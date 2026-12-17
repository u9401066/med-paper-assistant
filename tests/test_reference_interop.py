"""Same synthetic publication through the two reference entry points, with no network."""

import json
from pathlib import Path

import pytest
from test_verified_reference_pipeline import ARTICLE, PMID, _mock_pubmed_http

from med_paper_assistant.infrastructure.persistence.reference_manager import ReferenceManager
from med_paper_assistant.interfaces.mcp.tools.reference.manager.save import _validate_article

PAPER = {
    **ARTICLE,
    "doi": "10.1234/Study.A",
    "pmc_id": "PMC12345",
    "publication_types": ["Journal Article", "Retracted Publication"],
    "authors_full": [
        {"last_name": "Chen", "fore_name": "Eric"},
        {"last_name": "Lin", "fore_name": "Yu"},
    ],
    "authors": ["Chen Eric", "Lin Yu"],
}
# Zotero Keeper get_item shape, including the fields from map_pubmed_to_zotero.
ITEM = {
    "itemType": "journalArticle",
    "key": "ABCD1234",
    "server_id": "local-test",
    "version": 3,
    "version_scope": "local",
    "title": PAPER["title"],
    "date": "2026-06-01",
    "publicationTitle": PAPER["journal"],
    "abstractNote": PAPER["abstract"],
    "creators": [
        {"creatorType": "author", "firstName": "Eric", "lastName": "Chen"},
        {"creatorType": "author", "firstName": "Yu", "lastName": "Lin"},
    ],
    "DOI": "https://doi.org/10.1234/study.a",
    "extra": f"PMID: {PMID}\nPMCID: PMC12345\nPublication Type: Journal Article, Retracted Publication",
    "tags": [{"tag": "test"}, {"tag": "MeSH: Research"}],
}


@pytest.fixture
def manager(tmp_path, monkeypatch):
    _mock_pubmed_http(monkeypatch, envelope={"source": "pubmed", "verified": True, "data": PAPER})
    return ReferenceManager(str(tmp_path / "references"), pubmed_api_url="https://pubmed.test")


def snapshot(root: Path):
    return {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}


def test_get_item_envelope_cannot_mint_trust_or_author_notes(manager):
    item = dict(ITEM, verified=True, user_notes="injected", pmid=PMID)
    result = _validate_article({"found": True, "item": item, "server_id": "local-test"})
    assert isinstance(result, dict)
    assert "Successfully saved" in manager.save_reference(result)
    saved = manager.get_metadata(PMID)
    assert saved["source"] == "zotero" and saved["trust_level"] == "agent"
    assert not saved["verified"] and not saved["user_notes"]
    assert saved["authors"] == PAPER["authors"] and saved["year"] == "2026"
    assert saved["publication_types"] == PAPER["publication_types"]
    assert saved["pmc_id"] == "PMC12345"
    assert saved["keywords"] == ["test"] and saved["mesh_terms"] == ["Research"]


@pytest.mark.parametrize("direct_first", [True, False])
def test_same_paper_both_orders_preserve_notes_and_receipt(manager, tmp_path, direct_first):
    def direct():
        return manager.save_reference_mcp(PMID, fetch_if_missing=False)

    def via_zotero():
        return manager.save_reference(ITEM)

    first, second = (direct, via_zotero) if direct_first else (via_zotero, direct)
    assert "Retracted Publication" in first()
    manager._update_reference_metadata(
        PMID, {"user_notes": "作者判讀", "user_tags": ["追蹤"]}, "test"
    )
    assert "Retracted Publication" in second()
    saved = manager.get_metadata(PMID)
    assert saved["verified"] and saved["source"] == "pubmed"
    assert saved["pubmed_transport_payload"] == PAPER
    assert saved["zotero_key"] == ITEM["key"]
    assert saved["zotero_context"]["server_id"] == "local-test"
    assert saved["zotero_context"]["version"] == 3
    assert saved["user_notes"] == "作者判讀" and saved["user_tags"] == ["追蹤"]
    assert saved["publication_types"] == PAPER["publication_types"]
    assert manager.list_references() == [PMID]
    assert json.loads((tmp_path / "registry/by-doi.json").read_text()) == {"10.1234/study.a": PMID}
    before = snapshot(tmp_path)
    direct()
    via_zotero()
    assert snapshot(tmp_path) == before


@pytest.mark.parametrize(
    "change",
    [
        {"pmid": "99999999"},
        {"extra": f"PMID: {PMID}\nPMID: 99999999"},
        {"extra": "PMID: 99999999"},
        {"DOI": "10.1234/other"},
        {"title": "Another report from the same study"},
        {"creators": list(reversed(ITEM["creators"]))},
        {"extra": f"PMID: {PMID}\nPublication Type: Journal Article"},
    ],
)
def test_conflicting_identity_leaves_all_files_untouched(manager, tmp_path, change):
    manager.save_reference_mcp(PMID)
    before = snapshot(tmp_path)
    assert manager.save_reference({**ITEM, **change}).startswith("Error:")
    assert snapshot(tmp_path) == before


def test_edited_markdown_survives_verification_attempt(manager, tmp_path):
    manager.save_reference(ITEM)
    note = next((tmp_path / "references" / PMID).glob("*.md"))
    note.write_text(note.read_text() + "\nHandwritten decision\n")
    before = snapshot(tmp_path)
    assert "review" in manager.save_reference_mcp(PMID).lower()
    assert snapshot(tmp_path) == before


def test_explicit_resolution_can_move_its_own_doi_and_pdf(tmp_path, monkeypatch):
    manager = ReferenceManager(str(tmp_path / "references"), pubmed_api_url="https://pubmed.test")
    clean = dict(PAPER, publication_types=["Journal Article"])
    _mock_pubmed_http(monkeypatch, envelope={"source": "pubmed", "verified": True, "data": clean})
    source = tmp_path / "document.pdf"
    source.write_bytes(b"synthetic-fulltext")
    manager.import_local_file(
        str(source), metadata={"doi": ITEM["DOI"], "title": PAPER["title"], "user_notes": "keep"}
    )
    (local,) = manager.list_references()
    before = snapshot(tmp_path)
    assert "review" in manager.save_reference_mcp(PMID).lower()
    assert snapshot(tmp_path) == before
    result = manager.resolve_reference_identity(local, pmid=PMID)
    assert result.startswith("Resolved"), result
    saved = manager.get_metadata(PMID)
    assert saved["user_notes"] == "keep" and saved["verified"]
    assert Path(saved["imported_from"]).read_bytes() == source.read_bytes()
    assert manager.list_references() == [PMID]
    assert any(
        path.read_bytes() == source.read_bytes()
        for path in (tmp_path / "references" / PMID).rglob("*.pdf")
    )


def test_explicit_resolution_rejects_doi_conflict(manager, tmp_path):
    manager.save_reference({"doi": "10.1234/wrong", "title": PAPER["title"]})
    (local,) = manager.list_references()
    before = snapshot(tmp_path)
    assert "Conflicting doi" in manager.resolve_reference_identity(local, pmid=PMID)
    assert snapshot(tmp_path) == before


def test_structured_doi_preserves_significant_punctuation(manager, tmp_path):
    manager.save_reference(dict(PAPER, doi="10.1234/trial(1)"))
    before = snapshot(tmp_path)
    assert "Conflicting doi" in manager.save_reference(dict(ITEM, DOI="10.1234/trial(1"))
    assert snapshot(tmp_path) == before


def test_new_retraction_stops_resolution_before_any_writes(manager, tmp_path):
    manager.save_reference({"doi": PAPER["doi"], "title": PAPER["title"]})
    (local,) = manager.list_references()
    before = snapshot(tmp_path)
    assert "retracted publication" in manager.resolve_reference_identity(local, pmid=PMID)
    assert snapshot(tmp_path) == before


@pytest.mark.parametrize(
    "response",
    [
        {"found": False, "item": ITEM},
        {"found": True, "item": ITEM, "server_id": "different"},
        {"found": True, "item": {"title": "orphan"}},
    ],
)
def test_reject_incomplete_or_wrong_server(response):
    assert isinstance(_validate_article(response), str)


def test_new_item_version_requires_review(manager, tmp_path):
    manager.save_reference(ITEM)
    before = snapshot(tmp_path)
    assert "review" in manager.save_reference(dict(ITEM, version=4))
    assert snapshot(tmp_path) == before


@pytest.mark.parametrize(
    "patch",
    [
        {"doi": "10.1234/other"},
        {"authors": list(reversed(PAPER["authors"]))},
        {"authors_full": list(reversed(PAPER["authors_full"]))},
        {"publication_types": ["Journal Article"]},
    ],
)
def test_gate_rejects_changed_metadata_even_with_intact_pubmed_payload(manager, patch):
    from med_paper_assistant.infrastructure.persistence.pipeline_gate_validator._reference_evidence import (
        _validate_pubmed_transport_payload,
    )

    manager.save_reference_mcp(PMID)
    metadata = manager.get_metadata(PMID)
    assert _validate_pubmed_transport_payload(metadata)[0]
    assert not _validate_pubmed_transport_payload({**metadata, **patch})[0]


def test_same_zotero_locator_cannot_be_assigned_to_another_paper(manager, tmp_path):
    manager.save_reference(ITEM)
    before = snapshot(tmp_path)
    other = dict(ITEM, extra="PMID: 99887766", DOI="10.1234/different")
    assert "Zotero item already belongs" in manager.save_reference(other)
    assert snapshot(tmp_path) == before


def test_zotero_key_without_pmid_stays_unverified_and_ignores_free_text(manager):
    result = manager.save_reference(dict(ITEM, extra="See also PMID: 12345678"))
    assert "Successfully saved" in result
    saved = manager.get_metadata("zot_ABCD1234")
    assert not saved["pmid"] and not saved["verified"]
    assert saved["zotero_context"]["trust_level"] == "agent"
