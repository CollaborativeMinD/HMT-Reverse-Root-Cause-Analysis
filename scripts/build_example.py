"""Collect real synthetic fixture observations into a complete RRCA request."""

import json
from datetime import datetime, timezone
from pathlib import Path

from encounter import campaign
from oracle import EXPECTED

from hmt_rrca.codec import canonical, digest


def example():
    actual = campaign()
    stamp = datetime.now(timezone.utc).isoformat()
    gates = [{"id": k, "requirement": "R_epoch", "expected": v,
              "mechanism": "epoch and mode admission fixture"} for k, v in EXPECTED.items()]
    evidence = [make_evidence(k, v, stamp) for k, v in actual.items()]
    statements = {
        "model": "Effect requires nonterminal mode, equal epochs, and reconciled recovery.",
        "necessary_conditions": "A stale commit requires unequal epochs and an absent guard outside Terminal.",
        "falsification": "The missing-guard explanation fails if restored guard still permits stale commit.",
        "contradictions": "Matched epoch control commits; blanket denial is not the observed mechanism.",
        "source_integrity": "The implementer produced these local fixture records; independent authenticity is unknown.",
    }
    audit = {k: {"statement": v, "state": "supported", "evidence_refs": [e["id"] for e in evidence]}
             for k, v in statements.items()}
    audit.update(model_domain="Sequential synthetic state machine; no physical model claim",
                 assumptions=["single thread", "source is the implementer"],
                 hypotheses=[{"id": "H_epoch", "explanation": "epoch guard was absent",
                              "necessary_conditions": ["snapshot differs from epoch"],
                              "falsifier": "stale commit remains after guard restoration",
                              "discriminating_test": "delete/restore guard with matched control"}],
                 source_motivation="documented", motivation_basis="Implementer testing own code")
    return {"contract": {
        "incident_id": "I_epoch", "scope": "Synthetic sequential receiver", "environment": "fixture",
        "as_of": stamp, "observation": "stale snapshot committed without the guard", "audit": audit,
        "symptom_node": "effect", "nodes": ["guard", "effect"],
        "edges": [{"id": "E_guard", "upstream": "guard", "downstream": "effect",
                   "explanation": "epoch guard discriminates stale effects",
                   "deletion": "guard_deleted", "restoration": "guard_restored",
                   "control": "matched_control", "compensation": "alternate_path"}],
        "boundary": {"kind": "initiating_condition", "node": "guard", "reason": "missing guard reproduced",
                     "evidence_refs": ["W_guard_deleted", "W_guard_restored"]},
        "gates": gates, "evidence": evidence,
        "tasks": [{"id": "T_repair", "baseline": "fixture-v1", "completed_at": stamp,
                   "required_gates": list(actual), "evidence_refs": [e["id"] for e in evidence]}],
        "final_gates": list(actual),
        "repair": {"description": "restore epoch check", "applied": True, "authorized": True,
                   "authority_ref": "user-authorized local tracer", "expected_epoch": 2,
                   "observed_epoch": 2, "baseline": "fixture-v1", "regression_gates": list(actual)},
        "escalation_condition": "Need a real substrate for a production claim",
        "limitations": ["Submitted fixture records; no producer authentication", "No concurrent atomicity claim"],
    }}


def make_evidence(key, value, stamp):
    content = canonical({"gate_id": key, "actual": value, "method": "executed",
                         "producer": "scripts/encounter.py", "run_id": "fixture_run"})
    return {"id": "W_" + key, "baseline": "fixture-v1", "environment": "fixture",
            "captured_at": stamp, "source_ref": "scripts/encounter.py", "content": content,
            "sha256": digest(content)}


if __name__ == "__main__":
    Path("examples").mkdir(exist_ok=True)
    Path("examples/repaired.json").write_text(json.dumps(example(), indent=2), encoding="utf-8")
