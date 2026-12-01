# Policy mapping and context discipline

Governing versions: RRCA 5.0.0, Requirements 3.0.0, PACE-T 3.0.0, Structural Complexity 3.0.0,
V&V 4.1.0, Mission Assurance 1.0.0. The five-question audit is a user-supplied extension.

RRCA-TRACER-001: execute a tracer before full construction and retain the receipt.
RRCA-ROOT-002: root Runbook.md and Agents.md contain validated commands and authority boundaries.
RRCA-SUBAGENT-003: supervised work needs cross-spectrum attestation for each declared task,
with supervisor, upstream, authority, timing, downstream checks and evidence links.
RRCA-CUMULATIVE-004 and STOP-005: rerun all prior passing gates at authored task boundaries;
stop affected progression if a good state breaks. Retain earlier gate results.
RRCA-CAUSAL-006 and REPAIR-007: witnessed backward checkpoints, bounded repair, forward proof.
RRCA-LEDGER-008 and ESCALATE-009: retain investigations and explicit escalation boundaries.

Cumulative columns: timestamp, task, gate_id, requirement, status, evidence_ref, evidence_hash_reason.
Reverse RCA columns: timestamp, incident_id, checkpoint, observed_state, causal_evidence,
validation_test, disposition. Supervised records add sub_agent_task_attestation as column eight.
Store both investigation and remediation states and their reason within disposition.

Structural function bands: 0–44 nominal, 45–49 watch, 50–59 refactor required, >=60 block.
Module bands: 0–99 nominal, 100–149 watch, 150–179 refactor required, >=180 block.
Python function AST spans include nested lines; modules count all physical lines.
V&V requires >=90% branch coverage for governed executable software, actual receiving-interface
replay, complete declared candidate spaces with applicability predicates, and preserved failures.
Docker/hosted deployment gates apply to a Docker derivative; this package is local stdio only.
PACE-T states, Assurance dispositions, RRCA states, and admission decisions stay separate.

Write short, active instructions. Keep one decision per paragraph. Use familiar words where
precise. Delete repetition, not obligations. Preserve IDs, numerical bounds, falsifiers, scope,
unknowns and evidence references in summaries. A concise summary is an index to evidence.
