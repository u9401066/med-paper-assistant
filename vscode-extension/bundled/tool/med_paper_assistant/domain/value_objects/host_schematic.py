"""Declarations required when the host provides a generated schematic."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, StrictBool

from .research_exchange import Digest, Text


class HostSchematic(BaseModel):
    """Agent declarations are auditable inputs, never independent proof of permission."""

    model_config = ConfigDict(extra="forbid", strict=True, str_strip_whitespace=True)

    status: Literal["generated"]
    purpose: Literal["schematic"]
    source: Text
    sha256: Digest
    disclosure: Text
    sharing_authorized: StrictBool
    journal_allows: StrictBool
    no_sensitive_data: StrictBool

    def accepts(self, caption: str, digest: str) -> bool:
        return (
            self.sharing_authorized
            and self.journal_allows
            and self.no_sensitive_data
            and self.sha256 == digest
            and self.disclosure in caption
        )
