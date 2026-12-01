"""Recompute audit, path and repair obligations from the complete request."""

from .causal import path_review
from .codec import canonical, digest
from .cumulative import task_results
from .evidence import inspect
from .findings import finding


def audit_issues(c, checked):
    issues = []
    for key in ("model", "necessary_conditions", "falsification", "contradictions", "source_integrity"):
        answer = getattr(c.audit, key)
        if answer.state != "supported":
            issues.append(("AUDIT_" + answer.state.upper(), key))
        if not answer.evidence_refs or any(checked[r]["witness"] is None for r in answer.evidence_refs):
            issues.append(("AUDIT_WITNESS_MISSING", key))
    return issues


def repair_issues(c, final):
    r = c.repair
    if r is None or not r.applied:
        return [("REPAIR_NOT_APPLIED", c.incident_id)]
    issues = []
    if not r.authorized or r.expected_epoch != r.observed_epoch:
        issues.append(("REPAIR_AUTHORITY_UNSATISFIED", c.incident_id))
    if r.baseline != c.tasks[-1].baseline:
        issues.append(("REPAIR_BASELINE_MISMATCH", c.incident_id))
    if not r.regression_gates or any(final.get(g) != "PASS" for g in r.regression_gates):
        issues.append(("FORWARD_REGRESSION_MISSING", c.incident_id))
    return issues


def evaluate(c):
    checked = inspect(c)
    issues = audit_issues(c, checked)
    if c.supervised:
        attested = {a.task_id for a in c.attestations if a.evidence_refs
                    and all(checked[r]["witness"] is not None for r in a.evidence_refs)}
        issues += [("SUPERVISOR_ATTESTATION_MISSING", t.id) for t in c.tasks if t.id not in attested]
    issues += [(v["reason"], k) for k, v in checked.items() if v["witness"] is None]
    rows, cumulative, final = task_results(c, checked)
    path, reached = path_review(c, final, checked)
    investigation = "INVESTIGATION_INCOMPLETE" if issues or path else "INVESTIGATION_COMPLETE"
    repair = repair_issues(c, final)
    all_issues = sorted(set(issues + path + cumulative + repair))
    applied = c.repair is not None and c.repair.applied and c.repair.authorized
    findings = [finding(c.incident_id, code, anchor) for code, anchor in all_issues]
    return {"schema_version": "1.0", "input_digest": digest(canonical(c.model_dump(mode="json"))),
            "investigation_state": investigation,
            "remediation_state": "SOLUTION_CANDIDATE_APPLIED" if applied else "REQUIRES_OPERATOR_ESCALATION",
            "verified_repair": not all_issues, "findings": findings,
            "evidence_checks": list(checked.values()), "gate_results": rows, "reached_nodes": reached,
            "admission_authorized": False, "security_certification": False,
            "evidence_basis": "submitted_record_consistency", "limitations": list(c.limitations)}
