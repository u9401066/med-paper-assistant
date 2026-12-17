"""Adversarial cases from docs/design/academic-loop-audit.md, using synthetic data."""

import pytest
from test_e2e_pipeline_lifecycle import PipelineProjectBuilder

from med_paper_assistant.domain.value_objects.manuscript_claim import ManuscriptClaim
from med_paper_assistant.infrastructure.persistence.data_artifact_tracker import DataArtifactTracker
from med_paper_assistant.infrastructure.persistence.export_pair import record_export
from med_paper_assistant.infrastructure.persistence.manuscript_readthrough import (
    ManuscriptReadthrough,
)
from med_paper_assistant.infrastructure.persistence.pipeline_gate_validator import (
    PipelineGateValidator,
)


def gate(b, phase):
    return PipelineGateValidator(b.root).validate_phase(phase)


def write_result(b, text):
    b.complete_up_to(5)
    ms = b.drafts / "manuscript.md"
    ms.write_text(
        ms.read_text().replace("The cohort showed the anticipated pattern of recovery.", text)
    )


def test_unrelated_summary_and_wrong_value_do_not_authorize_p(tmp_path):
    b = PipelineProjectBuilder(tmp_path / "study")
    write_result(b, "p = 0.013.")
    tracker = DataArtifactTracker(b.audit, b.root)
    for kind, summary in [("descriptive", "Mean age 45"), ("statistics", "P-value: 0.13")]:
        tracker.record_artifact("test", kind, {}, data_source="study.csv", result_summary=summary)
        assert "data-artifacts:result-values" in [c.name for c in gate(b, 5).critical_failures]
    tracker.record_artifact(
        "test", "statistics", {}, data_source="study.csv", result_summary="P-value: 0.0130"
    )
    assert gate(b, 5).passed


def test_standalone_results_need_current_source_and_interval(tmp_path):
    b = PipelineProjectBuilder(tmp_path / "study")
    text = "HR 0.71 (95% CI 0.54–0.93)."
    write_result(b, text)
    assert not gate(b, 5).passed
    source = b.root / "results" / "comparison.txt"
    source.write_text(text, encoding="utf-8")
    read = ManuscriptReadthrough(b.root)
    card = ManuscriptClaim(
        claim_id="hazard",
        question="Outcome?",
        answer=text,
        relation="supported",
        limitation="Synthetic",
        sections=["Results"],
        sources=[
            {"role": "user_primary_material", "path": "results/comparison.txt", "excerpt": text}
        ],
    )
    read.record(card, None)
    read.link("hazard", 1, "manuscript.md", "Results", "result", text)
    assert gate(b, 5).passed
    source.write_text(text.replace("0.93", "1.03"), encoding="utf-8")
    assert not gate(b, 5).passed


@pytest.mark.parametrize("phase", [9, 11])
def test_mixed_old_exports_do_not_mask_damage(tmp_path, phase):
    b = PipelineProjectBuilder(tmp_path / "study")
    b.complete_up_to(10)
    assert gate(b, phase).passed
    (b.exports / "paper.docx").rename(b.exports / "old.docx")
    (b.exports / "paper.pdf").rename(b.exports / "other.pdf")
    (b.exports / "paper.docx").write_bytes(b"broken")
    (b.exports / "paper.pdf").write_bytes(b"broken")
    assert "export:pair" in [c.name for c in gate(b, phase).critical_failures]


def test_current_export_pair_rechecked_and_failed_retry_invalidates(tmp_path):
    b = PipelineProjectBuilder(tmp_path / "study")
    b.complete_up_to(10)
    ms = b.drafts / "manuscript.md"
    doc = b.exports / "selected.docx"
    pdf = b.exports / "printing.pdf"
    with record_export(ms, doc):
        b._write_minimal_docx(doc)
    assert not gate(b, 9).passed
    with record_export(ms, pdf):
        b._write_minimal_pdf(pdf)
    assert gate(b, 9).passed and gate(b, 11).passed
    data = pdf.read_bytes()
    pdf.write_bytes(data + b" ")
    assert not gate(b, 11).passed
    pdf.write_bytes(data)
    with pytest.raises(RuntimeError), record_export(ms, doc):
        raise RuntimeError("Interrupted renderer")
    assert not gate(b, 9).passed


def test_legacy_pair_reports_unverified_version(tmp_path):
    b = PipelineProjectBuilder(tmp_path / "study")
    b.complete_up_to(10)
    check = next(c for c in gate(b, 9).checks if c.name == "export:pair")
    assert not check.passed and check.severity == "WARNING"


def test_revision_change_requires_both_formats_again(tmp_path):
    b = PipelineProjectBuilder(tmp_path / "study")
    b.complete_up_to(10)
    ms = b.drafts / "manuscript.md"
    doc = b.exports / "paper.docx"
    pdf = b.exports / "paper.pdf"
    with record_export(ms, pdf):
        b._write_minimal_pdf(pdf)
    ms.write_text(ms.read_text() + "\nNew revision\n")
    with record_export(ms, doc):
        b._write_minimal_docx(doc)
    assert "export:pair" in [c.name for c in gate(b, 9).critical_failures]
    with pytest.raises(ValueError, match="changed during export"), record_export(ms, pdf):
        ms.write_text(ms.read_text() + "\nAnother revision\n")
    assert "export:pair" in [c.name for c in gate(b, 11).critical_failures]


def test_broken_receipt_cannot_fall_back_to_legacy(tmp_path):
    b = PipelineProjectBuilder(tmp_path / "study")
    b.complete_up_to(10)
    (b.audit / "export-pair.json").write_text("invalid")
    assert "export:pair" in [c.name for c in gate(b, 9).critical_failures]
