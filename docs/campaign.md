# Qualification campaign

Scope: Python evaluator, local MCP stdio, CLI, packaged skill, and repository qualification scripts on the recorded local Windows/Python environment. Pure tests and actual SDK client/server processes are separate observations. The installed-wheel campaign runs outside the source checkout.

`scripts/campaign.py` uses SQLite CROSS JOIN over four invariants, two failure modes, and four gates. All 4 x 2 x 4 = 32 candidates remain in evidence/campaign.sqlite. Twenty-four are applicable. Eight are excluded by the recorded predicate: identifier grammar has a separate regex suite; non-identifier logic has the unit suite; integration and real stdio cover all four invariants. The declared resource cap is 1,000 candidates, checked before execution. No sampled space is called complete.

Each applicable candidate has an exact pytest node reference. `scripts/reconcile_campaign.py` binds the complete ledger to actual JUnit results. Classification is not itself evidence of execution.

| Test family | Applicability and witness |
| --- | --- |
| Unit | Pure evaluation and evidence/cumulative/causal branches; test_engine, test_evidence, test_causal, test_campaign_unit |
| Negative | Invalid shape, wrong authority, tampering, conflicting results, missing witnesses; test_contract and candidate violations |
| Mutation | Isolated deletion of epoch, hash, and cumulative guards plus restoration of the historical closure bug; four mutants must fail targeted tests; stdout/stderr retained in evidence/mutations |
| Behavioral | Independent investigation/remediation states, unknown facts, motive neutrality, preserved valid controls; test_engine |
| API | Strict request/output schemas, unknown tools, extra fields, error redaction; test_protocol and test_contract |
| Filtering/routing | Allowlisted tools and deterministic evidence acceptance; same protocol and evidence suites |
| Switching/queueing/scheduling | NOT_APPLICABLE: no such runtime service or queue in this scoped evaluator |
| Boundary | Exact identifier bounds, UTC, time windows, size limits, source bands, task temporal windows; test_boundaries, test_campaign_regex, test_build_tools |
| Security/fault injection | Hash alteration, hostile inert URLs, HTML injection, epoch mismatch, stale/duplicate evidence; test_protocol, test_evidence, test_engine |
| CVE-specific | NOT_APPLICABLE: no named CVE exploit or affected mechanism is asserted in the declared campaign. Dependency vulnerability certification is not claimed. |
| Semantic/structural | State/disposition semantics and exact physical/AST source bands; test_engine, check_structure.py |
| Temporal authority drift | Repair epoch mismatch and fresh task-boundary records; test_engine, test_boundaries |
| Causal interventions | Four declared intervention obligations per edge, guard deletion/restoration/control/alternate compensation in tracer; test_causal, test_mutation |
| Speed | Measured local replay timing in test_performance; bounded smoke criterion, no service throughput claim |
| Regex | Dedicated test_campaign_regex checks the actual schema grammar and boundary cases |
| Integration | Dispatch/output schema/SQLite/CLI/resource installation; test_campaign_integration, test_cli, test_build_tools |
| E2E | Actual child stdio server, SDK initialization/discovery/calls and A/B/A replay; test_protocol, test_campaign_e2e; repeated from installed wheel |

Coverage includes src/hmt_rrca and scripts, with branch instrumentation and subprocess support. Mutation copies are outside these source paths: their purpose is to be killed, and they are not delivered software in the coverage denominator. Coverage.py's branch ratio is checked independently of its combined line/branch percentage. Test sources are structurally checked but are not in the product/harness coverage denominator.

The tracer and example use a predeclared oracle. Replaying a record tests deterministic evaluation; executing the fixture tests its narrow synthetic behavior. Neither authenticates an external producer or proves that the model explains a real incident.

Original observed development failures and corrections remain in evidence/development-incidents.json and the development RCA ledger. No removed assertion has been silently superseded. A corrected regex positive fixture preserves the original grammar; the invalid spelling is retained as a negative case.

Software qualification is local and scoped. Installed-wheel qualification establishes that packaging and stdio work in a fresh environment. Signed-in host acceptance, Linux/Python-version matrices, hosted CI, a container derivative, production deployment, and operational substrate behavior are unclaimed. VV-017/018's container and hosted deployment gates do not apply to this local stdio package; any future container derivative must earn them separately. VV-013/014/015 receiver replay and rejection checks use the actual adapter. VV-016 composite qualification with an external evidence producer remains unestablished: this campaign does not qualify a general upstream collector.
