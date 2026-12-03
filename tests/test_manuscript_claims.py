"""Regression cases for stale source decisions, custom sections and missing material."""

from pathlib import Path

import pytest

from med_paper_assistant.domain.value_objects.manuscript_claim import ManuscriptClaim
from med_paper_assistant.infrastructure.persistence.manuscript_readthrough import (
    ManuscriptReadthrough,
)

pytestmark = pytest.mark.edge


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


def test_old_database_retries_and_declared_amendments(tmp_path):
    import sqlite3

    from med_paper_assistant.domain.value_objects.manuscript_claim import OutcomePlan

    work = ManuscriptReadthrough(tmp_path)
    work.record(finding(), None)
    # Reopen the two-table layout shipped in v1.4. Reading it must not migrate the file.
    with sqlite3.connect(work.store.path) as old:
        old.execute("DROP TABLE outcomes")
    old_bytes = work.store.path.read_bytes()
    assert work.outcome_report() == [] and work.store.path.read_bytes() == old_bytes
    assert work.record(finding(), None)["version"] == 1
    plan = {
        "claim_id": "travel",
        "kind": "exploratory",
        "question": "How did readers choose routes?",
        "design": "Interviews.",
        "section": "The journey",
    }
    current = OutcomePlan.model_validate(plan)
    booked = work.plan_outcome(current, None)
    assert booked["version"] == 1 and work.outcome_report()[0]["status"] == "plan_revised"
    amended = OutcomePlan.model_validate({**plan, "design": "Interviews and field notes."})
    with pytest.raises(ValueError, match="amendment_reason"):
        work.plan_outcome(amended, 1)
    correction = OutcomePlan.model_validate(
        {**amended.model_dump(), "amendment_reason": "Recovered field notes."}
    )
    assert work.plan_outcome(correction, 1)["version"] == 2
    assert work.plan_outcome(correction, 1)["version"] == 2
    with pytest.raises(ValueError, match="expected_version=2"):
        work.plan_outcome(current, 1)
    with pytest.raises(ValueError, match="plan_version=2"):
        work.record(finding(plan_version=1), 1)
    with pytest.raises(ValueError, match="protocol passage"):
        OutcomePlan.model_validate({**plan, "kind": "primary"})


def test_protocol_quote_cannot_be_relabeled_as_an_observed_result(tmp_path):
    from med_paper_assistant.domain.value_objects.manuscript_claim import OutcomePlan

    result = tmp_path / "results"
    result.mkdir()
    source = result / "report.txt"
    source.write_text("Plan: count journeys.\nObserved: four journeys.", encoding="utf8")
    work = ManuscriptReadthrough(tmp_path)
    locator = {
        "path": "results/report.txt",
        "excerpt": "Plan: count journeys.",
        "role": "user_primary_material",
    }
    plan = OutcomePlan.model_validate(
        {
            "claim_id": "travel",
            "kind": "primary",
            "question": "How many journeys?",
            "design": "Count the recorded journeys.",
            "section": "The journey",
            "protocol": locator,
        }
    )
    work.plan_outcome(plan, None)
    card = {
        "plan_version": 1,
        "answer": "Four.",
        "relation": "supported",
        "sources": [{**locator, "excerpt": "count journeys"}],
    }
    work.record(finding(**card), None)
    assert work.outcome_report()[0]["status"] == "missing_result_evidence"
    # An independent Results passage in the same document remains eligible.
    card["sources"] = [{**locator, "excerpt": "Observed: four journeys."}]
    work.record(finding(**card), 1)
    assert work.outcome_report()[0]["status"] == "missing_reasoning"
