"""Exact SC-003/004 bands, including tests and scripts."""

import ast
import json
from pathlib import Path


def measure():
    rows = []
    for folder in ("src", "tests", "scripts"):
        for path in Path(folder).rglob("*.py"):
            text = path.read_text(encoding="utf-8")
            rows.append(classify(str(path), "module", len(text.splitlines()), (100, 150, 180)))
            for node in ast.walk(ast.parse(text)):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    rows.append(classify(f"{path}:{node.name}", "function",
                                         node.end_lineno - node.lineno + 1, (45, 50, 60)))
    return rows


def classify(name, kind, count, bounds):
    band = sum(count >= limit for limit in bounds)
    return {"artifact": name, "kind": kind, "count": count,
            "status": ("NOMINAL", "WATCH", "REFACTOR_REQUIRED", "BLOCK")[band]}


if __name__ == "__main__":
    rows = measure()
    Path("evidence/structure.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    failures = [r for r in rows if r["status"] in ("REFACTOR_REQUIRED", "BLOCK")]
    print(json.dumps(failures))
    raise SystemExit(bool(failures))
