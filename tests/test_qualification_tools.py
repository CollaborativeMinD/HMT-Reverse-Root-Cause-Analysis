import sqlite3
import subprocess
import sys
from contextlib import closing
from pathlib import Path

import pytest

from scripts.campaign import populate
from scripts.reconcile_campaign import reconcile
from scripts.verify_install import run


def test_installed_wheel():
    result = subprocess.run([sys.executable, "scripts/verify_install.py"], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


def test_command_failure(tmp_path):
    with pytest.raises(RuntimeError):
        run([sys.executable, "-c", "raise SystemExit(7)"], tmp_path)


def test_campaign_reconciliation(tmp_path):
    database = tmp_path / "campaign.sqlite"
    with closing(sqlite3.connect(database)) as db, db:
        populate(db)
        ids = [r[0] for r in db.execute("SELECT id FROM candidates WHERE applicability='APPLICABLE'")]
    xml = tmp_path / "results.xml"
    xml.write_text('<testsuite>' + ''.join(f'<testcase name="test[{i}]"/>' for i in ids) + '</testsuite>')
    assert reconcile(database, xml)["PASS"] == 24
    xml.write_text('<testsuite><testcase name="plain"><failure/></testcase></testsuite>')
    with pytest.raises(AssertionError):
        reconcile(database, xml)
    assert Path(database).is_file()
