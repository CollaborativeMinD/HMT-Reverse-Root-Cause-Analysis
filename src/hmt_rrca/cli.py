"""Explicit file I/O boundary; never overwrite an existing destination."""

import argparse
import json
import shutil
from importlib.resources import files
from pathlib import Path

from .codec import MAX_BYTES, canonical, parse
from .contract import Request
from .ledger import export
from .reports import report


def install(destination):
    source = files("hmt_rrca").joinpath("data")
    if source.is_dir():
        shutil.copytree(str(source), destination)
        return
    root = Path(__file__).resolve().parents[2]
    if not (root / "SKILL.md").is_file():
        raise FileNotFoundError("skill resource unavailable")
    target = Path(destination)
    target.mkdir(parents=True, exist_ok=False)
    shutil.copy2(root / "SKILL.md", target / "SKILL.md")
    shutil.copytree(root / "references", target / "references")


def evaluate_file(source, destination):
    with Path(source).open("rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    request = Request.model_validate_json(canonical(parse(raw.decode("utf-8"))))
    bundle = report(request.contract)
    target = Path(destination)
    target.mkdir(parents=True, exist_ok=False)
    (target / "assessment.json").write_text(json.dumps(bundle["record"], indent=2), encoding="utf-8")
    (target / "report.md").write_text(bundle["markdown"], encoding="utf-8")
    (target / "report.html").write_text(bundle["html"], encoding="utf-8")
    export(target / "ledgers.sqlite", request.contract, bundle["assessment"])
    return 0 if bundle["assessment"]["verified_repair"] else 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("schema")
    evaluate = sub.add_parser("evaluate")
    evaluate.add_argument("input")
    evaluate.add_argument("--out", required=True)
    skill = sub.add_parser("install-skill")
    skill.add_argument("--dest", required=True)
    args = parser.parse_args()
    try:
        if args.action == "schema":
            print(json.dumps(Request.model_json_schema(), indent=2))
            return
        if args.action == "install-skill":
            install(args.dest)
            return
        raise SystemExit(evaluate_file(args.input, args.out))
    except (OSError, ValueError, TypeError, RecursionError):
        print("INVALID_INPUT_OR_DESTINATION")
        raise SystemExit(3) from None


if __name__ == "__main__":
    main()
