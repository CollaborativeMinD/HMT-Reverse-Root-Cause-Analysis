import copy
import json
from datetime import datetime, timedelta

import pytest

from hmt_rrca.codec import canonical, digest
from hmt_rrca.server import dispatch


def test_fresh_cumulative_rerun(raw):
    c = raw["contract"]
    stamp = (datetime.fromisoformat(c["as_of"]) + timedelta(seconds=1)).isoformat()
    task = copy.deepcopy(c["tasks"][0])
    task.update(id="T_final", baseline="fixture-v2", completed_at=stamp, evidence_refs=[])
    for old in list(c["evidence"]):
        e = dict(old, id=old["id"] + "_new", captured_at=stamp, baseline="fixture-v2")
        c["evidence"].append(e)
        task["evidence_refs"].append(e["id"])
    c["tasks"].append(task)
    c["as_of"], c["repair"]["baseline"] = stamp, "fixture-v2"
    assert dispatch("verify_repair", raw).structuredContent["verified_repair"]
    e = c["evidence"][-1]
    body = json.loads(e["content"])
    body["actual"] = "regression"
    e["content"] = canonical(body)
    e["sha256"] = digest(e["content"])
    result = dispatch("verify_repair", raw).structuredContent
    assert not result["verified_repair"]
    assert any(g["status"] == "FAIL" for g in result["gate_results"])


@pytest.mark.parametrize("key,value", [("max_age_seconds", 0), ("max_age_seconds", 31536001),
                                        ("as_of", "2026-01-01T00:00:00+01:00"),
                                        ("nodes", []), ("gates", [])])
def test_exact_rejection_boundaries(raw, key, value):
    raw["contract"][key] = value
    assert dispatch("verify_repair", raw).isError


def test_explicit_clock_and_input_immutability(raw):
    before = canonical(raw)
    first = dispatch("verify_repair", raw)
    assert canonical(raw) == before
    assert dispatch("verify_repair", raw) == first
    raw["contract"]["as_of"] = "2099-01-01T00:00:00Z"
    assert not dispatch("verify_repair", raw).structuredContent["verified_repair"]
