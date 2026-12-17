"""Check producer-declared revision bindings without importing an extraction runtime."""

import hashlib
import json
from typing import Any


def _locator_hash(blocks: list[dict[str, Any]]) -> str:
    """Asset-Aware v1.4.1 blocks_locator_sha256 wire projection, covered by provider smoke."""
    fields = ("block_id", "block_type", "page", "bbox", "section_hierarchy")
    rows = []
    for block in blocks:
        metadata = block.get("metadata")
        meta = metadata if isinstance(metadata, dict) else {}
        rows.append(
            {
                **{key: block.get(key) for key in fields},
                "line_start": meta.get("line_start"),
                "line_end": meta.get("line_end"),
            }
        )
    canonical = json.dumps(rows, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


def validate_extraction_identity(incoming: dict[str, Any], digest: str) -> None:
    """Older payloads can lack optional digests. Never ignore a supplied conflicting one."""
    doc_id = incoming.get("asset_aware_doc_id")
    manifest = incoming.get("asset_aware_manifest") or {}
    segmentation = incoming.get("asset_aware_segmentation") or {}
    for record in (manifest, segmentation):
        if not isinstance(record, dict) or record.get("doc_id", doc_id) != doc_id:
            raise ValueError("Asset-Aware document ID mismatch")
    if manifest.get("source_pdf_sha256") and manifest["source_pdf_sha256"] != digest:
        raise ValueError("Asset-Aware PDF hash mismatch")
    markdown = incoming.get("extracted_markdown") or ""
    if not isinstance(markdown, str):
        raise ValueError("Expected Markdown text")
    revision = hashlib.sha256(markdown.encode()).hexdigest()
    blocks = incoming.get("asset_aware_blocks") or []
    segments = segmentation.get("segments") or []
    if not isinstance(blocks, list) or not isinstance(segments, list):
        raise ValueError("Expected Asset-Aware blocks and segments as lists")
    if not all(isinstance(item, dict) for item in blocks + segments):
        raise ValueError("Invalid Asset-Aware block or segment")
    locator = _locator_hash(blocks) if blocks else ""
    for record in [segmentation, *segments]:
        if record.get("source_revision_id") and record["source_revision_id"] != revision:
            raise ValueError("Asset-Aware Markdown revision mismatch")
        if record.get("locator_source_sha256") and record["locator_source_sha256"] != locator:
            raise ValueError("Asset-Aware locator hash mismatch")
