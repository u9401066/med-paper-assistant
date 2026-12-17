"""Independent release examples. Neither companion checkout is required."""

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from pydantic import ValidationError

from med_paper_assistant.domain.value_objects.research_exchange import ResearchExchange

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "schemas" / "research"


def sample(workflow):
    return json.loads((FIXTURES / f"{workflow}.example.json").read_text(encoding="utf-8"))


def test_schema_matches_reference_model():
    schema = (FIXTURES / "exchange-v1.schema.json").read_text(encoding="utf-8")
    assert json.loads(schema) == ResearchExchange.model_json_schema()


@pytest.mark.parametrize("workflow", ["manuscript", "research_report"])
def test_standalone_snapshot(workflow):
    data = sample(workflow)
    snapshot = ResearchExchange.model_validate(data)
    assert snapshot.project.workflow == workflow
    assert {r.producer for r in snapshot.records} == {snapshot.project.producer}


VALIDATOR = Draft202012Validator(
    json.loads((FIXTURES / "exchange-v1.schema.json").read_text(encoding="utf-8"))
)
CASES = json.loads((FIXTURES / "conformance-v1.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", CASES, ids=[case["name"] for case in CASES])
def test_exchange_conformance(case):
    data = sample(case["workflow"])
    if "record" in case:
        (target,) = [item for item in data["records"] if item["id"] == case["record"]]
    else:
        target = data
    target.update(case["set"])
    assert VALIDATOR.is_valid(data) == (case["expect"] != "reject_schema")
    if case["expect"] == "accept":
        ResearchExchange.model_validate(data)
    else:
        assert case["expect"] in {"reject_schema", "reject_semantics"}
        with pytest.raises(ValidationError):
            ResearchExchange.model_validate(data)


def test_portable_review_instructions():
    for folder in [
        ROOT / ".claude",
        ROOT / "plugins/med-paper-assistant",
        ROOT / "vscode-extension",
    ]:
        skills = folder / "skills"
        for path in (
            "auto-paper/references/phase-2-1-fulltext-appraisal.md",
            "literature-review/SKILL.md",
        ):
            text = (skills / path).read_text(encoding="utf-8")
            assert "runSubagent" not in text
            assert "單一 Agent" in text and "授權" in text
            assert "analysis_get" in text and "analysis_save" in text
    for path in (ROOT / ".github/agents").glob("*.agent.md"):
        assert "model:" not in path.read_text(encoding="utf-8").split("---")[1]
