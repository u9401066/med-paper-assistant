"""Resolve the image embedded in a draft and checked by the manuscript asset gates."""

from pathlib import Path

from defusedxml import ElementTree
from defusedxml.common import DefusedXmlException

from med_paper_assistant.shared.path_guard import PathGuardError, resolve_child_path

RENDERED_SUFFIXES = (".png", ".svg", ".jpg", ".jpeg", ".tiff")
_DRAWIO_PREVIEW = "Draw.io Diagram (請使用 Draw.io 開啟 .drawio 檔案以獲得完整渲染)"


def _is_rendered_svg(path: Path) -> bool:
    """Reject malformed SVG and the text-only preview emitted by the pinned draw.io fork."""
    try:
        root = ElementTree.parse(path).getroot()
    except (OSError, ElementTree.ParseError, DefusedXmlException):
        return False
    return root.tag in {"svg", "{http://www.w3.org/2000/svg}svg"} and (
        "".join(root.itertext()).strip() != _DRAWIO_PREVIEW
    )


def resolve_rendered_figure(figures_dir: Path, filename: str) -> Path | None:
    """Use the explicit rendered filename, or look for a same-stem source companion."""
    try:
        path = resolve_child_path(figures_dir, filename)
    except (PathGuardError, OSError):
        return None
    candidates = (
        [filename]
        if path.suffix.lower() in RENDERED_SUFFIXES
        else [f"{path.stem}{suffix}" for suffix in RENDERED_SUFFIXES]
    )
    for name in candidates:
        try:
            candidate = resolve_child_path(figures_dir, name)
        except (PathGuardError, OSError):
            continue
        if candidate.is_file() and (
            candidate.suffix.lower() != ".svg" or _is_rendered_svg(candidate)
        ):
            return candidate
    return None
