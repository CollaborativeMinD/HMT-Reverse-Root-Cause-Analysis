"""Complete SQL cross product; preserve excluded combinations and predicates."""

import json
import sqlite3
from contextlib import closing
from pathlib import Path

INVARIANTS = [("R_AUTH", "equal authority epochs"), ("R_EVIDENCE", "content integrity"),
              ("R_CUMULATIVE", "all prior passes rerun"), ("R_ID", "ASCII identifiers")]
MODES = [("valid", "satisfying input"), ("violation", "single invariant violated")]
GATES = [("unit", "pure evaluation"), ("regex", "identifier schema"),
         ("integration", "tool dispatch"), ("e2e", "real stdio process")]


def populate(db):
    for name, rows in (("invariants", INVARIANTS), ("failure_modes", MODES), ("gates", GATES)):
        db.execute(f"CREATE TABLE {name} (id TEXT, description TEXT)")
        db.executemany(f"INSERT INTO {name} VALUES (?,?)", rows)
    db.execute("CREATE TABLE candidates (id, requirement, mode, gate, applicability, predicate, test_ref, result)")
    rows = db.execute("SELECT i.id, m.id, g.id FROM invariants i CROSS JOIN failure_modes m CROSS JOIN gates g").fetchall()
    assert len(rows) == len(INVARIANTS) * len(MODES) * len(GATES) <= 1000
    for requirement, mode, gate in rows:
        applicable = (gate != "regex" or requirement == "R_ID") and (gate != "unit" or requirement != "R_ID")
        identity = f"{requirement}-{mode}-{gate}"
        predicate = "regex iff R_ID; unit iff not R_ID; integration and e2e cover all"
        test = f"tests/test_campaign_{gate}.py::test_candidate[{identity}]" if applicable else ""
        db.execute("INSERT INTO candidates VALUES (?,?,?,?,?,?,?,?)", (identity, requirement, mode, gate,
                   "APPLICABLE" if applicable else "NOT_APPLICABLE", predicate, test,
                   "NOT_RUN" if applicable else "NOT_APPLICABLE"))


def candidates(gate):
    with closing(sqlite3.connect(":memory:")) as db:
        populate(db)
        return db.execute("SELECT id,requirement,mode FROM candidates WHERE gate=? AND applicability='APPLICABLE'",
                          (gate,)).fetchall()


def main():
    path = Path("evidence/campaign.sqlite")
    path.parent.mkdir(exist_ok=True)
    with closing(sqlite3.connect(":memory:")) as db:
        populate(db)
        with closing(sqlite3.connect(path)) as target:
            db.commit()
            db.backup(target)
        counts = dict(db.execute("SELECT applicability,count(*) FROM candidates GROUP BY applicability"))
    print(json.dumps(counts))


if __name__ == "__main__":
    main()
