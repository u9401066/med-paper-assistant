"""Replace an explicitly selected extraction while retaining its previous evidence."""

from __future__ import annotations

import shutil
from pathlib import Path
from tempfile import TemporaryDirectory, mkdtemp
from typing import TYPE_CHECKING, Any

from med_paper_assistant.domain.services.citation_converter import extract_citation_keys
from med_paper_assistant.domain.services.reference_identity import conflicts

if TYPE_CHECKING:
    from ._manager import ReferenceManager

_EXTRACTION = (
    "asset_aware_doc_id",
    "fulltext_sections",
    "extracted_markdown",
    "asset_aware_manifest",
    "asset_aware_blocks",
    "asset_aware_segmentation",
)


def _revision(path: Path, metadata: dict[str, Any]) -> str:
    from ..pipeline_gate_validator import derive_reference_source_revision

    valid, reason, revision, _ = derive_reference_source_revision(path, metadata)
    if not valid:
        raise ValueError(reason)
    return revision


def _validate_extraction(incoming: dict[str, Any]) -> str:
    doc_id = incoming.get("asset_aware_doc_id")
    sections = incoming.get("fulltext_sections")
    if (
        not isinstance(doc_id, str)
        or not doc_id.strip()
        or not isinstance(sections, list)
        or not sections
        or not all(isinstance(v, str) and v.strip() for v in sections)
    ):
        raise ValueError("New Asset-Aware document ID and sections are required")
    if (
        not isinstance(incoming.get("extracted_markdown"), str)
        or not incoming["extracted_markdown"].strip()
    ):
        raise ValueError("New extracted_markdown is required for review")
    return doc_id


def _replacement_payload(
    old: dict[str, Any], incoming: dict[str, Any], digest: str, revision: str
) -> dict[str, Any]:
    mismatch = conflicts(old, incoming)
    if mismatch:
        raise ValueError(f"Conflicting reference identity: {', '.join(mismatch)}")
    doc_id = _validate_extraction(incoming)
    payload = {
        k: v
        for k, v in old.items()
        if not k.startswith("analysis_")
        and k not in _EXTRACTION
        and k not in ("fulltext_receipt_sha256", "fulltext_artifact_sha256")
    }
    payload.update({k: incoming[k] for k in _EXTRACTION if k in incoming})
    payload.update(
        content_hash=digest,
        fulltext_ingested=True,
        fulltext_unavailable_reason="",
        previous_source_revision_sha256=revision,
        analysis_completed=False,
        analysis_summary="",
        usage_sections=[],
        provenance=[
            *old.get("provenance", []),
            {
                "event": "replace_fulltext",
                "previous_source_revision_sha256": revision,
                "content_hash": digest,
                "asset_aware_doc_id": doc_id,
            },
        ],
    )
    return payload


def _install(manager: ReferenceManager, root: Path, stage: Path, payload: dict[str, Any]) -> None:
    history = root / ".revisions"
    if history.is_symlink() or (root / "artifacts").is_symlink():
        raise ValueError("Unsafe reference archive path")
    history.mkdir(exist_ok=True)
    archive = Path(mkdtemp(prefix=payload["previous_source_revision_sha256"] + "-", dir=history))
    note = manager._citation_note_filename(payload["citation_key"])
    names = [
        "source",
        "artifacts/asset-aware",
        "analysis.json",
        "metadata.json",
        "provenance.json",
        note,
        "sections",
        *(p.name for p in root.glob("fulltext.*")),
    ]
    moved = []
    installed = []
    try:
        for name in names:
            if (root / name).exists():
                (archive / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).rename(archive / name)
                moved.append(name)
        for name in ("source", "artifacts/asset-aware"):
            (root / name).parent.mkdir(exist_ok=True)
            (stage / name).rename(root / name)
            installed.append(name)
        manager._persist_reference_payload(payload, log_event="replace_fulltext")
    except Exception:
        for name in installed:
            shutil.rmtree(root / name)
        for name in reversed(moved):
            (archive / name).replace(root / name)
        manager._upsert_identity_registry(manager.get_metadata(root.name))
        manager._rebuild_index()
        raise


def _affected_lines(drafts: Path, old: dict[str, Any]) -> str:
    """Point reviewers to cited lines without copying study text into the audit log."""
    keys = {old["citation_key"], old["unique_id"], *old.get("legacy_aliases", [])}
    locations = []
    if drafts.is_dir() and not drafts.is_symlink():
        for draft in sorted(drafts.rglob("*.md")):
            if (
                not draft.is_file()
                or draft.is_symlink()
                or not draft.resolve().is_relative_to(drafts.resolve())
            ):
                continue
            try:
                with draft.open(encoding="utf-8") as handle:
                    for number, line in enumerate(handle, 1):
                        if keys.intersection(extract_citation_keys(line)):
                            locations.append(f"{draft.relative_to(drafts)}:{number}")
            except (OSError, UnicodeError):
                locations.append(f"{draft.relative_to(drafts)} (unreadable)")
    return ", ".join(locations) or "no direct Markdown matches, verify manually"


def replace_extraction(
    manager: ReferenceManager, source: Path, digest: str, incoming: dict[str, Any]
) -> str:
    """Require a read-before-write revision and validate in a clean directory."""
    try:
        identifier = str(incoming["replace_reference_id"])
        root = manager._reference_dir(identifier)
        old = manager.get_metadata(identifier)
        if old.get("unique_id") != identifier or not old.get("fulltext_receipt_sha256"):
            raise ValueError("Select an existing Asset-Aware reference")
        manager._check_local_note(old)
        revision = _revision(root, old)
        if incoming.get("expected_source_revision_sha256") != revision:
            raise ValueError(
                "Stale source revision. Read the current reference before replacement."
            )
        if digest != old.get("content_hash") and manager._already_imported_message(digest, "Local"):
            raise ValueError("Source belongs to another reference")
        payload = _replacement_payload(old, incoming, digest, revision)
        affected = _affected_lines(Path(manager._project_root_dir()) / "drafts", old)
        with TemporaryDirectory(dir=root) as directory:
            stage = Path(directory)
            copied = Path(manager._copy_source_artifact(source, stage))
            payload["imported_from"] = str(root / "source" / copied.name)
            manager._persist_extracted_artifacts(stage, payload)
            current = _revision(stage, payload)
            if current == revision:
                return "Source unchanged. Existing analysis retained."
            if manager.get_metadata(identifier) != old or _revision(root, old) != revision:
                raise ValueError("Source changed while preparing replacement")
            manager._check_local_note(old)
            _install(manager, root, stage, payload)
        return (
            f"Replaced fulltext for {identifier}. Recheck all claims citing [[{old['citation_key']}]] "
            "including pages, paragraphs, figures and tables. Read and save a new analysis."
            f" Draft locations: {affected}"
        )
    except (OSError, ValueError) as exc:
        return f"Error: {exc}"
