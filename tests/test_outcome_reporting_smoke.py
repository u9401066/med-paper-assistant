"""A prespecified missing outcome must remain visible through the public writing and export tools."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from med_paper_assistant.infrastructure.persistence.pipeline_gate_validator import (
    PipelineGateValidator,
)
from med_paper_assistant.infrastructure.persistence.project_manager import _reset_project_manager
from med_paper_assistant.interfaces.mcp.server import create_server

pytestmark = pytest.mark.smoke
MATERIALS = Path(__file__).parent / "fixtures" / "outcome_reporting"


def response(result):
    parts = result[0] if isinstance(result, tuple) else getattr(result, "content", result)
    return "\n".join(p.text for p in parts)


def declaration(key, kind, excerpt):
    return {
        "claim_id": key,
        "kind": kind,
        "question": excerpt,
        "design": "Two periods with ten attempts each.",
        "section": "Findings",
        "protocol": {
            "path": "results/protocol.txt",
            "excerpt": excerpt,
            "role": "user_primary_material",
        },
    }


@pytest.mark.parametrize("surface", ["compact", "full"])
@pytest.mark.asyncio
async def test_from_protocol_to_report_and_revision(surface, tmp_path, monkeypatch):
    monkeypatch.setenv("MEDPAPER_BASE_DIR", str(tmp_path))
    _reset_project_manager()
    server = create_server(tool_surface=surface)
    await server.call_tool(
        "project_action", {"action": "create", "name": "Tasks", "paper_type": "student-paper"}
    )
    project = tmp_path / "projects" / "tasks"
    for name in ("protocol.txt", "counts.csv"):
        dest = project / "results" / name
        dest.parent.mkdir(exist_ok=True)
        dest.write_bytes((MATERIALS / name).read_bytes())
    saved = project / "drafts" / "manuscript.md"
    saved.write_text((MATERIALS / "report.md").read_text(encoding="utf8"), encoding="utf8")

    async def call(action, payload=None, **kwargs):
        args = {"action": action, "project": "tasks", **kwargs}
        if payload is not None:
            args["content"] = json.dumps(payload)
        return json.loads(response(await server.call_tool("draft_action", args)))

    async def export_error(action):
        try:
            value = await server.call_tool(
                "export_document",
                {"action": action, "project": "tasks", "draft_filename": "manuscript.md"},
            )
        except Exception as exc:
            return str(exc)
        return response(value)

    async def status():
        report = await call("manuscript")
        return {row["claim_id"]: row["status"] for row in report["outcomes"]}

    primary = declaration(
        "count", "primary", "Primary outcome: completed tasks among ten attempts in each period."
    )
    other = declaration(
        "time", "secondary", "Secondary outcome: time per completed task in each period."
    )
    assert (await call("plan_outcome", primary))["version"] == 1
    assert (await call("plan_outcome", primary))["version"] == 1
    await call("plan_outcome", other)
    assert await status() == {"count": "missing_claim", "time": "missing_claim"}
    focus = await call("manuscript", topic="time")
    assert focus["next_task"]["repair_action"] == "record_claim"
    assert focus["suggested_call"]["arguments"]["action"] == "brief"
    assert (await call("manuscript", topic="time"))["outcomes"][0]["protocol"]["line_start"] == 3
    assert "time (missing_claim" in await export_error("docx")
    assert "time (missing_claim" in await export_error("pdf")
    assert not list((project / "exports").glob("*.docx"))

    card = {
        "claim_id": "count",
        "plan_version": 1,
        "question": primary["question"],
        "answer": "Eight of ten in each period.",
        "limitation": "Task assignment may differ.",
        "relation": "contradicted",
        "sections": ["Findings"],
        "sources": [{**primary["protocol"], "role": "method_authority"}],
    }
    await call("record_claim", card)
    assert (await status())["count"] == "missing_result_evidence"
    card.update(
        expected_version=1,
        sources=[
            {
                "path": "results/counts.csv",
                "role": "user_primary_material",
                "excerpt": "first,8,10\nsecond,8,10",
            }
        ],
    )
    await call("record_claim", card)
    assert (await status())["count"] == "missing_reasoning"
    card.update(
        expected_version=2,
        reasoning={
            "observation": "8/10 in both periods.",
            "warrant": "Same denominator and outcome definition support a descriptive comparison.",
            "alternative": "Case mix could differ.",
            "discriminating_evidence": "Task-level difficulty by period would help distinguish case mix.",
        },
    )
    await call("record_claim", card)
    assert (await status())["count"] == "missing_result_passage"
    await call(
        "link_claim",
        {"claim_id": "count", "version": 3},
        filename="manuscript.md",
        section="Findings",
        target_text="Eight of ten",
    )
    assert await status() == {"count": "reported", "time": "missing_claim"}
    missing = {
        "claim_id": "time",
        "plan_version": 1,
        "question": other["question"],
        "answer": "Timing was unavailable.",
        "limitation": "No duration was recorded; the difference cannot be estimated.",
        "relation": "unresolved",
        "sections": ["Findings"],
        "sources": [],
    }
    await call("record_claim", missing)
    assert (await status())["time"] == "missing_result_passage"
    await call(
        "link_claim",
        {"claim_id": "time", "version": 1},
        filename="manuscript.md",
        section="Findings",
        target_text="recording sheets omitted completion times",
    )
    server = create_server(tool_surface=surface)
    assert await status() == {"count": "reported", "time": "disclosed_unavailable"}
    gate = PipelineGateValidator(project).validate_phase(7)
    assert next(c for c in gate.checks if c.name == "review:outcome_reporting").passed
    assert "Review loop" in await export_error("docx")
    report = await call("brief", section="Discussion")
    assert [p["claim_id"] for p in report["manuscript_work"]["outcomes"]] == ["count", "time"]
    saved.write_text(
        saved.read_text(encoding="utf8").replace("Eight of ten", "Nine of ten"), encoding="utf8"
    )
    assert (await status())["count"] == "missing_result_passage"
    assert "count (missing_result_passage" in await export_error("docx")
    protocol = project / "results" / "protocol.txt"
    protocol.write_text(
        protocol.read_text(encoding="utf8") + "\nAmendment: the observation window was one week.",
        encoding="utf8",
    )
    assert (await status())["time"] == "protocol_changed"
    await call(
        "plan_outcome",
        {
            **other,
            "expected_version": 1,
            "amendment_reason": "Reviewed the amended observation window.",
        },
    )
    assert (await status())["time"] == "plan_revised"
