"""Check submitted bytes and context without authenticating their producer."""

from pydantic import ValidationError

from .base import utc
from .codec import digest, parse
from .records import Witness


def inspect(c):
    rows = {}
    for e in c.evidence:
        reason, witness = check(c, e)
        rows[e.id] = {"id": e.id, "reason": reason, "witness": witness}
    return rows


def check(c, e):
    if digest(e.content) != e.sha256:
        return "HASH_MISMATCH", None
    if e.environment != c.environment or e.baseline not in {t.baseline for t in c.tasks}:
        return "CONTEXT_MISMATCH", None
    age = (utc(c.as_of) - utc(e.captured_at)).total_seconds()
    if not 0 <= age <= c.max_age_seconds:
        return "OUTSIDE_TIME_WINDOW", None
    try:
        w = Witness.model_validate(parse(e.content))
    except (ValidationError, ValueError, TypeError, RecursionError):
        return "MALFORMED_WITNESS", None
    if w.gate_id not in {g.id for g in c.gates}:
        return "UNRESOLVED_GATE", None
    if w.method != "executed":
        return "NARRATIVE_IS_NOT_EXECUTION", None
    return "USABLE_SUBMITTED_WITNESS", w.model_dump()
