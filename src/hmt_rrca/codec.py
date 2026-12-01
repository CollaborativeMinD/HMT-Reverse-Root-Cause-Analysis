"""Bounded, duplicate-rejecting JSON; references are inert strings."""

import hashlib
import json

MAX_BYTES = 1048576


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def parse(raw):
    if len(raw.encode("utf-8")) > MAX_BYTES:
        raise ValueError("input too large")
    return json.loads(raw, object_pairs_hook=unique, parse_constant=reject_constant)


def reject_constant(value):
    raise ValueError("nonfinite number")
