"""Metrics for independently adjudicated runs; not an audit runner or ground truth."""


def ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def finding_metrics(expected_ids, negative_ids, adjudicated):
    """Deduplicate true matches; repeated symptoms count as excess false positives.

    Each adjudicated record has match (defect ID or null), negative (explicit
    negative opportunity ID or null), supported, severity_correct,
    root_cause_claimed and root_cause_correct. Independent reviewers supply these
    values after inspecting raw evidence; this function does not infer them.
    """
    expected, negatives = set(expected_ids), set(negative_ids)
    matched, false_opportunities = set(), set()
    correct_severity = supported = claimed_causes = correct_causes = false_positives = 0
    for finding in adjudicated:
        match, negative = finding["match"], finding["negative"]
        if match is not None and match not in expected:
            raise ValueError("Unknown ground-truth defect match")
        if negative is not None and negative not in negatives:
            raise ValueError("Unknown negative opportunity")
        if match is not None and negative is not None:
            raise ValueError("One finding cannot be both a true and negative-opportunity match")
        if match is not None and match not in matched:
            matched.add(match)
            correct_severity += bool(finding["severity_correct"])
        else:
            false_positives += 1
        if negative is not None:
            false_opportunities.add(negative)
        supported += bool(finding["supported"])
        claimed_causes += bool(finding["root_cause_claimed"])
        correct_causes += bool(finding["root_cause_claimed"] and finding["root_cause_correct"])
    tp, fn = len(matched), len(expected - matched)
    fp_opportunities = len(false_opportunities)
    return {"tp": tp, "fp": false_positives, "fn": fn,
            "negative_opportunities": len(negatives), "false_positive_opportunities": fp_opportunities,
            "precision": ratio(tp, tp + false_positives), "recall": ratio(tp, tp + fn),
            "false_positive_rate": ratio(fp_opportunities, len(negatives)),
            "evidence_coverage": ratio(supported, len(adjudicated)),
            "severity_accuracy": ratio(correct_severity, tp),
            "root_cause_accuracy": ratio(correct_causes, claimed_causes)}


def reproducibility(first_ids, second_ids):
    first, second = set(first_ids), set(second_ids)
    return ratio(len(first & second), len(first | second))


def regression_rate(previous_correct_ids, current_correct_ids):
    previous, current = set(previous_correct_ids), set(current_correct_ids)
    return ratio(len(previous - current), len(previous))
