"""Reconcile a protocol commitment with the evidence and prose a reader can inspect."""

from __future__ import annotations

from typing import Any


def reporting_status(plan: dict[str, Any], claim: dict[str, Any] | None) -> str:
    if plan["source_issues"]:
        return "protocol_changed"
    if claim is None:
        return "missing_claim"
    if claim.get("plan_version") != plan["version"]:
        return "plan_revised"
    if claim["source_issues"]:
        return "evidence_changed"
    if claim["relation"] != "unresolved":
        if not any(
            s["role"] in {"claim_evidence", "user_primary_material"} for s in claim["sources"]
        ):
            return "missing_result_evidence"
        if not claim.get("reasoning"):
            return "missing_reasoning"
    target = plan["section"]
    if not any(p["section"] == target and p["status"] == "current" for p in claim["passages"]):
        return "missing_result_passage"
    return "disclosed_unavailable" if claim["relation"] == "unresolved" else "reported"


ACCOUNTED = frozenset({"reported", "disclosed_unavailable"})

OUTCOME_REPAIR = {
    "protocol_changed": "Reopen the protocol and amend the declaration with the current source excerpt.",
    "missing_claim": "Record the answer or explicitly disclose why this outcome is unavailable.",
    "plan_revised": "Reassess the answer against the current plan version before relinking its paragraph.",
    "evidence_changed": "Reopen the result source and reassess the observation and interpretation.",
    "missing_result_evidence": "Attach the study result or the source study that reports it.",
    "missing_reasoning": "Distinguish the observation from the inference. State the design warrant, a rival explanation and what could distinguish them.",
    "missing_result_passage": "Link the result or the disclosure in the declared reporting section of the saved manuscript.",
}
