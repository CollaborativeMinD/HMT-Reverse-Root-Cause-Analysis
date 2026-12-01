"""Synthetic epoch encounter; production authority is never touched."""


def admit(snapshot, epoch, mode, reconciled, guarded=True):
    if mode == "T":
        return "denied_terminal"
    if guarded and snapshot != epoch:
        return "denied_stale"
    if mode == "RECOVERY" and not reconciled:
        return "denied_recovery"
    return "effect_committed"


def campaign():
    return {
        "stale_before": admit(1, 2, "P", True, False),
        "stale_after": admit(1, 2, "P", True),
        "matched_control": admit(2, 2, "P", True),
        "guard_deleted": admit(1, 2, "P", True, False),
        "guard_restored": admit(1, 2, "P", True),
        "alternate_path": admit(1, 2, "T", True, False),
        "premature_recovery": admit(2, 2, "RECOVERY", False),
        "reconciled_recovery": admit(2, 2, "RECOVERY", True),
    }
