"""Validate identifiers, ownership and temporal ordering before assessment."""

from .base import utc


def subset(values, allowed):
    if len(values) != len(set(values)) or set(values) - set(allowed):
        raise ValueError("duplicate or unresolved reference")


def validate_links(c):
    groups = [c.nodes, *(tuple(x.id for x in group) for group in
               (c.edges, c.gates, c.evidence, c.tasks, c.audit.hypotheses))]
    ids = [value for group in groups for value in group]
    if len(ids) != len(set(ids)):
        raise ValueError("globally unique IDs required")
    gates, evidence = {g.id for g in c.gates}, {e.id for e in c.evidence}
    subset((c.symptom_node,), c.nodes)
    subset((c.boundary.node,), c.nodes)
    subset(c.boundary.evidence_refs, evidence)
    subset(c.final_gates, gates)
    validate_tasks(c, gates, evidence)
    for a in c.attestations:
        subset((a.task_id,), {t.id for t in c.tasks})
        subset(a.evidence_refs, evidence)
    if len({a.task_id for a in c.attestations}) != len(c.attestations):
        raise ValueError("duplicate attestation")
    for key in ("model", "necessary_conditions", "falsification", "contradictions", "source_integrity"):
        subset(getattr(c.audit, key).evidence_refs, evidence)
    for hypothesis in c.audit.hypotheses:
        subset(hypothesis.evidence_refs, evidence)
    for edge in c.edges:
        subset((edge.upstream, edge.downstream), c.nodes)
        subset((edge.deletion, edge.restoration, edge.control, edge.compensation), gates)
    if c.repair:
        subset(c.repair.regression_gates, gates)
    acyclic(c.edges)


def acyclic(edges):
    pending = {(e.upstream, e.downstream) for e in edges}
    while pending:
        targets = {b for a, b in pending}
        roots = {a for a, b in pending} - targets
        if not roots:
            raise ValueError("cyclic causal graph")
        pending = {(a, b) for a, b in pending if a not in roots}


def validate_tasks(c, gates, evidence):
    previous = None
    for task in c.tasks:
        stamp = utc(task.completed_at)
        if stamp > utc(c.as_of) or (previous is not None and stamp < previous):
            raise ValueError("task time ordering")
        previous = stamp
        subset(task.required_gates, gates)
        subset(task.evidence_refs, evidence)
