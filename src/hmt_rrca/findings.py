"""Stable findings with bounded evidence conditions; never grant authority."""

from .codec import digest

CONDITIONS = {
    "AUDIT_UNKNOWN": "Resolve the named answer with scoped observations or retain it as unknown.",
    "AUDIT_CONTRADICTED": "Resolve the contradiction with a discriminating test and preserve the contrary record.",
    "AUDIT_WITNESS_MISSING": "Link usable evidence to the named audit answer.",
    "SUPERVISOR_ATTESTATION_MISSING": "Supply the task supervisor's coupling checks and usable evidence.",
    "HASH_MISMATCH": "Recollect the original bytes and digest; preserve the mismatch in the incident history.",
    "CONTEXT_MISMATCH": "Collect evidence for the declared environment and task baseline.",
    "OUTSIDE_TIME_WINDOW": "Collect evidence within the declared time window; do not relabel its timestamp.",
    "MALFORMED_WITNESS": "Supply the strict execution record with a traceable producer and run ID.",
    "UNRESOLVED_GATE": "Bind the witness to a gate in the approved contract.",
    "NARRATIVE_IS_NOT_EXECUTION": "Execute the gate with an authorized collector and retain its actual result.",
    "CUMULATIVE_GATE_UNSATISFIED": "Rerun the gate in this task window; retain earlier failures and resolve conflicts.",
    "UNCONNECTED_CAUSAL_EDGES": "Remove an unsupported hypothesis from the admitted chain or witness its connection.",
    "UNWITNESSED_CAUSAL_EDGE": "Supply current passing deletion, restoration, control, and compensation witnesses.",
    "BOUNDARY_NOT_REACHED": "Witness the path to the declared stopping boundary or narrow the boundary.",
    "BOUNDARY_WITNESS_MISSING": "Supply usable observations for the stopping boundary.",
    "REPAIR_NOT_APPLIED": "Apply a scoped candidate only with authority, or retain the escalation disposition.",
    "REPAIR_AUTHORITY_UNSATISFIED": "Resolve repair authority and epoch consistency before claiming verified repair.",
    "REPAIR_BASELINE_MISMATCH": "Regress the actual candidate baseline at the final task boundary.",
    "FORWARD_REGRESSION_MISSING": "Declare and execute the forward regression gates for the repaired chain.",
}


def finding(incident, code, anchor):
    return {"id": "F-" + digest(f"{incident}:{anchor}:{code}")[:20], "code": code,
            "anchor": anchor, "release_condition": CONDITIONS[code]}
