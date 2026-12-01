"""Predeclared observations, independent of fixture execution."""

EXPECTED = {
    "stale_before": "effect_committed", "stale_after": "denied_stale",
    "matched_control": "effect_committed", "guard_deleted": "effect_committed",
    "guard_restored": "denied_stale", "alternate_path": "denied_terminal",
    "premature_recovery": "denied_recovery", "reconciled_recovery": "effect_committed",
}
