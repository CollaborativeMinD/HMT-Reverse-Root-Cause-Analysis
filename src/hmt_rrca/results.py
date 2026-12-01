"""Typed wire results; values are still assessments of submitted records."""

from typing import Any, Literal

from .base import Model


class Assessment(Model):
    schema_version: Literal["1.0"]
    input_digest: str
    investigation_state: Literal["INVESTIGATION_COMPLETE", "INVESTIGATION_INCOMPLETE"]
    remediation_state: Literal["SOLUTION_CANDIDATE_APPLIED", "REQUIRES_OPERATOR_ESCALATION"]
    verified_repair: bool
    findings: list[dict[str, str]]
    evidence_checks: list[dict[str, Any]]
    gate_results: list[dict[str, str]]
    reached_nodes: list[str]
    admission_authorized: Literal[False]
    security_certification: Literal[False]
    evidence_basis: Literal["submitted_record_consistency"]
    limitations: list[str]


class Report(Model):
    assessment: Assessment
    record: dict[str, Any]
    markdown: str
    html: str
