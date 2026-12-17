"""Bind the active DOCX/PDF pair to the same manuscript revision, single writer."""

import hashlib
import json
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Any


def _digest(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def _save(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as file:
        file.write(json.dumps(data, sort_keys=True).encode())
    Path(file.name).replace(path)


@contextmanager
def record_export(draft: Path, output: Path) -> Iterator[None]:
    """A failed render leaves an incomplete pair. Re-exporting starts a new pair."""
    if draft.name != "manuscript.md" or draft.parent.name != "drafts":
        yield
        return
    root = draft.parent.parent
    receipt = root / ".audit" / "export-pair.json"
    if receipt.parent.is_symlink() or receipt.is_symlink():
        raise ValueError("Invalid export receipt path")
    revision = _digest(draft)
    ext = output.suffix.lower()[1:]
    state: dict[str, Any] = {"manuscript_sha256": revision, "files": {}}
    if receipt.is_file() and not receipt.is_symlink():
        try:
            previous = json.loads(receipt.read_bytes())
            if (
                isinstance(previous, dict)
                and previous.get("manuscript_sha256") == revision
                and isinstance(previous.get("files"), dict)
                and ext not in previous["files"]
            ):
                state["files"] = previous["files"]
        except (ValueError, OSError):
            pass
    _save(receipt, state)
    yield
    if _digest(draft) != revision:
        raise ValueError("Manuscript changed during export. Recheck and render again.")
    state["files"][ext] = {
        "path": output.relative_to(root / "exports").as_posix(),
        "sha256": _digest(output),
    }
    _save(receipt, state)


def export_pair(root: Path) -> tuple[Path, Path, str]:
    """Return only the selected files. Never substitute another file on failure."""
    receipt = root / ".audit" / "export-pair.json"
    folder = root / "exports"
    if folder.is_symlink() or receipt.parent.is_symlink() or receipt.is_symlink():
        raise ValueError("Invalid export directory or receipt link")
    if not receipt.exists():
        docx = list(folder.glob("*.docx"))
        pdf = list(folder.glob("*.pdf"))
        if (
            len(docx) == len(pdf) == 1
            and docx[0].stem == pdf[0].stem
            and not any(p.is_symlink() for p in docx + pdf)
        ):
            return docx[0], pdf[0], "legacy"
        raise ValueError(
            "Missing or ambiguous legacy pair. Export both formats from manuscript.md."
        )
    state = json.loads(receipt.read_bytes())
    if not isinstance(state, dict) or not isinstance(state.get("files"), dict):
        raise ValueError("Invalid export receipt")
    if state.get("manuscript_sha256") != _digest(root / "drafts" / "manuscript.md"):
        raise ValueError("Manuscript changed since export")
    selected: list[Path] = []
    for ext in ("docx", "pdf"):
        item = state["files"].get(ext)
        if not isinstance(item, dict) or not isinstance(item.get("path"), str):
            raise ValueError(f"Missing {ext} in this pair. Export both formats.")
        path = folder / item["path"]
        if (
            Path(item["path"]).is_absolute()
            or ".." in Path(item["path"]).parts
            or path.suffix.lower() != "." + ext
            or path.is_symlink()
            or not path.resolve().is_relative_to(folder.resolve())
            or not path.is_file()
            or _digest(path) != item.get("sha256")
        ):
            raise ValueError(f"Invalid or changed {ext} export")
        selected.append(path)
    return selected[0], selected[1], "bound"
