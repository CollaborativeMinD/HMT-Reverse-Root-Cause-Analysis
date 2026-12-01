"""Evidence, gates, causal checkpoints and repair proposals."""

from typing import Annotated, Literal

from pydantic import Field, field_validator

from .base import ID, Digest, Model, Refs, Text, utc


class Witness(Model):
    gate_id: ID
    actual: Text
    method: Literal["executed", "narrative"]
    producer: Text
    run_id: ID


class Evidence(Model):
    id: ID
    baseline: Text
    environment: ID
    captured_at: Annotated[str, Field(max_length=40)]
    source_ref: Text
    content: Annotated[str, Field(min_length=1, max_length=16000)]
    sha256: Digest

    @field_validator("captured_at")
    @classmethod
    def time(cls, value):
        utc(value)
        return value


class Gate(Model):
    id: ID
    requirement: ID
    expected: Text
    mechanism: Text


class TaskBoundary(Model):
    id: ID
    baseline: Text
    completed_at: Annotated[str, Field(max_length=40)]
    required_gates: Refs
    evidence_refs: Refs


class Edge(Model):
    id: ID
    upstream: ID
    downstream: ID
    explanation: Text
    deletion: ID
    restoration: ID
    control: ID
    compensation: ID


class Boundary(Model):
    kind: Literal["initiating_condition", "external_dependency", "architecture", "environment"]
    node: ID
    reason: Text
    evidence_refs: Refs


class Repair(Model):
    description: Text
    applied: bool
    authorized: bool
    authority_ref: Text
    expected_epoch: Annotated[int, Field(ge=0)]
    observed_epoch: Annotated[int, Field(ge=0)]
    baseline: Text
    regression_gates: Refs


class Attestation(Model):
    task_id: ID
    supervisor: Text
    upstream_check: Text
    authority_check: Text
    timing_check: Text
    downstream_check: Text
    evidence_refs: Refs
