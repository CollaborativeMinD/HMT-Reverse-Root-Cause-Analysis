import copy
import json
from datetime import datetime, timedelta

from hmt_rrca.codec import canonical, digest
from hmt_rrca.server import dispatch


def extend(c, index, fail=False):
    stamp = (datetime.fromisoformat(c["as_of"]) + timedelta(seconds=1)).isoformat()
    baseline = f"fixture-{index}"
    task = {"id": f"T_{index}", "baseline": baseline, "completed_at": stamp,
            "required_gates": [], "evidence_refs": []}
    for old in list(c["evidence"][:8]):
        e = dict(old, id=f'{old["id"]}_{index}', baseline=baseline, captured_at=stamp)
        if fail and old["id"] == "W_reconciled_recovery":
            body = json.loads(e["content"])
            body["actual"] = "regression"
            e.update(content=canonical(body), sha256=digest(canonical(body)))
        c["evidence"].append(e)
        task["evidence_refs"].append(e["id"])
    c["tasks"].append(task)
    c["as_of"], c["repair"]["baseline"] = stamp, baseline


def test_witnessed_regression_then_restoration(raw):
    c = raw["contract"]
    extend(c, 2, fail=True)
    failed = dispatch("verify_repair", raw).structuredContent
    assert not failed["verified_repair"]
    extend(c, 3)
    restored = dispatch("verify_repair", raw).structuredContent
    assert restored["verified_repair"]
    assert any(r["task"] == "T_2" and r["status"] == "FAIL" for r in restored["gate_results"])
    missing = copy.deepcopy(raw)
    missing["contract"]["tasks"][1]["evidence_refs"] = []
    assert not dispatch("verify_repair", missing).structuredContent["verified_repair"]
