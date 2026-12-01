---
name: hmt-rrca
description: Investigate observed failures through witnessed causal edges, test competing explanations, and verify bounded repairs with cumulative regression. Use for incidents and audit contradictions with a defined scope.
---

# Reverse Root Cause Analysis

Start with the observed effect. Keep the claim, observation, explanation, and authority distinct.
Use short sentences and concrete verbs. Retain IDs and evidence links when compressing context.

## Bind the work

Record the request, baseline, environment, authority, requirements, finite task/gate set,
and definition of done. Identify prior passing gates. Assess a relevant tracer before full builds.
The tool reviews submitted records. It cannot authenticate a producer, execute a target,
approve a repair, or grant admission. Use authorized host tools for collection and execution.

## Ask the five questions

1. What model explains the observed effects? Name its dynamics, domain, assumptions, units,
   uncertainty, and sources. Use state transitions for software where appropriate.
2. What must be true? Test necessary conditions, constraints, dependencies, and authority.
   A necessary condition alone does not prove the claim.
3. What falsifies the claim? Declare the defeating observation and test before reading results.
4. What contradicts the model? Preserve residuals and competing explanations. Use discriminating
   tests. Do not adjust tolerances after seeing the outcome.
5. What compels the source? Record provenance, access, incentives, and authority. Distinguish
   documented facts, inferred motives, and unknowns. Motive alone neither proves nor refutes a claim.

Read [the contract](references/contract.md) when constructing a tool request.

## Investigate and repair

Keep hypotheses separate from witnessed causal checkpoints. Traverse backward only where
evidence supports the edge. Test claimed causes through deletion, restoration, matched controls,
and alternate-path compensation. Stop at a reproducible initiating condition or an evidenced
external, architectural, or environmental boundary. Missing evidence is not a demonstrated defect.

Apply a repair only within the user's authority and frozen scope. Preserve the original failure.
Prove forward through the broken chain. Check epoch, snapshot, and effect boundaries where relevant.
Connection recovery alone does not authorize PACE recovery; Terminal requires separate restart authority.

After each authored task and at completion, rerun every previously passing gate against the new
baseline. Stop affected progression on regression. Receipts and report projections are not new tasks.
Read [policy mapping](references/policies.md) for exact boundaries and ledger conventions.

## Use tools or the fallback

Call `audit_information_integrity`, `review_causal_chain`, or `verify_repair` with the complete
`{"contract": ...}` request. All three return the same complete assessment; names offer task routing.
Call `emit_investigation_report` for that assessment plus JSON, Markdown, and safe offline HTML.
Each call recomputes. Prior calls confer no state or authority. No source reference is fetched.

If the server is unavailable, perform the same questions and checks with authorized host tools.
Record `manual_policy_review`, the inspected inputs, checks actually performed, and missing witnesses.
Do not claim a tool invocation, hash check, or execution that did not occur.

## Close and hand off

Retain the original observation, alternatives, tests, boundary, correction, and regression results.
Keep investigation completion separate from applied remediation and verified repair.
Export the exact ledgers with the CLI. Store source and report data only in authorized destinations.
For supervised work, set supervised and supply each task's supervisor attestation with upstream,
authority, timing, downstream checks and evidence. The export adds the required eighth column.

Carry forward a compact checkpoint: scope, baseline, unresolved findings, evidence references,
current gate set, authority boundary, and next authorized action. Load supporting references only
for the current decision. Stop when the scoped conditions and final cumulative pass are established,
or state the precise unresolved boundary and the evidence needed to proceed.
