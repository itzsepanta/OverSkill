"""Offline schema and semantic checks for maintainer tests and evaluation artifacts."""

import json
from datetime import datetime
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
        "open", "not-reproduced"
    }


def checkpoint_metrics(checkpoints):
    applicable = [c for c in checkpoints if c["applicability"] == "applicable"]
    evaluated = [c for c in applicable if c["result"] in {"pass", "fail"}]
    total = sum(WEIGHTS[c["risk"]] for c in applicable)
    checked = sum(WEIGHTS[c["risk"]] for c in evaluated)
    passing = sum(WEIGHTS[c["risk"]] for c in evaluated if c["result"] == "pass")
    return {"score": float(round(Fraction(100 * passing, checked), 2)) if checked else None,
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
          any(c["mandatory"] and c["result"] == "not-run" for c in applicable) or
          (full and (checked != total or not approved or not full_plan_complete))):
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
    scored = [Fraction(100 * d["passing_weight"], d["evaluated_weight"])
              for d in dimensions if d["evaluated_weight"]]
    covered = [Fraction(d["evaluated_weight"], d["applicable_weight"])
               for d in dimensions if d["applicable_weight"]]
    metrics["score"] = float(round(sum(scored) / len(scored), 2)) if scored else None
    metrics["coverage"] = float(round(sum(covered) / len(covered), 2)) if covered else None
    return {"policy": "over-0.2", **metrics, "dimensions": dimensions,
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
    report_time = datetime.fromisoformat(report["created_at"].replace("Z", "+00:00"))
    if datetime.fromisoformat(report["planned_at"].replace("Z", "+00:00")) > report_time:
        errors.append("plan cannot postdate report")
    for item in evidence.values():
        if datetime.fromisoformat(item["observed_at"].replace("Z", "+00:00")) > report_time:
            errors.append(f"{item['id']}: evidence cannot postdate report")

    def check_refs(ids, known, owner):
        for item_id in ids:
            if item_id not in known:
                errors.append(f"{owner}: unknown reference {item_id}")

    def direct(ids, current=False, method=None):
        kinds = {"command"} if method == "execution" else {"interaction"} if method == "interaction" else {
            "static", "command", "interaction"
        }
        return any(evidence.get(item_id, {}).get("execution_status") in {
            "passed", "failed", "observed"
        } and evidence.get(item_id, {}).get("kind") in kinds
            and (not current or evidence.get(item_id, {}).get("revision") == report["revision"])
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
        expected_binding = {"audit_id": report["audit_id"], "revision": report["revision"],
                            "reviewer": independence["reviewer"]}
        if not any(evidence.get(item_id, {}).get("kind") == "review" and
                   evidence[item_id].get("review_binding") == expected_binding and
                   evidence[item_id]["revision"] == report["revision"]
                   for item_id in independence["evidence_ids"]):
            errors.append("review lacks current evidence bound to this report, revision and reviewer")
    for finding in findings.values():
        check_refs(finding["evidence_ids"], evidence, finding["id"])
        verification = finding["verification"]
        check_refs(verification["evidence_ids"], evidence, finding["id"] + " verification")
        if finding["state"] in {"confirmed", "probable", "rejected"} and not direct(finding["evidence_ids"]):
            errors.append(f"{finding['id']}: state requires direct evidence")
        if verification["status"] in {"fixed", "rejected", "not-reproduced"} and not direct(
                verification["evidence_ids"], current=True):
            errors.append(f"{finding['id']}: verification requires current direct evidence")
        if verification["status"] == "fixed" and not direct(
                set(verification["evidence_ids"]) - set(finding["evidence_ids"]), current=True):
            errors.append(f"{finding['id']}: fixed requires new evidence distinct from original support")
        if unresolved(finding) and finding["state"] in {"confirmed", "probable"} and not direct(
                finding["evidence_ids"], current=True):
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
                checkpoint["evidence_ids"], current=True, method=checkpoint["method"]):
            errors.append(f"{checkpoint['id']}: evaluated check requires current direct evidence for its method")
        linked = [findings[item] for item in checkpoint["finding_ids"] if item in findings]
        if checkpoint["result"] == "fail" and not any(
                f["state"] == "confirmed" and unresolved(f) for f in linked):
            errors.append(f"{checkpoint['id']}: failure requires confirmed open finding")
        if checkpoint["result"] == "pass" and any(unresolved(f) for f in linked):
            errors.append(f"{checkpoint['id']}: passing check links unresolved finding")
    previous = report["previous_audit"]
    if previous:
        if previous["audit_id"] == report["audit_id"]:
            errors.append("previous audit cannot refer to itself")
        for finding_id in previous["finding_ids"]:
            if finding_id not in findings:
                errors.append(f"previous finding {finding_id} must be retained")
            elif not any(evidence.get(e, {}).get("revision") == previous["revision"]
                         for e in findings[finding_id]["evidence_ids"]):
                errors.append(f"{finding_id}: original revision evidence must be retained")
    if report["mode"] == "full":
        mapped = {rid for checkpoint in report["checkpoints"] for rid in checkpoint["requirement_ids"]}
        if requirements - mapped:
            errors.append("full audit omits declared requirement decisions")
    if report["summary"] != expected_summary(report):
        errors.append("summary disagrees with scoring/gate policy")
    return errors
