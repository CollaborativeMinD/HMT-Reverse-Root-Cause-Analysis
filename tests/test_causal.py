import copy

import pytest

from hmt_rrca.codec import canonical
from hmt_rrca.contract import Request
from hmt_rrca.engine import evaluate


def result(raw):
    return evaluate(Request.model_validate_json(canonical(raw)).contract)


def test_missing_edge_and_boundary(raw):
    c = raw["contract"]
    c["tasks"][0]["evidence_refs"].remove("W_guard_deleted")
    codes = {f["code"] for f in result(raw)["findings"]}
    assert {"UNWITNESSED_CAUSAL_EDGE", "BOUNDARY_NOT_REACHED"} <= codes
    c["boundary"]["evidence_refs"] = []
    assert "BOUNDARY_WITNESS_MISSING" in {f["code"] for f in result(raw)["findings"]}


def test_disconnected_and_cycle(raw):
    c = raw["contract"]
    c["nodes"].extend(["unrelated", "other"])
    edge = copy.deepcopy(c["edges"][0])
    edge.update(id="E_unrelated", upstream="unrelated", downstream="other")
    c["edges"].append(edge)
    assert "UNCONNECTED_CAUSAL_EDGES" in {f["code"] for f in result(raw)["findings"]}
    edge.update(upstream="effect", downstream="guard")
    with pytest.raises(ValueError):
        result(raw)


def test_cumulative_rerun_cannot_reuse_witness(raw):
    c = raw["contract"]
    task = copy.deepcopy(c["tasks"][0])
    task["id"] = "T_final"
    task["required_gates"] = []
    c["tasks"].append(task)
    assert not result(raw)["verified_repair"]
    final = [r for r in result(raw)["gate_results"] if r["task"] == "T_final"]
    assert len(final) == len(c["gates"])
    assert all(r["status"] == "MISSING" for r in final)


def test_supervision(raw):
    c = raw["contract"]
    c["supervised"] = True
    assert "SUPERVISOR_ATTESTATION_MISSING" in {f["code"] for f in result(raw)["findings"]}
    c["attestations"] = [{"task_id": "T_repair", "supervisor": "reviewer",
                           "upstream_check": "guard inputs", "authority_check": "local fixture",
                           "timing_check": "same execution", "downstream_check": "actual effects",
                           "evidence_refs": ["W_guard_restored"]}]
    assert result(raw)["verified_repair"]
    c["attestations"] *= 2
    with pytest.raises(ValueError):
        result(raw)
