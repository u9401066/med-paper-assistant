"""Publication identity checks. Study-level deduplication is a separate decision."""

from __future__ import annotations

import re
from typing import Any

from med_paper_assistant.shared.doi import normalize_doi

_NOTICES = {
    "retracted publication",
    "retraction of publication",
    "published erratum",
    "corrected and republished article",
    "expression of concern",
}


def publication_types(value: Any) -> list[str]:
    if isinstance(value, str):
        value = [value]
    if not isinstance(value, list):
        return []
    return [v.strip() for v in value if isinstance(v, str) and v.strip()]


def notices(record: dict[str, Any]) -> list[str]:
    types = publication_types(record.get("publication_types"))
    return [value for value in types if value.casefold() in _NOTICES]


def zotero_fields(item: dict[str, Any]) -> dict[str, Any]:
    """Read Keeper's line-oriented Extra fields, never a PMID mentioned in free text."""
    extra = item.get("extra") or ""
    if not isinstance(extra, str):
        raise ValueError("Zotero extra must be text.")
    pmids = {str(item["pmid"]).strip()} if item.get("pmid") else set()
    pmc_ids = {str(item["pmc_id"]).strip()} if item.get("pmc_id") else set()
    types = publication_types(item.get("publication_types"))
    for line in extra.splitlines():
        key, sep, value = line.partition(":")
        if not sep:
            continue
        field = key.strip().casefold()
        if field == "pmid":
            pmids.add(value.strip())
        elif field == "pmcid":
            pmc_ids.add(value.strip())
        elif field == "publication type":
            types.extend(part.strip() for part in value.split(",") if part.strip())
    if len(pmids) > 1 or any(not re.fullmatch(r"[0-9]+", p) for p in pmids):
        raise ValueError("Invalid or conflicting Zotero PMID. Review the item.")
    if len(pmc_ids) > 1:
        raise ValueError("Conflicting Zotero PMCID. Review the item.")
    keywords, mesh = [], []
    tags = item.get("tags") or []
    if not isinstance(tags, list):
        raise ValueError("Invalid Zotero tags.")
    for tag in tags:
        label = tag.get("tag") if isinstance(tag, dict) else tag
        if isinstance(label, str):
            if label.startswith("MeSH:"):
                mesh.append(label[5:].strip())
            else:
                keywords.append(label.strip())
    return dict(
        pmid=next(iter(pmids), None),
        pmc_id=next(iter(pmc_ids), None),
        publication_types=list(dict.fromkeys(types)),
        keywords=keywords,
        mesh_terms=mesh,
    )


def doi_key(doi: str | None) -> str:
    return normalize_doi(doi or "", from_prose=False).casefold()


def _author_order(record: dict[str, Any]) -> list[tuple[str, str]]:
    authors = record.get("authors_full") or []
    return [
        (
            str(author.get("last_name") or "").strip().casefold(),
            str(author.get("fore_name") or author.get("first_name") or author.get("initials") or "")
            .strip()
            .casefold(),
        )
        for author in authors
        if isinstance(author, dict)
    ]


def conflicts(existing: dict[str, Any], incoming: dict[str, Any]) -> list[str]:
    """Only compare supplied coordinates. Missing information grants no verification."""
    differences = []
    for field in ("pmid", "pmc_id", "doi", "title", "year", "zotero_key"):
        old, new = existing.get(field), incoming.get(field)
        if not old or not new:
            continue
        if field == "doi":
            old, new = doi_key(old), doi_key(new)
        elif field == "title":
            old, new = (" ".join(str(v).split()).casefold() for v in (old, new))
        if str(old) != str(new):
            differences.append(field)
    a, b = _author_order(existing), _author_order(incoming)
    if (
        a
        and b
        and (
            len(a) != len(b)
            or any(
                last != other_last or (first and other_first and first != other_first)
                for (last, first), (other_last, other_first) in zip(a, b, strict=True)
            )
        )
    ):
        differences.append("author order")
    if existing.get("zotero_key") and incoming.get("zotero_key"):
        if existing.get("zotero_context", {}) != incoming.get("zotero_context", {}):
            differences.append("Zotero origin/version")
    old_flags = {n.casefold() for n in notices(existing)}
    new_flags = {n.casefold() for n in notices(incoming)}
    if new_flags != old_flags and (
        new_flags or incoming.get("publication_types") or incoming.get("verified")
    ):
        differences.append("publication notice " + ", ".join(sorted(old_flags | new_flags)))
    return differences
