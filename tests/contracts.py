"""Offline schema and semantic checks for maintainer tests and evaluation artifacts."""

import json
import hashlib
import re
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "over" / "schemas"
WEIGHTS = {"critical": 8, "high": 5, "medium": 2, "low": 1, "info": 1}
DIMENSIONS = {
    "discovery", "requirements", "code-quality", "architecture", "functionality", "security",
    "performance", "ux-accessibility", "testing", "reliability", "integration", "data-integrity",
    "maintainability", "deployment-operations", "release-readiness"
}


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def validator():
    documents = [read_json(path) for path in sorted(SCHEMAS.glob("*.schema.json"))]
    registry = Registry().with_resources(
        (doc["$id"], Resource.from_contents(doc)) for doc in documents
    )
    schema = read_json(SCHEMAS / "audit-report.schema.json")
    return Draft202012Validator(schema, registry=registry, format_checker=FormatChecker())


def unresolved(finding):
    return finding["state"] != "rejected" and finding["verification"]["status"] in {
        "open", "not-reproduced", "partially-fixed", "unverifiable"
    }


def content_digest(value):
    """Deterministic JSON integrity digest, not identity authentication."""
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=True, allow_nan=False).encode()).hexdigest()


def review_subject(report):
    subject = {k: v for k, v in report.items() if k not in {"summary", "independence", "evidence"}}
    subject["authors"] = {k: report["independence"][k] for k in ("implementer", "audit_author")}
    subject["evidence"] = [e for e in report["evidence"] if e["kind"] != "review"]
    return content_digest(subject)


def approval_binding(report):
    review = report["independence"]
    return {"repository_id": report["repository_id"], "audit_id": report["audit_id"],
            "revision": report["revision"], "reviewer": review["reviewer"],
            "reviewer_role": review["reviewer_role"], "scope": review["scope"],
            "decision": review["status"], "subject_sha256": review_subject(report)}


def timestamp(value):
    """Accept RFC3339 casing; unsupported leap seconds return a controlled error."""
    if re.search(r"\.\d{7,}", value):
        raise ValueError("submicrosecond timestamps are unsupported")
    return datetime.fromisoformat(value.upper().replace("Z", "+00:00")).astimezone(timezone.utc)


def checkpoint_metrics(checkpoints):
    applicable = [c for c in checkpoints if c["applicability"] == "applicable"]
    evaluated = [c for c in applicable if c["result"] in {"pass", "fail"}]
    total = sum(WEIGHTS[c["risk"]] for c in applicable)
    checked = sum(WEIGHTS[c["risk"]] for c in evaluated)
    passing = sum(WEIGHTS[c["risk"]] for c in evaluated if c["result"] == "pass")
    return {"score": float(round(Fraction(100 * passing, total), 2)) if total else None,
            "coverage": float(round(Fraction(checked, total), 2)) if total else None,
            "passing_weight": passing, "evaluated_weight": checked, "applicable_weight": total}


def expected_summary(report):
    """Executable policy oracle; input truth still requires independent review."""
    applicable = [c for c in report["checkpoints"] if c["applicability"] == "applicable"]
    metrics = checkpoint_metrics(report["checkpoints"])
    total, checked = metrics["applicable_weight"], metrics["evaluated_weight"]
    open_findings = [f for f in report["findings"] if unresolved(f)]
    confirmed = [f for f in open_findings if f["state"] == "confirmed"]
    pending_severe = any(f["state"] in {"probable", "unverified"} and
                         f["severity"] in {"critical", "high"} for f in open_findings)
    approved = report["independence"]["status"] == "approved"
    full = report["mode"] == "full"
    full_plan_complete = {c["dimension"] for c in report["checkpoints"]} == DIMENSIONS
    if any(f["severity"] == "critical" for f in confirmed):
        gate = "BLOCKED"
    elif any(f["severity"] in {"high", "medium"} for f in confirmed):
        gate = "NEEDS CHANGES"
    elif (pending_severe or not checked or
          (report["previous_audit"] is not None and
           report["previous_audit"].get("status") == "unavailable") or
          any(c["mandatory"] and c["result"] == "not-run" for c in applicable) or
          (full and (checked != total or not approved or not full_plan_complete or
                     report["independence"]["scope"] != "release" or
                     report["independence"]["reviewer_role"] != "release-reviewer"))):
        gate = "INSUFFICIENT EVIDENCE"
    elif open_findings or checked != total or not approved:
        gate = "PASS WITH WARNINGS"
    else:
        gate = "PASS"
    release = "not-assessed"
    if full:
        release = ("ready" if gate == "PASS" else "not-ready" if gate in {
            "BLOCKED", "NEEDS CHANGES"
        } else "insufficient-evidence")
    dimensions = [{"dimension": dimension, **checkpoint_metrics(
        [c for c in report["checkpoints"] if c["dimension"] == dimension])}
        for dimension in sorted({c["dimension"] for c in report["checkpoints"]})]
    # Fixed equal dimension budgets prevent test-heavy dimensions dominating a score.
    scored = [Fraction(100 * d["passing_weight"], d["applicable_weight"])
              for d in dimensions if d["applicable_weight"]]
    covered = [Fraction(d["evaluated_weight"], d["applicable_weight"])
               for d in dimensions if d["applicable_weight"]]
    metrics["score"] = float(round(sum(scored) / len(scored), 2)) if scored else None
    metrics["coverage"] = float(round(sum(covered) / len(covered), 2)) if covered else None
    return {"policy": "over-0.3", **metrics, "dimensions": dimensions,
            "gate": gate, "release_decision": release}


def report_errors(report):
    """Return structural/cross-reference/policy errors, never fetch remote resources."""
    errors = [f"{list(error.path)}: {error.message}" for error in validator().iter_errors(report)]
    if errors:
        return errors
    for group in ("evidence", "findings", "checkpoints", "requirements"):
        ids = [item["id"] for item in report[group]]
        if len(ids) != len(set(ids)):
            errors.append(f"duplicate {group} IDs")
    evidence = {item["id"]: item for item in report["evidence"]}
    findings = {item["id"]: item for item in report["findings"]}
    requirements = {item["id"] for item in report["requirements"]}
    try:
        report_time = timestamp(report["created_at"])
        plan_time = timestamp(report["planned_at"])
        times = {e["id"]: timestamp(e["observed_at"]) for e in report["evidence"]}
        for finding in report["findings"]:
            if finding["verification"]["remediation"]:
                timestamp(finding["verification"]["remediation"]["authorized_at"])
    except (ValueError, OverflowError):
        return errors + ["unsupported RFC3339 timestamp"]
    if plan_time > report_time:
        errors.append("plan cannot postdate report")
    supplied_previous = report["previous_audit"]
    unavailable_previous = supplied_previous is not None and supplied_previous.get("status") == "unavailable"
    previous = None if unavailable_previous else supplied_previous
    if unavailable_previous:
        if report["mode"] != "post-fix":
            errors.append("unavailable baseline is only valid for post-fix mode")
        if not report["limitations"]:
            errors.append("unavailable baseline requires an explicit limitation")
    prior_evidence = {e["id"]: e for e in previous["evidence"]} if previous else {}

    def historical(item):
        """Ownership follows retained identity, without relabeling original records."""
        return bool(previous and item["id"] in prior_evidence and
                    item["context"]["audit_id"] == previous["audit_id"] and
                    item["context"]["repository_id"] == previous["repository_id"] and
                    item["revision"] == previous["revision"])

    for owner in [report] + ([previous] if previous else []):
        paths = [a["path"] for a in owner["artifacts"]]
        if len(paths) != len(set(paths)):
            errors.append("duplicate artifact paths")
        if owner["revision"].startswith("snapshot:sha256:") and owner["revision"] != (
                "snapshot:sha256:" + content_digest(sorted(owner["artifacts"], key=lambda a: a["path"]))):
            errors.append("snapshot revision disagrees with artifact manifest")
    for item in evidence.values():
        if times[item["id"]] > report_time:
            errors.append(f"{item['id']}: evidence cannot postdate report")
        context = item["context"]
        original = historical(item) or context["stage"] == "original"
        owner = previous if original else report
        if not owner or any((context["repository_id"] != report["repository_id"],
                             context["audit_id"] != owner["audit_id"],
                             item["revision"] != owner["revision"])):
            errors.append(f"{item['id']}: evidence context mismatch")
        manifest = {a["path"]: a["sha256"] for a in owner["artifacts"]} if owner else {}
        if any(manifest.get(a["path"]) != a["sha256"] for a in context["artifacts"]):
            errors.append(f"{item['id']}: stale or unknown artifact")
        if not original and times[item["id"]] < plan_time:
            errors.append(f"{item['id']}: current evidence predates plan")
        if (item["kind"] == "review") != (context["stage"] == "review"):
            errors.append(f"{item['id']}: review stage/kind mismatch")
        if any(fid not in findings for fid in context["finding_ids"]):
            errors.append(f"{item['id']}: unknown finding binding")
        if context["stage"] not in {"verification", "remediation"} and context["attempt_id"] is not None:
            errors.append(f"{item['id']}: remediation attempt requires verification or remediation stage")

    def check_refs(ids, known, owner):
        for item_id in ids:
            if item_id not in known:
                errors.append(f"{owner}: unknown reference {item_id}")

    def direct(ids, current=False, method=None, finding_id=None, stage=None, attempt=None, successful=False):
        kinds = {"command"} if method == "execution" else {"interaction"} if method == "interaction" else {
            "static", "command", "interaction"
        }
        return any(evidence.get(item_id, {}).get("execution_status") in {
            "passed", "failed", "observed"
        } and evidence.get(item_id, {}).get("kind") in kinds
            and (not current or (evidence.get(item_id, {}).get("revision") == report["revision"]
                                 and evidence[item_id]["context"]["audit_id"] == report["audit_id"]
                                 and not historical(evidence[item_id])))
            and (finding_id is None or finding_id in evidence[item_id]["context"]["finding_ids"])
            and (stage is None or (historical(evidence[item_id]) if stage == "original"
                                  else evidence[item_id]["context"]["stage"] == stage))
            and (attempt is None or evidence[item_id]["context"]["attempt_id"] == attempt)
            and (not successful or evidence[item_id]["execution_status"] != "failed")
            for item_id in ids)

    independence = report["independence"]
    check_refs(independence["evidence_ids"], evidence, "independence")
    if independence["status"] in {"approved", "rejected"}:
        identities = [independence[k].strip().casefold() for k in
                      ("implementer", "audit_author", "reviewer")]
        if not all(identities):
            errors.append("review identities cannot be blank")
        if identities[2] in identities[:2]:
            errors.append("reviewer must differ from implementer and audit author")
        expected_binding = approval_binding(report)
        if not any(evidence.get(item_id, {}).get("kind") == "review" and
                   {k: evidence[item_id].get("review_binding", {}).get(k) for k in expected_binding} == expected_binding and
                   evidence[item_id]["revision"] == report["revision"] and
                   times[item_id] >= max([plan_time] + [times[e["id"]] for e in report["evidence"]
                                                       if e["kind"] != "review"])
                   for item_id in independence["evidence_ids"]):
            errors.append("review lacks current evidence bound to subject, decision, scope and reviewer role")
    for finding in findings.values():
        check_refs(finding["evidence_ids"], evidence, finding["id"])
        verification = finding["verification"]
        check_refs(verification["evidence_ids"], evidence, finding["id"] + " verification")
        if finding["state"] in {"confirmed", "probable", "rejected"} and not direct(
                finding["evidence_ids"], finding_id=finding["id"]):
            errors.append(f"{finding['id']}: state requires direct evidence")
        if verification["status"] in {"fixed", "rejected", "not-reproduced"} and not direct(
                verification["evidence_ids"], current=True, finding_id=finding["id"], stage="verification"):
            errors.append(f"{finding['id']}: verification requires current direct evidence")
        if verification["status"] in {"rejected", "not-reproduced"}:
            floor = max([plan_time] + [times[e] for e in finding["evidence_ids"] if e in times])
            if any(times[e] < floor for e in verification["evidence_ids"] if e in times):
                errors.append(f"{finding['id']}: verification predates original support")
        if verification["status"] == "fixed" and not direct(
                set(verification["evidence_ids"]) - set(finding["evidence_ids"]), current=True,
                finding_id=finding["id"], stage="verification", successful=True):
            errors.append(f"{finding['id']}: fixed requires new evidence distinct from original support")
        if verification["status"] == "fixed":
            remediation = verification["remediation"]
            if not previous or finding["id"] not in previous["finding_ids"] or not remediation:
                errors.append(f"{finding['id']}: fixed requires original audit and remediation provenance")
            elif any(remediation[k] != value for k, value in {
                    "repository_id": report["repository_id"], "audit_id": report["audit_id"],
                    "finding_id": finding["id"], "source_revision": previous["revision"],
                    "candidate_revision": report["revision"]}.items()):
                errors.append(f"{finding['id']}: remediation binding mismatch")
            elif not direct(verification["evidence_ids"], current=True, finding_id=finding["id"],
                            stage="verification", attempt=remediation["attempt_id"], successful=True):
                errors.append(f"{finding['id']}: verification does not bind remediation attempt")
            if remediation:
                authorized_artifacts = remediation["authorized_artifacts"]
                if (not authorized_artifacts or any(a not in report["artifacts"] for a in authorized_artifacts) or
                        any(a not in authorized_artifacts for e in
                            verification["evidence_ids"] + remediation["execution_evidence_ids"] if e in evidence
                            for a in evidence[e]["context"]["artifacts"])):
                    errors.append(f"{finding['id']}: verification exceeds authorized artifact scope")
                expected_operation = "modify" if remediation["mode"] == "executed" else "inspect"
                if remediation["operation"] != expected_operation:
                    errors.append(f"{finding['id']}: authorization operation mismatch")
                check_refs(remediation["execution_evidence_ids"], evidence, finding["id"] + " execution")
                authorized = timestamp(remediation["authorized_at"])
                support_times = [times[e] for e in finding["evidence_ids"] if e in times]
                execution_times = [times[e] for e in remediation["execution_evidence_ids"] if e in times]
                if remediation["mode"] == "executed":
                    if not direct(remediation["execution_evidence_ids"], current=True, method="execution",
                                  finding_id=finding["id"], stage="remediation", attempt=remediation["attempt_id"],
                                  successful=True):
                        errors.append(f"{finding['id']}: executed remediation requires bound command evidence")
                    if any(t < max([plan_time, authorized] + support_times) for t in execution_times):
                        errors.append(f"{finding['id']}: execution predates authorization or original support")
                elif remediation["execution_evidence_ids"]:
                    errors.append(f"{finding['id']}: inspection cannot claim remediation execution")
                floor = max([plan_time, authorized] + support_times + execution_times)
                if authorized > report_time or any(times[e] < floor for e in verification["evidence_ids"] if e in times):
                    errors.append(f"{finding['id']}: verification predates plan, authorization or original support")
        retained = previous and finding["id"] in previous["finding_ids"]
        if (unresolved(finding) and finding["state"] in {"confirmed", "probable"} and not retained
                and not direct(finding["evidence_ids"], current=True, finding_id=finding["id"])):
            errors.append(f"{finding['id']}: unresolved claim lacks current direct evidence")
    criteria = set()
    for checkpoint in report["checkpoints"]:
        key = (checkpoint["dimension"], " ".join(checkpoint["criterion"].split()).casefold())
        if key in criteria:
            errors.append(f"{checkpoint['id']}: duplicate acceptance criterion")
        criteria.add(key)
        check_refs(checkpoint["requirement_ids"], requirements, checkpoint["id"])
        check_refs(checkpoint["evidence_ids"], evidence, checkpoint["id"])
        check_refs(checkpoint["finding_ids"], findings, checkpoint["id"])
        if checkpoint["result"] in {"pass", "fail"} and not direct(
                checkpoint["evidence_ids"], current=True, method=checkpoint["method"],
                successful=checkpoint["result"] == "pass"):
            errors.append(f"{checkpoint['id']}: evaluated check requires current direct evidence for its method")
        linked = [findings[item] for item in checkpoint["finding_ids"] if item in findings]
        if checkpoint["result"] == "fail" and not any(
                f["state"] == "confirmed" and unresolved(f) for f in linked):
            errors.append(f"{checkpoint['id']}: failure requires confirmed open finding")
        if checkpoint["result"] == "pass" and any(unresolved(f) for f in linked):
            errors.append(f"{checkpoint['id']}: passing check links unresolved finding")
    if previous:
        if previous["audit_id"] == report["audit_id"]:
            errors.append("previous audit cannot refer to itself")
        if previous["repository_id"] != report["repository_id"]:
            errors.append("previous audit belongs to another repository")
        if previous["revision"] == report["revision"]:
            errors.append("post-fix requires a distinct candidate revision")
        originals = {f["id"]: f for f in previous["findings"]}
        if len(originals) != len(previous["findings"]) or set(originals) != set(previous["finding_ids"]):
            errors.append("original finding inventory mismatch")
        original_evidence = {e["id"]: e for e in previous["evidence"]}
        if len(original_evidence) != len(previous["evidence"]):
            errors.append("duplicate original evidence IDs")
        for item in report["evidence"]:
            if (historical(item) or item["context"]["stage"] == "original") and original_evidence.get(item["id"]) != item:
                errors.append(f"{item['id']}: original evidence content must be retained")
        for finding_id in previous["finding_ids"]:
            if finding_id not in findings:
                errors.append(f"previous finding {finding_id} must be retained")
            else:
                original = originals.get(finding_id, {})
                current = findings[finding_id]
                retained_keys = set(original) - {"verification"}
                if current["state"] == "rejected" and current["verification"]["status"] == "rejected":
                    retained_keys.discard("state")  # Original state remains in the immutable snapshot.
                if any(current.get(k) != original[k] for k in retained_keys):
                    errors.append(f"{finding_id}: original finding content must be retained")
                if not direct(current["evidence_ids"], finding_id=finding_id, stage="original"):
                    errors.append(f"{finding_id}: original direct evidence must be retained")
                if any(e not in original_evidence for e in original.get("evidence_ids", [])):
                    errors.append(f"{finding_id}: original support missing from prior evidence inventory")
    if report["mode"] == "full":
        mapped = {rid for checkpoint in report["checkpoints"] for rid in checkpoint["requirement_ids"]}
        if requirements - mapped:
            errors.append("full audit omits declared requirement decisions")
    if report["summary"] != expected_summary(report):
        errors.append("summary disagrees with scoring/gate policy")
    return errors
