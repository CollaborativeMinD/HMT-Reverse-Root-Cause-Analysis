import pytest

from hmt_rrca.server import dispatch
from scripts.campaign import candidates
from tests.cases import assert_result, input_for


@pytest.mark.parametrize("identity,requirement,mode", candidates("integration"), ids=[r[0] for r in candidates("integration")])
def test_candidate(raw, identity, requirement, mode):
    result = dispatch("verify_repair", input_for(raw, requirement, mode))
    assert_result(result, requirement, mode)
