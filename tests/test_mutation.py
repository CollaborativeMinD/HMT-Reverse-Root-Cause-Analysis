"""Run real tests against isolated source mutants; production files remain unchanged."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize("file,before,after,test", [
    ("engine.py", "r.expected_epoch != r.observed_epoch", "False",
     "tests/test_engine.py::test_verified_repair_and_replay"),
    ("evidence.py", "digest(e.content) != e.sha256", "False",
     "tests/test_evidence.py::test_invalid_witnesses"),
    ("cumulative.py", "obligations |= prior_passes | set(task.required_gates)", "obligations = set(task.required_gates)",
     "tests/test_mutation.py::test_cumulative_oracle"),
    ("cumulative.py", '(status == "MISSING" or (task == c.tasks[-1] and status != "PASS"))', 'status != "PASS"',
     "tests/test_recovery.py::test_witnessed_regression_then_restoration"),
])
def test_guard_mutants_killed(tmp_path, file, before, after, test):
    target = tmp_path / "hmt_rrca"
    shutil.copytree("src/hmt_rrca", target)
    source = target / file
    text = source.read_text()
    assert before in text
    source.write_text(text.replace(before, after))
    env = dict(os.environ, PYTHONPATH=str(tmp_path))
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", "--no-cov", test],
                            env=env, capture_output=True, text=True)
    receipt = {"file": file, "before": before, "after": after, "test": test,
               "baseline_sha256": hashlib.sha256(text.encode()).hexdigest(),
               "exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr}
    folder = Path("evidence/mutations")
    folder.mkdir(parents=True, exist_ok=True)
    identity = hashlib.sha256(before.encode()).hexdigest()[:12]
    (folder / (identity + ".json")).write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    assert result.returncode == 1, result.stdout + result.stderr


def test_cumulative_oracle(raw):
    import copy

    from hmt_rrca.server import dispatch
    c = raw["contract"]
    t = copy.deepcopy(c["tasks"][0])
    t.update(id="T_new", required_gates=[], evidence_refs=[])
    c["tasks"].append(t)
    c["final_gates"] = []
    result = dispatch("verify_repair", raw).structuredContent
    final = [r for r in result["gate_results"] if r["task"] == "T_new"]
    assert len(final) == len(c["gates"])
