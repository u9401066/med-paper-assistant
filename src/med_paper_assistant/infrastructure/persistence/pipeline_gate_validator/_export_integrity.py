"""Export artifact integrity checks used by the Phase 9 and Phase 11 gates."""

from __future__ import annotations

from pathlib import Path

from med_paper_assistant.shared.export_integrity import (
    inspect_docx_xml_smoke,
    inspect_pdf_smoke,
)

from ..export_pair import export_pair
from ._base import GateBase
from ._types import GateCheck


class ExportIntegrityMixin(GateBase):
    """Release-gate smoke checks for exported DOCX and PDF deliverables."""

    @staticmethod
    def _check_docx_integrity(path: Path) -> tuple[bool, str]:
        """Validate a DOCX export enough for a release gate."""
        result = inspect_docx_xml_smoke(path)
        if result.get("passed"):
            stats = result.get("stats", {})
            return (
                True,
                "valid DOCX "
                f"({path.stat().st_size} bytes, "
                f"{stats.get('paragraphs', 0)} paragraph(s), "
                f"{stats.get('text_chars', 0)} text chars)",
            )
        failed = [
            f"{check.get('name')}: {check.get('details') or 'failed'}"
            for check in result.get("checks", [])
            if not check.get("passed")
        ]
        return False, "; ".join(failed[:5]) or "DOCX smoke failed"

    @staticmethod
    def _check_pdf_integrity(path: Path) -> tuple[bool, str]:
        """Validate a PDF export with lightweight structural checks."""
        result = inspect_pdf_smoke(path)
        if result.get("passed"):
            stats = result.get("stats", {})
            return (
                True,
                f"valid PDF ({stats.get('bytes', path.stat().st_size)} bytes, "
                f"{stats.get('pages', 'unknown')} page(s))",
            )
        failed = [
            f"{check.get('name')}: {check.get('details') or 'failed'}"
            for check in result.get("checks", [])
            if not check.get("passed")
        ]
        return False, "; ".join(failed[:5]) or "PDF smoke failed"

    def _delivery_checks(self, *, final: bool = False) -> list[GateCheck]:
        try:
            docx, pdf, mode = export_pair(self._project_dir)
        except (OSError, ValueError, RuntimeError) as error:
            docx, pdf = None, None
            pair = GateCheck("export:pair", "Current export pair", False, str(error))
        else:
            pair = GateCheck(
                "export:pair",
                "Current export pair",
                mode == "bound",
                "Verified manuscript and file hashes"
                if mode == "bound"
                else "Legacy same-name pair. Manuscript version unverified. Re-export both formats.",
                severity="WARNING" if mode == "legacy" else "CRITICAL",
            )
        checks = [pair]
        if final:
            checks.append(
                GateCheck(
                    "prereq:exports",
                    "Selected Phase 9 pair",
                    docx is not None and pdf is not None,
                    pair.details,
                )
            )
        for ext, path in (("docx", docx), ("pdf", pdf)):
            if not final:
                checks.append(
                    GateCheck(
                        f"export:{ext}",
                        f"Selected {ext.upper()} file",
                        path is not None,
                        path.name if path else "No verified pair",
                    )
                )
            checks.append(self._build_export_integrity_check(ext, path))
        return checks

    def _build_export_integrity_check(self, ext: str, path: Path | None) -> GateCheck:
        """Inspect only the selected file, never a fallback from another export."""
        checker = self._check_docx_integrity if ext == "docx" else self._check_pdf_integrity
        passed, details = checker(path) if path else (False, "No verified pair")
        return GateCheck(
            name=f"export:{ext}:integrity",
            description=f"Exported {ext.upper()} file integrity",
            passed=passed,
            details=f"{path.name}: {details}" if path else details,
        )
