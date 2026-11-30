from __future__ import annotations

import hashlib
from io import BytesIO
from pathlib import Path
from urllib.parse import quote

import pytest
from PIL import Image, PngImagePlugin

from med_paper_assistant.infrastructure.services.drawio_canvas import (
    create_canvas,
    read_canvas,
    snapshot_canvas,
)

MODEL = (
    '<mxfile><diagram><mxGraphModel><root><mxCell id="0"/></root></mxGraphModel></diagram></mxfile>'
)


def editable_png(model: str, *, compressed: bool = False) -> bytes:
    output = BytesIO()
    metadata = PngImagePlugin.PngInfo()
    metadata.add_text("mxfile", quote(model, safe=""), zip=compressed)
    Image.new("RGB", (12, 12), "white").save(output, format="PNG", pnginfo=metadata)
    return output.getvalue()


@pytest.mark.parametrize("compressed", [False, True])
def test_editor_revision_handoff(tmp_path, compressed):
    source = create_canvas(tmp_path, "study-flow", MODEL)
    with pytest.raises(ValueError, match="already exists"):
        create_canvas(tmp_path, source.name, MODEL.replace('id="0"', 'id="1"'))
    assert read_canvas(tmp_path, source.name) == MODEL
    working = tmp_path / "study-flow.drawio.png"
    first_bytes = editable_png(MODEL, compressed=compressed)
    working.write_bytes(first_bytes)
    original, digest = snapshot_canvas(tmp_path, working.name)
    assert original.read_bytes() == first_bytes
    assert digest == hashlib.sha256(first_bytes).hexdigest()
    assert snapshot_canvas(tmp_path, working.name) == (original, digest)
    changed_model = MODEL.replace('id="0"', 'id="edited"')
    working.write_bytes(editable_png(changed_model))
    assert read_canvas(tmp_path, working.name) == changed_model
    changed, changed_hash = snapshot_canvas(tmp_path, working.name)
    assert changed != original and changed_hash != digest
    assert original.read_bytes() == first_bytes


def test_plain_png_corrupt_input_and_unsafe_paths_do_not_create_snapshot(tmp_path):
    working = tmp_path / "flow.drawio.png"
    Image.new("RGB", (2, 2)).save(working)
    with pytest.raises(ValueError, match="XML"):
        snapshot_canvas(tmp_path, working.name)
    working.write_bytes(b"invalid")
    with pytest.raises(OSError):
        snapshot_canvas(tmp_path, working.name)
    with pytest.raises(ValueError):
        create_canvas(tmp_path, "../escape.drawio", MODEL)
    assert list(tmp_path.iterdir()) == [working]


def test_read_editable_png_exported_by_vscode_editor(tmp_path):
    example = Path(__file__).resolve().parents[1] / "docs/assets/enrollment-example.drawio.png"
    working = tmp_path / example.name
    working.write_bytes(example.read_bytes())
    model = read_canvas(tmp_path, working.name)
    assert 'value="Enrolled (n = 32)"' in model
    assert 'target="enroll"' in model
    snapshot, _ = snapshot_canvas(tmp_path, working.name)
    assert snapshot.read_bytes() == example.read_bytes()
