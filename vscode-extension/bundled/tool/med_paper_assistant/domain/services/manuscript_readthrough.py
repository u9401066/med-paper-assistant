"""Select the next writing task from the persisted evidence and manuscript."""

from __future__ import annotations

from typing import Any

_READER_TASKS = {
    "introduction": "Lead from the reader's problem to the unanswered question. End with the objective the study actually tested.",
    "methods": "Give the reader the design, comparison, population, outcome definition, time window and analysis needed to interpret each result.",
    "results": "Answer the prespecified questions in order. Report the denominator, direction, magnitude and available uncertainty. Include null and contrary results.",
    "discussion": "Answer the question, compare the strongest competing explanation, and identify what the design leaves uncertain.",
    "conclusion": "State the answer the evidence permits and its scope in language the intended reader can use.",
    "abstract": "Write from the finished body. Carry across the design, main comparison, magnitude, uncertainty and the most consequential limitation.",
}


def reader_task(section: str) -> str:
    return _READER_TASKS.get(
        section,
        "Identify the question this section answers for its reader, its evidence and what the next section needs from it.",
    )


def next_writing_task(
    cards: list[dict[str, Any]], locations: dict[str, list[str]]
) -> dict[str, str]:
    if not cards:
        return {
            "action": "frame_question",
            "instruction": "Choose the primary reader and one research question. Record the bounded answer, original evidence and a limitation with record_claim. Missing evidence can be recorded as unresolved.",
        }
    for card in cards:
        if card["source_issues"]:
            return {
                "action": "recheck_source",
                "claim_id": card["claim_id"],
                "instruction": "Reopen the changed source. Reconsider direction, denominator and uncertainty, then record the revised claim using its current version.",
            }
    for card in cards:
        for passage in card["passages"]:
            if passage["status"] != "current":
                return {
                    "action": "revise_passage",
                    "claim_id": card["claim_id"],
                    "section": passage["section"],
                    "filename": passage["filename"],
                    "slot": passage["slot"],
                    "instruction": "Read the author's current paragraph and the source. Preserve author edits, patch only what the finding changes, then link the reread passage.",
                }
    for section, files in locations.items():
        if not files:
            return {
                "action": "draft_section",
                "section": section,
                "instruction": reader_task(section),
            }
    for card in cards:
        if card["unlinked_sections"]:
            return {
                "action": "link_passage",
                "claim_id": card["claim_id"],
                "section": card["unlinked_sections"][0],
                "instruction": "Read the persisted section. Check its wording and limitation against the source, then link the passage.",
            }
    return {
        "action": "read_as_reader",
        "instruction": "Reread the whole saved manuscript in publication order. Can a new reader state the question, answer, uncertainty and contribution? Check title and abstract against the body. Record the author's remaining decisions before review and export.",
    }
