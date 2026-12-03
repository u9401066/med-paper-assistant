"""Resolve exact passages in the current project files for a single read-through."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path, PurePosixPath
from typing import Any

from med_paper_assistant.domain.value_objects.manuscript_claim import section_key
from med_paper_assistant.shared.path_guard import normalize_relative_filename

from .manuscript_claim_store import digest
from .writing_hooks._section_tree import parse_section_nodes

_SOURCE_DIRS = {"data", "results", "references", "assets", "uploads"}
_TEXT_FORMATS = {".txt", ".md", ".csv", ".tsv", ".json", ".jsonl"}


class ManuscriptDocuments:
    def __init__(self, project_dir: Path) -> None:
        self.root = project_dir.resolve()
        self._files: dict[Path, tuple[str, str]] = {}
        self._sections: dict[str, dict[str, str]] = {}

    def refresh(self) -> None:
        """Read file revisions anew at each writing or inspection operation."""
        self._files.clear()
        self._sections.clear()

    def _path(self, relative: str, roots: set[str]) -> Path:
        name = PurePosixPath(relative.replace("\\", "/"))
        if not name.parts or name.parts[0] not in roots or ".." in name.parts or ":" in str(name):
            raise ValueError(f"Use a project-relative text file under {', '.join(sorted(roots))}.")
        for part in name.parts:
            normalize_relative_filename(part)
        path = (self.root / name).resolve()
        if (
            not path.is_relative_to(self.root)
            or path.relative_to(self.root).parts[:1] != name.parts[:1]
        ):
            raise ValueError("The resolved file is outside the selected project directory.")
        if path.suffix.casefold() not in _TEXT_FORMATS:
            raise ValueError("Use a UTF-8 text source or a text extraction with a source locator.")
        return path

    def _read(self, path: Path) -> tuple[str, str]:
        if path not in self._files:
            if not path.is_file():
                raise ValueError(f"Missing project file: {path.relative_to(self.root).as_posix()}")
            raw = path.read_bytes()
            text = raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
            self._files[path] = (text, hashlib.sha256(raw).hexdigest())
        return self._files[path]

    def locate(self, relative: str, excerpt: str) -> dict[str, Any]:
        path = self._path(relative, _SOURCE_DIRS)
        if path.name in {"analysis.json", "agent_notes.md"} and path.is_relative_to(
            self.root / "references"
        ):
            raise ValueError(
                "Use the original source passage for a claim. Reference notes are for interpretation."
            )
        text, revision = self._read(path)
        start = text.find(excerpt)
        if start < 0:
            raise ValueError("The source excerpt is absent from the current file.")
        if text.find(excerpt, start + 1) >= 0:
            raise ValueError(
                "The source excerpt occurs more than once. Include distinguishing context."
            )
        return {
            "path": path.relative_to(self.root).as_posix(),
            "source_revision_id": revision,
            "text_sha256": digest(excerpt),
            "char_start": start,
            "char_end": start + len(excerpt),
            "line_start": text.count("\n", 0, start) + 1,
        }

    def sections(self, filename: str) -> dict[str, str]:
        if filename not in self._sections:
            normalize_relative_filename(filename, allowed_suffixes={".md"})
            path = self._path("drafts/" + filename, {"drafts"})
            body, _ = self._read(path)
            sections: dict[str, str] = {}
            for node in parse_section_nodes(body):
                key = section_key(re.sub(r"^\d+(?:\.\d+)*[.)]?\s+", "", node.name))
                sections[key] = (sections.get(key, "") + "\n" + node.full_text).strip()
            sections.setdefault(section_key(path.stem), body.strip())
            self._sections[filename] = sections
        return self._sections[filename]

    def paragraph_hash(self, filename: str, section: str, quote: str) -> str:
        body = self.sections(filename).get(section, "")
        if not quote.strip() or body.count(quote) != 1:
            raise ValueError(
                "Select an exact, unique excerpt from the named section of the saved draft."
            )
        for paragraph in re.split(r"\n\s*\n", body):
            if quote in paragraph:
                return digest(paragraph.strip())
        raise ValueError("Select a passage within one paragraph.")

    def locations(self, expected: list[str], filename: str) -> dict[str, list[str]]:
        locations: dict[str, list[str]] = {section_key(section): [] for section in expected}
        files = (
            [filename]
            if filename
            else [p.name for p in sorted((self.root / "drafts").glob("*.md"))]
        )
        for name in files:
            sections = self.sections(name)
            for key in locations:
                if sections.get(key):
                    locations[key].append(name)
        return locations

    def reverse_outline(self, section: str, files: list[str]) -> list[dict[str, Any]]:
        """Show the actual paragraph openings and endings, with stable edit targets."""
        outline = []
        for name in files:
            body = self.sections(name).get(section, "")
            paragraphs = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
            for position, paragraph in enumerate(paragraphs, 1):
                outline.append(
                    {
                        "filename": name,
                        "paragraph": position,
                        "opening": paragraph[:180],
                        "ending": paragraph[-160:] if len(paragraph) > 180 else "",
                        "paragraph_sha256": digest(paragraph),
                    }
                )
        return outline
