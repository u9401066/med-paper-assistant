"""Opt-in smoke with the locked Asset-Aware extractor in its own Python environment."""

import json
import os
import subprocess
from pathlib import Path

import pytest
from test_fulltext_replacement import PMID, revision
from test_reference_mcp_local_import import ROOT

from med_paper_assistant.infrastructure.persistence.reference_manager import ReferenceManager

_PROVIDER = """
import asyncio, hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import pymupdf
from src.application.segmentation_service import SegmentationService
from src.domain.services import ManifestGenerator
from src.infrastructure.pdf_extractor import PyMuPDFExtractor


def extract(folder, page):
    key = f"edition-{page}"
    pdf = folder / (key + ".pdf")
    with pymupdf.open() as doc:
        for i in range(page):
            p = doc.new_page()
            p.insert_text((72, 72), f"Study edition {page}, synthetic page {i+1}.")
        p.insert_text((72, 124), f"Results for version {page} derive from synthetic study data.")
        doc.save(pdf)
    markdown = PyMuPDFExtractor().extract_text(pdf)
    path = folder / (key + ".md")
    path.write_bytes(markdown.encode())
    manifest = ManifestGenerator().generate(
        key, pdf.name, markdown, [], page, str(path),
        source_pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),
    )
    line = next(i for i, s in enumerate(markdown.splitlines(), 1) if "Results for" in s)
    blocks = [{"block_id": "results", "block_type": "Text", "page": page,
               "text": markdown.splitlines()[line-1], "metadata":{"line_start":line,"line_end":line}}]
    repository = SimpleNamespace(load_manifest=lambda _:manifest, get_doc_dir=lambda _:folder,
                                 load_blocks=lambda _:blocks)
    seg = asyncio.run(SegmentationService(repository).export_document_segmentation(key))
    result = {"asset_aware_doc_id": key, "fulltext_sections":["Results"],
              "extracted_markdown": markdown, "asset_aware_blocks":blocks,
              "asset_aware_manifest":manifest.model_dump(mode="json"),
              "asset_aware_segmentation":seg.model_dump(mode="json")}
    (folder / (key + ".json")).write_text(json.dumps(result), encoding="utf-8")


if __name__ == "__main__":
    for page in (1, 2):
        extract(Path(sys.argv[1]), page)
"""


@pytest.mark.integration
def test_pinned_asset_aware_pdf_revision(tmp_path: Path):
    python = os.environ.get("ASSET_AWARE_PYTHON")
    if not python:
        pytest.skip("Set ASSET_AWARE_PYTHON to the locked provider interpreter")
    pin = json.loads((ROOT / "mcp-integration-lock.json").read_text())
    config = pin["integrations"]["asset-aware"]
    provider = ROOT / config["path"]
    assert (
        subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=provider, text=True).strip()
        == config["commit"]
    )
    driver = tmp_path / "extract.py"
    driver.write_text(_PROVIDER, encoding="utf-8")
    subprocess.run(
        [python, str(driver), str(tmp_path)],
        cwd=provider,
        check=True,
        timeout=90,
        env={**os.environ, "PYTHONPATH": str(provider)},
    )
    manager = ReferenceManager(str(tmp_path / "references"))
    root = tmp_path / "references" / PMID
    one, two = [json.loads((tmp_path / f"edition-{n}.json").read_text()) for n in (1, 2)]
    assert one["asset_aware_segmentation"]["segments"][0]["page_number"] == 1
    result = manager.import_local_file(
        str(tmp_path / "edition-1.pdf"),
        dict(one, pmid=PMID, title="Synthetic paper", authors=["Chen Eric"], year="2025"),
    )
    assert "Successfully" in result, result
    first = revision(root)
    request = dict(two, replace_reference_id=PMID, expected_source_revision_sha256=first)
    updated = str(tmp_path / "edition-2.pdf")
    for field in ("asset_aware_manifest", "asset_aware_segmentation"):
        stale = {**request, field: {**one[field], "doc_id": "edition-2"}}
        assert "mismatch" in manager.import_local_file(updated, stale)
    stale = {**request, "asset_aware_blocks": one["asset_aware_blocks"]}
    assert "locator hash mismatch" in manager.import_local_file(updated, stale)
    assert revision(root) == first
    result = manager.import_local_file(updated, request)
    assert "Replaced" in result, result
    assert revision(root) != first
    seg = json.loads((root / "artifacts/asset-aware/segmentation.json").read_text())
    assert seg["segments"][0]["page_number"] == 2
