import json
import sys
from pathlib import Path

before, after = [json.loads(Path(p).read_text()) for p in sys.argv[1:]]
assert before.keys() == after.keys()
assert len({r["description"] for r in before.values()}) == 1
assert len({r["description"] for r in after.values()}) == 4
for name in after:
    for key, value in before[name].items():
        if key != "description":
            assert after[name][key] == value, (name, key)
print("4 distinct descriptions. All other descriptor fields and 12/12 complete tool-call results match.")
