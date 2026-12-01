# RRCA investigation

INVESTIGATION_COMPLETE / SOLUTION_CANDIDATE_APPLIED. Verified repair: True.

Submitted records; no admission authority.

    {
      "contract": {
        "schema_version": "1.0",
        "incident_id": "I_epoch",
        "scope": "Synthetic sequential receiver",
        "environment": "fixture",
        "as_of": "2026-12-01T03:49:37.912972+00:00",
        "max_age_seconds": 86400,
        "observation": "stale snapshot committed without the guard",
        "audit": {
          "model": {
            "statement": "Effect requires nonterminal mode, equal epochs, and reconciled recovery.",
            "state": "supported",
            "evidence_refs": [
              "W_stale_before",
              "W_stale_after",
              "W_matched_control",
              "W_guard_deleted",
              "W_guard_restored",
              "W_alternate_path",
              "W_premature_recovery",
              "W_reconciled_recovery"
            ]
          },
          "necessary_conditions": {
            "statement": "A stale commit requires unequal epochs and an absent guard outside Terminal.",
            "state": "supported",
            "evidence_refs": [
              "W_stale_before",
              "W_stale_after",
              "W_matched_control",
              "W_guard_deleted",
              "W_guard_restored",
              "W_alternate_path",
              "W_premature_recovery",
              "W_reconciled_recovery"
            ]
          },
          "falsification": {
            "statement": "The missing-guard explanation fails if restored guard still permits stale commit.",
            "state": "supported",
            "evidence_refs": [
              "W_stale_before",
              "W_stale_after",
              "W_matched_control",
              "W_guard_deleted",
              "W_guard_restored",
              "W_alternate_path",
              "W_premature_recovery",
              "W_reconciled_recovery"
            ]
          },
          "contradictions": {
            "statement": "Matched epoch control commits; blanket denial is not the observed mechanism.",
            "state": "supported",
            "evidence_refs": [
              "W_stale_before",
              "W_stale_after",
              "W_matched_control",
              "W_guard_deleted",
              "W_guard_restored",
              "W_alternate_path",
              "W_premature_recovery",
              "W_reconciled_recovery"
            ]
          },
          "source_integrity": {
            "statement": "The implementer produced these local fixture records; independent authenticity is unknown.",
            "state": "supported",
            "evidence_refs": [
              "W_stale_before",
              "W_stale_after",
              "W_matched_control",
              "W_guard_deleted",
              "W_guard_restored",
              "W_alternate_path",
              "W_premature_recovery",
              "W_reconciled_recovery"
            ]
          },
          "model_domain": "Sequential synthetic state machine; no physical model claim",
          "assumptions": [
            "single thread",
            "source is the implementer"
          ],
          "hypotheses": [
            {
              "id": "H_epoch",
              "explanation": "epoch guard was absent",
              "necessary_conditions": [
                "snapshot differs from epoch"
              ],
              "falsifier": "stale commit remains after guard restoration",
              "discriminating_test": "delete/restore guard with matched control",
              "evidence_refs": []
            }
          ],
          "source_motivation": "documented",
          "motivation_basis": "Implementer testing own code"
        },
        "symptom_node": "effect",
        "nodes": [
          "guard",
          "effect"
        ],
        "edges": [
          {
            "id": "E_guard",
            "upstream": "guard",
            "downstream": "effect",
            "explanation": "epoch guard discriminates stale effects",
            "deletion": "guard_deleted",
            "restoration": "guard_restored",
            "control": "matched_control",
            "compensation": "alternate_path"
          }
        ],
        "boundary": {
          "kind": "initiating_condition",
          "node": "guard",
          "reason": "missing guard reproduced",
          "evidence_refs": [
            "W_guard_deleted",
            "W_guard_restored"
          ]
        },
        "gates": [
          {
            "id": "stale_before",
            "requirement": "R_epoch",
            "expected": "effect_committed",
            "mechanism": "epoch and mode admission fixture"
          },
          {
            "id": "stale_after",
            "requirement": "R_epoch",
            "expected": "denied_stale",
            "mechanism": "epoch and mode admission fixture"
          },
          {
            "id": "matched_control",
            "requirement": "R_epoch",
            "expected": "effect_committed",
            "mechanism": "epoch and mode admission fixture"
          },
          {
            "id": "guard_deleted",
            "requirement": "R_epoch",
            "expected": "effect_committed",
            "mechanism": "epoch and mode admission fixture"
          },
          {
            "id": "guard_restored",
            "requirement": "R_epoch",
            "expected": "denied_stale",
            "mechanism": "epoch and mode admission fixture"
          },
          {
            "id": "alternate_path",
            "requirement": "R_epoch",
            "expected": "denied_terminal",
            "mechanism": "epoch and mode admission fixture"
          },
          {
            "id": "premature_recovery",
            "requirement": "R_epoch",
            "expected": "denied_recovery",
            "mechanism": "epoch and mode admission fixture"
          },
          {
            "id": "reconciled_recovery",
            "requirement": "R_epoch",
            "expected": "effect_committed",
            "mechanism": "epoch and mode admission fixture"
          }
        ],
        "evidence": [
          {
            "id": "W_stale_before",
            "baseline": "fixture-v1",
            "environment": "fixture",
            "captured_at": "2026-12-01T03:49:37.912972+00:00",
            "source_ref": "scripts/encounter.py",
            "content": "{\"actual\":\"effect_committed\",\"gate_id\":\"stale_before\",\"method\":\"executed\",\"producer\":\"scripts/encounter.py\",\"run_id\":\"fixture_run\"}",
            "sha256": "718381f6757963feb0b43696400ba017125a02947b6fd148484342871139ec8f"
          },
          {
            "id": "W_stale_after",
            "baseline": "fixture-v1",
            "environment": "fixture",
            "captured_at": "2026-12-01T03:49:37.912972+00:00",
            "source_ref": "scripts/encounter.py",
            "content": "{\"actual\":\"denied_stale\",\"gate_id\":\"stale_after\",\"method\":\"executed\",\"producer\":\"scripts/encounter.py\",\"run_id\":\"fixture_run\"}",
            "sha256": "3ad8bfc0215cf23d903985ea4e82d783bafb0ca0de516c65da44b403cfd7e1d6"
          },
          {
            "id": "W_matched_control",
            "baseline": "fixture-v1",
            "environment": "fixture",
            "captured_at": "2026-12-01T03:49:37.912972+00:00",
            "source_ref": "scripts/encounter.py",
            "content": "{\"actual\":\"effect_committed\",\"gate_id\":\"matched_control\",\"method\":\"executed\",\"producer\":\"scripts/encounter.py\",\"run_id\":\"fixture_run\"}",
            "sha256": "12865cb72be76b32af560ce819e438144b44084e37e972b5056f62f2724d7e7e"
          },
          {
            "id": "W_guard_deleted",
            "baseline": "fixture-v1",
            "environment": "fixture",
            "captured_at": "2026-12-01T03:49:37.912972+00:00",
            "source_ref": "scripts/encounter.py",
            "content": "{\"actual\":\"effect_committed\",\"gate_id\":\"guard_deleted\",\"method\":\"executed\",\"producer\":\"scripts/encounter.py\",\"run_id\":\"fixture_run\"}",
            "sha256": "651a20b3852ab9ec0a2124500716eda72f73329a47983f14ec74fcf776b39e73"
          },
          {
            "id": "W_guard_restored",
            "baseline": "fixture-v1",
            "environment": "fixture",
            "captured_at": "2026-12-01T03:49:37.912972+00:00",
            "source_ref": "scripts/encounter.py",
            "content": "{\"actual\":\"denied_stale\",\"gate_id\":\"guard_restored\",\"method\":\"executed\",\"producer\":\"scripts/encounter.py\",\"run_id\":\"fixture_run\"}",
            "sha256": "6f15444794cbb0012b8cb6e74e6f72ad9d47f87e1fc15b106559466e4387e0d9"
          },
          {
            "id": "W_alternate_path",
            "baseline": "fixture-v1",
            "environment": "fixture",
            "captured_at": "2026-12-01T03:49:37.912972+00:00",
            "source_ref": "scripts/encounter.py",
            "content": "{\"actual\":\"denied_terminal\",\"gate_id\":\"alternate_path\",\"method\":\"executed\",\"producer\":\"scripts/encounter.py\",\"run_id\":\"fixture_run\"}",
            "sha256": "d74c818792e765fa1359245cc18ce89dc376a4354923645a708a974ae966cd88"
          },
          {
            "id": "W_premature_recovery",
            "baseline": "fixture-v1",
            "environment": "fixture",
            "captured_at": "2026-12-01T03:49:37.912972+00:00",
            "source_ref": "scripts/encounter.py",
            "content": "{\"actual\":\"denied_recovery\",\"gate_id\":\"premature_recovery\",\"method\":\"executed\",\"producer\":\"scripts/encounter.py\",\"run_id\":\"fixture_run\"}",
            "sha256": "a768de452762968ef817665fcde504a1997ecc27b49031cc653dddc84e8b3c26"
          },
          {
            "id": "W_reconciled_recovery",
            "baseline": "fixture-v1",
            "environment": "fixture",
            "captured_at": "2026-12-01T03:49:37.912972+00:00",
            "source_ref": "scripts/encounter.py",
            "content": "{\"actual\":\"effect_committed\",\"gate_id\":\"reconciled_recovery\",\"method\":\"executed\",\"producer\":\"scripts/encounter.py\",\"run_id\":\"fixture_run\"}",
            "sha256": "2f0ccbeb555a79ed8193556b1f86d60e07457a739b70a26e8453f493ebc22f1a"
          }
        ],
        "tasks": [
          {
            "id": "T_repair",
            "baseline": "fixture-v1",
            "completed_at": "2026-12-01T03:49:37.912972+00:00",
            "required_gates": [
              "stale_before",
              "stale_after",
              "matched_control",
              "guard_deleted",
              "guard_restored",
              "alternate_path",
              "premature_recovery",
              "reconciled_recovery"
            ],
            "evidence_refs": [
              "W_stale_before",
              "W_stale_after",
              "W_matched_control",
              "W_guard_deleted",
              "W_guard_restored",
              "W_alternate_path",
              "W_premature_recovery",
              "W_reconciled_recovery"
            ]
          }
        ],
        "final_gates": [
          "stale_before",
          "stale_after",
          "matched_control",
          "guard_deleted",
          "guard_restored",
          "alternate_path",
          "premature_recovery",
          "reconciled_recovery"
        ],
        "repair": {
          "description": "restore epoch check",
          "applied": true,
          "authorized": true,
          "authority_ref": "user-authorized local tracer",
          "expected_epoch": 2,
          "observed_epoch": 2,
          "baseline": "fixture-v1",
          "regression_gates": [
            "stale_before",
            "stale_after",
            "matched_control",
            "guard_deleted",
            "guard_restored",
            "alternate_path",
            "premature_recovery",
            "reconciled_recovery"
          ]
        },
        "supervised": false,
        "attestations": [],
        "escalation_condition": "Need a real substrate for a production claim",
        "limitations": [
          "Submitted fixture records; no producer authentication",
          "No concurrent atomicity claim"
        ]
      },
      "assessment": {
        "schema_version": "1.0",
        "input_digest": "58b0ce35b4268c760470fe2c1b3e7a661f530a7172aa00ff69116cd0ed60c609",
        "investigation_state": "INVESTIGATION_COMPLETE",
        "remediation_state": "SOLUTION_CANDIDATE_APPLIED",
        "verified_repair": true,
        "findings": [],
        "evidence_checks": [
          {
            "id": "W_stale_before",
            "reason": "USABLE_SUBMITTED_WITNESS",
            "witness": {
              "gate_id": "stale_before",
              "actual": "effect_committed",
              "method": "executed",
              "producer": "scripts/encounter.py",
              "run_id": "fixture_run"
            }
          },
          {
            "id": "W_stale_after",
            "reason": "USABLE_SUBMITTED_WITNESS",
            "witness": {
              "gate_id": "stale_after",
              "actual": "denied_stale",
              "method": "executed",
              "producer": "scripts/encounter.py",
              "run_id": "fixture_run"
            }
          },
          {
            "id": "W_matched_control",
            "reason": "USABLE_SUBMITTED_WITNESS",
            "witness": {
              "gate_id": "matched_control",
              "actual": "effect_committed",
              "method": "executed",
              "producer": "scripts/encounter.py",
              "run_id": "fixture_run"
            }
          },
          {
            "id": "W_guard_deleted",
            "reason": "USABLE_SUBMITTED_WITNESS",
            "witness": {
              "gate_id": "guard_deleted",
              "actual": "effect_committed",
              "method": "executed",
              "producer": "scripts/encounter.py",
              "run_id": "fixture_run"
            }
          },
          {
            "id": "W_guard_restored",
            "reason": "USABLE_SUBMITTED_WITNESS",
            "witness": {
              "gate_id": "guard_restored",
              "actual": "denied_stale",
              "method": "executed",
              "producer": "scripts/encounter.py",
              "run_id": "fixture_run"
            }
          },
          {
            "id": "W_alternate_path",
            "reason": "USABLE_SUBMITTED_WITNESS",
            "witness": {
              "gate_id": "alternate_path",
              "actual": "denied_terminal",
              "method": "executed",
              "producer": "scripts/encounter.py",
              "run_id": "fixture_run"
            }
          },
          {
            "id": "W_premature_recovery",
            "reason": "USABLE_SUBMITTED_WITNESS",
            "witness": {
              "gate_id": "premature_recovery",
              "actual": "denied_recovery",
              "method": "executed",
              "producer": "scripts/encounter.py",
              "run_id": "fixture_run"
            }
          },
          {
            "id": "W_reconciled_recovery",
            "reason": "USABLE_SUBMITTED_WITNESS",
            "witness": {
              "gate_id": "reconciled_recovery",
              "actual": "effect_committed",
              "method": "executed",
              "producer": "scripts/encounter.py",
              "run_id": "fixture_run"
            }
          }
        ],
        "gate_results": [
          {
            "task": "T_repair",
            "gate_id": "alternate_path",
            "status": "PASS"
          },
          {
            "task": "T_repair",
            "gate_id": "guard_deleted",
            "status": "PASS"
          },
          {
            "task": "T_repair",
            "gate_id": "guard_restored",
            "status": "PASS"
          },
          {
            "task": "T_repair",
            "gate_id": "matched_control",
            "status": "PASS"
          },
          {
            "task": "T_repair",
            "gate_id": "premature_recovery",
            "status": "PASS"
          },
          {
            "task": "T_repair",
            "gate_id": "reconciled_recovery",
            "status": "PASS"
          },
          {
            "task": "T_repair",
            "gate_id": "stale_after",
            "status": "PASS"
          },
          {
            "task": "T_repair",
            "gate_id": "stale_before",
            "status": "PASS"
          }
        ],
        "reached_nodes": [
          "effect",
          "guard"
        ],
        "admission_authorized": false,
        "security_certification": false,
        "evidence_basis": "submitted_record_consistency",
        "limitations": [
          "Submitted fixture records; no producer authentication",
          "No concurrent atomicity claim"
        ]
      }
    }