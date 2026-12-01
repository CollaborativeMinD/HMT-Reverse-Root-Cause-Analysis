from hmt_rrca.codec import canonical, digest
from hmt_rrca.contract import Request
from hmt_rrca.engine import evaluate


def run(raw):
    return evaluate(Request.model_validate_json(canonical(raw)).contract)


def codes(raw):
    return {f["code"] for f in run(raw)["findings"]}


def test_verified_repair_and_replay(raw):
    result = run(raw)
    assert result["verified_repair"] and not result["admission_authorized"]
    assert result == run(raw)
    raw["contract"]["repair"]["observed_epoch"] = 3
    assert "REPAIR_AUTHORITY_UNSATISFIED" in codes(raw)


def test_missing_unknown_and_source_motive(raw):
    c = raw["contract"]
    c["audit"]["model"]["state"] = "unknown"
    assert "AUDIT_UNKNOWN" in codes(raw)
    c["audit"]["model"]["state"] = "contradicted"
    assert "AUDIT_CONTRADICTED" in codes(raw)
    c["audit"]["model"]["state"] = "supported"
    c["audit"]["source_motivation"] = "inferred"
    assert run(raw)["verified_repair"]
    c["audit"]["model"]["evidence_refs"] = []
    assert "AUDIT_WITNESS_MISSING" in codes(raw)


def test_escalation_complete_is_not_repair(raw):
    raw["contract"]["repair"] = None
    result = run(raw)
    assert result["investigation_state"] == "INVESTIGATION_COMPLETE"
    assert result["remediation_state"] == "REQUIRES_OPERATOR_ESCALATION"
    assert not result["verified_repair"]


def test_repair_guards(raw):
    r = raw["contract"]["repair"]
    r["applied"] = False
    assert "REPAIR_NOT_APPLIED" in codes(raw)
    r["applied"], r["authorized"] = True, False
    assert "REPAIR_AUTHORITY_UNSATISFIED" in codes(raw)
    r["authorized"], r["baseline"], r["regression_gates"] = True, "other", []
    assert {"REPAIR_BASELINE_MISMATCH", "FORWARD_REGRESSION_MISSING"} <= codes(raw)


def test_conflict_never_erased(raw):
    c = raw["contract"]
    e = dict(c["evidence"][0])
    e["id"] = "W_conflict"
    import json
    w = json.loads(e["content"])
    w["actual"] = "other"
    e["content"] = canonical(w)
    e["sha256"] = digest(e["content"])
    c["evidence"].append(e)
    c["tasks"][0]["evidence_refs"].append(e["id"])
    assert "CUMULATIVE_GATE_UNSATISFIED" in codes(raw)
    assert any(g["status"] == "CONFLICT" for g in run(raw)["gate_results"])
