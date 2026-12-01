"""Admit only witnessed backward paths; adjacency never proves a cause."""


def path_review(c, final, checked):
    issues, reached = [], {c.symptom_node}
    pending = list(c.edges)
    while pending:
        ready = [e for e in pending if e.downstream in reached]
        if not ready:
            issues.append(("UNCONNECTED_CAUSAL_EDGES", c.incident_id))
            break
        for edge in ready:
            pending.remove(edge)
            gates = (edge.deletion, edge.restoration, edge.control, edge.compensation)
            if any(final.get(g) != "PASS" for g in gates):
                issues.append(("UNWITNESSED_CAUSAL_EDGE", edge.id))
            else:
                reached.add(edge.upstream)
    if c.boundary.node not in reached:
        issues.append(("BOUNDARY_NOT_REACHED", c.boundary.node))
    refs = c.boundary.evidence_refs
    if not refs or any(checked[r]["witness"] is None for r in refs):
        issues.append(("BOUNDARY_WITNESS_MISSING", c.boundary.node))
    return issues, sorted(reached)
