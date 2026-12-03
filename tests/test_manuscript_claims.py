"""Regression cases for stale source decisions, custom sections and missing material."""

from pathlib import Path

import pytest

from med_paper_assistant.domain.value_objects.manuscript_claim import ManuscriptClaim
from med_paper_assistant.infrastructure.persistence.manuscript_readthrough import (
    ManuscriptReadthrough,
)


def finding(**changes):
    data = dict(
        claim_id="travel",
        question="How did readers choose a route?",
        answer="Unresolved",
        relation="unresolved",
        limitation="The interviews are incomplete.",
        sources=[],
        sections=["The journey"],
    )
    return ManuscriptClaim.model_validate({**data, **changes})


def test_missing_material_and_split_draft(tmp_path):
    work = ManuscriptReadthrough(tmp_path)
    work.record(finding(), None)
    drafts = tmp_path / "drafts"
    drafts.mkdir()
    (drafts / "the_journey.md").write_text("The interviews are incomplete.", encoding="utf-8")
    work.link("travel", 1, "the_journey.md", "The Journey", "main", "interviews")
    card = ManuscriptReadthrough(tmp_path).inspect()[0]
    assert card["relation"] == "unresolved" and card["sources"] == []
    assert card["passages"][0]["status"] == "current"
    with pytest.raises(ValueError, match="source passage"):
        finding(relation="supported")
    second = finding(answer="The material is unavailable.")
    assert work.record(second, 1)["version"] == 2
    with pytest.raises(ValueError, match="expected_version=2"):
        work.record(finding(answer="A competing revision."), 1)
    with pytest.raises(ValueError, match="current claim"):
        work.link("travel", 1, "the_journey.md", "The Journey", "main", "interviews")


def test_source_locator_and_paragraph_scope(tmp_path):
    results = tmp_path / "results"
    results.mkdir()
    file = results / "routes.txt"
    file.write_text("A longer route.\nA longer route.", encoding="utf-8")
    work = ManuscriptReadthrough(tmp_path)
    with pytest.raises(ValueError, match="more than once"):
        work.documents.locate("results/routes.txt", "longer")
    with pytest.raises(ValueError, match="absent"):
        work.documents.locate("results/routes.txt", "shorter")
    for path in ("../outside.txt", "results/../concept.md", "C:/outside.txt", "drafts/claim.md"):
        with pytest.raises(ValueError):
            work.documents.locate(path, "route")
    snapshot = work.store.snapshot()
    assert snapshot == ([], []) and not work.store.path.exists()


def test_narrowing_claim_scope_keeps_previous_wording_visible_until_removed(tmp_path):
    work = ManuscriptReadthrough(tmp_path)
    drafts = tmp_path / "drafts"
    drafts.mkdir()
    chapter = drafts / "chapter.md"
    chapter.write_text("## The journey\n\nThe interviews are incomplete.", encoding="utf-8")
    work.record(finding(), None)
    work.link("travel", 1, "chapter.md", "The journey", "main", "interviews")
    work.record(finding(sections=["Discussion"]), 1)
    assert work.inspect()[0]["passages"][0]["status"] == "claim_revised"
    args = ("travel", 2, "chapter.md", "The journey", "main", "", "Moved to Discussion.")
    with pytest.raises(ValueError, match="unchanged"):
        work.link(*args)
    chapter.write_text("## The journey\n\nReaders chose two routes.", encoding="utf-8")
    assert work.link(*args) == work.link(*args)
    assert work.inspect()[0]["passages"] == []
    assert work.inspect()[0]["unlinked_sections"] == ["discussion"]


def test_source_revision_and_named_passage_slots(tmp_path: Path):
    (tmp_path / "data").mkdir()
    (tmp_path / "drafts").mkdir()
    source = tmp_path / "data" / "survey.txt"
    source.write_text("Early survey: 40 walkers.", encoding="utf-8")
    (tmp_path / "drafts" / "chapter.md").write_text(
        "## The journey\n\nThe survey counted 40 walkers.\n\nLater interviews add context.",
        encoding="utf-8",
    )
    work = ManuscriptReadthrough(tmp_path)
    card = finding(
        answer="40 walkers",
        relation="partial",
        sources=[
            {"path": "data/survey.txt", "excerpt": "40 walkers", "role": "user_primary_material"}
        ],
    )
    work.record(card, None)
    for slot, quote in [("measure", "40 walkers"), ("context", "Later interviews")]:
        work.link("travel", 1, "chapter.md", "The journey", slot, quote)
    assert len(work.inspect()[0]["passages"]) == 2
    source.write_text("Correction pending. Early survey: 40 walkers.", encoding="utf-8")
    revised = ManuscriptReadthrough(tmp_path)
    issues = revised.inspect()[0]["source_issues"]
    assert [issue["status"] for issue in issues] == ["source_revision_changed"]
    with pytest.raises(ValueError, match="source has changed"):
        revised.link("travel", 1, "chapter.md", "The journey", "measure", "40 walkers")
