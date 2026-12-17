"""Save paths for verified PubMed articles and agent-provided metadata."""

import hashlib
import json
from copy import deepcopy
from typing import Any, Dict

import structlog

from med_paper_assistant.domain.services.reference_identity import conflicts, doi_key, notices

logger = structlog.get_logger()


class SaveReferenceMixin:
    """Save paths for verified PubMed articles and agent-provided metadata."""

    def save_reference(self, article: Dict[str, Any], download_pdf: bool = False) -> str:
        """
        Save a reference with provided article metadata.

        檔案結構 (2025-12 重構):
        ```
        references/
        └── {unique_id}/
            ├── {citation_key}.md   ← 主檔案，包含 YAML frontmatter + 內容
            └── metadata.json       ← 程式用完整 metadata
        ```

        支援來源：
        - PubMed (需要 pmid 欄位)
        - Zotero (需要 key 或 zotero_key 欄位)
        - DOI (需要 doi 或 DOI 欄位)

        Args:
            article: Article metadata dictionary from any source.
                     Must contain at least one identifier: pmid, zotero_key/key, or doi/DOI.
            download_pdf: Deprecated - PDF download handled externally.

        Returns:
            Status message with Foam citation key.
        """
        return self._save_reference_article(self._agent_article(article), download_pdf=download_pdf)

    @staticmethod
    def _agent_article(article: Dict[str, Any]) -> Dict[str, Any]:
        # This public path is Agent-mediated.  Strip transport attestations so
        # callers cannot promote arbitrary metadata by adding ``verified=true``.
        untrusted_article = dict(article)
        untrusted_article.pop("_verified", None)
        untrusted_article.pop("_pubmed_transport_payload", None)
        untrusted_article.pop("pubmed_transport_payload", None)
        untrusted_article["verified"] = False
        untrusted_article["data_source"] = "agent"
        untrusted_article["trust_level"] = "agent"
        for field in ("retrieved_at", "source_url", "payload_hash", "provenance"):
            untrusted_article.pop(field, None)

        return untrusted_article

    def _save_reference_article(
        self,
        article: Dict[str, Any],
        *,
        download_pdf: bool = False,
        resolving_id: str | None = None,
    ) -> str:
        """Persist an article after its caller has established the trust boundary."""
        if download_pdf:
            logger.warning(
                "reference_manager.download_pdf_deprecated",
                guidance="Use the asset-aware full-text ingestion pathway instead.",
            )
        # Use domain converter to standardize format
        try:
            ref = self._converter.convert(article)
        except ValueError as e:
            return f"Error: {str(e)}"

        # Add pre-formatted citation strings to metadata
        ref_dict = ref.to_dict()
        transport_payload = article.get("_pubmed_transport_payload")
        if ref.verified and isinstance(transport_payload, dict):
            canonical = json.dumps(
                transport_payload,
                allow_nan=False,
                ensure_ascii=False,
                sort_keys=True,
                separators=(",", ":"),
            ).encode("utf-8")
            if hashlib.sha256(canonical).hexdigest() != ref.payload_hash:
                return "Error: PubMed transport payload no longer matches its provenance hash."
            ref_dict["pubmed_transport_payload"] = deepcopy(transport_payload)
        ref_dict["citation"] = self._format_citation(ref_dict)
        ref_dict["saved_at"] = __import__("datetime").datetime.now().isoformat()

        try:
            duplicate = self._check_saved_identity(ref_dict, resolving_id)
        except ValueError as exc:
            return f"Error: {exc}"
        if duplicate:
            return duplicate

        persisted_dir = self._persist_reference_payload(ref_dict, log_event="save_reference")

        foam_tip = f"\n💡 Foam: Use [[{ref.citation_key}]] to link this reference."
        source_info = f" (source: {ref.source})"
        return f"Successfully saved reference {ref.unique_id} to {persisted_dir}.{source_info}{foam_tip}{self._notice(ref_dict)}"

    @staticmethod
    def _notice(record: Dict[str, Any]) -> str:
        flags = notices(record)
        return (
            f"\n⚠️ Publication notice: {', '.join(flags)}. Review before citation." if flags else ""
        )

    def _check_zotero_owner(self, record: Dict[str, Any], resolving_id: str | None) -> None:
        """An item cannot silently change PMID, even when both incoming IDs changed."""
        if not record.get("zotero_key"):
            return
        context = record["zotero_context"]
        for owner in self.list_references():
            if owner in (record["unique_id"], resolving_id):
                continue
            other = self.get_metadata(owner)
            if other.get("zotero_key") != record["zotero_key"]:
                continue
            prior = other.get("zotero_context") or {}
            if any(
                prior.get(k) and context.get(k) and prior[k] != context[k]
                for k in ("server_id", "libraryID")
            ):
                continue
            raise ValueError(f"Zotero item already belongs to {owner}. Manual review required.")

    def _check_saved_identity(self, record: Dict[str, Any], resolving_id: str | None) -> str:
        """Check all supplied identifiers before creating or updating any reference."""
        identifier = record["unique_id"]
        directory = self._reference_dir(identifier)
        self._check_zotero_owner(record, resolving_id)
        doi = doi_key(record.get("doi"))
        if doi:
            registry = self._read_json_file(self._doi_registry_path(), {})
            for key, owner in registry.items():
                if doi_key(key) == doi and owner not in (identifier, resolving_id):
                    raise ValueError(f"DOI already belongs to {owner}. Manual review required.")
        if record.get("pmid"):
            by_pmid = self._read_json_file(self._pmid_registry_path(), {})
            owner = by_pmid.get(str(record["pmid"]))
            if owner and owner not in (identifier, resolving_id):
                raise ValueError(f"PMID already belongs to {owner}. Manual review required.")
        if not directory.exists():
            return ""
        saved = self.get_metadata(identifier)
        if not saved or saved.get("unique_id", identifier) != identifier:
            raise ValueError("Cannot verify saved identity. Manual review required.")
        different = conflicts(saved, record)
        if different:
            raise ValueError(f"Conflicting {', '.join(different)}. Manual review required.")

        if saved.get("verified") and record.get("zotero_key") and not saved.get("zotero_key"):
            # Only add the unverified locator. Never rewrite the author's Markdown.
            saved["zotero_key"] = record["zotero_key"]
            saved["zotero_context"] = record["zotero_context"]
            self._write_json_file(str(directory / "metadata.json"), saved)
            self._append_log("link_zotero", saved)
            return f"Linked Zotero item to {identifier} (unverified link).{self._notice(saved)}"
        if record.get("verified") and not saved.get("verified") and saved.get("zotero_key"):
            return self._verify_zotero_reference(saved, record)
        return f"Reference {identifier} already exists.{self._notice(saved)}"

    def _check_local_note(self, saved: Dict[str, Any]) -> None:
        if not saved.get("unique_id") or not saved.get("citation_key"):
            raise ValueError("Missing local citation identity. Manual review required.")
        identifier = saved["unique_id"]
        note = self._reference_dir(identifier) / self._citation_note_filename(saved["citation_key"])
        if not note.is_file() or note.read_text(encoding="utf-8") != self._generate_content_md(
            saved
        ):
            raise ValueError("Local note has changed. Manual review required before verification.")

    def _verify_zotero_reference(self, saved: Dict[str, Any], verified: Dict[str, Any]) -> str:
        """Promote matching bibliographic fields while retaining the local workspace."""
        self._check_local_note(saved)
        identifier = saved["unique_id"]
        merged = {**saved, **verified}
        for key in ("zotero_key", "zotero_context", "citation_key", "saved_at"):
            if key in saved:
                merged[key] = saved[key]
        merged["agent_notes"] = verified["agent_notes"] or saved.get("agent_notes", "")
        merged["provenance"] = self._dedupe_provenance(
            saved.get("provenance", []) + verified["provenance"]
        )
        self._persist_reference_payload(merged, log_event="verify_zotero")
        return f"Verified existing Zotero reference {identifier}.{self._notice(merged)}"

    def save_reference_by_pmid(self, pmid: str) -> str:
        """
        [DEPRECATED] 舊版接口，保留向後相容。

        新的工作流程應該是:
        1. Agent 呼叫 pubmed-search MCP 的 fetch_article_details(pmid)
        2. Agent 呼叫 mdpaper MCP 的 save_reference(article_metadata)

        或者使用新的 MCP-to-MCP 方法:
        - save_reference_mcp(pmid, agent_notes) - 自動從 pubmed-search 取得驗證資料

        Returns:
            提示訊息，指引使用者使用新的工作流程。
        """
        return (
            f"❌ save_reference_by_pmid is deprecated.\n\n"
            f"New workflows:\n\n"
            f"Option A - Agent-mediated (current):\n"
            f"1. pubmed-search: fetch_article_details(pmid='{pmid}')\n"
            f"2. mdpaper: save_reference(article=<metadata>)\n\n"
            f"Option B - MCP-to-MCP direct (recommended):\n"
            f"1. mdpaper: save_reference_mcp(pmid='{pmid}', agent_notes='...')\n"
            f"   → mdpaper fetches verified data directly from pubmed-search"
        )
