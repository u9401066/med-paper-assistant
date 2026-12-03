"""Whole-manuscript writing actions using one host model and local artifacts."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, ConfigDict, Field

from med_paper_assistant.domain.paper_types import PAPER_TYPES, WRITING_ORDER
from med_paper_assistant.domain.services.manuscript_readthrough import (
    next_writing_task,
    reader_task,
)
from med_paper_assistant.domain.services.outcome_reporting import ACCOUNTED, OUTCOME_REPAIR
from med_paper_assistant.domain.value_objects.manuscript_claim import (
    ClaimId,
    ManuscriptClaim,
    OutcomePlan,
    Text,
    section_key,
)
from med_paper_assistant.infrastructure.persistence.manuscript_readthrough import (
    ManuscriptReadthrough,
)
from med_paper_assistant.infrastructure.persistence.narrative_thread_store import (
    extract_concept_anchors,
)

from .._shared import resolve_project_context
from .facade_specs import DraftArgs


class _Record(ManuscriptClaim):
    expected_version: int | None = Field(default=None, ge=0)


class _Plan(OutcomePlan):
    expected_version: int | None = Field(default=None, ge=0)


class _Link(BaseModel):
    model_config = ConfigDict(extra="forbid")
    claim_id: ClaimId
    version: int = Field(ge=1)
    slot: Text = "main"
    retire_reason: Text | None = None


def _planned_sections(root: Path, paper_type: str) -> list[str]:
    order = WRITING_ORDER.get(paper_type, {})
    names = sorted(order, key=lambda key: order[key]["order"])
    path = root / "manuscript-plan.yaml"
    if path.is_file():
        plan = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        if not isinstance(plan, dict):
            raise ValueError("manuscript-plan.yaml must contain a mapping.")
        sections = plan.get("sections", {})
        if isinstance(sections, dict):
            names.extend(str(key) for key in sections)
    return list(dict.fromkeys(section_key(name) for name in names))


def _overview(card: dict[str, Any]) -> dict[str, Any]:
    return {
        "claim_id": card["claim_id"],
        "version": card["version"],
        "relation": card["relation"],
        "question": card["question"],
        "answer": card["answer"],
        "limitation": card["limitation"],
        "editorial_note": card["editorial_note"],
        "reasoning": card.get("reasoning"),
        "plan_version": card.get("plan_version"),
        "sections": card["sections"],
        "source_issues": card["source_issues"],
        "unlinked_sections": card["unlinked_sections"],
        "passages": [
            {k: link[k] for k in ("section", "filename", "slot", "status")}
            for link in card["passages"]
        ],
    }


def _next_call(task: dict[str, str], slug: str, filename: str) -> dict[str, Any]:
    action = task["action"]
    if action == "draft_section":
        args = {"action": "brief", "section": task["section"]}
    elif action == "revise_passage":
        args = {"action": "read", "filename": task["filename"]}
    elif action in {"link_passage", "recheck_source"}:
        args = {"action": "manuscript", "topic": task["claim_id"]}
    elif action == "reconcile_outcome":
        args = {"action": "manuscript", "topic": task["claim_id"]}
    elif action == "read_as_reader":
        return {
            "tool": "run_quality_checks",
            "arguments": {"action": "coherence", "project": slug, "draft_filename": filename},
        }
    else:
        args = {"action": "thread"}
    return {"tool": "draft_action", "arguments": {**args, "project": slug}}


def _reader_outline(
    review: ManuscriptReadthrough, paper_type: str, locations: dict[str, list[str]]
) -> list[dict[str, str]]:
    profile = PAPER_TYPES.get(paper_type)
    headings = [section_key(s) for s in profile.sections] if profile else []
    order = dict.fromkeys(["abstract", *headings, *locations])
    outline = []
    for section in order:
        for name in locations.get(section, []):
            body = review.documents.sections(name)[section]
            outline.append(
                {
                    "section": section,
                    "filename": name,
                    "opening": body[:160],
                    "ending": body[-160:] if len(body) > 160 else "",
                }
            )
    return outline


def _manuscript(
    root: Path, project: dict[str, Any], args: DraftArgs, review: ManuscriptReadthrough
) -> dict[str, Any]:
    paper_type = str(project.get("paper_type") or "other")
    cards = review.inspect(args.filename)
    selected = [card for card in cards if card["claim_id"] == args.topic]
    outcomes = review.outcome_report(cards)
    planned = [row for row in outcomes if row["claim_id"] == args.topic]
    if args.topic and not (selected or planned):
        raise ValueError(f"Unknown claim_id: {args.topic}")
    names = _planned_sections(root, paper_type)
    names.extend(name for card in cards for name in card["sections"] if name not in names)
    locations = review.documents.locations(names, args.filename)
    anchors = extract_concept_anchors(root)
    task = next_writing_task(cards, locations)
    for row in planned if args.topic else outcomes:
        if row["status"] not in ACCOUNTED:
            task = {
                "action": "reconcile_outcome",
                "claim_id": row["claim_id"],
                "section": row["section"],
                "instruction": OUTCOME_REPAIR[row["status"]],
            }
            break
    result = {
        "schema": "mdpaper.manuscript.v1",
        "project": project["slug"],
        "paper_type": paper_type,
        "research_question": anchors["research_question"],
        "section_files": locations,
        "reader_outline": _reader_outline(review, paper_type, locations),
        "claims": selected if args.topic else [_overview(card) for card in cards],
        "outcomes": planned if args.topic else outcomes,
        "next_task": task,
        "suggested_call": _next_call(task, project["slug"], args.filename),
        "verification_scope": "Coverage of explicitly registered questions, current source bytes, claim versions and saved paragraphs. Authors assess protocol timing, semantic support and interpretation.",
    }
    if args.section:
        section = section_key(args.section)
        files = review.documents.locations([section], args.filename)[section]
        result["reverse_outline"] = review.documents.reverse_outline(section, files)
        result["editing_guidance"] = (
            "Read these paragraphs in order. State the job each performs for the reader. "
            "Test whether its last thought prepares the next opening. Mark duplicated or missing "
            "reasoning. Patch one passage at a time, retaining the author's voice and uncertainty."
        )
    return result


def manuscript_action(action: str, args: DraftArgs) -> str:
    project, error = resolve_project_context(args.project, required_mode="manuscript")
    if error or project is None:
        return error or "❌ Select a manuscript project first."
    root = Path(project["project_path"])
    try:
        review = ManuscriptReadthrough(root)
        if action == "plan_outcome":
            plan = _Plan.model_validate_json(args.content)
            result = review.plan_outcome(
                OutcomePlan.model_validate(plan.model_dump(exclude={"expected_version"})),
                plan.expected_version,
            )
        elif action == "record_claim":
            record = _Record.model_validate_json(args.content)
            claim = ManuscriptClaim.model_validate(record.model_dump(exclude={"expected_version"}))
            result = review.record(claim, record.expected_version)
        elif action == "link_claim":
            link = _Link.model_validate_json(args.content)
            result = review.link(
                link.claim_id,
                link.version,
                args.filename,
                args.section,
                link.slot,
                args.target_text,
                link.retire_reason or "",
            )
        else:
            result = _manuscript(root, project, args, review)
    except (ValueError, OSError, sqlite3.Error, yaml.YAMLError) as exc:
        return f"❌ {action}: {exc}"
    return json.dumps(result, ensure_ascii=False)


def section_claims(root: Path, section: str) -> dict[str, Any]:
    """Bring recorded answers and author constraints into the existing section brief."""
    review = ManuscriptReadthrough(root)
    cards = review.inspect()
    outcomes = review.outcome_report(cards)
    key = section_key(section)
    return {
        "outcomes": [
            p for p in outcomes if key in {p["section"], "methods", "discussion", "abstract"}
        ],
        "reader_task": reader_task(section_key(section)),
        "claims": [
            {
                **_overview(card),
                "sources": [
                    {"path": s["path"], "line": s["line_start"], "excerpt": s["excerpt"]}
                    for s in card["sources"]
                ],
            }
            for card in cards
            if section_key(section) in card["sections"]
            or any(link["section"] == section_key(section) for link in card["passages"])
        ],
    }
