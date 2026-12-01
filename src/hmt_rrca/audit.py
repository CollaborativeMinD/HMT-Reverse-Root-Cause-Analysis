"""Five audit questions, retaining explicit unknowns and competing accounts."""

from typing import Annotated, Literal

from pydantic import Field

from .base import ID, Model, Refs, Text


class Answer(Model):
    statement: Text
    state: Literal["supported", "unknown", "contradicted"]
    evidence_refs: Refs = ()


class Hypothesis(Model):
    id: ID
    explanation: Text
    necessary_conditions: Annotated[tuple[Text, ...], Field(min_length=1, max_length=16)]
    falsifier: Text
    discriminating_test: Text
    evidence_refs: Refs = ()


class Audit(Model):
    model: Answer
    necessary_conditions: Answer
    falsification: Answer
    contradictions: Answer
    source_integrity: Answer
    model_domain: Text
    assumptions: Annotated[tuple[Text, ...], Field(min_length=1, max_length=16)]
    hypotheses: Annotated[tuple[Hypothesis, ...], Field(min_length=1, max_length=16)]
    source_motivation: Literal["documented", "inferred", "unknown"]
    motivation_basis: Text
