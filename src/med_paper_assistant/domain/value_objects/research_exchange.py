"""Portable, opt-in research exchange. Structural validation never grants approval."""

from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

Identifier = Annotated[str, Field(pattern=r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$")]
Digest = Annotated[str, Field(pattern=r"^[0-9a-f]{64}$")]
Text = Annotated[str, Field(min_length=1, pattern=r"\S")]


class Record(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, allow_inf_nan=False)
    id: Identifier
    producer: Identifier
    revision: int = Field(ge=1)


class ResearchProject(Record):
    kind: Literal["project"]
    workflow: Literal["manuscript", "research_report"]
    project_type: Identifier


class Evidence(Record):
    kind: Literal["evidence"]
    source_sha256: Digest
    locator: Text
    level: Literal["abstract", "full_text", "protocol", "observed", "synthesis"]


class AnalysisResult(Record):
    kind: Literal["analysis"]
    evidence_ids: list[Identifier] = Field(min_length=1)
    outcome_id: Identifier
    population_id: Identifier
    method: Text
    run_id: Identifier
    receipt_sha256: Digest
    execution: Literal["recorded", "computed"]
    status: Literal["estimated", "unavailable", "failed"]
    estimate: float | None = None
    unit: Text | None = None
    reason: Text | None = None

    @model_validator(mode="after")
    def check_result(self) -> Self:
        if self.status == "estimated":
            if self.estimate is None or not self.unit:
                raise ValueError("An estimate requires a value and unit")
        elif self.estimate is not None or not self.reason:
            raise ValueError("Missing or failed results require a reason and no estimate")
        return self


class AcademicArtifact(Record):
    kind: Literal["artifact"]
    category: Literal["report", "manuscript", "figure", "table", "supplement"]
    sha256: Digest
    input_ids: list[Identifier] = Field(min_length=1)


class ReviewIssue(Record):
    kind: Literal["review"]
    artifact_id: Identifier
    artifact_sha256: Digest
    round: int = Field(ge=1)
    reviewer: Literal["single_agent", "delegated_agent", "human", "deterministic"]
    locator: Text
    finding: Text
    status: Literal["open", "addressed", "disputed"]


class HumanDecision(Record):
    """Only a reference to the decision. The receiving authority verifies its issuer."""

    kind: Literal["decision"]
    artifact_id: Identifier
    artifact_sha256: Digest
    purpose: Literal["transfer", "author_review", "method_change"]
    status: Literal["pending", "accepted", "declined"]
    receipt_sha256: Digest | None = None

    @model_validator(mode="after")
    def check_receipt(self) -> Self:
        if (self.status == "pending") != (self.receipt_sha256 is None):
            raise ValueError("Only a recorded decision must reference a receipt")
        return self


Entry = Annotated[
    Evidence | AnalysisResult | AcademicArtifact | ReviewIssue | HumanDecision,
    Field(discriminator="kind"),
]


class ResearchExchange(BaseModel):
    """One project snapshot with dependencies in producer order."""

    model_config = ConfigDict(extra="forbid", strict=True)
    schema_version: Literal["research-exchange/1"]
    project: ResearchProject
    records: list[Entry] = Field(min_length=1)

    @model_validator(mode="after")
    def check_dependencies(self) -> Self:
        prior: dict[str, Record] = {self.project.id: self.project}
        for item in self.records:
            if item.id in prior:
                raise ValueError(f"Duplicate ID: {item.id}")
            if isinstance(item, AnalysisResult):
                for ref in item.evidence_ids:
                    source = prior.get(ref)
                    if not isinstance(source, Evidence) or source.level == "protocol":
                        raise ValueError(f"Expected result evidence: {ref}")
            elif isinstance(item, AcademicArtifact):
                for ref in item.input_ids:
                    if not isinstance(prior.get(ref), (Evidence, AnalysisResult, AcademicArtifact)):
                        raise ValueError(f"Expected earlier evidence, analysis or artifact: {ref}")
            elif isinstance(item, (ReviewIssue, HumanDecision)):
                target = prior.get(item.artifact_id)
                if (
                    not isinstance(target, AcademicArtifact)
                    or target.sha256 != item.artifact_sha256
                ):
                    raise ValueError(f"Missing or stale artifact: {item.artifact_id}")
            prior[item.id] = item
        return self
