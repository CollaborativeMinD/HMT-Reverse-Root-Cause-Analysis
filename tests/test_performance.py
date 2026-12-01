import json
import time
from pathlib import Path

from hmt_rrca.engine import evaluate


def test_local_replay_timing(contract):
    start = time.perf_counter()
    for _ in range(100):
        assert evaluate(contract)["verified_repair"]
    elapsed = time.perf_counter() - start
    Path("evidence/performance.json").write_text(json.dumps({
        "operation": "evaluate", "replays": 100, "elapsed_seconds": elapsed,
        "limit_seconds": 10, "basis": "local responsiveness smoke bound, not a service SLO",
    }), encoding="utf-8")
    assert elapsed < 10
