"""Build, install, and exercise the wheel outside the source checkout."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def run(command, cwd, env=None):
    result = subprocess.run(command, cwd=cwd, env=env, text=True, capture_output=True)
    print(result.stdout, end="")
    if result.returncode:
        raise RuntimeError(result.stdout + result.stderr)
    return result.stdout


def verify(root, temp, uv):
    run(uv + ["build", "--wheel", "--out-dir", str(temp / "dist")], root)
    wheel = next((temp / "dist").glob("*.whl"))
    run(uv + ["export", "--frozen", "--group", "dev", "--no-emit-project", "--output-file", str(temp / "deps.txt")], root)
    run(uv + ["venv", "--python", sys.executable, str(temp / "venv")], root)
    executable = temp / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    run(uv + ["pip", "install", "--python", str(executable), "-r", str(temp / "deps.txt"), str(wheel)], root)
    env = {k: v for k, v in os.environ.items() if not k.startswith(("COVERAGE", "COV_CORE", "PYTHONPATH"))}
    for folder in ("tests", "scripts", "examples"):
        shutil.copytree(root / folder, temp / folder, ignore=shutil.ignore_patterns("__pycache__"))
    run([str(executable), "-c", "import hmt_rrca; print(hmt_rrca.__file__); assert 'site-packages' in hmt_rrca.__file__"], temp, env)
    suite = ["tests/test_protocol.py", "tests/test_cli.py", "tests/test_campaign_e2e.py"]
    output = run([str(executable), "-m", "pytest", "-q", "--no-cov", *suite], temp, env)
    skill = temp / "installed-skill"
    run([str(executable), "-m", "hmt_rrca.cli", "install-skill", "--dest", str(skill)], temp, env)
    assert (skill / "SKILL.md").read_bytes() == (root / "SKILL.md").read_bytes()
    assert (skill / "references/contract.md").read_bytes() == (root / "references/contract.md").read_bytes()
    return {"wheel": wheel.name, "sha256": hashlib.sha256(wheel.read_bytes()).hexdigest(),
            "scope": "fresh venv outside source checkout", "tests": output.strip(),
            "skill_resources_match": True, "status": "PASS"}


def main():
    root = Path.cwd()
    uv = [shutil.which("uv")] if shutil.which("uv") else [sys._base_executable, "-m", "uv"]
    with tempfile.TemporaryDirectory(prefix="hmt-rrca-install-") as name:
        receipt = verify(root, Path(name), uv)
    (root / "evidence/installed-package.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()
