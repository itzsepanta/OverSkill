"""Offline maintainer validation of preserved, unmodified OVER report bytes.

This module is evaluation tooling, not part of the runtime Skill package. It
never repairs a report, executes an artifact, or retrieves a remote schema.
"""

import argparse
import hashlib
import importlib.metadata
import json
import math
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import platform
import re
import stat
import subprocess
import sys

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATHS = ("over/schemas/audit-report.schema.json", "over/schemas/finding.schema.json")
HARNESS_VERSION = "1.0.0"


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def strict_json(raw):
    """Decode exactly one UTF-8 JSON object; retain no normalized replacement."""
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError(f"duplicate object key: {key!r}")
            result[key] = value
        return result

    def constant(value):
        raise ValueError(f"non-JSON numeric constant: {value}")

    def number(value):
        parsed = float(value)
        if not math.isfinite(parsed):
            raise ValueError(f"number exceeds finite validator range: {value}")
        return parsed

    document = json.loads(raw.decode("utf-8", errors="strict"),
                          object_pairs_hook=pairs, parse_constant=constant, parse_float=number)
    if not isinstance(document, dict):
        raise ValueError("report input must contain one JSON object")
    return document


def pointer(value, address):
    """Select an explicitly addressed preserved object; inherit no wrapper data."""
    if not address:
        return value
    if not address.startswith("/") or re.search(r"~(?![01])", address):
        raise ValueError("invalid JSON pointer")
    for token in address[1:].split("/"):
        token = token.replace("~1", "/").replace("~0", "~")
        if isinstance(value, list):
            if not re.fullmatch(r"0|[1-9][0-9]*", token):
                raise ValueError("JSON pointer array index must be canonical")
            value = value[int(token)]
        elif isinstance(value, dict):
            value = value[token]
        else:
            raise ValueError("JSON pointer traverses a scalar")
    if not isinstance(value, dict):
        raise ValueError("selected report must be a JSON object")
    return value


def _git(*arguments):
    return subprocess.run(["git", "-C", str(ROOT), *arguments], check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout


def load_contract(revision=None):
    """Load only the two exact local schemas, optionally from an existing commit."""
    if revision is not None and not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", revision):
        raise ValueError("contract revision must be a full lowercase Git object ID")
    if revision:
        resolved = _git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
        read = lambda path: _git("show", resolved + ":" + path)
    else:
        try:
            resolved = _git("rev-parse", "HEAD").decode().strip()
        except (OSError, subprocess.CalledProcessError):
            resolved = None
        read = lambda path: (ROOT / path).read_bytes()
    documents = [(path, read(path)) for path in SCHEMA_PATHS]
    schemas = [strict_json(raw) for _, raw in documents]
    for schema in schemas:
        Draft202012Validator.check_schema(schema)
    registry = Registry().with_resources((s["$id"], Resource.from_contents(s)) for s in schemas)
    entries = [{"path": path, "sha256": sha256(raw), "id": schema["$id"]}
               for (path, raw), schema in zip(documents, schemas)]
    metadata = {
        "schema_version": schemas[0]["properties"]["schema_version"]["const"],
        "source": "git-commit" if revision else "working-tree",
        "base_git_revision": resolved,
        "schemas": entries,
        "bundle_sha256": sha256(json.dumps(entries, sort_keys=True, separators=(",", ":")).encode()),
        "skill_file_sha256": sha256(read("over/SKILL.md")),
    }
    return {
        "validator": Draft202012Validator(schemas[0], registry=registry, format_checker=FormatChecker()),
        "metadata": metadata,
        # Existing historical semantics are not silently replaced with today's.
        "current_semantics": revision is None,
    }


def _diagnostic(error):
    return {"instance_path": list(error.absolute_path),
            "schema_path": list(error.absolute_schema_path),
            "keyword": error.validator, "message": error.message}


def _completion(report, schema_errors):
    reasons = [{"code": "missing-required-data", "instance_path": list(e.absolute_path),
                "message": e.message} for e in schema_errors if e.validator == "required"]
    checkpoints = report.get("checkpoints")
    if isinstance(checkpoints, list):
        reasons += [{"code": "checkpoint-not-run", "instance_path": ["checkpoints", i],
                     "message": "Applicable checkpoint was not run"}
                    for i, c in enumerate(checkpoints) if isinstance(c, dict)
                    and c.get("applicability") == "applicable" and c.get("result") == "not-run"]
        if report.get("mode") == "full":
            from tests.contracts import DIMENSIONS
            represented = {c["dimension"] for c in checkpoints if isinstance(c, dict)
                           and isinstance(c.get("dimension"), str)}
            missing = sorted(DIMENSIONS - represented)
            if missing:
                reasons.append({"code": "full-plan-dimensions-missing", "instance_path": ["checkpoints"],
                                "dimensions": missing, "message": "Full plan omits required dimension decisions"})
            requirements = report.get("requirements")
            if isinstance(requirements, list):
                declared = {r["id"] for r in requirements if isinstance(r, dict) and isinstance(r.get("id"), str)}
                mapped = {rid for c in checkpoints if isinstance(c, dict) and isinstance(c.get("requirement_ids"), list)
                          for rid in c["requirement_ids"] if isinstance(rid, str)}
                unmapped = sorted(declared - mapped)
                if unmapped:
                    reasons.append({"code": "full-plan-requirements-unmapped", "instance_path": ["requirements"],
                                    "requirement_ids": unmapped, "message": "Full plan omits declared requirement decisions"})
    independence = report.get("independence")
    if report.get("mode") == "full" and isinstance(independence, dict) and independence.get("status") == "pending":
        reasons.append({"code": "release-review-pending", "instance_path": ["independence"],
                        "message": "Full-mode independent release review is pending"})
    if (report.get("mode") == "full" and isinstance(independence, dict)
            and independence.get("status") in {"approved", "rejected"}
            and (independence.get("scope") != "release" or independence.get("reviewer_role") != "release-reviewer")):
        reasons.append({"code": "full-release-review-missing", "instance_path": ["independence"],
                        "message": "Full mode requires a release-scoped decision from a release-reviewer"})
    previous = report.get("previous_audit")
    if isinstance(previous, dict) and previous.get("status") == "unavailable":
        reasons.append({"code": "prior-audit-unavailable", "instance_path": ["previous_audit"],
                        "message": "Original audit baseline is explicitly unavailable"})
    return {"status": "incomplete" if reasons else "complete" if not schema_errors else "unknown",
            "diagnostics": reasons}


def _is_link(path):
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0) & 0x400)


def _safe_parts(relative):
    if (not isinstance(relative, str) or not relative or "\\" in relative or "\0" in relative
            or ":" in relative or PurePosixPath(relative).is_absolute()
            or PureWindowsPath(relative).is_absolute()
            or any(part in {"", ".", ".."} for part in relative.split("/"))):
        raise ValueError("unsafe artifact path")
    return relative.split("/")


def _windows_open(path, root):
    """Inspect the opened handle's final path before reading any artifact bytes."""
    import ctypes
    from ctypes import wintypes
    import msvcrt

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    create = kernel.CreateFileW
    create.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
                       wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
    create.restype = wintypes.HANDLE
    # OPEN_REPARSE_POINT prevents following a final symlink; sharing only reads
    # prevents replacement/writes to the opened file while its digest is read.
    handle = create(str(path), 0x80000000, 1, None, 3, 0x00200000, None)
    if handle == wintypes.HANDLE(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        final = kernel.GetFinalPathNameByHandleW
        final.argtypes = [wintypes.HANDLE, wintypes.LPWSTR, wintypes.DWORD, wintypes.DWORD]
        final.restype = wintypes.DWORD
        buffer = ctypes.create_unicode_buffer(32768)
        length = final(handle, buffer, len(buffer), 0)
        if not length or length >= len(buffer):
            raise OSError("cannot resolve opened artifact handle")
        name = buffer.value
        name = "\\\\" + name[8:] if name.startswith("\\\\?\\UNC\\") else name.removeprefix("\\\\?\\")
        Path(name).relative_to(root)
        descriptor = msvcrt.open_osfhandle(handle, os.O_RDONLY | os.O_BINARY)
        handle = None  # descriptor owns it now
        return descriptor
    finally:
        if handle is not None:
            close = kernel.CloseHandle
            close.argtypes = [wintypes.HANDLE]
            close.restype = wintypes.BOOL
            close(handle)


def artifact_digest(root, relative):
    """Hash a regular file under root, refusing symlinks/reparse points and escapes."""
    parts = _safe_parts(relative)
    root = Path(root).absolute()
    # Reject a link in the supplied root itself or any path component.
    for item in [*reversed(root.parents), root]:
        if _is_link(item):
            raise ValueError("evidence root contains a symlink or reparse point")
    root = root.resolve(strict=True)
    candidate = root.joinpath(*parts)
    current = root
    for part in parts:
        current = current / part
        if _is_link(current):
            raise ValueError("artifact path contains a symlink or reparse point")
    candidate.resolve(strict=True).relative_to(root)
    if os.name == "nt":
        descriptor = _windows_open(candidate, root)
    else:
        # Open each directory by descriptor so an intervening directory cannot
        # be replaced with a followed link between inspection and open.
        directory = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            for part in parts[:-1]:
                child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=directory)
                os.close(directory)
                directory = child
            descriptor = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=directory)
        finally:
            os.close(directory)
    with os.fdopen(descriptor, "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("artifact must be a regular non-reparse file")
        digest = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
        return digest.hexdigest()


def _verifiability(report, evidence_root, previous_evidence_root, skill_revision):
    diagnostics, artifacts = [], []
    if skill_revision is None:
        diagnostics.append({"code": "producer-revision-unavailable", "message": "Actual Skill producer revision was not supplied"})
    owners = [("current", report, evidence_root)]
    previous = report.get("previous_audit")
    if isinstance(previous, dict) and previous.get("status") != "unavailable":
        owners.append(("previous", previous, previous_evidence_root))
    for stage, owner, root in owners:
        manifest = owner.get("artifacts")
        if not isinstance(manifest, list) or not manifest:
            diagnostics.append({"code": "manifest-unavailable", "stage": stage,
                                "message": "No nonempty artifact manifest is available"})
            continue
        if root is None:
            diagnostics.append({"code": "evidence-root-unavailable", "stage": stage,
                                "message": "Artifact bytes were not supplied for independent hashing"})
        for entry in manifest:
            record = {"stage": stage, "path": entry.get("path") if isinstance(entry, dict) else None,
                      "expected_sha256": entry.get("sha256") if isinstance(entry, dict) else None,
                      "actual_sha256": None, "status": "not-checked"}
            if root is not None:
                try:
                    record["actual_sha256"] = artifact_digest(root, record["path"])
                    record["status"] = "match" if record["actual_sha256"] == record["expected_sha256"] else "mismatch"
                except (OSError, ValueError, TypeError) as error:
                    record.update(status="unavailable", diagnostic=str(error))
            artifacts.append(record)
    for i, item in enumerate(report.get("evidence", []) if isinstance(report.get("evidence"), list) else []):
        if isinstance(item, dict) and item.get("execution_status") in {"skipped", "not-available"}:
            diagnostics.append({"code": "evidence-not-observed", "instance_path": ["evidence", i],
                                "message": "Evidence records an unavailable or skipped observation"})
    for i, finding in enumerate(report.get("findings", []) if isinstance(report.get("findings"), list) else []):
        verification = finding.get("verification") if isinstance(finding, dict) else None
        if isinstance(verification, dict) and verification.get("status") == "unverifiable":
            diagnostics.append({"code": "finding-unverifiable", "instance_path": ["findings", i],
                                "message": "Finding verification is explicitly unverifiable"})
    if isinstance(previous, dict) and previous.get("status") == "unavailable":
        diagnostics.append({"code": "prior-audit-unavailable", "message": "Original audit provenance is unavailable"})
    checked = bool(artifacts) and all(a["status"] == "match" for a in artifacts)
    return {"status": "artifact-integrity-consistent" if checked and not diagnostics else "unverifiable",
            "artifact_integrity": "consistent" if checked else "failed" if any(a["status"] in {"mismatch", "unavailable"} for a in artifacts) else "not-checked",
            "diagnostics": diagnostics, "artifacts": artifacts,
            "scope": "Artifact byte consistency only; observation truth, identity and authorization are not authenticated"}


def validate_bytes(raw, *, source=None, instance_pointer="", contract=None,
                   skill_revision=None, evidence_root=None, previous_evidence_root=None):
    """Return a receipt with independent axes. Raw bytes are never rewritten."""
    if skill_revision is not None and not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", skill_revision):
        raise ValueError("Skill revision must be a full lowercase Git object ID")
    contract = contract or load_contract()
    semantic_path = ROOT / "tests/contracts.py"
    result = {
        "receipt_version": "1.0.0", "input": {"source": str(source) if source is not None else None,
            "raw_bytes": len(raw), "raw_sha256": sha256(raw), "instance_pointer": instance_pointer,
            "modified": False},
        "contract": contract["metadata"],
        "producer": {"skill_revision": skill_revision, "provenance": "caller-declared; not authenticated"},
        "validator": {"name": "OVER offline conformance", "version": HARNESS_VERSION,
            "harness_sha256": sha256(Path(__file__).read_bytes()),
            "semantic_source_sha256": sha256(semantic_path.read_bytes()),
            "python": platform.python_version(),
            "jsonschema": importlib.metadata.version("jsonschema"),
            "referencing": importlib.metadata.version("referencing"),
            "schema_engine": "Draft202012Validator with FormatChecker and local-only Registry"},
        "parse": {"status": "not-evaluated", "diagnostics": []},
        "selection": {"status": "not-evaluated", "diagnostics": []},
        "schema": {"status": "not-evaluated", "diagnostics": []},
        "semantic": {"status": "not-evaluated", "diagnostics": []},
        "completion": {"status": "not-evaluated", "diagnostics": []},
        "verifiability": {"status": "not-evaluated", "diagnostics": []},
    }
    try:
        document = strict_json(raw)
    except (UnicodeError, ValueError, RecursionError) as error:
        result["parse"] = {"status": "invalid", "diagnostics": [{"message": str(error)}]}
        return result
    result["parse"]["status"] = "valid"
    try:
        report = pointer(document, instance_pointer)
    except (KeyError, IndexError, ValueError) as error:
        result["selection"] = {"status": "invalid", "diagnostics": [{"message": str(error)}]}
        return result
    result["selection"]["status"] = "valid"
    errors = list(contract["validator"].iter_errors(report))
    result["schema"] = {"status": "invalid" if errors else "valid", "diagnostics": [_diagnostic(e) for e in errors]}
    if not errors and contract["current_semantics"]:
        from tests.contracts import report_errors
        try:
            semantic = report_errors(report)
            result["semantic"] = {"status": "invalid" if semantic else "valid",
                                  "diagnostics": [{"message": e} for e in semantic]}
        except Exception as error:
            result["semantic"] = {"status": "error", "diagnostics": [{
                "code": "validator-error", "message": f"{type(error).__name__}: {error}"}]}
    else:
        result["semantic"]["diagnostics"] = [{"message": "Blocked by schema errors" if errors else "Pinned historical schema selected; current semantic rules are inapplicable"}]
    result["completion"] = _completion(report, errors)
    result["verifiability"] = _verifiability(report, evidence_root, previous_evidence_root, skill_revision)
    return result


def _preserve(path, raw):
    """Create immutable evidence, or accept an existing identical copy."""
    try:
        with path.open("xb") as stream:
            stream.write(raw)
    except FileExistsError:
        if path.read_bytes() != raw:
            raise ValueError(f"refusing to replace different preserved bytes: {path}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--skill-revision", help="actual producer commit, recorded as caller-declared provenance")
    parser.add_argument("--contract-revision", help="existing full Git commit ID; schema-only historical comparison")
    parser.add_argument("--instance-pointer", default="", help="explicit JSON pointer into an unchanged wrapper")
    parser.add_argument("--evidence-root", type=Path)
    parser.add_argument("--previous-evidence-root", type=Path)
    parser.add_argument("--output", type=Path, help="write the JSON receipt (stdout by default)")
    parser.add_argument("--preserve-dir", type=Path, help="retain raw bytes and receipt under content-addressed names")
    args = parser.parse_args(argv)
    try:
        if args.output and (args.output.resolve() == args.report.resolve() or
                            args.output.exists() and os.path.samefile(args.output, args.report)):
            raise ValueError("receipt output cannot overwrite the raw input")
        raw = args.report.read_bytes()
        result = validate_bytes(raw, source=args.report, instance_pointer=args.instance_pointer,
            contract=load_contract(args.contract_revision), skill_revision=args.skill_revision,
            evidence_root=args.evidence_root, previous_evidence_root=args.previous_evidence_root)
        encoded = (json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False) + "\n").encode("utf-8")
        if args.preserve_dir:
            args.preserve_dir.mkdir(parents=True, exist_ok=True)
            stem = result["input"]["raw_sha256"]
            _preserve(args.preserve_dir / (stem + ".raw"), raw)
            receipt = stem + "." + sha256(encoded) + ".validation.json"
            _preserve(args.preserve_dir / receipt, encoded)
        if args.output:
            args.output.write_bytes(encoded)
        else:
            sys.stdout.buffer.write(encoded)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.stderr.write(f"conformance tool error: {error}\n")
        return 2
    # Exit 0 is contract conformance, not release approval or evidence truth.
    return 0 if result["schema"]["status"] == result["semantic"]["status"] == "valid" else 1


if __name__ == "__main__":
    raise SystemExit(main())
