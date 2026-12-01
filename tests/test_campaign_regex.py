import json

import pytest
from pydantic import ValidationError

from hmt_rrca.contract import Request
from scripts.campaign import candidates
from tests.cases import input_for


@pytest.mark.parametrize("identity,requirement,mode", candidates("regex"), ids=[r[0] for r in candidates("regex")])
def test_candidate(raw, identity, requirement, mode):
    value = json.dumps(input_for(raw, requirement, mode))
    if mode == "valid":
        assert Request.model_validate_json(value).contract.incident_id
    else:
        with pytest.raises(ValidationError):
            Request.model_validate_json(value)


@pytest.mark.parametrize("identity", ["x" * 64, "A_b-123"])
def test_identifier_boundary(raw, identity):
    raw["contract"]["incident_id"] = identity
    assert Request.model_validate_json(json.dumps(raw)).contract.incident_id == identity


@pytest.mark.parametrize("identity", ["x" * 65, "", "é", "A\n", "../x", "a b", "A_b-1.2:3"])
def test_identifier_rejection(raw, identity):
    raw["contract"]["incident_id"] = identity
    with pytest.raises(ValidationError):
        Request.model_validate_json(json.dumps(raw))
