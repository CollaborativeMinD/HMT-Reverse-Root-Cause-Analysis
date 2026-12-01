import copy
import json
from pathlib import Path

import pytest

from hmt_rrca.codec import canonical
from hmt_rrca.contract import Request


@pytest.fixture
def raw():
    return copy.deepcopy(json.loads(Path("examples/repaired.json").read_text()))


@pytest.fixture
def contract(raw):
    return Request.model_validate_json(canonical(raw)).contract
