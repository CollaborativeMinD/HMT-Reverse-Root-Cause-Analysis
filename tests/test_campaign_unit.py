import json

import pytest

from hmt_rrca.contract import Request
from hmt_rrca.engine import evaluate
from scripts.campaign import candidates
from tests.cases import input_for


@pytest.mark.parametrize("identity,requirement,mode", candidates("unit"), ids=[r[0] for r in candidates("unit")])
def test_candidate(raw, identity, requirement, mode):
    result = evaluate(Request.model_validate_json(json.dumps(input_for(raw, requirement, mode))).contract)
    assert result["verified_repair"] == (mode == "valid")
