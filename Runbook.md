# Local operation

Use the package root and Python 3.12 or newer. The recorded qualification used Windows/Python 3.14.3. `python -m uv` works when uv is installed as a Python package; a standalone installation can use `uv` instead.

## Finite qualification gates

```powershell
python -m uv sync --frozen --group dev
python -m uv run python scripts/tracer.py
python -m uv run python scripts/build_example.py
python -m uv run python scripts/campaign.py
python -m uv run pytest -q --cov --cov-report=json:evidence/coverage.json --junitxml=evidence/pytest.xml
python -m uv run python scripts/check_schema.py
python -m uv run python scripts/reconcile_campaign.py
python -m uv run python scripts/check_structure.py
python -m uv run ruff check .
python -m uv build
```

G-TRACER enforces RRCA-TRACER-001. G-TEST includes mutation kills, real MCP processes, CLI exports, and the installed-wheel campaign. G-SCHEMA checks schema parity and the example. G-COVERAGE checks the actual branch ratio inside the schema checker. G-CAMPAIGN reconciles all candidate results. G-STRUCTURE enforces the exact SC bands. G-LINT checks source consistency. G-PACKAGE is the installed test nested in G-TEST plus the final wheel digest match; rerun it alone with `python -m uv run python scripts/verify_install.py` when packaging changes.

G-SKILL uses the skill-creator validator, when installed:

```powershell
python -m uv run python "$HOME/.codex/skills/.system/skill-creator/scripts/quick_validate.py" .
```

Also check the two links from SKILL.md and the read-only/fallback authority rules. The validator checks structure, not the quality of an investigation. Its script is an external tool, recorded in evidence/provenance.json, not bundled product code.

At each authored task boundary and final completion, rerun every previously passing gate and retain the command, exit status, baseline digest, log hash, and timestamp in the cumulative ledger. Never overwrite an earlier failed receipt with a later pass. A receipt or projection alone is not another authored task. The delivered evidence/runs directories and development-ledgers.sqlite record this build.

## Investigate with the server or CLI

Use the README's stdio profile, or launch `python -m uv run hmt-rrca-mcp`. Stdio is an MCP protocol endpoint; an idle terminal is not an interactive prompt. The host must initialize the session before tool calls. Supply the complete contract on every call.

Use `python -m uv run hmt-rrca schema` to inspect ingress constraints. Export an investigation with:

```powershell
python -m uv run hmt-rrca evaluate examples/repaired.json --out first-report
```

Choose a new destination on each export. Exit 0 means verified repair within the declared records; exit 2 retains findings; exit 3 reports invalid input or destination. Report artifacts contain the submitted content. Select only data appropriate for the destination. The MCP evaluator writes none of these files itself.

If transport fails, restart the local process and replay the full contract. If the tool is unavailable, use SKILL.md's manual path and retain what was actually checked. The host performs authorized collection and repair; the evaluator never grants that authority.

If a gate regresses, stop affected progression, preserve the original failure, identify the last witnessed edge, apply the bounded correction, and rerun the full prior gate set. If evidence or authority cannot be obtained, record both disposition dimensions and the precise boundary. Do not turn a missing witness into a fabricated failure or success.

The tracer executes a local synthetic fixture. It changes no production service. Reports and ledgers describe their declared scope; they do not repair or certify the mesh.
