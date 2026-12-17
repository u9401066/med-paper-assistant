"""A3c: replace extracted fulltext without carrying old locators or approval forward."""

import json
from pathlib import Path

import pytest
from test_reference_mcp_local_import import _tool_text, open_mcp_session

from med_paper_assistant.infrastructure.persistence.pipeline_gate_validator import (
    PipelineGateValidator,
    derive_reference_source_revision,
)
from med_paper_assistant.infrastructure.persistence.reference_manager import ReferenceManager

PMID = "12345678"
INITIAL = {
    "pmid": PMID,
    "title": "Synthetic study",
    "authors": ["Chen Eric"],
    "year": "2025",
    "user_notes": "Keep the author note",
    "asset_aware_doc_id": "doc-A",
    "fulltext_sections": ["Results"],
    "extracted_markdown": "# Results\n\nOriginal results on page 3.",
    "asset_aware_manifest": {
        "doc_id": "doc-A",
        "figures": [{"page": 3, "caption": "Original figure"}],
    },
    "asset_aware_segmentation": {"doc_id": "doc-A", "segments": [{"page": 3, "segment_id": "old"}]},
    "asset_aware_blocks": [{"page": 3, "block_id": "old", "text": "Original results"}],
}
NEXT = {
    "replace_reference_id": PMID,
    "asset_aware_doc_id": "doc-B",
    "fulltext_sections": ["Results"],
    "extracted_markdown": "# Results\n\nCorrected results on page 7.",
}
ANALYSIS = {
    "pmid": PMID,
    "summary": "The synthetic study demonstrates the reported outcome.",
    "methodology": "A synthetic cohort was evaluated in a controlled comparison.",
    "key_findings": "The outcome difference was reported with confidence bounds.",
    "limitations": "Independent confirmation in an external cohort remains necessary.",
    "usage_sections": "Discussion",
    "relevance_score": 4,
}


def revision(root):
    meta = json.loads((root / "metadata.json").read_text())
    ok, reason, version, kind = derive_reference_source_revision(root, meta)
    assert ok, reason
    assert kind == "asset-aware"
    return version


@pytest.fixture
def imported(tmp_path):
    manager = ReferenceManager(str(tmp_path / "references"))
    source = tmp_path / "study.pdf"
    source.write_bytes(b"Synthetic study edition one " * 3)
    assert "Successfully" in manager.import_local_file(str(source), INITIAL)
    root = tmp_path / "references" / PMID
    return root, manager, str(source), {**NEXT, "expected_source_revision_sha256": revision(root)}


@pytest.mark.parametrize(
    "name", ["blocks.json", "receipt.json", "sections.md", "segmentation.json"]
)
def test_local_pdf_does_not_mask_corrupt_extraction(imported, name):
    root, manager, _, _ = imported
    artifact = root / "artifacts/asset-aware" / name
    artifact.unlink()
    assert not derive_reference_source_revision(root, manager.get_metadata(PMID))[0]
    manager.update_reference_analysis_status(PMID, "untrusted")
    assert not artifact.exists()


def test_same_pdf_new_extraction_rejects_old_locators(imported):
    root, manager, source, request = imported
    drafts = root.parent.parent / "drafts"
    drafts.mkdir(exist_ok=True)
    key = manager.get_metadata(PMID)["citation_key"]
    (drafts / "results.md").write_text(f"# Results\nOutcome [[{key}]]\nAlso [@{key}]")
    response = manager.import_local_file(source, request)
    assert "Replaced" in response and "results.md:2, results.md:3" in response
    assert revision(root) != request["expected_source_revision_sha256"]
    assert "Stale" in manager.import_local_file(source, request)
    (root / "artifacts/asset-aware/blocks.json").write_text(
        json.dumps(INITIAL["asset_aware_blocks"])
    )
    assert not derive_reference_source_revision(root, manager.get_metadata(PMID))[0]
    assert not manager._load_reference_asset_contexts()


@pytest.mark.parametrize(
    "change",
    [
        {"pmid": "12345679"},
        {"asset_aware_segmentation": {"doc_id": "doc-A"}},
        {"extracted_markdown": "tiny"},
        {"expected_source_revision_sha256": "stale"},
    ],
)
def test_invalid_replacement_preserves_old_record(imported, change):
    root, manager, source, request = imported
    before = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
    assert "Error:" in manager.import_local_file(source, {**request, **change})
    assert before == {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}


def test_edited_note_blocks_replacement(imported):
    root, manager, source, request = imported
    note = root / (manager.get_metadata(PMID)["citation_key"] + ".md")
    note.write_text("Manual amendments")
    assert "Manual review" in manager.import_local_file(source, request)
    assert note.read_text() == "Manual amendments"


@pytest.mark.asyncio
async def test_replace_and_reanalyse_through_stdio(tmp_workspace: Path):
    source = tmp_workspace / "paper.pdf"
    root = tmp_workspace / "projects/temp-exploration/references" / PMID
    source.write_bytes(b"Synthetic PDF edition one " * 5)
    async with open_mcp_session(tmp_workspace, surface="compact") as session:

        async def ingest(metadata):
            return _tool_text(
                await session.call_tool(
                    "reference_action",
                    {
                        "action": "import_local",
                        "paths": str(source),
                        "metadata_json": json.dumps(metadata),
                    },
                )
            )

        async def save(**fields):
            return _tool_text(
                await session.call_tool(
                    "reference_action", {"action": "analysis_save", **ANALYSIS, **fields}
                )
            )

        assert "Successfully" in await ingest(INITIAL)
        first = revision(root)
        assert "Analysis saved" in await save()
        old = (root / "analysis.json").read_bytes()
        source.write_bytes(b"Synthetic PDF edition two " * 5)
        assert "already exists" in await ingest(INITIAL)
        assert "Replaced" in await ingest({**NEXT, "expected_source_revision_sha256": first})
        current = revision(root)
        assert current != first
        (archive,) = (root / ".revisions").iterdir()
        assert (archive / "analysis.json").read_bytes() == old
        assert (archive / "artifacts/asset-aware/segmentation.json").exists()
        assert not (root / "analysis.json").exists()
        assert {p.name for p in (root / "artifacts/asset-aware").iterdir()} == {
            "receipt.json",
            "sections.md",
        }
        meta = json.loads((root / "metadata.json").read_text())
        assert not meta["analysis_completed"] and meta["user_notes"] == INITIAL["user_notes"]
        assert "Source changed" in await save(expected_source_revision_sha256=first)
        assert "Source changed" in await save()
        text = _tool_text(
            await session.call_tool("reference_action", {"action": "analysis_get", "pmid": PMID})
        )
        assert current in text and "page 7" in text and "page 3" not in text
        assert "Analysis saved" in await save(
            expected_source_revision_sha256=current,
            summary="The revised cohort results on page 7 now include confidence bounds.",
        )
        validate = PipelineGateValidator._validate_reference_analysis
        meta = json.loads((root / "metadata.json").read_text())
        args = dict(source_revision_sha256=current, source_kind="asset-aware")
        assert validate(root, meta, **args)[0]
        (root / "analysis.json").write_bytes(old)
        assert not validate(root, meta, **args)[0]
        pack = _tool_text(await session.call_tool("reference_action", {"action": "evidence_pack"}))
        assert json.loads(pack)["unanalyzed_pmids"] == [PMID]


def test_persistence_failure_restores_evidence(imported, monkeypatch):
    root, manager, source, request = imported
    before = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
    original = manager._persist_reference_payload

    def fail_after_write(*args, **kwargs):
        original(*args, **kwargs)
        raise OSError("synthetic failure")

    monkeypatch.setattr(manager, "_persist_reference_payload", fail_after_write)
    assert "synthetic failure" in manager.import_local_file(source, request)
    assert before == {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
    assert revision(root) == request["expected_source_revision_sha256"]
