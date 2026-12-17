"""Narrow Phase 5 checks for numeric results. A match is not scientific verification."""

import re
import sqlite3
from decimal import Decimal
from pathlib import Path
from typing import Any

from ..manuscript_readthrough import ManuscriptReadthrough
from ._types import GateCheck

_VALUE = r"(\d+(?:\.\d+)?|\.\d+)(?![\w]|\.\d)"
_P = re.compile(r"\bp(?:[- ]value)?\s*([=:<>≤≥])\s*" + _VALUE, re.I)
_RATIO = re.compile(r"\b(a?HR|RR|a?OR)\s*(?:[=:]\s*|\s+)" + _VALUE, re.I)
_INTERVAL = re.compile(
    r"\b(\d+(?:\.\d+)?)\s*%\s*CI\s*[:=(\[]*\s*" + _VALUE + r"\s*(?:[-–—,]|to)\s*" + _VALUE,
    re.I,
)


def _values(text: str) -> set[tuple[str, ...]]:
    values: set[tuple[str, ...]] = {
        ("p", "=" if op == ":" else op, str(Decimal(value).normalize()))
        for op, value in _P.findall(text)
    }
    values.update(
        (metric.lower(), str(Decimal(value).normalize()))
        for metric, value in _RATIO.findall(text)
        if metric.lower() != "or" or metric == "OR"
    )
    values.update(
        ("ci", level, str(Decimal(low).normalize()), str(Decimal(high).normalize()))
        for level, low, high in _INTERVAL.findall(text)
    )
    return values


def _linked_values(root: Path) -> set[tuple[str, ...]]:
    supported: set[tuple[str, ...]] = set()
    if not (root / ".memory" / "manuscript-claims.sqlite3").is_file():
        return supported
    for card in ManuscriptReadthrough(root).inspect(filename="manuscript.md"):
        if card["source_issues"] or card["relation"] == "unresolved":
            continue
        for link in card["passages"]:
            if link["section"] != "results" or link["status"] != "current":
                continue
            for source in card["sources"]:
                if source["role"] != "method_authority":
                    supported.update(_values(link["quote"]) & _values(source["excerpt"]))
    return supported


def result_sources(root: Path, results: str, artifacts: list[dict[str, Any]]) -> GateCheck | None:
    required = _values(results)
    if not required:
        return None
    try:
        supported = _linked_values(root)
    except (OSError, ValueError, sqlite3.Error):
        return GateCheck(
            "data-artifacts:result-values",
            "Read linked result excerpts",
            False,
            "Cannot verify claim sources. Check the project and evidence store.",
        )
    for record in artifacts:
        if record.get("artifact_type") == "statistics" and record.get("data_source"):
            supported.update(_values(str(record.get("result_summary") or "")))
    missing = sorted(required - supported)
    return GateCheck(
        name="data-artifacts:result-values",
        description="Results statistics appear in statistical records or linked result excerpts",
        passed=not missing,
        details="Missing support: " + ", ".join(" ".join(m) for m in missing[:8])
        if missing
        else "Matched recorded values. Check population and interpretation separately.",
        fix_hint="Check Results against the analysis. Link the exact value and source via record_claim and link_claim.",
    )
