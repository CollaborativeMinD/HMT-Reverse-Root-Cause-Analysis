"""Finite task boundaries; prior passes remain obligations after subsequent failures."""

from .base import utc


def task_results(c, checked):
    prior_passes, used, rows, issues = set(), set(), [], []
    obligations = set()
    previous = None
    final = {}
    for task in c.tasks:
        results = outcomes(c, task, checked, previous, used)
        obligations |= prior_passes | set(task.required_gates)
        required = set(obligations)
        if task == c.tasks[-1]:
            required |= set(c.final_gates)
        for gate in sorted(required | results.keys()):
            status = results.get(gate, "MISSING")
            rows.append({"task": task.id, "gate_id": gate, "status": status})
            if gate in required and (status == "MISSING" or (task == c.tasks[-1] and status != "PASS")):
                issues.append(("CUMULATIVE_GATE_UNSATISFIED", f"{task.id}:{gate}"))
        prior_passes |= {g for g, status in results.items() if status == "PASS"}
        used.update(task.evidence_refs)
        previous = utc(task.completed_at)
        final = results
    return rows, issues, final


def outcomes(c, task, checked, previous, used):
    expected = {g.id: g.expected for g in c.gates}
    observations = {}
    for e in c.evidence:
        if e.id not in task.evidence_refs:
            continue
        item = checked[e.id]
        stamp = utc(e.captured_at)
        valid = (e.id not in used and e.baseline == task.baseline
                 and stamp <= utc(task.completed_at) and (previous is None or stamp > previous))
        if item["witness"] is None or not valid:
            continue
        w = item["witness"]
        observations.setdefault(w["gate_id"], set()).add(w["actual"])
    return {g: ("CONFLICT" if len(values) > 1 else
                "PASS" if values == {expected[g]} else "FAIL")
            for g, values in observations.items()}
