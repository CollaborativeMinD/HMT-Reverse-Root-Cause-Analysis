"""One violated condition per candidate, retaining valid controls."""

import copy


def input_for(raw, requirement, mode):
    result = copy.deepcopy(raw)
    if mode == "valid":
        return result
    c = result["contract"]
    if requirement == "R_AUTH":
        c["repair"]["observed_epoch"] += 1
    elif requirement == "R_EVIDENCE":
        c["evidence"][0]["sha256"] = "0" * 64
    elif requirement == "R_CUMULATIVE":
        task = dict(c["tasks"][-1], id="T_missing", evidence_refs=[], required_gates=[])
        c["tasks"].append(task)
        c["final_gates"] = []
    else:
        c["incident_id"] = "bad identifier/../../"
    return result


def assert_result(result, requirement, mode):
    if requirement == "R_ID" and mode == "violation":
        assert result.isError
    else:
        assert not result.isError
        assert result.structuredContent["verified_repair"] == (mode == "valid")
