import json
import sqlite3
import subprocess
import sys
from contextlib import closing

import pytest

from hmt_rrca.cli import evaluate_file
from hmt_rrca.codec import canonical
from hmt_rrca.contract import Request
from hmt_rrca.engine import evaluate
from hmt_rrca.ledger import GATE_COLUMNS, RCA_COLUMNS, export


def test_cli_exports_and_preserves(raw, tmp_path):
    source = tmp_path / "input.json"
    source.write_text(canonical(raw))
    output = tmp_path / "report"
    assert evaluate_file(source, output) == 0
    assert json.loads((output / "assessment.json").read_text())["assessment"]["verified_repair"]
    with closing(sqlite3.connect(output / "ledgers.sqlite")) as db:
        assert tuple(r[1] for r in db.execute("PRAGMA table_info(cumulative_gate_ledger)")) == GATE_COLUMNS
        assert tuple(r[1] for r in db.execute("PRAGMA table_info(reverse_rca_ledger)")) == RCA_COLUMNS
    with pytest.raises(FileExistsError):
        evaluate_file(source, output)
    raw["contract"]["repair"] = None
    source.write_text(canonical(raw))
    assert evaluate_file(source, tmp_path / "incomplete") == 2


def test_supervised_ledger(raw, tmp_path):
    raw["contract"]["supervised"] = True
    c = Request.model_validate_json(canonical(raw)).contract
    path = tmp_path / "ledgers.sqlite"
    export(path, c, evaluate(c))
    with closing(sqlite3.connect(path)) as db:
        assert len(list(db.execute("PRAGMA table_info(reverse_rca_ledger)"))) == 8


def test_cli_process(raw, tmp_path):
    cmd = [sys.executable, "-m", "hmt_rrca.cli"]
    schema = subprocess.run(cmd + ["schema"], capture_output=True, text=True, check=True)
    assert "contract" in json.loads(schema.stdout)["properties"]
    bad = tmp_path / "bad.json"
    bad.write_text('{"x":1,"x":2}')
    result = subprocess.run(cmd + ["evaluate", str(bad), "--out", str(tmp_path / "bad")], capture_output=True)
    assert result.returncode == 3
    source = tmp_path / "source.json"
    source.write_text(canonical(raw))
    result = subprocess.run(cmd + ["evaluate", str(source), "--out", str(tmp_path / "good")], capture_output=True)
    assert result.returncode == 0
