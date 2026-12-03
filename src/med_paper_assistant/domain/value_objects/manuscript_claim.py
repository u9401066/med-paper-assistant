"""A proposed answer and the source passages a writer used to reach it."""

from __future__ import annotations

from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
ClaimId = Annotated[str, StringConstraints(pattern=r"^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$")]


def section_key(name: str) -> str:
    """Case-insensitive section identity, including custom profile headings."""
    key = " ".join(name.casefold().replace("_", " ").replace("-", " ").split())
    return {"conclusions": "conclusion", "materials and methods": "methods"}.get(key, key)


class SourcePassage(BaseModel):
    model_config = ConfigDict(extra="forbid")

    path: Text
    excerpt: Text
    role: Literal["user_primary_material", "claim_evidence", "method_authority"]


class ManuscriptClaim(BaseModel):
    model_config = ConfigDict(extra="forbid")

    claim_id: ClaimId
    question: Text
    answer: Text
    relation: Literal["supported", "partial", "contradicted", "unresolved"]
    limitation: Text
    sources: list[SourcePassage]
    sections: list[Text] = Field(min_length=1)
    editorial_note: str = ""

    @model_validator(mode="after")
    def validate_evidence_and_sections(self) -> Self:
        if self.relation != "unresolved" and not self.sources:
            raise ValueError("A resolved answer requires at least one original source passage.")
        keys = [section_key(section) for section in self.sections]
        if not all(keys) or len(keys) != len(set(keys)):
            raise ValueError("Provide distinct nonempty target section names.")
        return self
