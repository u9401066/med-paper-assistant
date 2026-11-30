from pathlib import Path
from subprocess import CompletedProcess

import pytest
from PIL import Image

from med_paper_assistant.infrastructure.services import mermaid_renderer as renderer


def test_revisions_keep_the_reviewed_image_and_its_editable_source(tmp_path, monkeypatch):
    def render(command, **kwargs):
        source_path = Path(command[command.index("-i") + 1])
        output_path = Path(command[command.index("-o") + 1])
        if "invalid" in source_path.read_text():
            return CompletedProcess(command, 1, "", "syntax error")
        Image.new("RGB", (8, 8), "white").save(output_path)
        return CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(renderer.shutil, "which", lambda name: "/usr/bin/mmdc")
    monkeypatch.setattr(renderer.subprocess, "run", render)
    first = renderer.render_mermaid_png(tmp_path, "flow.mmd", "flowchart TD\n A-->B")
    assert renderer.render_mermaid_png(tmp_path, "flow.mmd", first[0].read_text()) == first
    second = renderer.render_mermaid_png(tmp_path, "flow", "flowchart TD\n B-->C")
    assert first != second
    with pytest.raises(ValueError, match="syntax error"):
        renderer.render_mermaid_png(tmp_path, "flow", "invalid")
    assert set(tmp_path.iterdir()) == {*first, *second}
    assert first[0].read_text() == "flowchart TD\n A-->B"
    assert Image.open(first[1]).format == "PNG"


def test_missing_renderer_or_unsafe_filename_leaves_no_figure(tmp_path, monkeypatch):
    monkeypatch.setattr(renderer.shutil, "which", lambda *args, **kwargs: None)
    for filename, message in [("flow", "mmdc"), ("../outside.mmd", "traversal")]:
        with pytest.raises(ValueError, match=message):
            renderer.render_mermaid_png(tmp_path, filename, "flowchart TD\n A-->B")
    assert not list(tmp_path.iterdir())
