# Mission Assurance Delta Report

**STABLE_AS_IS** — SCOPED_WITNESSES_MATCH

Evaluation findings only. No security certification or implementation promotion is authorized.

| Baseline | Version | Environment | As of UTC | Contract SHA-256 |
| --- | --- | --- | --- | --- |
| hmt-rrca | 942a0a4f5a27b223c617447563574437d029f8b7ce57861eb4de1b3dd56a8135 | windows-python314 | 2026-12-01T04:22:14.928556+00:00 | 7a53374388e8b2905687398083bc2dd7337c7194a3acf991d76be6c0702ca16c |

## Scope and evidence basis

Three declared receiver cases from the implementation checkpoint; no whole-project or producer certification.

Consistency of caller-supplied execution records against a caller-declared contract. Hashes verify content integrity, not producer identity, execution authenticity, or truth.

- Same-author supplied execution receipts; not independent attestation.
- No deployed infrastructure, external collector qualification, or effect authority.
- No independent execution or producer authentication is performed.
- No inference of completeness outside declared claims, scenarios, and couplings.
- A matching witness establishes neither causal attribution nor generalization.

| Declared scenarios | Exercised | Satisfied | Undeclared mode obligations |
| --- | --- | --- | --- |
| 3 | 3 | 3 | 0 |

Counts cover the declared scenario set. They are not whole-project coverage or confidence scores.

## Baseline claims

| Claim | Statement | Implementation references |
| --- | --- | --- |
| C\_RECEIVER | The three named receiver tests pass on the recorded baseline. | src/hmt\_rrca/server.py, src/hmt\_rrca/cumulative.py |

## Findings and hypotheses

| Finding | Disposition | Expected | Observed | Evidence | Hypothesis | Release condition |
| --- | --- | --- | --- | --- | --- | --- |

## Falsifiable requirements and proposed changes

| Requirement | Gap | Kind | Baseline evidence | Acceptance threshold | Regression witness | Proposed change |
| --- | --- | --- | --- | --- | --- | --- |

If improvement is not demonstrated: preserve the baseline and do not promote.

## Traceability matrix

| Claim | Scenario | Mode | Acceptance | Evidence | Findings | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| C\_RECEIVER | S\_RECOVERY | regression | PASS | EV\_S\_RECOVERY | scoped match | none |
| C\_RECEIVER | S\_REJECT | negative | PASS | EV\_S\_REJECT | scoped match | none |
| C\_RECEIVER | S\_VALID | positive | PASS | EV\_S\_VALID | scoped match | none |

## Declared couplings

| Coupling | Source | Target | Witness scenario | Meaning |
| --- | --- | --- | --- | --- |

## Evidence accountability

| Evidence | Source | Producer context | Captured UTC | SHA-256 | Check |
| --- | --- | --- | --- | --- | --- |
| EV\_S\_VALID | evidence/publication/run-20261201T042143Z/pytest.xml#test\_real\_stdio | hmt-rrca/942a0a4f5a27b223c617447563574437d029f8b7ce57861eb4de1b3dd56a8135/windows-python314 | 2026-12-01T04:22:14.928556+00:00 | c15f5878acc54235dc87987e4520d4c0faf1cbdfefa14cc0b9a2387eca232a3b | USABLE\_SUBMITTED\_WITNESS |
| EV\_S\_REJECT | evidence/publication/run-20261201T042143Z/pytest.xml#test\_real\_rejection\_receipts | hmt-rrca/942a0a4f5a27b223c617447563574437d029f8b7ce57861eb4de1b3dd56a8135/windows-python314 | 2026-12-01T04:22:14.928556+00:00 | 0df7f6b1b5ee08298c46b7f0d7e188ccac59122572b6f789c8bae911140ee0a9 | USABLE\_SUBMITTED\_WITNESS |
| EV\_S\_RECOVERY | evidence/publication/run-20261201T042143Z/pytest.xml#test\_witnessed\_regression\_then\_restoration | hmt-rrca/942a0a4f5a27b223c617447563574437d029f8b7ce57861eb4de1b3dd56a8135/windows-python314 | 2026-12-01T04:22:14.928556+00:00 | 30ce2d9d723bc130b800bd6be69a3e7fe82f3e8dd1b5977ed71243846a77b9eb | USABLE\_SUBMITTED\_WITNESS |

## Decision flow

```mermaid
flowchart TD
  B["Declared baseline"] --> W["Submitted witnesses"]
  W --> G["Gaps and contradictions"]
  W --> D["STABLE_AS_IS"]
  G --> R["Falsifiable requirements"]
  G --> D
```

The complete graph, including every declared coupling, is in the structured record and offline HTML.

## Machine-readable evaluation and graph

```json
{"admission_authorized":false,"as_of":"2026-12-01T04:22:14.928556+00:00","baseline_version":"942a0a4f5a27b223c617447563574437d029f8b7ce57861eb4de1b3dd56a8135","contract_sha256":"7a53374388e8b2905687398083bc2dd7337c7194a3acf991d76be6c0702ca16c","coverage":{"basis":"declared_scenarios_only","declared_scenarios":3,"exercised_scenarios":3,"missing_mode_obligations":0,"satisfied_scenarios":3},"delta_required":false,"evaluator_version":"0.1.1+container.1","evidence_basis":"Consistency of caller-supplied execution records against a caller-declared contract. Hashes verify content integrity, not producer identity, execution authenticity, or truth.","evidence_checks":[{"actual":"PASS","evidence_id":"EV_S_RECOVERY","reason_code":"USABLE_SUBMITTED_WITNESS","scenario_id":"S_RECOVERY","usable":true},{"actual":"PASS","evidence_id":"EV_S_REJECT","reason_code":"USABLE_SUBMITTED_WITNESS","scenario_id":"S_REJECT","usable":true},{"actual":"PASS","evidence_id":"EV_S_VALID","reason_code":"USABLE_SUBMITTED_WITNESS","scenario_id":"S_VALID","usable":true}],"findings":[],"graph":{"edges":[{"relation":"scoped_match","source":"claim:C_RECEIVER","target":"disposition:primary"},{"relation":"regression","source":"claim:C_RECEIVER","target":"scenario:S_RECOVERY"},{"relation":"negative","source":"claim:C_RECEIVER","target":"scenario:S_REJECT"},{"relation":"positive","source":"claim:C_RECEIVER","target":"scenario:S_VALID"},{"relation":"submitted","source":"scenario:S_RECOVERY","target":"evidence:EV_S_RECOVERY"},{"relation":"submitted","source":"scenario:S_REJECT","target":"evidence:EV_S_REJECT"},{"relation":"submitted","source":"scenario:S_VALID","target":"evidence:EV_S_VALID"}],"nodes":[{"id":"claim:C_RECEIVER","kind":"claim","label":"The three named receiver tests pass on the recorded baseline."},{"id":"disposition:primary","kind":"disposition","label":"STABLE_AS_IS"},{"id":"evidence:EV_S_RECOVERY","kind":"evidence","label":"evidence/publication/run-20261201T042143Z/pytest.xml#test_witnessed_regression_then_restoration"},{"id":"evidence:EV_S_REJECT","kind":"evidence","label":"evidence/publication/run-20261201T042143Z/pytest.xml#test_real_rejection_receipts"},{"id":"evidence:EV_S_VALID","kind":"evidence","label":"evidence/publication/run-20261201T042143Z/pytest.xml#test_real_stdio"},{"id":"scenario:S_RECOVERY","kind":"scenario","label":"Witnessed restoration closes repair while failed historical rows remain"},{"id":"scenario:S_REJECT","kind":"scenario","label":"Stale and conflicting observations produce rejection findings"},{"id":"scenario:S_VALID","kind":"scenario","label":"Valid contracts produce typed reports through actual stdio"}]},"limitations":["Same-author supplied execution receipts; not independent attestation.","No deployed infrastructure, external collector qualification, or effect authority.","No independent execution or producer authentication is performed.","No inference of completeness outside declared claims, scenarios, and couplings.","A matching witness establishes neither causal attribution nor generalization."],"primary_disposition":"STABLE_AS_IS","reason_code":"SCOPED_WITNESSES_MATCH","requirements":[],"scope":"Three declared receiver cases from the implementation checkpoint; no whole-project or producer certification.","security_certification":false,"tool_id":"hmt-rrca"}
```
