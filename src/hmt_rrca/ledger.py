"""Explicit CLI-only SQLite export with fixed RRCA column contracts."""

import sqlite3
from contextlib import closing

from .codec import canonical

GATE_COLUMNS = ("timestamp", "task", "gate_id", "requirement", "status", "evidence_ref", "evidence_hash_reason")
RCA_COLUMNS = ("timestamp", "incident_id", "checkpoint", "observed_state", "causal_evidence", "validation_test", "disposition")


def export(path, c, result):
    gates = {g.id: g for g in c.gates}
    tasks = {t.id: t for t in c.tasks}
    with closing(sqlite3.connect(path)) as db, db:
        db.execute('CREATE TABLE cumulative_gate_ledger (' + ','.join(GATE_COLUMNS) + ')')
        columns = RCA_COLUMNS + (("sub_agent_task_attestation",) if c.supervised else ())
        db.execute('CREATE TABLE reverse_rca_ledger (' + ','.join(columns) + ')')
        for row in result["gate_results"]:
            task = tasks[row["task"]]
            db.execute('INSERT INTO cumulative_gate_ledger VALUES (?,?,?,?,?,?,?)',
                       (task.completed_at, task.id, row["gate_id"], gates[row["gate_id"]].requirement,
                        row["status"], canonical(task.evidence_refs), result["input_digest"]))
        disposition = canonical({k: result[k] for k in
                                 ("investigation_state", "remediation_state", "verified_repair", "findings")})
        for checkpoint, observed, evidence, tests in checkpoints(c):
            row = (c.as_of, c.incident_id, checkpoint, observed, evidence, tests, disposition)
            if c.supervised:
                row += (canonical([a.model_dump(mode="json") for a in c.attestations]),)
            db.execute('INSERT INTO reverse_rca_ledger VALUES (' + ','.join('?' for _ in row) + ')', row)


def checkpoints(c):
    yield "observation", c.observation, canonical([e.id for e in c.evidence]), ""
    for edge in c.edges:
        yield edge.id, edge.explanation, canonical([edge.upstream, edge.downstream]), canonical(
            [edge.deletion, edge.restoration, edge.control, edge.compensation])
    yield "boundary", c.boundary.reason, canonical(c.boundary.evidence_refs), ""
    if c.repair:
        yield "repair", c.repair.description, c.repair.authority_ref, canonical(c.repair.regression_gates)
    yield "disposition", c.escalation_condition, "", canonical(c.final_gates)
