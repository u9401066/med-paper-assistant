"""One host writes a saved manuscript, then reopens and checks a separate author's edit."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from med_paper_assistant.infrastructure.persistence.project_manager import _reset_project_manager
from med_paper_assistant.interfaces.mcp.server import create_server
from med_paper_assistant.interfaces.mcp.tools.export.pandoc_export_helpers import (
    _pre_export_gate_error,
)

FIXTURE = Path(__file__).parent / "fixtures" / "manuscript_readthrough"
pytestmark = pytest.mark.smoke


def text(result: Any) -> str:
    parts = result[0] if isinstance(result, tuple) else getattr(result, "content", result)
    return "\n".join(part.text for part in parts)


@pytest.mark.asyncio
@pytest.mark.parametrize("surface", ["compact", "full"])
async def test_one_writer_full_paper_and_revision(surface, monkeypatch, tmp_path):
    monkeypatch.setenv("MEDPAPER_BASE_DIR", str(tmp_path))
    _reset_project_manager()
    server = create_server(tool_surface=surface)
    await server.call_tool(
        "project_action",
        {"action": "create", "name": "Attendance", "paper_type": "original-research"},
    )
    project = tmp_path / "projects" / "attendance"
    # This closed-material exercise reports its own table and makes no external literature claim.
    (project / "journal-profile.yaml").write_text(
        "references:\n  minimum_reference_limits:\n    original-research: 0\n", encoding="utf-8"
    )
    (project / "concept.md").write_text(
        "# Study\n\n## Research Question\nDid attendance change?\n\n"
        "## 🔒 NOVELTY STATEMENT\nThis synthetic study compares attendance over equal thirty-day "
        "windows and explicitly distinguishes a calendar-period difference from the independent "
        "effect of reminders in the presence of a simultaneous booking change.\n\n"
        "## 🔒 KEY SELLING POINTS\n"
        "1. **Comparable follow-up**: Define the same observation window for both periods.\n"
        "2. **Absolute estimates**: Report numbers and denominators for each scheduling period.\n"
        "3. **Concurrent changes**: Examine how the booking change limits attribution.\n",
        encoding="utf-8",
    )
    results = project / "results"
    results.mkdir(exist_ok=True)
    for name in ("attendance.csv", "protocol.txt"):
        (results / name).write_bytes((FIXTURE / name).read_bytes())

    async def call(action, **kwargs):
        return text(
            await server.call_tool(
                "draft_action", {"action": action, "project": "attendance", **kwargs}
            )
        )

    assert json.loads(await call("manuscript"))["next_task"]["action"] == "frame_question"
    assert not (project / ".memory" / "manuscript-claims.sqlite3").exists()
    card = {
        "claim_id": "attendance",
        "question": "Did attendance change?",
        "answer": "70% vs 80%",
        "relation": "partial",
        "limitation": "Booking changed concurrently.",
        "editorial_note": "Retain the author's descriptive wording.",
        "sources": [
            {
                "role": "user_primary_material",
                "path": "results/attendance.csv",
                "excerpt": "later,40,50,30",
            },
            {
                "role": "method_authority",
                "path": "results/protocol.txt",
                "excerpt": "Assignment was not randomized.",
            },
            {
                "role": "user_primary_material",
                "path": "results/attendance.csv",
                "excerpt": "earlier,35,50,30",
            },
        ],
        "sections": ["Results", "Discussion", "Abstract"],
    }
    assert json.loads(await call("record_claim", content=json.dumps(card)))["version"] == 1
    assert json.loads(await call("record_claim", content=json.dumps(card)))["version"] == 1
    brief = json.loads(await call("brief", section="Discussion"))
    assert brief["manuscript_work"]["claims"][0]["editorial_note"] == card["editorial_note"]
    draft = (FIXTURE / "manuscript.md").read_text(encoding="utf-8")
    await call("write", filename="manuscript.md", content=draft)
    saved = project / "drafts" / "manuscript.md"
    assert saved.read_text(encoding="utf-8").strip() == draft.strip()
    quotes = {
        "Results": "Attendance rose",
        "Abstract": "We compared attendance",
        "Discussion": "Attendance was higher",
    }
    for section, quote in quotes.items():
        await call(
            "link_claim",
            content=json.dumps({"claim_id": "attendance", "version": 1}),
            filename="manuscript.md",
            section=section,
            target_text=quote,
        )
    baseline = json.loads(await call("manuscript", topic="attendance", section="Discussion"))
    assert baseline["next_task"]["action"] == "read_as_reader"
    assert len(baseline["reverse_outline"]) == 2
    assert baseline["claims"][0]["sources"][0]["line_start"] == 3

    # The anchor still appears verbatim, but the surrounding author interpretation changed.
    saved.write_text(draft.replace("cannot isolate", "does isolate"), encoding="utf-8")
    server = create_server(tool_surface=surface)
    edited = json.loads(await call("manuscript"))
    assert edited["next_task"]["section"] == "discussion"
    passages = edited["claims"][0]["passages"]
    assert {p["section"] for p in passages if p["status"] != "current"} == {"discussion"}
    assert "discussion/main" in _pre_export_gate_error(
        "export_docx", str(saved), str(project), saved.name
    )

    table = results / "attendance.csv"
    table.write_text(
        table.read_text(encoding="utf-8").replace("later,40", "later,38"), encoding="utf-8"
    )
    assert json.loads(await call("manuscript"))["next_task"]["action"] == "recheck_source"
    card["sources"][0]["excerpt"] = "later,38,50,30"
    card.update(answer="70% vs 76%", expected_version=1)
    assert json.loads(await call("record_claim", content=json.dumps(card)))["version"] == 2
    report = json.loads(await call("manuscript"))
    assert all(p["status"] != "current" for p in report["claims"][0]["passages"])
    fixed = (
        draft.replace("40 of 50", "38 of 50")
        .replace("80%", "76%")
        .replace("10 percentage", "6 percentage")
    )
    changed = saved.read_text(encoding="utf-8").strip().split("\n\n")
    repairs = [(old, new) for old, new in zip(changed, fixed.strip().split("\n\n")) if old != new]
    assert len(repairs) == 3
    for old, new in repairs:
        await call("patch", filename="manuscript.md", old_text=old, new_text=new)
    for section, quote in quotes.items():
        await call(
            "link_claim",
            content=json.dumps({"claim_id": "attendance", "version": 2}),
            filename="manuscript.md",
            section=section,
            target_text=quote,
        )
    assert json.loads(await call("manuscript"))["next_task"]["action"] == "read_as_reader"
    assert saved.read_text(encoding="utf-8").strip() == fixed.strip()
    # Clearing the linked-evidence warning must still leave the ordinary review gate in effect.
    export_error = _pre_export_gate_error("export_docx", str(saved), str(project), saved.name)
    assert export_error and "Review loop" in export_error
