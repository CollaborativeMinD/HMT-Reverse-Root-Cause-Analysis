"""Execute the pre-build tracer and retain its finite receipt."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from encounter import campaign
from oracle import EXPECTED


def main():
    actual = campaign()
    expected = EXPECTED
    assert actual == expected
    receipt = {
        "gate_id": "G-TRACER", "requirement": "RRCA-TRACER-001",
        "timestamp": datetime.now(timezone.utc).isoformat(), "method": "executed",
        "scope": "Synthetic sequential epoch admission; no concurrent or hardware claim",
        "model": "effect requires nonterminal state, matching epoch, and reconciled recovery",
        "falsifier": "stale operation commits after guard restoration",
        "competing_explanation": "all operations are denied; defeated by matched control",
        "source": "local fixture owned by implementer; independent authenticity not established",
        "actual": actual, "expected": expected, "status": "PASS",
        "fixture_sha256": hashlib.sha256(Path('scripts/encounter.py').read_bytes()).hexdigest(),
        "proceed_basis": "Finite observed behaviors support building the record evaluator",
    }
    Path("evidence").mkdir(exist_ok=True)
    archive = Path("evidence/tracer-runs")
    archive.mkdir(exist_ok=True)
    serialized = json.dumps(receipt, indent=2)
    with (archive / (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ") + ".json")).open("x", encoding="utf-8") as stream:
        stream.write(serialized)
    Path("evidence/tracer.json").write_text(serialized, encoding="utf-8")
    print("G-TRACER PASS")


if __name__ == "__main__":
    main()
