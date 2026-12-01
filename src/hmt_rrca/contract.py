"""Complete immutable request; no session identifier can substitute for evidence."""

from typing import Annotated, Literal, Self

from pydantic import Field, model_validator

from .audit import Audit
from .base import ID, Model, Refs, Text, utc
from .records import Attestation, Boundary, Edge, Evidence, Gate, Repair, TaskBoundary


class Contract(Model):
    schema_version: Literal["1.0"] = "1.0"
    incident_id: ID
    scope: Text
    environment: ID
    as_of: Annotated[str, Field(max_length=40)]
    max_age_seconds: Annotated[int, Field(ge=1, le=31536000)] = 86400
    observation: Text
    audit: Audit
    symptom_node: ID
    nodes: Annotated[tuple[ID, ...], Field(min_length=1, max_length=64)]
    edges: Annotated[tuple[Edge, ...], Field(max_length=64)]
    boundary: Boundary
    gates: Annotated[tuple[Gate, ...], Field(min_length=1, max_length=64)]
    evidence: Annotated[tuple[Evidence, ...], Field(max_length=256)]
    tasks: Annotated[tuple[TaskBoundary, ...], Field(min_length=1, max_length=32)]
    final_gates: Refs
    repair: Repair | None = None
    supervised: bool = False
    attestations: Annotated[tuple[Attestation, ...], Field(max_length=32)] = ()
    escalation_condition: Text
    limitations: Annotated[tuple[Text, ...], Field(min_length=1, max_length=16)]

    @model_validator(mode="after")
    def links(self) -> Self:
        from .links import validate_links

        utc(self.as_of)
        validate_links(self)
        return self


class Request(Model):
    contract: Contract
