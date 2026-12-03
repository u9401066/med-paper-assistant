# Changelog

## 1.5.0 - 2026-12-03

- Compare the written paper with its declared outcomes in the bundled drafting tool. Missing results, a reused protocol excerpt and stale passages remain visible through Word and PDF export. The compact MCP interface includes the same workflow.

## 1.4.0 - 2026-12-03

- Use one coding agent to write and reread an entire paper. Each research question can carry a bounded answer, an original source excerpt and its main limitation into the relevant manuscript sections.
- Review paragraph openings and endings in publication order. Changed source data or author edits identify the linked passages to recheck before Word or PDF export.

## 1.3.0 - 2026-11-30

- Create a native study diagram from `@mdpaper /drawio` and open it beside the chat using **Open Diagram Canvas**. The companion editor handles nodes, labels, arrows and editable PNG conversion.
- Hand a saved diagram back to the agent for a versioned snapshot, figure review and Word insertion. The portable plugin and VSIX consume the same diagram actions.
- Fixed `/autopaper` command routing and added a manuscript flowchart walkthrough in English and Traditional Chinese.

## 1.2.0 - 2026-11-27

- Added compact-first agent harness & cognitive writing actions (`pipeline_action(action="next")` GPS, `reference_action(action="evidence_pack")`, `draft_action(action="brief"|"thread")` 5-layer cognitive brief + persistent `.memory/narrative-thread.yaml`, `run_quality_checks(action="coherence"|"repair_plan")` prose coherence & concept-threading audit `COH-1..3` / `THR-1..3`, `library_action(action="help")`), eliminated full-only tool name leaks across server instructions/agents/hooks, made `writing_hooks` section-aware, and hardened VSIX install smoke against transient Electron SIGABRT shutdown crashes.
- See the repository CHANGELOG for the complete release notes.

## 1.1.1 - 2026-11-26

- Native Google Antigravity plugin/MCP/hooks support, Foam 0.47 read-only MCP integration, and critical-only push/PR CI with local pre-commit parity.
- See the repository CHANGELOG for the complete release notes.

## 1.1.0 - 2026-11-04

- Contributed the bundled skills, agents and prompt files natively through `chatSkills`, `chatAgents` and `chatPromptFiles` (VS Code 1.109+), so they work right after installation; a workspace copy of the same asset hides the bundled one. Older VS Code keeps the Setup Workspace copy flow.
- Bundled the explicit workspace binding (`workspace_state_action(action="bind", workspace_dir=...)`) and the `workspace` root/source report in `get_workspace_state`.
- Refreshed companion pins (Asset-Aware 1.4.1, PubMed Search 0.8.0, CGU 0.9.0, Zotero Keeper 2.4.0) and shipped each skill's `references/` alongside its `SKILL.md`.
- See the repository CHANGELOG for the complete release notes.

## 1.0.3 - 2026-09-01

- See the repository CHANGELOG for the complete release notes.

## 1.0.2 - 2026-09-01

- See the repository CHANGELOG for the complete release notes.

## 1.0.1 - 2026-08-17

- Hardened the bundled content-integrity gate with deterministic offline visible/open-DWT checks, live receipt reinspection, and fail-closed detector coverage.
- Aligned the extension with VS Code 1.101 MCP provider APIs and pinned all runtime integrations to audited SDK2 revisions.
- Added a verified Marketplace recovery path for the already-built VSIX when trusted-publishing infrastructure is unavailable.
- Required externally issued Ed25519 receipts for any human-approved concept or review exception; MCP tools can inspect or revoke but cannot mint the approval.
- Updated dependencies and immutable CI actions; see the repository CHANGELOG for the complete release notes.

## 1.0.0 - 2026-08-17

- Migrated MedPaper, PubMed Search, CGU, Asset-Aware, Draw.io, and Zotero Keeper launch contracts to MCP SDK2-only, immutable runtimes.
- Reduced the default MCP surface to 12 workflow facades while retaining the complete 118-tool advanced surface and three prompts/resources.
- Added Asset-Aware document ingestion to the Marketplace provider and provenance-aware content-integrity review for figures and research artifacts.
- Added fail-closed verified PubMed persistence, exact integration-lock revisions, direct/stdio smoke coverage, and source/bundle drift gates.
- Removed floating `uvx`, arbitrary PATH binary reuse, MCP SDK1/FastMCP fallbacks, and the legacy Draw.io npm launcher.
- Refreshed the cross-agent academic-writing harness, MkDocs/GitHub Pages handbook, dependency locks, and release automation.

## 0.7.9 - 2026-04-24

- Corrected marketplace README bundled-template wording to mention the packaged CSL styles.

## 0.7.8 - 2026-04-24

- Fixed Vancouver/BJA superscript export so Pandoc citeproc runs with bibliography-backed DOCX/PDF output instead of leaking raw `[@citekey]` tokens.
- Added FOAM-compatible citation handling so manuscript citations and library-wiki embeds/anchors/aliases can coexist without corrupting export or audit hooks.
- Added raw citation token checks to DOCX XML smoke validation and synced the bundled Python/CSL assets.
- Folded the remaining exports/workspace-state/review-loop branch fixes into the main release line.

## 0.7.7 - 2026-04-24

- Fixed release CI hygiene after v0.7.6 with Ruff, Prettier, mypy, Bandit, and bundled Python mirror cleanup.
- Switched DOCX XML smoke parsing to `defusedxml` for release security scanning.

## 0.7.6 - 2026-04-24

- Added `pipeline_action(action="doctor")` for one-shot 11-phase readiness, external MCP, and cached gate diagnostics.
- Added DOCX XML smoke inspection through `inspect_export(action="docx_smoke")` / `inspect_export(action="xml_smoke")`.
- Added source-material intake, asset-aware ingestion receipts, C14 claim-evidence alignment, and stronger data-anchor provenance checks to reduce autonomous agent friction.
- Updated the packaged MCP authority to `117 full / 22 compact` tools and synced bundled Python/assets.

## 0.7.2 - 2026-04-22

- Guarded `insert_citation()` against drafts already synced from citation wikilinks so numbered-bibliography workflows cannot silently contaminate library-wiki drafts.
- Added deterministic and UTF-8-safe wikilink validation, plus a `resolve_project_context()` regression fix for project info payloads that omit a `success` flag.
- Added machine-checked tool-surface authority validation, wired it into extension validation and release gating, and synchronized the published counts across repo and VSIX docs.

## 0.7.1 - 2026-04-22

- Fixed Foam graph citation visibility by emitting reversible citation wikilinks in visible form while preserving compatibility with legacy HTML-comment anchors.
- Centralized reversible citation restoration in the shared converter and restricted whitespace parsing to same-line spaces or tabs so cross-line text is not misread as synced citations.
- Added regression coverage for legacy and APA resync flows plus bundled Python mirror parity, and updated bundle drift detection to ignore Python cache artifacts.

## 0.7.0 - 2026-04-22

- Centralized MCP workflow guard resolution behind `resolve_project_context` so manuscript and library-wiki tools share one validation entrypoint instead of duplicating local helpers.
- Delegated legacy project creation flows through `ProjectManager`, keeping repository and use-case layers thin while preserving workflow-aware exploration conversion behavior.
- Tightened drafter git repo binding so the auto-committer refreshes when the active project changes.
- Expanded bundle drift detection to cover mirrored Python source directories and re-synced packaged prompts / support files so VSIX validation catches real source-to-bundle drift.

## 0.6.9 - 2026-04-21

- Added full-surface agent wiki stage 2 orchestration: `ingest_web_source`, `ingest_markdown_source`, `build_knowledge_map`, `build_synthesis_page`, and `materialize_agent_wiki`.
- Extended canonical reference persistence so markdown/web intake, knowledge maps, synthesis pages, and `notes/index.md` all flow through the same durable writer.
- Updated packaged instructions and VSIX README counts to reflect the current `101 full / 44 compact` MCP surface.
- Bundled the Foam / LLM wiki reference docs and workflow figure into the VSIX so `MedPaper: Setup Workspace` can scaffold them into a user's `docs/` directory.
- Added a command palette shortcut to open the bundled LLM wiki guide directly, and updated Setup Workspace to announce which `docs/` files were scaffolded.

## 0.6.8 - 2026-04-20

- Synced the bundled MedPaper Python package to include the latest reference persistence and MCP registration changes.
- Added the `mdpaper.toolSurface` VS Code setting so packaged VSIX installs can switch from the default compact surface to the full surface when advanced wiki/reference orchestration tools are needed.
- Updated bundled instructions and help prompt counts to reflect the current `96 full / 44 compact` MCP surface.
- Documented the local import -> canonical identity resolution workflow for agent wiki materialization in the VSIX README.
- Tightened reference identity resolution so stale DOI registry entries are cleaned up, merged artifact conflicts are preserved instead of overwritten, and the final knowledge-base index is rebuilt once at the correct point.
