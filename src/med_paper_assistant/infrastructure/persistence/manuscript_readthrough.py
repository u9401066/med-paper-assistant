"""Read claim versions, literal evidence spans and their current manuscript uses."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from med_paper_assistant.domain.services.outcome_reporting import ACCOUNTED, reporting_status
from med_paper_assistant.domain.value_objects.manuscript_claim import (
    ManuscriptClaim,
    OutcomePlan,
    section_key,
)

from .manuscript_claim_store import ManuscriptClaimStore
from .manuscript_documents import ManuscriptDocuments


class ManuscriptReadthrough:
    def __init__(self, project_dir: Path) -> None:
        self.store = ManuscriptClaimStore(project_dir)
        self.documents = ManuscriptDocuments(project_dir)

    def record(self, claim: ManuscriptClaim, expected_version: int | None) -> dict[str, Any]:
        self.documents.refresh()
        card = claim.model_dump(exclude_none=True)
        card["sections"] = [section_key(name) for name in claim.sections]
        for source in card["sources"]:
            source.update(self.documents.locate(source["path"], source["excerpt"]))
        version = self.store.record(card, expected_version)
        return {"claim_id": claim.claim_id, "version": version, "sources": card["sources"]}

    def plan_outcome(self, plan: OutcomePlan, expected_version: int | None) -> dict[str, Any]:
        self.documents.refresh()
        data = plan.model_dump(exclude_none=True)
        data["section"] = section_key(plan.section)
        if plan.protocol:
            data["protocol"].update(
                self.documents.locate(plan.protocol.path, plan.protocol.excerpt)
            )
        version = self.store.register(data, expected_version)
        return {**data, "version": version}

    def outcome_report(self, cards: list[dict[str, Any]] | None = None) -> list[dict[str, Any]]:
        plans = self.store.outcomes()
        if not plans:
            return []
        self.documents.refresh()
        by_id = {c["claim_id"]: c for c in (self.inspect() if cards is None else cards)}
        for plan in plans:
            protocol = [plan["protocol"]] if plan.get("protocol") else []
            plan["source_issues"] = self._source_issues({"sources": protocol})
            plan["status"] = reporting_status(plan, by_id.get(plan["claim_id"]))
        priority = {"primary": 0, "secondary": 1, "exploratory": 2}
        return sorted(plans, key=lambda plan: (priority[plan["kind"]], plan["claim_id"]))

    @staticmethod
    def outstanding(outcomes: list[dict[str, Any]]) -> list[str]:
        return [
            f"{p['claim_id']} ({p['status']}, {p['section']})"
            for p in outcomes
            if p["status"] not in ACCOUNTED
        ]

    def _source_issues(self, card: dict[str, Any]) -> list[dict[str, str]]:
        issues = []
        for source in card["sources"]:
            try:
                now = self.documents.locate(source["path"], source["excerpt"])
            except (OSError, ValueError) as exc:
                issues.append(
                    {"path": source["path"], "status": "excerpt_unavailable", "detail": str(exc)}
                )
                continue
            if now["source_revision_id"] != source["source_revision_id"]:
                issues.append(
                    {
                        "path": source["path"],
                        "status": "source_revision_changed",
                        "detail": "The exact excerpt remains. Inspect its new context before recording this revision.",
                    }
                )
        return issues

    def link(
        self,
        claim_id: str,
        version: int,
        filename: str,
        section: str,
        slot: str,
        quote: str,
        retire_reason: str = "",
    ) -> dict[str, Any]:
        self.documents.refresh()
        cards, links = self.store.snapshot()
        card = next((item for item in cards if item["claim_id"] == claim_id), None)
        key = section_key(section)
        if card is None or card["version"] != version:
            raise ValueError("Read the current claim and supply its claim_id and version.")
        prior = next(
            (
                row
                for row in links
                if (row["id"], row["filename"], row["section"], row["slot"])
                == (claim_id, filename, key, slot)
            ),
            None,
        )
        if retire_reason:
            return self._retire(prior, version, retire_reason)
        if key not in card["sections"] and not (prior and prior["paragraph_sha256"]):
            raise ValueError("Choose one of the claim's target sections.")
        if self._source_issues(card):
            raise ValueError(
                "The recorded source has changed. Review the source before linking prose."
            )
        fingerprint = self.documents.paragraph_hash(filename, key, quote)
        self.store.link(claim_id, version, filename, key, slot, quote, fingerprint)
        return {
            "claim_id": claim_id,
            "version": version,
            "filename": filename,
            "section": key,
            "slot": slot,
            "paragraph_sha256": fingerprint,
        }

    def _retire(self, prior: dict[str, Any] | None, version: int, reason: str) -> dict[str, Any]:
        if not prior:
            raise ValueError("Choose an existing passage slot to retire.")
        if prior["paragraph_sha256"] and self._passage_status(prior, prior["version"]) == "current":
            raise ValueError(
                "The linked paragraph is unchanged. Revise or remove the claim from the draft first."
            )
        if not prior["paragraph_sha256"] and (
            prior["version"] != version or prior["quote"] != reason
        ):
            raise ValueError("This passage slot is already retired.")
        self.store.link(
            prior["id"],
            version,
            prior["filename"],
            prior["section"],
            prior["slot"],
            reason,
            "",
            prior["seq"],
        )
        return {
            "claim_id": prior["id"],
            "version": version,
            "slot": prior["slot"],
            "retired_reason": reason,
        }

    def _passage_status(self, link: dict[str, Any], version: int) -> str:
        try:
            current = self.documents.paragraph_hash(
                link["filename"], link["section"], link["quote"]
            )
        except (ValueError, OSError):
            return "passage_missing_or_ambiguous"
        if current != link["paragraph_sha256"]:
            return "paragraph_changed"
        if link["version"] != version:
            return "claim_revised"
        return "current"

    def inspect(self, filename: str = "", claim_id: str = "") -> list[dict[str, Any]]:
        self.documents.refresh()
        cards, links = self.store.snapshot()
        output = []
        for card in cards:
            if claim_id and card["claim_id"] != claim_id:
                continue
            passages = [
                {**link, "status": self._passage_status(link, card["version"])}
                for link in links
                if link["id"] == card["claim_id"]
                and link["paragraph_sha256"]
                and (not filename or link["filename"] == filename)
            ]
            linked = {link["section"] for link in passages}
            output.append(
                {
                    **card,
                    "source_issues": self._source_issues(card),
                    "passages": passages,
                    "unlinked_sections": [key for key in card["sections"] if key not in linked],
                }
            )
        if claim_id and not output:
            raise ValueError(f"Unknown claim_id: {claim_id}")
        return output
