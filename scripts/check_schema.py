"""Schema parity and explicit branch-coverage gate."""

import json
import sys
from pathlib import Path

from jsonschema import validate

from hmt_rrca.contract import Request


def main():
    schema = Request.model_json_schema()
    path = Path("schemas/request.schema.json")
    if "--write" in sys.argv:
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps(schema, indent=2), encoding="utf-8")
    assert json.loads(path.read_text()) == schema
    validate(json.loads(Path("examples/repaired.json").read_text()), schema)
    totals = json.loads(Path("evidence/coverage.json").read_text())["totals"]
    assert totals["covered_branches"] / totals["num_branches"] >= 0.9
    print(f"Schema parity PASS; branches {totals['covered_branches']}/{totals['num_branches']}")


if __name__ == "__main__":
    main()
