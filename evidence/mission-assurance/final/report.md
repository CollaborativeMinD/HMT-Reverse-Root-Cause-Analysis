# Mission Assurance Delta Report

**STABLE_AS_IS** — SCOPED_WITNESSES_MATCH

Evaluation findings only. No security certification or implementation promotion is authorized.

| Baseline | Version | Environment | As of UTC | Contract SHA-256 |
| --- | --- | --- | --- | --- |
| hmt-rrca | 65840a0185e02ba2eac7f7d0c5c185f83491c15277c4360c3bb74e2ee053b399 | windows-python314 | 2026-12-01T04:00:37.472404+00:00 | a3257032ccd0b72602c747e14c209613c162586116c7e77cb99cc7737fbacc28 |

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
| EV\_S\_VALID | evidence/runs/final-20261201T040007Z/pytest.xml#test\_real\_stdio | hmt-rrca/65840a0185e02ba2eac7f7d0c5c185f83491c15277c4360c3bb74e2ee053b399/windows-python314 | 2026-12-01T04:00:34.775913+00:00 | e7120f14d48db3c6358714e7375aac3c889a9f0056cfef10d9a8e9a342cfbd27 | USABLE\_SUBMITTED\_WITNESS |
| EV\_S\_REJECT | evidence/runs/final-20261201T040007Z/pytest.xml#test\_real\_rejection\_receipts | hmt-rrca/65840a0185e02ba2eac7f7d0c5c185f83491c15277c4360c3bb74e2ee053b399/windows-python314 | 2026-12-01T04:00:34.775913+00:00 | f71b3e4dc77f92b21ed01d3c810a844993cbd7f3be5c7c531c61ad45ee68ea4b | USABLE\_SUBMITTED\_WITNESS |
| EV\_S\_RECOVERY | evidence/runs/final-20261201T040007Z/pytest.xml#test\_witnessed\_regression\_then\_restoration | hmt-rrca/65840a0185e02ba2eac7f7d0c5c185f83491c15277c4360c3bb74e2ee053b399/windows-python314 | 2026-12-01T04:00:34.775913+00:00 | 6751bdcfc5cefd65b5a39325265760ac47fba5a0304efe139ed5fd02c0c1d5ff | USABLE\_SUBMITTED\_WITNESS |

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
{"admission_authorized":false,"as_of":"2026-12-01T04:00:37.472404+00:00","baseline_version":"65840a0185e02ba2eac7f7d0c5c185f83491c15277c4360c3bb74e2ee053b399","contract_sha256":"a3257032ccd0b72602c747e14c209613c162586116c7e77cb99cc7737fbacc28","coverage":{"basis":"declared_scenarios_only","declared_scenarios":3,"exercised_scenarios":3,"missing_mode_obligations":0,"satisfied_scenarios":3},"delta_required":false,"evaluator_version":"0.1.1+container.1","evidence_basis":"Consistency of caller-supplied execution records against a caller-declared contract. Hashes verify content integrity, not producer identity, execution authenticity, or truth.","evidence_checks":[{"actual":"PASS","evidence_id":"EV_S_RECOVERY","reason_code":"USABLE_SUBMITTED_WITNESS","scenario_id":"S_RECOVERY","usable":true},{"actual":"PASS","evidence_id":"EV_S_REJECT","reason_code":"USABLE_SUBMITTED_WITNESS","scenario_id":"S_REJECT","usable":true},{"actual":"PASS","evidence_id":"EV_S_VALID","reason_code":"USABLE_SUBMITTED_WITNESS","scenario_id":"S_VALID","usable":true}],"findings":[],"graph":{"edges":[{"relation":"scoped_match","source":"claim:C_RECEIVER","target":"disposition:primary"},{"relation":"regression","source":"claim:C_RECEIVER","target":"scenario:S_RECOVERY"},{"relation":"negative","source":"claim:C_RECEIVER","target":"scenario:S_REJECT"},{"relation":"positive","source":"claim:C_RECEIVER","target":"scenario:S_VALID"},{"relation":"submitted","source":"scenario:S_RECOVERY","target":"evidence:EV_S_RECOVERY"},{"relation":"submitted","source":"scenario:S_REJECT","target":"evidence:EV_S_REJECT"},{"relation":"submitted","source":"scenario:S_VALID","target":"evidence:EV_S_VALID"}],"nodes":[{"id":"claim:C_RECEIVER","kind":"claim","label":"The three named receiver tests pass on the recorded baseline."},{"id":"disposition:primary","kind":"disposition","label":"STABLE_AS_IS"},{"id":"evidence:EV_S_RECOVERY","kind":"evidence","label":"evidence/runs/final-20261201T040007Z/pytest.xml#test_witnessed_regression_then_restoration"},{"id":"evidence:EV_S_REJECT","kind":"evidence","label":"evidence/runs/final-20261201T040007Z/pytest.xml#test_real_rejection_receipts"},{"id":"evidence:EV_S_VALID","kind":"evidence","label":"evidence/runs/final-20261201T040007Z/pytest.xml#test_real_stdio"},{"id":"scenario:S_RECOVERY","kind":"scenario","label":"Witnessed restoration closes repair while failed historical rows remain"},{"id":"scenario:S_REJECT","kind":"scenario","label":"Stale and conflicting observations produce rejection findings"},{"id":"scenario:S_VALID","kind":"scenario","label":"Valid contracts produce typed reports through actual stdio"}]},"limitations":["Same-author supplied execution receipts; not independent attestation.","No deployed infrastructure, external collector qualification, or effect authority.","No independent execution or producer authentication is performed.","No inference of completeness outside declared claims, scenarios, and couplings.","A matching witness establishes neither causal attribution nor generalization."],"primary_disposition":"STABLE_AS_IS","reason_code":"SCOPED_WITNESSES_MATCH","requirements":[],"scope":"Three declared receiver cases from the implementation checkpoint; no whole-project or producer certification.","security_certification":false,"tool_id":"hmt-rrca"}
```
