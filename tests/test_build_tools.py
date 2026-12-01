import shutil
import subprocess
import sys
from pathlib import Path

import pytest


def test_tracer_and_source_bounds(monkeypatch):
    monkeypatch.syspath_prepend(str(Path("scripts").resolve()))
    import check_structure
    import encounter
    import tracer
    tracer.main()
    assert encounter.campaign()["premature_recovery"] == "denied_recovery"
    for count, expected in [(44, "NOMINAL"), (45, "WATCH"), (49, "WATCH"),
                            (50, "REFACTOR_REQUIRED"), (59, "REFACTOR_REQUIRED"), (60, "BLOCK")]:
        assert check_structure.classify("test", "function", count, (45, 50, 60))["status"] == expected
    assert check_structure.classify("m", "module", 180, (100, 150, 180))["status"] == "BLOCK"
    assert check_structure.measure()


def test_example_builder(monkeypatch):
    monkeypatch.syspath_prepend(str(Path("scripts").resolve()))
    import build_example

    from hmt_rrca.server import dispatch
    assert dispatch("verify_repair", build_example.example()).structuredContent["verified_repair"]
    bad = dict(build_example.campaign(), stale_after="effect_committed")
    monkeypatch.setattr(build_example, "campaign", lambda: bad)
    assert not dispatch("verify_repair", build_example.example()).structuredContent["verified_repair"]


def test_schema_script(monkeypatch, tmp_path):
    import json
    monkeypatch.syspath_prepend(str(Path("scripts").resolve()))
    import check_schema
    raw = Path("examples/repaired.json").read_text()
    monkeypatch.chdir(tmp_path)
    Path("examples").mkdir()
    Path("evidence").mkdir()
    Path("examples/repaired.json").write_text(raw)
    Path("evidence/coverage.json").write_text(json.dumps({"totals": {"covered_branches": 9, "num_branches": 10}}))
    monkeypatch.setattr(sys, "argv", ["check_schema", "--write"])
    check_schema.main()
    monkeypatch.setattr(sys, "argv", ["check_schema"])
    check_schema.main()
    Path("evidence/coverage.json").write_text(json.dumps({"totals": {"covered_branches": 8, "num_branches": 10}}))
    with pytest.raises(AssertionError):
        check_schema.main()


def test_script_entrypoints(tmp_path):
    shutil.copytree("scripts", tmp_path / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
    for script in ("tracer.py", "build_example.py", "check_structure.py", "campaign.py"):
        result = subprocess.run([sys.executable, "scripts/" + script], cwd=tmp_path, capture_output=True)
        assert result.returncode == 0


def test_cli_skill_install(tmp_path):
    from hmt_rrca.cli import install
    destination = tmp_path / "skill"
    install(destination)
    assert (destination / "SKILL.md").is_file()
    assert (destination / "references/contract.md").is_file()
    with pytest.raises(FileExistsError):
        install(destination)
