import json

import pytest

from hmt_rrca.codec import canonical, digest
from hmt_rrca.server import dispatch


@pytest.mark.parametrize("field,value,reason", [
    ("sha256", "0" * 64, "HASH_MISMATCH"),
    ("environment", "different", "CONTEXT_MISMATCH"),
    ("baseline", "different", "CONTEXT_MISMATCH"),
    ("captured_at", "2000-01-01T00:00:00Z", "OUTSIDE_TIME_WINDOW"),
    ("captured_at", "2099-01-01T00:00:00Z", "OUTSIDE_TIME_WINDOW"),
])
def test_invalid_witnesses(raw, field, value, reason):
    raw["contract"]["evidence"][0][field] = value
    result = dispatch("verify_repair", raw).structuredContent
    assert reason in {f["code"] for f in result["findings"]}
    assert not result["verified_repair"]


@pytest.mark.parametrize("body,reason", [
    ('{"x":1,"x":2}', "MALFORMED_WITNESS"),
    ('{"n":NaN}', "MALFORMED_WITNESS"),
    ('not-json', "MALFORMED_WITNESS"),
    ('[]', "MALFORMED_WITNESS"),
])
def test_malformed_body(raw, body, reason):
    e = raw["contract"]["evidence"][0]
    e["content"], e["sha256"] = body, digest(body)
    result = dispatch("verify_repair", raw).structuredContent
    assert result["evidence_checks"][0]["reason"] == reason


@pytest.mark.parametrize("field,value,reason", [
    ("method", "narrative", "NARRATIVE_IS_NOT_EXECUTION"),
    ("gate_id", "absent", "UNRESOLVED_GATE"),
])
def test_semantic_body(raw, field, value, reason):
    e = raw["contract"]["evidence"][0]
    body = json.loads(e["content"])
    body[field] = value
    e["content"] = canonical(body)
    e["sha256"] = digest(e["content"])
    result = dispatch("verify_repair", raw).structuredContent
    assert result["evidence_checks"][0]["reason"] == reason
