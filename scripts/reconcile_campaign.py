"""Join complete candidate definitions to actual JUnit case results."""

import json
import sqlite3
import xml.etree.ElementTree as ET
from contextlib import closing
from pathlib import Path


def reconcile(path, junit):
    results = {}
    for case in ET.parse(junit).iter("testcase"):
        name = case.attrib["name"]
        identity = name.split("[", 1)[1].removesuffix("]") if "[" in name else name
        results[identity] = ("FAIL" if len(case) else "PASS")
    with closing(sqlite3.connect(path)) as db, db:
        rows = db.execute("SELECT id FROM candidates WHERE applicability='APPLICABLE'").fetchall()
        for identity, in rows:
            db.execute("UPDATE candidates SET result=? WHERE id=?", (results.get(identity, "MISSING"), identity))
        counts = dict(db.execute("SELECT result,count(*) FROM candidates GROUP BY result"))
        assert counts == {"NOT_APPLICABLE": 8, "PASS": 24}, counts
    return counts


if __name__ == "__main__":
    result = reconcile("evidence/campaign.sqlite", "evidence/pytest.xml")
    Path("evidence/campaign-summary.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result))
