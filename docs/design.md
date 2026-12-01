# Scope, requirements, and design

This is an RRCA implementation assignment. It consumes Requirements Engineering's scope and identity rules. It is not the deferred HMT-Mission-Requirements architecture-report product; RE-012's interactive architecture-report deliverable is outside this scope.

## Baseline and acceptance

| ID | Actor, operation, condition, and observable result | Verification |
| --- | --- | --- |
| R_AUDIT | Agent submits all five questions; unknown and contradicted answers remain findings, distinct from witnessed execution | test_engine, test_evidence |
| R_AUTH | Reviewer submits a repair; missing authority or unequal epochs prevents verified repair | test_engine, candidate unit/integration/E2E |
| R_EVIDENCE | Reviewer submits records; bad hashes, context, freshness, shape, or method cannot satisfy a gate | test_evidence, candidate suites |
| R_CUMULATIVE | Agent completes a task; every earlier passing gate must have fresh current results even if omitted from the new gate list | test_boundaries, test_causal, candidate suites |
| R_CAUSAL | Reviewer declares an edge; four distinct intervention gates must pass on the final baseline before traversal | test_causal, tracer, test_mutation |
| R_ID | Client submits identifiers and references; only the declared ASCII grammar, uniqueness, and resolved relationships are accepted | test_contract, test_campaign_regex |
| R_STATELESS | Client submits A, then B, then A; the two A assessments match and B cannot confer authority | test_protocol, test_boundaries |
| R_IO | Client supplies URL/path/script-like data; tool evaluation performs no target I/O and escaped reports cannot execute it | test_protocol |
| R_EXPORT | Operator selects a new destination; CLI exports exact 7/7-column ledgers, or 7/8 with supervision, and refuses overwrite | test_cli, installed-package check |
| R_PACKAGE | Operator installs the wheel; real stdio, CLI reports, and skill resources work outside the checkout | verify_install.py |
| R_STRUCTURE | Governed Python source remains below refactor bands; branch coverage is at least 90% | check_structure.py, check_schema.py |

Canonical IDs and relationships live in the request schema and candidate ledger. `Request -> Contract -> Audit / Hypotheses / Gates / Evidence / Tasks / Edges / Boundary / Repair / Attestations` is the entity graph. An edge points from an upstream node to a downstream node; traversal starts at the symptom and moves backward. Repeated temporal states require separate node IDs in this acyclic representation.

The system accepts one incident per call. It limits canonical requests to 1 MiB, gates/nodes/edges to 64, witnesses to 256, task boundaries to 32, and hypotheses to 16. These are local implementation bounds, not externally measured capacities. Time is UTC; age is seconds. Equality compares declared observation strings, without inferred units or numerical tolerance. No physics model, controller, estimator, rate capacity, concurrency atomicity, or distributed availability guarantee is claimed.

## Dependencies and mode applicability

| Dependency | Capability and boundary |
| --- | --- |
| MCP SDK and local pipes | Primary transport. Process or pipe loss ends that connection. A new process and full contract are required to resume; there is no session recovery authority. |
| CLI + same pure evaluator | Alternate transport with explicit new-directory output. It preserves the assessment rules. |
| Agent + supplied policy/skill | Contingency manual investigation. Mark checks actually performed; missing execution witnesses remain missing. |
| Operator review of retained records | Emergency disposition at an evidenced boundary. This is not automatic admission or a successful-repair claim. |
| Terminal | Stop scoped evaluation/execution when authority is unavailable. Starting a fresh host process does not restore target authority. |

These delivery recommendations do not implement a PACE-T operating controller. The tracer tests only stale admission, Terminal denial, and a reconciled-recovery guard in a sequential fixture. Hysteresis, DDIL links, a complete P/A/C/E/T transition system, and hardware power behavior have no operating substrate in this read-only evaluator.

## Interface and implementation

Strict immutable Pydantic values form the ingress boundary. Evidence validation, cumulative outcomes, causal traversal, and repair assessment are pure functions. MCP and CLI are adapters. SQLite export is restricted to the explicit CLI destination. No singleton investigation, credential state, webhook, queue, scheduler, outbound API, or model call exists.

```python
request = Request.model_validate_json(canonical(arguments))
assessment = evaluate(request.contract)
# A finding is information for the host; it is never effect authority.
```

The server's tool allowlist, fresh validation, no-target-I/O design, and safe report projection implement the scoped zero-trust behavior. Tool annotations alone provide no enforcement. The runtime treats producer labels, authorized flags, motives, and clocks as submitted assertions; it does not impersonate a collector or authorization service.

## Delivery trade study

One comparison group: four local RRCA delivery paths. Three criteria, twelve cells, three scoped source anchors. No benchmark score is invented.

| Candidate | Typed repeatable assessment | Agent interface | Explicit local export |
| --- | --- | --- | --- |
| MCP low-level adapter + pure engine | Strict request and output models, covered by tests [S1] | Real stdio discovery/calls [S1] | Companion CLI [S1] |
| CLI + same engine | Same contract and result [S1] | Shell invocation, no MCP discovery [S1] | New report directory and SQLite [S1] |
| Skill-only manual review | Human/agent review; automated contract parity INSUFFICIENT_EVIDENCE [S2] | Portable instructions [S2] | Operator-maintained records [S2] |
| Retained ledger + operator escalation | No new automatic assessment [S2] | Explicit handoff [S2] | Existing records only [S2] |

1. Primary: MCP + pure engine for automated assessment within the host's authority.
2. Alternate: CLI when MCP is unavailable and the same typed evaluation can run.
3. Contingency: skill fallback, preserving actual checks and missing witnesses.
4. Emergency: retain the last evidence and escalate at the boundary.

All four are retained as delivery roles; none is rejected within this group. `OUT_OF_SCOPE_RECC`: a hosted HTTP deployment, autonomous target execution, and an automatic Mission Assurance contract converter are deferred extensions, not members silently removed from the four-candidate matrix. They require new authority, authentication/resource controls, or semantic mappings. Reopen the choice if remote transport, producer authenticity, or effect execution becomes a requirement.

S1: HMT-RRCA src/hmt_rrca/server.py, cli.py, and actual protocol/CLI test receipts. Quote: “Each call validates a fresh immutable request.”

S2: supplied RRCA 5.0, procedure when runtime tool is unavailable. Quote: “The method may differ; the admission conditions do not.” Source digest is retained in evidence/provenance.json.

S3: [HMT Mission Assurance baseline](https://github.com/CollaborativeMinD/HMT-Mission-Assurance/tree/f705066a16d06fc7a6a3317def466469ec824814), README and src package. Quote: “A caller can fabricate a matching record and hash.” This limits every automated delivery claim. The source policy corpus is not licensed or redistributed by implication.

The design follows Assurance's typed envelopes, read-only stdio, explicit CLI, reports, independent dispositions, and supplied-record limitations. Policy-as-Code Agentic Runtime (`df5b01854f96add9c29fc381dcae72f28b3227e3`) informed epoch/receipt boundaries. HMT-DevSecOPs-lib (`9e0e559b792834f945653041221bcbc283f3293c`) supplied configuration/adapter style. Their runtime authorization kernels and TOML policy semantics are not claimed as implemented here. Native Assurance input is a separate contract; a matching RRCA result is not wire-compatible with it.
