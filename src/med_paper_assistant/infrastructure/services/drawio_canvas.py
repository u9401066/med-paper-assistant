"""File handoff between the VS Code draw.io editor and manuscript figure review."""

from __future__ import annotations

import base64
import binascii
import hashlib
import os
import zlib
from io import BytesIO
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import unquote
from xml.etree.ElementTree import tostring  # nosec B405 - serialization only

from defusedxml import ElementTree
from defusedxml.common import DefusedXmlException
from PIL import Image

from med_paper_assistant.shared.path_guard import resolve_child_path


def _read_model(xml: str) -> str:
    """Expose each editable page to the agent, including draw.io's compressed pages."""
    try:
        root = ElementTree.fromstring(xml)
        if root.tag == "mxGraphModel" and root.find("root") is not None:
            return xml
        pages = root.findall("diagram") if root.tag == "mxfile" else []
        if not pages:
            raise ValueError("Expected an mxfile with diagrams or an mxGraphModel with a root.")
        expanded = False
        for page in pages:
            if page.find("mxGraphModel/root") is not None:
                continue
            compressed = base64.b64decode((page.text or "").strip(), validate=True)
            inflater = zlib.decompressobj(-15)
            # A figure page is returned to an MCP client as text. Bound expansion per page.
            content = inflater.decompress(compressed, 8 * 1024 * 1024)
            if not inflater.eof:
                raise ValueError("Incomplete or oversized draw.io page.")
            model = ElementTree.fromstring(unquote(content.decode("utf-8")))
            if model.tag != "mxGraphModel" or model.find("root") is None:
                raise ValueError("Expected a draw.io page with a graph model.")
            page.text = None
            page.append(model)
            expanded = True
        return tostring(root, encoding="unicode") if expanded else xml
    except (ElementTree.ParseError, DefusedXmlException, binascii.Error, zlib.error) as exc:
        raise ValueError("Invalid draw.io XML or compressed diagram.") from exc


def _create_file(path: Path, content: bytes) -> None:
    """Publish complete files without replacing a diagram another editor has saved."""
    with NamedTemporaryFile(dir=path.parent, delete=False) as staged:
        temp = Path(staged.name)
    try:
        temp.write_bytes(content)
        os.link(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def create_canvas(directory: Path, filename: str, content: str) -> Path:
    path = resolve_child_path(
        directory, filename, default_suffix=".drawio", allowed_suffixes={".drawio"}
    )
    _read_model(content)
    directory.mkdir(parents=True, exist_ok=True)
    try:
        _create_file(path, content.encode("utf-8"))
    except FileExistsError as exc:
        raise ValueError(
            f"{path.name} already exists. Read the current canvas or choose a new filename."
        ) from exc
    return path


def _read_editable_png(data: bytes) -> str:
    with Image.open(BytesIO(data), formats=["PNG"]) as image:
        image.verify()
    with Image.open(BytesIO(data), formats=["PNG"]) as image:
        metadata = image.text
        xml = metadata.get("mxfile") or metadata.get("mxGraphModel") or ""
    for _ in range(2):
        if xml.startswith("%"):
            xml = unquote(xml)
    return _read_model(xml)


def read_canvas(directory: Path, filename: str) -> str:
    path = resolve_child_path(directory, filename, allowed_suffixes={".drawio", ".png"})
    if path.name.lower().endswith(".drawio.png"):
        return _read_editable_png(path.read_bytes())
    if path.suffix.lower() != ".drawio":
        raise ValueError("Open a .drawio file or an editable .drawio.png.")
    xml = path.read_text(encoding="utf-8-sig")
    return _read_model(xml)


def snapshot_canvas(directory: Path, filename: str) -> tuple[Path, str]:
    path = resolve_child_path(directory, filename, allowed_suffixes={".png"})
    if not path.name.lower().endswith(".drawio.png"):
        raise ValueError("Use Draw.io: Convert To... and save the editable .drawio.png first.")
    data = path.read_bytes()
    _read_editable_png(data)
    digest = hashlib.sha256(data).hexdigest()
    snapshot = resolve_child_path(
        directory, f"{path.name[: -len('.drawio.png')]}-{digest[:16]}.png"
    )
    try:
        _create_file(snapshot, data)
    except FileExistsError:
        if snapshot.read_bytes() != data:
            raise ValueError(
                "Snapshot filename collision. Existing reviewed figure was preserved."
            ) from None
    return snapshot, digest
