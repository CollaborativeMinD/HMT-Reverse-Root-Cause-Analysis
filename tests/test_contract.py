import pytest

from hmt_rrca.codec import MAX_BYTES, parse
from hmt_rrca.server import dispatch


@pytest.mark.parametrize("mutation", [
    lambda c: c.update(extra="SECRET"),
    lambda c: c.update(as_of="2026-01-01"),
    lambda c: c.update(max_age_seconds="10"),
    lambda c: c.update(nodes=["effect", "effect"]),
    lambda c: c.update(final_gates=["absent"]),
    lambda c: c["boundary"].update(node="absent"),
    lambda c: c["tasks"][0].update(completed_at="2099-01-01T00:00:00Z"),
    lambda c: c["edges"][0].update(upstream="effect"),
    lambda c: c["repair"].update(regression_gates=["absent"]),
])
def test_reject_invalid_contract(raw, mutation):
    mutation(raw["contract"])
    result = dispatch("verify_repair", raw)
    assert result.isError
    assert "SECRET" not in str(result)


def test_envelope_and_limits(raw):
    assert dispatch("execute", raw).isError
    assert dispatch("verify_repair", {"x": "a" * MAX_BYTES}).isError
    assert dispatch("verify_repair", {"x": float("nan")}).isError
    with pytest.raises(ValueError):
        parse("x" * (MAX_BYTES + 1))
    with pytest.raises(ValueError):
        parse('{"a":1,"a":2}')
