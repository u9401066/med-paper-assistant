"""Tests for figure embedding helpers used by autopaper/export workflows."""

from __future__ import annotations

import base64

from med_paper_assistant.interfaces.mcp.tools.analysis.figures import (
    _build_figure_insertion_markdown,
    _to_markdown_asset_path,
)
from med_paper_assistant.interfaces.mcp.tools.project.diagrams import (
    _save_companion_rendered_asset,
)


def test_build_figure_insertion_markdown_prefers_companion_asset(tmp_path):
    project_dir = tmp_path / "project"
    drafts_dir = project_dir / "drafts"
    figures_dir = project_dir / "results" / "figures"
    drafts_dir.mkdir(parents=True)
    figures_dir.mkdir(parents=True)

    (figures_dir / "consort.drawio").write_text("<mxfile />", encoding="utf-8")
    (figures_dir / "consort.png").write_bytes(b"png-bytes")

    markdown, asset_path = _build_figure_insertion_markdown(
        str(project_dir),
        "consort.drawio",
        "CONSORT patient flow.",
        1,
    )

    assert asset_path == str(figures_dir / "consort.png")
    assert "![Figure 1. CONSORT patient flow.]" in markdown
    assert "../results/figures/consort.png" in markdown
    assert "**Figure 1.** CONSORT patient flow." in markdown


def test_build_figure_insertion_markdown_falls_back_to_caption_only(tmp_path):
    project_dir = tmp_path / "project"
    figures_dir = project_dir / "results" / "figures"
    figures_dir.mkdir(parents=True)
    (figures_dir / "prisma.drawio").write_text("<mxfile />", encoding="utf-8")

    markdown, asset_path = _build_figure_insertion_markdown(
        str(project_dir),
        "prisma.drawio",
        "PRISMA selection flow.",
        2,
    )

    assert asset_path is None
    assert markdown.strip() == "**Figure 2.** PRISMA selection flow."


def test_save_companion_rendered_asset_writes_binary_png(tmp_path):
    diagram_path = tmp_path / "study-flow.drawio"
    diagram_path.write_text("<mxfile />", encoding="utf-8")
    png_payload = base64.b64encode(b"fake-png-binary").decode("ascii")

    asset_path = _save_companion_rendered_asset(
        diagram_path,
        png_payload,
        "png",
        "auto",
    )

    assert asset_path.name == "study-flow.png"
    assert asset_path.read_bytes() == b"fake-png-binary"


def test_to_markdown_asset_path_normalizes_windows_separators(monkeypatch, tmp_path):
    drafts_dir = tmp_path / "drafts"
    drafts_dir.mkdir()

    monkeypatch.setattr(
        "med_paper_assistant.interfaces.mcp.tools.analysis.figures.os.path.relpath",
        lambda asset_path, start: "..\\results\\figures\\consort.png",
    )

    markdown_path = _to_markdown_asset_path(
        str(tmp_path / "results" / "figures" / "consort.png"),
        drafts_dir,
    )

    assert markdown_path == "../results/figures/consort.png"


def test_drawio_placeholder_fails_review_and_both_manuscript_gates(tmp_path):
    from med_paper_assistant.infrastructure.persistence.pipeline_gate_validator import (
        PipelineGateValidator,
    )
    from med_paper_assistant.infrastructure.persistence.writing_hooks import WritingHooksEngine
    from med_paper_assistant.interfaces.mcp.tools.analysis.figure_review import _locate_review_asset

    figures = tmp_path / "results" / "figures"
    figures.mkdir(parents=True)
    svg = figures / "flow.svg"
    svg.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg"><text>Draw.io Diagram (請使用 Draw.io 開啟 .drawio 檔案以獲得完整渲染)</text></svg>',
        encoding="utf-8",
    )
    gate = PipelineGateValidator(project_dir=tmp_path)
    hooks = WritingHooksEngine(project_dir=tmp_path)
    assert not gate._has_exportable_figure("flow.drawio")
    assert not hooks._has_exportable_figure_asset("flow.svg")
    assert _locate_review_asset(str(tmp_path), "figure", "flow.svg")[1]
    assert _build_figure_insertion_markdown(str(tmp_path), "flow.drawio", "Flow", 1)[1] is None

    svg.write_text('<svg xmlns="http://www.w3.org/2000/svg"><rect width="8" height="8"/></svg>')
    assert gate._has_exportable_figure("flow.drawio")
    assert hooks._has_exportable_figure_asset("flow.svg")
    assert not _locate_review_asset(str(tmp_path), "figure", "flow.svg")[1]
