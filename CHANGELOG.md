# Changelog

<!-- markdownlint-disable MD024 -->

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

- Host-generated schematics now carry source, permissions, image hash and caption disclosure in asset reviews. Missing capability and declined sharing stop before registration.

- Bind reference analysis to the local file and Asset-Aware extraction. Explicit replacements archive previous sources, invalidate locators and require a fresh revision for analysis.

- Added PubMed and Zotero reference reconciliation, publication notice checks, preservation of author notes and a replayable smoke test for both import orders. Explicit DOI resolution now checks the copied full-text path.

- Added portable exchange conformance cases and checks for submodule URLs, gitlinks, entry points and archive pins. Phase 5 can use authorized host image generation for illustrations while preserving review requirements.

- Documented independent manuscript and research-report workflows. Added a versioned offline exchange validator, synthetic examples and portable review instructions.
- Phase 5 checks selected Results statistics against linked excerpts or statistical records. Phases 9 and 11 recheck paired manuscript exports. Legacy pairs without receipts are flagged. When pypdf is installed, PDF checks use parsed catalog and page dictionaries to support compressed XeLaTeX output.

## [1.5.0] - 2026-12-03

### Scientific manuscript writing

- Declare primary, secondary and exploratory questions from the protocol through `draft_action(action="plan_outcome")`. Record the design, the expected reporting section and the source passage. Amendments retain the previous version.
- Reconcile each declaration with an observation, the inference the design permits, a competing explanation and the evidence that could distinguish them. Missing measurements can be disclosed in the manuscript. Reusing an overlapping protocol quote as an observed result leaves the outcome unresolved.
- Review and both document exports check declared outcomes against the saved paragraphs. The selected export must contain the result or its disclosure. Existing v1.4 projects can opt in through their normal drafting tools.

### Verification and delivery

- Push and tag workflows exercise product smoke and failure-edge cases. Scoped platform checks, release authority and wheel/VSIX installation remain part of the release. The full fast Python suite is available through the manual pre-commit stage or an explicit CI input.
- Both READMEs show the evidence-to-inference workflow and link to the synthetic 8/10 task-completion manuscript.

## [1.4.0] - 2026-12-03

- A tracked manuscript must pass the same Phase 7 prerequisites for Word and PDF as it does in the writing pipeline. Student papers, theses and other profiles use their own required concept sections when writing a draft.
- Write a manuscript with one coding agent using a read-through in reader order, section briefs, paragraph reverse outlines and a concrete next writing task.
- Register a supported, partial, contrary or unresolved answer with exact source passages. Link each use in the saved draft to a versioned claim and paragraph. DOCX/PDF export rechecks existing links when sources or prose change.
- Results and Discussion prompts now elicit contrary evidence and preserve the limits of the study. The existing lexical coherence score describes its scope.

## [1.3.0] - 2026-11-30

- Copilot Chat can hand an agent-created study diagram to a researcher in the VS Code draw.io editor. Reopen the editable PNG and revise labels, nodes and edges. The agent can read back the saved model, including compressed pages.
- The new `create_canvas`, `read_canvas`, and `snapshot_canvas` actions share one on-disk protocol across the VSIX and Agent Plugin. Publication snapshots preserve the exact saved bytes and SHA-256 for review and Word embedding.
- Added bilingual installation, revision and export guides with a downloadable, editable enrollment diagram.

- The compact `project_action(action="render_flowchart")` renders Mermaid source with the local Mermaid CLI and saves a revisioned source/PNG pair for manuscript review. Phase 5 and C7b reject the placeholder SVG from the pinned draw.io fork. The VS Code `/autopaper` command now reaches the full workflow prompt, and `/drawio` can use the shared project and figure tools.

## [1.2.0] - 2026-11-27

### Added

- **Agent-First & Cognitive Writing Harness** (inside the existing 12-tool compact / 118-tool full surface):
  - **`pipeline_action(action="next")`** (aliases: `next_step`, `gps`, `what_next`, `navigate`): single-call JSON GPS navigator (`mdpaper.pipeline_next.v1`, ~1–2 KB vs. `doctor`'s 15 KB) returning the first unpassed phase, its concise blockers, and copy-pasteable compact MCP calls for both `manuscript` and `library-wiki` projects.
  - **`reference_action(action="evidence_pack")`** (aliases: `digest`, `evidence`, `pack`, `synthesis_pack`): single-call drafting evidence digest (`mdpaper.evidence_pack.v1`) returning `citation_key`, `pmid`, `year`, `title`, `summary`, `methodology`, `key_findings`, `limitations`, `usage_sections`, `relevance_score`, `has_fulltext`, `trust_level`, and `unanalyzed_pmids`, filterable by `usage_sections`, `query`, and `relevance_score`.
  - **`draft_action(action="brief")`** (aliases: `thinking_brief`, `section_brief`, `prepare`): 5-layer pre-write cognitive brief (`mdpaper.cognitive_brief.v1`) synthesizing the manuscript's Golden Thread (`concept.md` + `.memory/narrative-thread.yaml`), `manuscript-plan.yaml` paragraph/asset blueprint, section-filtered `analysis.json` evidence, reading-order upstream/downstream neighbor handoffs (`opening_paragraph`, `closing_paragraph`, `numeric_anchors`, `abbreviations`), and section-specific pre-write Socratic thinking questions + Given→New coherence rules.
  - **`draft_action(action="thread")`** (aliases: `narrative_thread`, `golden_thread`) & **`NarrativeThreadStore`**: persistent `.memory/narrative-thread.yaml` (`mdpaper.narrative_thread.v1`) storing `central_thesis`, `canonical_terms`, `selling_point_map`, and auto-extracted per-section handoff cards refreshed on every `draft_action(action="write"|"patch")`.
  - **`run_quality_checks(action="coherence")`** (aliases: `thread`, `flow`, `narrative`, `golden_thread`, `prose_coherence`): deterministic prose coherence & whole-manuscript conceptual threading audit (`mdpaper.coherence_audit.v1`) implementing 6 checks — `COH-1` (Given→New lexical bridge & mechanical opener audit), `COH-2` (Results→Discussion verbatim 8-word clause copy-paste guard with matched snippet), `COH-3` (canonical terminology drift against `narrative-thread.yaml`), `THR-1` (`🔒 NOVELTY STATEMENT` real grounding in Intro/Discussion), `THR-2` (per-point `🔒 KEY SELLING POINTS` cross-section coverage matrix flagging evaporated points), and `THR-3` (Intro final objective → Discussion opening echo + Abstract ↔ Results exact statistic reconciliation).
  - **`run_quality_checks(action="repair_plan")`** (aliases: `repair`, `fix_plan`, `fixes`): runs writing/manuscript hooks and outputs a prioritized JSON repair plan (`mdpaper.repair_plan.v1`) mapping every `CRITICAL`/`WARNING` issue to a concrete compact MCP fix call plus a `recheck_call` for bounded `patch → recheck → converge` loops.
  - **`library_action(action="help")`**: added machine-readable `mdpaper.facade_actions.v1` self-inspection parity across all compact facades.
  - Added `tests/test_agent_harness_ergonomics.py` and `tests/test_cognitive_writing_smoke.py` covering compact zero-leak contracts, GPS/evidence_pack/repair_plan, nonlinear `brief → write → coherence` convergence, and missing-plan/empty-section edges.

### Changed

- **Zero Ghost Tool Names on Compact Surface**:
  - Rewrote `interfaces/mcp/instructions.py` (`SERVER_INSTRUCTIONS`) to be 100% compact-accurate (~45% fewer prompt tokens), removing 19 full-only tool leaks and 4 non-existent/contradictory compact actions (e.g., `draft_action(action="review_asset")` → `analysis_action(action="review_asset")`, `draft_action(action="list")` → `list_drafts`, replacing bare reference verbs with `reference_action(...)`), and adding `pipeline_action` + `run_quality_checks` quick guides.
  - Added `compact_tool_hint()` in `tools/_shared/guidance.py` and updated `build_startup_guidance()`, `validate_concept`, `run_meta_learning`, `writing_gates.py`, `reference/manager/save.py`, `pipeline_gate/_doctor.py`, and `workspace_state_manager/_recovery.py` to emit compact facade hints when `MEDPAPER_TOOL_SURFACE=compact`.
  - Updated all 9 bundled subagent definitions (`.github/agents/*.agent.md`, regenerated into `plugins/med-paper-assistant/agents/*.md` and `vscode-extension/agents/`) to use compact facade actions and valid `draft_action(action="read", filename=...)` parameters.
  - Added fuzzy `"Did you mean ...?"` + schema-hint error formatting (`format_unsupported_action_error`) across all compact facades, and inlined the top 3 auto-hook findings directly into `draft_action`'s post-write summary.
  - Refactored `reference/facade.py` and `project/crud/create.py`, reducing `code-quality-authority.json` exceptions from 102 to **99**.

### Fixed

- **`report_tool_progress` crash outside request context**: guarded `ctx.report_progress(...)` against `(ValueError, RuntimeError)` so `run_quality_checks(action="writing_hooks")` and other progress-reporting tools never fail when called in-process or without an active progress token.
- **Section-aware `writing_hooks`**: `run_quality_checks(action="writing_hooks", draft_filename=...)` now targets a specific section draft and falls back to existing `drafts/*.md` files when `drafts/manuscript.md` has not yet been assembled.
- **`reference_action(action="analysis_save")`**: now accepts `usage_sections` as either a comma-separated string or a `list[str]` and recognizes the `save_analysis` alias.
- **`project_action(action="create")`**: now rejects empty/whitespace `name` with an actionable error instead of silently creating an `untitled` project.
- **Lifecycle hook compact parity & `development`-mode noise**: `pre_tool_guard.py` now intercepts `reference_action(action="save_agent")`, `post_tool_check.py` matches compact `draft_action`/`reference_action`/`validation_action` calls across Copilot and Antigravity namespaces, `prompt_analyzer.py` suppresses manuscript/wiki workflow banners in `development` mode and on repo/architecture meta-questions, and `antigravity_dispatch.py` deduplicates unchanged `PreInvocation` prompts per conversation.
- **VSIX isolated install smoke resilience**: added a 60s timeout and bounded retry on transient Electron SIGABRT (exit 134) shutdown crashes in `vscode-extension/scripts/install-smoke.cjs` while still requiring a genuine exit-0 verification.

## [1.1.1] - 2026-11-26

### Added

- **Google Antigravity native integration** (App / IDE / CLI):
  - `scripts/build_agent_plugin.py` now emits Antigravity-native `plugins/med-paper-assistant/mcp_config.json` (6 pinned `uvx` MCP servers with `MEDPAPER_TOOL_SURFACE=compact` and `CGU_PROVIDER=passthrough`), `plugins/med-paper-assistant/rules/AGENTS.md`, and 9 converted Antigravity subagents under `plugins/med-paper-assistant/agents/*.md`, alongside `.agents/plugins.json` and `.agents/skills.json` for zero-config repository discovery without duplicate skills.
  - Added `.agents/hooks.json` and pure-stdlib fail-open `scripts/hooks/antigravity_dispatch.py` bridging Antigravity `SessionStart`, `PreInvocation`, `PreToolUse`, `PostToolUse`, and `Stop` events onto `copilot_hook_guard` and `mdpaper_hooks`, plus `run_command`/`write_file`/`toolCall` payload support in `scripts/copilot_hook_guard.py`.
  - Added `tests/test_antigravity_hooks.py` and expanded `tests/test_agent_plugin.py` to enforce Antigravity plugin/MCP/agent/rule contracts and `AGENTS.md` <= 24,000 bytes.
- **Foam 0.47 modularization & read-only Foam MCP**:
  - Split `foam_settings.py` into `infrastructure/services/foam_graph_views.py` and `shared/foam_queries.py` (sandboxed Foam 0.47 `jexl` frontmatter queries and `.foam/queries/medpaper-*.yaml` Smart Folders), reducing `code-quality-authority.json` exceptions from 105 to 102 and syncing the VSIX bundled mirror.
  - Added `vscode-extension/src/foamMcp.ts` and `node_integrations.foam` in `mcp-integration-lock.json` to register the official read-only `foam-cli@0.47.0 mcp` graph server when `npx` is on `PATH`, covered by `foamMcp.test.ts` and `test_mcp_integration_lock.py`.

### Changed

- **Critical-only push/PR CI + full local pre-commit/pre-push + targeted dev testing**:
  - Push/PR runs of `.github/workflows/ci.yml` now execute critical gates only (`ruff check`, `bandit`, tool-surface/plugin drift, critical `contract|mcp|smoke` pytest, MCP boot, compact greedy smoke, VSX bundle/compile/test, dashboard build, docs link/nav check).
  - Non-critical and heavy checks (`ruff format`, `mypy`, `vulture`, code-quality ratchet, `check_consistency`, companion skill drift, full fast pytest, full 118-tool greedy smoke, VSX `validate`/eslint, dashboard lint, Prettier Markdown) live in `.pre-commit-config.yaml` (`pre-commit` / `pre-push`, 33 hooks) and still run on weekly schedule, `workflow_dispatch`, and `release.yml`.
  - `scripts/ci_changed_areas.py` keeps branch-protection required check names intact while triggering `markdown` only on `docs/`/`mkdocs.yml` and running cross-platform smoke only on OS-sensitive changes (including `.agents/hooks.json`) or scheduled/manual/release runs.
  - Documented targeted-only development testing in `AGENTS.md`, `CONTRIBUTING.md`, `.github/copilot-instructions.md`, and `docs/wiki/development-and-release.md`.
- Compacted `AGENTS.md` from 24,021 bytes to ~20.4 KB so Antigravity loads the full rule file without hitting its 24,000-byte per-file cap.
- Removed duplicated implementations without changing behaviour:
  - The three per-module manuscript guards (`_guard_editing_tool`, `_guard_writing_tool` and the inline guard in `validate_concept`) and the citation guard now share `guard_manuscript_tool()` in `interfaces/mcp/tools/_shared/project_context.py`.
  - The content-integrity inspection had parallel copies in the application and infrastructure layers. Both now delegate to `domain/services/content_integrity_inspection.py`, which removes about 210 lines.
  - The DOCX and PDF export smoke checks now share a result builder.
  - The Foam note indexers now share a markdown-page iterator.
- Removed seven `test_base_has_*` tests that the set-equality check in `test_all_domain_paper_types_present` already covers.

### Fixed

- `check_consistency.py` now runs in CI. Before this release it existed only as a local script, so drift between documented and actual repository counts could reach `master`.
- `scripts/greedy_mcp_tool_smoke.py` no longer counts the export hard gate's `review loop not completed` response as a tool failure. A fresh smoke project has no completed review rounds, so the gate correctly refuses the export. The smoke now records this as an expected precondition, as it already did for `pandoc not available`. The false failure only appeared on machines with pandoc installed, which CI runners don't have, so it surfaced locally but never in CI.
- README and README.zh-TW now list 29 pre-commit hooks, up from 16.

- Release workflow: the VS Marketplace publisher is built from the vsce v4.1.0 release commit (stable OIDC publishing, Marketplace CI-provider header), with `@azure/identity` pinned to 4.14.1 inside vsce's `^4.13.2` range so the `npm audit --audit-level=high` gate passes without weakening it (GHSA-xcx6-jx8p-x3h5 in `@azure/msal-node` 6.0.1). A contract test keeps the publisher SHA-pinned and audited after every dependency pin. The v1.1.0 VS Marketplace listing is still pending: PyPI and the GitHub Release (with the VSIX) are published, while the Marketplace publish needs either a renewed `VSCE_PAT` for `marketplace-recovery.yml` or a Marketplace trusted-publishing policy for `release.yml`.

## [1.1.0] - 2026-11-04

### Added

- A portable [Agent Plugins](https://agent-plugins.org/) package in `plugins/med-paper-assistant/`, generated by `scripts/build_agent_plugin.py`. It includes:

  - The compact `mdpaper` server and the five companion MCPs, all launched through pinned `uvx` sources.
  - 25 research skills and 9 Copilot agents.
  - Marketplaces for Copilot and Claude Code (`.claude-plugin/marketplace.json`) and for Codex (`.agents/plugins/marketplace.json`).

  CI and the release workflow run `build_agent_plugin.py --check`, and `scripts/bump-version.sh` regenerates the manifests.

- The VS Code extension contributes its 14 bundled skills, 9 agents and 13 prompt files natively through the `chatSkills`, `chatAgents` and `chatPromptFiles` contribution points (VS Code 1.109+), so they are available right after installation without copying files into the workspace.

  - Each entry has a per-asset `when: "!mdpaper.workspaceAsset.<type>.<name>"` clause. The extension sets these context keys on activation, after Setup Workspace and on workspace-folder changes, so a workspace copy (`.claude/skills`, `.github/skills`, `.agents/skills`, `.github/agents`, `.claude/agents` or `.github/prompts`) always hides the bundled duplicate.
  - `scripts/bundle-assets.cjs sync` generates the entries from `bundle-manifest.json`, and `bundle:check` fails when `package.json` drifts.
  - On 1.109+ the activation reminder only counts missing support docs/files. Older VS Code (the engine floor stays `^1.101.0`) ignores the new contribution points and keeps the workspace-copy flow.
  - The `MedPaper: Setup Workspace` command now returns its promise, so callers that execute the command wait for it to finish.

- Explicit workspace binding, because MCP roots are deprecated (SEP-2577) and Agent Plugins clients start servers inside the plugin package:
  - `workspace_state_action(action="bind", workspace_dir=...)` (alias `set_workspace`) and `get_workspace_state(workspace_dir=...)` point the running server at an absolute research folder.
  - The bound root takes precedence over `MEDPAPER_BASE_DIR` and `CLAUDE_PROJECT_DIR` for the rest of the session. It rebinds the shared `ProjectManager` in place, resets the workspace-state manager and moves tool telemetry to the new `.audit/`.
  - Relative, missing, non-directory and plugin-package paths are rejected without changing the current root.
  - Every `get` response now includes `workspace: {root, source, binding_hint}`. The source is `bound`, `env:<NAME>`, `plugin_data` or `cwd`, and the hint suggests binding when the server fell back to plugin data or a cwd without `projects/`.
  - No tool was added, so the surface stays at 118 full / 12 compact tools.

### Changed

- The `auto-paper` skill now follows Agent Skills progressive disclosure. `SKILL.md` drops from 2218 to 287 lines and keeps the pipeline overview, hard gates, non-negotiable rules and a "read this when …" index. Per-phase procedures, hook catalogues, the cross-tool orchestration map, checklists and lessons learned move to 19 topic files under `.claude/skills/auto-paper/references/`, each at most 400 lines. The agent plugin and the VS Code extension now ship each skill's `references/` alongside its `SKILL.md`. Workspace setup copies missing reference files, and `/autopaper` loads `SKILL.md` together with its references.
- The `.github/hooks/mdpaper-lifecycle.json` hooks are now implemented in stdlib-only Python (`scripts/hooks/copilot/mdpaper_hooks/`, one module per hook) and run in-process from `hook_dispatch.py`. They no longer need Git-for-Windows bash or `jq`; previously, on hosts without `jq`, every lifecycle hook was a silent no-op. The `*.sh` scripts are now thin POSIX shims that `exec` the dispatcher, so there is a single implementation. Any hook exception is appended to `.github/hooks/_state/hook_errors.jsonl` and answered with `{"continue": true}`, and the dispatcher still always exits 0. The Git-bash fallback was removed because the shims call back into the dispatcher. The literal `\n` sequences that the shell versions printed in the PreCompact, SubagentStart and Stop messages are now real newlines. `tests/test_copilot_lifecycle_hooks_py.py` covers each hook.
- A new `.gitattributes` forces LF endings for `*.sh`, so the POSIX hook shims keep working in Git Bash checkouts that use `core.autocrlf=true`. `.gitignore` now excludes harness assets that companion VS Code extensions install into the workspace: `.cline/`, `.clinerules/`, `.codex/`, `.asset-aware-mcp/`, the pubmed-search `copilot-tool-policy.json` and `pipeline-enforcer.json` hook files with their `scripts/hooks/copilot/*` runtimes, and the companion `.github/agents/*.agent.md` files.
- Converted the legacy `.github/{architect,ask,code,debug}.chatmode.md` files, which VS Code never loaded from that location, into custom agents named `.github/agents/dev-*.agent.md`. Their deprecated tool lists were removed.
- The README now covers GitHub Copilot (VS Code/CLI) and Cline setup alongside Claude Code, Codex and OpenClaw.
- Updated the companion MCP pins in `mcp-integration-lock.json` and every place that mirrors them (submodules, `.vscode/mcp.json`, `scripts/migrate_mcp_json.py`, the agent plugin, and the VSIX `mcpIntegrationPackages.ts`):

  | Companion     | New pin                     | Surface (tools / prompts / resources) |
  | ------------- | --------------------------- | ------------------------------------- |
  | asset-aware   | v1.4.1                      | 30 / 0 / 4                            |
  | pubmed-search | v0.8.0                      | 41 / 9 / 14                           |
  | CGU           | v0.9.0                      | 11 / 4 / 5                            |
  | zotero-keeper | v0.10.0-ext (package 2.4.0) | 50 / 0 / 6                            |

  draw.io is unchanged. asset-aware v1.4.1 also stops its VS Code extension from installing harness files into workspaces.

- **Breaking, CGU 0.9.0:** CGU replaced its 21-tool surface with 11 `cgu_*` tools and removed the `cgu.server` module.
  - `deep_think` and `generate_ideas` become `cgu_diverge` plus `cgu_ideas`, `spark_collision` becomes `cgu_diverge(action=collide)`, and `check_novelty` becomes `cgu_ideas(action=measure)` or `cgu_judge`.
  - Managed launchers now run the `cgu-server` entrypoint with `CGU_PROVIDER=passthrough`, so no extra LLM is needed. Skills, agents, prompts and docs use the new tool names.
  - `scripts/migrate_mcp_json.py` rewrites the old `python -m cgu.server` launcher, drops the obsolete `CGU_THINKING_ENGINE`, `CGU_LLM_PROVIDER` and `CGU_USE_LLM` variables, and upgrades the previous zotero-keeper archive pin.
  - Low-novelty concept validation reports now recommend `cgu_diverge(action=anti_typical) + cgu_judge` instead of the removed `deep_think`.
- **Breaking, pubmed-search 0.8.0:** `parse_pico` was replaced by `validate_pico_plan`, where the agent supplies P/I/C/O and the tool returns a runnable PICO pipeline. `get_session_log` and `manage_pipeline` were removed, and `read_session`/`read_research_chronicle` take a `request={...}` envelope, for example `read_session(request={"action":"pmids"})`. Skills, agents, prompts, server instructions, the extension chat help and the README use the new calls.
- The 10 PubMed skills in `.claude/skills/` (`pubmed-*` and `pipeline-persistence`) are now verbatim copies of the skills shipped by the pinned pubmed-search plugin. `scripts/sync_companion_skills.py` refreshes them, and CI and the release workflow run it with `--check` so vendored skills cannot drift from the pinned MCP surface again.
- Split the oversized modules into cohesive packages while keeping every import path and the MCP tool surface (names, schemas, descriptions and registration order) unchanged. Code-quality ratchet exceptions dropped from 388 to 108, and every module produced by the split is under 400 lines. Two latent crashes surfaced by the split are fixed: hook C12 now treats a `null` citation-decision file as empty, and the concept validation report no longer fails when `cgu_recommendation` is `None`. The second wave was checked with differential old-vs-new runs (zero mismatches) in addition to the unchanged test suite.

  | Area        | Old module                                                                                                 | New package                                                           |
  | ----------- | ---------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
  | persistence | `reference_manager.py` (≈3.5k lines)                                                                       | `reference_manager/` mixins composed in `_manager.py`                 |
  | persistence | `pipeline_gate_validator.py`                                                                               | `pipeline_gate_validator/`, one module per phase                      |
  | persistence | `writing_hooks/_post_write.py`, `_manuscript.py`, `_section_quality.py`, `_precommit.py`, `_constants.py`  | subpackages, one module per hook family                               |
  | persistence | `domain_constraint_engine.py`, `meta_learning_engine.py`, `review_hooks.py`                                | packages of the same name                                             |
  | persistence | `data_artifact_tracker.py`, `autonomous_audit_loop.py`                                                     | packages of the same name (models, validation, persistence, report)   |
  | persistence | `project_manager.py`, `checkpoint_manager.py`, `workspace_state_manager.py`                                | mixin packages; singletons stay in `__init__`                         |
  | services    | `concept_validator.py`                                                                                     | `concept_validator/`                                                  |
  | services    | `drafter.py`, `citation_assistant.py`                                                                      | mixin packages of the same name                                       |
  | application | `export_pipeline.py`                                                                                       | `export_pipeline/` (ports, inputs, bibliography, exporters)           |
  | MCP tools   | `project/{crud,settings,library_notes,facade}.py`, `reference/manager.py`                                  | packages with module-level handlers bound through `tools/_binding.py` |
  | MCP tools   | `review/{pipeline_gate,audit_hooks,facade,formatting,medrxiv_screening}.py`                                | packages                                                              |
  | MCP tools   | `draft/writing.py`, `draft/editing.py`, `analysis/figures.py`, `export/pandoc_export.py`, `export/word.py` | sibling helper modules                                                |

### Fixed

- Made the `PreToolUse` mode guard fail-open and fast: `.github/hooks/mode-guard.json` now runs `scripts/hooks/copilot/mode-guard.{ps1,sh}`, which calls the project `.venv` Python directly instead of `uv run`. Before this fix, a `uv.lock` re-resolve or a locked `.venv` made every hook invocation time out, which denied **all** agent tools. Malformed hook payloads and guard exceptions now always return `{"continue": true}`.
- The mode guard now understands Copilot CLI payloads (`toolName`/`toolArgs`, including JSON-string args) and checks the `powershell`/`bash`/`shell` terminal tools as well as `run_in_terminal`.
- Fixed locale-dependent text I/O that crashed on Windows hosts with CJK code pages (cp950/cp936/cp932). Every `read_text`/`write_text`/`open`/`subprocess(text=True)` call in `src`, `scripts`, and `tests` now passes an explicit UTF-8 encoding, and `tests/test_text_encoding_guard.py` keeps it that way. CLI scripts that print emoji no longer crash on legacy consoles.
- `import_local_papers` now accepts native Windows absolute paths that are inside the workspace. It still rejects UNC, drive-relative, and alternate-data-stream paths, and anything outside the workspace. The path resolver moved to `shared/path_guard.resolve_local_import_path`.
- The MCP round-trip tests now spawn `sys.executable` instead of whichever `python` is on `PATH`.
- Chat hooks no longer steal VS Code window focus on Windows. `.github/hooks/mdpaper-lifecycle.json` ran `./scripts/hooks/copilot/*.sh` directly. Windows resolved those through the `.sh` file association (`git-bash.exe`), which opened a mintty window on every prompt and tool call. Every hook entry now has an explicit `windows` command that runs `scripts/hooks/copilot/hook_dispatch.py` under `pythonw.exe`, which never creates a console window. The dispatcher calls Git's console `bash.exe` with `CREATE_NO_WINDOW` and fails open. POSIX commands now call `bash` explicitly. `tests/test_hook_dispatch.py` guards against regressions.
- Copilot agent-host hooks (Copilot CLI semantics, used by VS Code's Copilot harness) no longer open VS Code tabs or block tool calls on Windows. In repository hook files that runtime ignores the `windows` key and copies `command` into PowerShell. There a bare `*.sh` path went through the `.sh` file association, which opened editor tabs. `bash` also resolved to WSL's `System32\bash.exe`, which exited with code 1, so the fail-closed `preToolUse` hook denied tool calls. Every entry now has an explicit `powershell` command that runs `hook_dispatch.py` under the repository `.venv` `pythonw.exe` and always ends with `exit 0`. Every entry also has a `bash` command for POSIX and the cloud agent, and `timeoutSec`. `mode-guard.json` now declares `version: 1`. The dispatcher always exits 0 and expresses decisions only through stdout JSON.
- The workspace root is now resolved in one place (`shared/workspace_root.py`), in this order: `MEDPAPER_BASE_DIR`, then `CLAUDE_PROJECT_DIR`, then the current directory. When an Agent Plugins client starts the server inside the plugin package, it uses `${PLUGIN_DATA}/workspace` instead, so user projects are never written into a plugin package that may be replaced on update.
- Citation and reference integrity (audit DOM-1/2/3/12/15):
  - Statistical parentheticals such as `(95% CI ...)` are no longer mistaken for reversible citation markers.
  - `insert_citation`, `sync_references`, `create_draft` and draft compilation keep content after the References section (appendices, supplementary notes) and no longer duplicate headings or rules. The split logic lives in `domain/services/references_section.py`.
  - Zotero and other non-PMID citation keys are resolved through `domain/services/reference_key_resolution.py`. Unresolved PMIDs are flagged instead of becoming "Unknown title".
  - `ReferenceId` folds non-ASCII author names and handles a missing year or last name.
- Writing hooks no longer pass by accident (audit DOM-4 to DOM-13):
  - Section word counts include subsections and merge duplicate headings (`writing_hooks/_section_tree.py`).
  - C3 treats Methods values as the source of truth and ignores thousands separators and subgroup counts (`_n_values.py`).
  - C7b no longer counts an empty filename or caption, or a bare "Figure" mention, as a placement (`_asset_manifest.py`).
  - C7a, C7b and C7d report corrupt manifests and plans instead of passing.
  - A4 and C12 accept hyphenated and Zotero citation keys.
  - C9 treats only labelled appendices as references.
  - The word counter counts CJK characters individually and numbers with separators as one token.
- Persistence safety (audit PERS-1 to PERS-15):
  - JSON and YAML state is written atomically. Corrupt or non-object files are quarantined instead of being silently replaced with empty state (`persistence/state_io.py`).
  - A corrupt constraint ledger is no longer reported as converged. Severity only escalates, and invalid status transitions are rejected.
  - The library-wiki mode no longer auto-passes Phase 2.1.
  - Pipeline gates tolerate null or non-dict journal profiles and manifests.
  - `complete_round` rejects invalid scores.
  - Re-pausing keeps the original draft hashes, and resuming without a pause state no longer raises.
  - Exploration conversion rejects unsafe slugs and never leaves a partial target.
  - The reference manager logs corrupt metadata instead of printing to stdout, and skips non-reference directories.
- MCP tool interfaces (audit IFACE-1 to IFACE-15, DOM-8/14):
  - Failure strings become proper MCP tool errors (`isError`) at the server boundary (`_shared/tool_errors.py`, `_shared/path_errors.py`). The greedy MCP smoke classifies these tool-reported `❌` errors as precondition or error. Only unhandled exceptions count as broken.
  - Opening VS Code no longer blocks the server and reports a missing `code` CLI.
  - CSL and reference-doc paths must stay inside the workspace. Unknown CSL names, Pandoc timeouts and non-zero exits produce explicit errors (`services/pandoc_runner.py`).
  - `source_dir` is confined to the workspace. Backslashes count as path separators on every OS, so `..\outside` is rejected on Linux and macOS as well as on Windows.
  - An existing `journal_profile` is not overwritten without confirmation.
  - `materialize_concept` keeps the caller's source notes.
  - Library-note tools return clean errors for case conflicts and path traversal, and read-only tools no longer create directories.
  - YAML escaping prevents key injection.
  - An unknown tool surface logs a warning.
  - The analyzer handles NaN pairs, NaN groups and non-finite p-values.
- The VSIX install smoke now looks for CGU 0.9's `cgu/interfaces/mcp/server.py` entry point instead of the removed `cgu/server.py`. A regression test checks every bundled path the smoke requires against the committed bundle on each CI run, not only at release time.

## [1.0.3] - 2026-09-01

### Added

- Added a technical Phase gate contract covering every code phase (`0`, `1`, `2`, `2.1`, `3`, `4`, `5`, `6`, `6.5`, `7`, `8`, `9`, `10`, and `11`) with the implemented hard gates, workflow obligations, advisories, and concrete repair paths.
- Added a documentation contract test derived from the validator's phase authority so new or changed code phases must remain represented in both the design contract and the human-facing website.

### Changed

- Rewrote the public research-pipeline page in plain language around what each stage produces, what actually blocks progress, how to repair a failure, and which decisions still require human judgment.
- Aligned the Auto-Paper skill, guide, design documents, README files, roadmap, and website navigation with the same Phase gate vocabulary and the implemented C5/C6/C7a/C7b/C7d/R6 responsibilities.

### Fixed

- Removed documentation overclaims around Phase 4 approval coverage, Phase 6 unresolved-critical enforcement, Phase 8 formatting and citation-budget enforcement, and a nonexistent Phase 11 completion marker.
- Clarified validator messages so recorded section approvals may come from manual review or an audited autopilot path, without changing the underlying enforcement behavior.

## [1.0.2] - 2026-09-01

### Changed

- Upgraded the frozen Python environment to stable MCP SDK 2.1.1 and current compatible dependencies, including `c2pa-python` 0.37.8 and the revalidated detection-only `remove-ai-watermarks` 0.36.0 adapter; refreshed compatible VSIX/dashboard dependencies and aligned source builds with the CI Node.js 24 baseline. The dashboard stays on ESLint 9.39.5 until the current Next.js plugin stack supports ESLint 10 without runtime failures.
- Grouped tests with contract, MCP, smoke, integration, and slow markers plus a concise execution guide.

### Removed

- Removed obsolete print-only/manual tests, standard-library round-trip tests, and a synthetic dictionary shape check that could pass without exercising production behavior.

### Fixed

- Made release archive verification reuse a successful canonical CI job only when its workflow path, branch, commit SHA, job name, status, and conclusion all match; the release still runs the five exact-archive smokes locally when that fail-closed evidence is unavailable, avoiding redundant GitHub codeload throttling without weakening the gate.
- Moved the Vitest config to native ESM and kept that source-only config out of the packaged VSIX.
- Aligned release-prep guidance with the executable CI authority: coverage remains reported, while release gates prioritize behavioral, protocol, security, packaging, and integration evidence instead of encouraging artificial unit-test inflation.

## [1.0.1] - 2026-08-17

### Added

- Added a fail-closed Marketplace recovery workflow that verifies the annotated tag, GitHub Release asset identity and SHA-256, isolated VSIX installation, publisher identity, PAT validity, and final Gallery digest before accepting a manual recovery publication.
- Added adversarial receipts and negative smoke coverage for content-integrity tampering, renamed raster files, decompression-bomb dimensions, missing detector capabilities, detector exceptions, incomplete DWT probes, untrusted metadata labels, and source-byte mutation.
- Added Ed25519 verification for exceptional human-approval receipts; trusted public keys come only from host process configuration, unsigned v2 receipts are rejected, and no signer or private-key path is exposed to MCP tools.
- Added a shrink-only 400/300/50 code-quality authority, high-confidence vulture gate, and exact archive initialize/list/call smokes for all five managed MCP integrations.

### Changed

- Replaced the aggregate watermark-package inspection path with deterministic, offline, per-detector registered-visible and open DWT-DCT checks. The pinned package remains detection-only in this project: originals and provenance are preserved, no removal API is called, and no cleaned derivative is written.
- Updated direct Python and Node dependencies within supported constraints, including MkDocs Material 9.7.7, and aligned the VSIX runtime/type contract with the first VS Code MCP provider API release (`^1.101.0`).
- Pinned every GitHub Action to an immutable reviewed commit, upgraded the action runtimes, disabled unsafe release caching, and made the strict zizmor audit free of unhandled findings.
- Aligned CGU and Draw.io package license metadata with their Apache-2.0 repositories and refreshed the immutable integration revisions.

### Fixed

- Fixed content-integrity receipt trust so insertion re-runs all read-only adapters against the current bytes and rejects downgraded C2PA, MIME, visible-watermark applicability, detector-completion, or gate fields; raster uncertainty still requires documented review.
- Fixed the compact analysis facade so raster watermark review evidence reaches the insertion gate, while raw asset-controlled metadata can no longer be reflected into agent-facing output as instructions.
- Fixed Phase 2, 2.1, 3, and 7 gates so duplicate or incomplete evidence, fabricated artifact receipts, serialized score/verdict edits, stale manuscript/concept hashes, and unsigned completion overrides cannot unlock later phases.
- Fixed the persistence-layer live inspection path to preserve the DDD dependency direction instead of importing the Application layer dynamically.

### Removed

- Removed five confirmed zero-reference legacy symbols, two no-op VSIX lifecycle commands, two unread settings, and mutable VSIX runtime-install paths; the remaining 391 declared size exceptions are visible debt that the new ratchet forbids from growing.

## [1.0.0] - 2026-08-17

### Added

- Added an immutable five-integration MCP lock for Asset-Aware, PubMed Search, CGU, Draw.io, and Zotero Keeper, with SDK2-only source contracts and direct plus real-stdio smoke tests.
- Added release gates for the exact Zotero/Draw.io archive installs, compact and full MCP surfaces, Python artifacts, VSIX bundle parity, and cross-platform server boot.
- Added a compact `reference_action` facade while keeping provenance-sensitive `save_reference_mcp` directly addressable; the default surface is now 12 tools and the advanced surface remains 118 tools.
- Added a fail-closed PubMed verification chain with typed attestations, canonical payload hashes, exact PMID matching, trust-preserving domain conversion, and persisted provenance receipts.
- Added a MkDocs Material GitHub Pages wiki with 35 navigable pages, native Mermaid diagrams, eight accessible SVG assets, topic-oriented navigation, bilingual full-text search, responsive layouts, and light/dark themes.
- Added a least-privilege Pages workflow that validates source contracts, performs a strict locked build on pull requests, and deploys the `master` artifact through GitHub's Pages actions.
- Added documentation contract tests for orphan pages, local links, Mermaid/SVG coverage, SVG accessibility, legacy-site removal, and build-before-deploy workflow ordering.
- Added a platform-neutral evaluation contract that separates solve from score and requires evidence locators, stage budgets, source-dominance checks, frozen positive/negative fixtures, and reproducible release evidence.
- Added an academic-agent benchmark roadmap grounded in primary project and paper sources, with explicit adoption boundaries, failure taxonomy, fixture families, and milestone gates.
- Added read-only content-integrity receipts with before/after SHA-256, MIME identity, optional `c2pa-python` provenance validation, conservative visible-watermark review signals, and insertion gates. The workflow preserves originals and intentionally provides no automatic watermark-removal tool.
- Added `CITATION.cff` and `CODE_OF_CONDUCT.md`, and replaced the placeholder security address and stale support/dependency claims with GitHub private advisory reporting and an honest security-practice inventory.

### Changed

- Updated the Python, dashboard, VSIX, and integration dependency locks; the supported MCP runtime is now official MCP SDK 2.x throughout the root package and every managed integration.
- Rebuilt the academic-writing harness around auditable evidence intake, output profiles, evaluation contracts, review loops, constraint-ledger convergence, human checkpoints, and autonomous multi-round execution.
- Refactored the dashboard's asynchronous React state around keyed request state and cancellation, and brought both Node production dependency trees to zero reported npm audit vulnerabilities.
- Made Marketplace runtimes reproducible: the core package is pinned to the VSIX version and every managed external MCP server runs from an immutable SDK2 revision rather than a PATH binary or floating package.
- Replaced the dependency-free card index and generated 13-page manifest with the public `u9401066.github.io/med-paper-assistant` wiki, including architecture, pipeline, evidence, output-profile, quality, workspace, MCP, visual-atlas, and release-operations guides.
- Updated the existing product, architecture, and Auto-Paper SVGs from VS Code-only and legacy phase wording to the cross-agent, 118-full/12-compact, auditable workspace model.
- Migrated the runtime contract to MCP SDK 2.x only, removed legacy v1 fallback expectations, and defined compact/full initialize, discovery, progress, elicitation fallback, cancellation, and shutdown smoke coverage.
- Reframed legacy “Anti-AI” language as style/authorship-integrity signals: the checks target specificity, consistency, evidence, and disclosure, not detector evasion or authorship classification.
- Made Phase 4 mode-aware (manual researcher approval or audited autopilot review) and restored Phase 6.5 to its canonical evolution-baseline role rather than an asset gate.
- Applied the repository description, five research-governance topics, and 15 structured workflow labels on GitHub; documented the remaining ruleset, security-update, wiki, and publishing governance decisions separately.

### Removed

- Removed MCP SDK1 and FastMCP launch paths, the Draw.io npm SDK1 fallback, activation-time floating upgrades, arbitrary pre-installed runtime reuse, fuzzy third-party provider suppression, and verified dead helper functions.

### Fixed

- Fixed `save_reference_mcp` so an unverified, malformed, source-mismatched, or PMID-mismatched PubMed envelope can never be promoted to VERIFIED; forged transport fields are stripped from ordinary agent saves.
- Fixed Git worktree detection in Hook G9, cross-project analyzer state leakage, compact-facade smoke defaults, project-file API handling, figure integrity receipts, and bundled source drift.
- Fixed release automation to checkout the requested tag, include recursive submodules, use VS Marketplace OIDC trusted publishing, attach Python and VSIX artifacts, and fail on exact version-surface or integration-smoke drift.

## [0.9.0] - 2026-07-14

### Added

- Added a platform-neutral academic-writing contract with native entrypoints for Claude Code, Codex, and OpenClaw, including proposals, project closeout reports, student papers, preprints, and safe exemplar-paper roles.
- Added cross-agent contract tests for skill frontmatter, discovery paths, extended output coverage, exemplar anti-copy boundaries, and portable MCP configuration.
- Added a dependency-free shared JSONC parser with URL, escaped-string, block-comment, trailing-comma, and invalid-input coverage.
- Added an external-project benchmark covering selected mechanisms from PaperQA, STORM, AI-Scientist-v2, and Quarto.
- Added six code-enforced formal output profiles: research proposals, project closeout reports, student papers, conference papers, theses/dissertations, and arXiv/repository preprints. The domain now exposes 13 profiles and `DomainConstraintEngine` enforces 110 base constraints.
- Added complete concept templates, profile-specific writing order, MCP selection schema, type-aware concept requirements, and cross-layer contract tests for every formal output.
- Added `.audit/exemplar-usage.yaml` and `project_action(action="exemplar_usage")` so structure/method/reporting/argument/style calibration is auditable while evidence eligibility, citation credit, and verbatim copying remain code-enforced false.
- Added static DDD dependency tests, a 118-tool greedy MCP smoke ratchet, legacy-reference migration coverage, and a dependency-free documentation website with a validated 13-page manifest.
- Added production architecture and output-profile documentation with native Mermaid diagrams for the cross-agent runtime, evidence, audit, DDD, and release flows.

### Changed

- Integrated upstream v0.8.0, including the 118-tool constraint ledger, article-type-aware hook applicability, adversarial harness, DOI validation, shared slug/YAML helpers, and pinned PubMed Search 0.5.9 / Asset-Aware 0.6.30 / current CGU submodules.
- Updated the repository skill authority from 26 to 38 and repaired five legacy skills with missing or invalid YAML frontmatter.
- Upgraded the VS Code extension toolchain to ESLint 10 flat config, typescript-eslint 8.64, VSCE 3.9, Vitest 4.1, and current compatible lockfile dependencies; `npm audit` now reports zero vulnerabilities.
- Refreshed Python lockfile dependencies within declared constraints, including APScheduler 3.11.3, Toons 0.7.0, and tzlocal 5.4.4.
- Made `domain.paper_types` the canonical output taxonomy for UI and hook applicability; conference papers, theses/dissertations, and preprints now run the empirical B8/B11/B16 checks while non-empirical formal outputs record auditable skips.
- Replaced Application-to-Infrastructure imports in project creation and export with application-owned Protocol ports, used the domain `Reference.to_csl_json()` conversion, and exposed public Pandoc adapter methods while preserving compatibility aliases.
- Made concept validation dynamically resolve required sections by output profile, skip novelty scoring where novelty is not part of the contract, and isolate cache entries by enabled validation modes.

### Fixed

- Fixed meta-learning coverage drift by replacing legacy `C7` with `C7a`/`C7b`/`C7d` and adding missing A3c/C14 telemetry IDs; the 79 documented checks now map explicitly to 64 meta-learning hook IDs.
- Fixed JSONC parsing that treated `http://` content inside strings as line comments in MCP and Foam settings.
- Isolated the default test workspace so fast and integration suites no longer rewrite the repository `.mdpaper-state.json`.
- Changed tool-surface authority counting to use tracked/staged skills, preventing local generated skills from producing false release failures.
- Removed unused extension imports/parameters and a type-only runtime constant exposed by the restored lint gate.
- Fixed greedy smoke data fixtures so variable-detection tools receive isolated CSV inputs and the entire 118-tool surface executes instead of stopping early.
- Fixed reference-analysis updates for legacy workspaces whose metadata predates `unique_id`; the known reference directory now migrates the identifier before centralized persistence.
- Converted the deprecated `download_pdf` compatibility parameter from a dead variable into explicit deprecation telemetry pointing to asset-aware ingestion.
- Regenerated the extension lockfile with npm 11 so clean Node 24 runners include required optional `@emnapi` packages, and normalized tracked Markdown with the CI-pinned Prettier 3.1 formatter.

## [0.8.0] - 2026-06-12

### Added

- Added an article-type-aware applicability layer to the always-on writing harness (`med_paper_assistant.infrastructure.persistence.writing_hooks._applicability`) so genre-specific hooks no longer misfire on manuscripts that lack a statistical Methods/Results structure. The statistical Methods↔Results hooks (B8 data-claim alignment, B11 results-interpretation guard, B16 effect-size reporting) are now gated to empirical paper types (`original-research`, `systematic-review`, `meta-analysis`); for `letter`, `review-article`, `case-report`, and `other` they are recorded as an auditable _not-applicable_ `HookResult` (`passed=True`, `stats.applicable=False`) instead of producing false-positive failures. The common tier (anti-AI, language, word count, citation integrity, wikilinks, paragraph/structure checks) still applies to every type, and the default `original-research` keeps the full legacy hook set unchanged. Adds `WritingHooksEngine.hook_applicability()` for tooling/audit, a single-source applicability matrix, design doc (`docs/design/article-type-aware-harness.md`), and tests (`tests/test_hook_applicability.py`).
- Added a monotonic constraint ledger (`med_paper_assistant.infrastructure.persistence.constraint_ledger.ConstraintLedger`) that models manuscript convergence as a ratchet: problems raised by hooks/reviewers become persistent constraints that can only move to `satisfied` or (with a required reason) `waived`, never silently disappear; convergence is defined as zero open constraints. Includes idempotent `ingest_hook_issues`, auditable transition history, and graceful handling of a corrupt ledger file.
- Exposed the constraint ledger through a new full-surface MCP tool, `constraint_action` (`status`/`add`/`satisfy`/`waive`/`reopen`/`ingest`), bringing the MCP tool surface to **118 full / 22 compact**. Compact-surface clients reach the same ledger via `run_quality_checks(action="constraint_ledger"|"constraint_add"|"constraint_satisfy"|"constraint_waive"|"constraint_reopen")`. The tool defaults to the read-only `status` action so smoke discovery stays side-effect free.
- Added an offline DOI validator (`med_paper_assistant.shared.doi`) and wired it into Hook P7 (reference integrity) so any DOI attached to a cited reference must be syntactically valid (`10.<registrant>/<suffix>`) before the manuscript is finalized; malformed DOIs are now CRITICAL blocking issues while references without a DOI remain acceptable.
- Added a shared `normalize_doi_for_filename` helper in `med_paper_assistant.shared.doi` as the single source of truth for filesystem-safe DOI slugs.
- Added a shared slug module (`med_paper_assistant.shared.slug`) exposing `slugify_name` (project-name slugs that drop punctuation) and `slugify_token` (generic tokens that keep punctuation as hyphen separators) as the single source of truth for the two distinct slug algorithms.
- Added an adversarial / metamorphic verification harness (`tests/test_adversarial_hooks.py`, design in `docs/design/adversarial-verification-harness.md`) that continuously PROVES the quality hooks reject bad input, not just accept good input. Each covered hook (A3 anti-AI, A5 language, A6 overlap, B8 stats alignment, C3 N-value, C4 abbreviation, P7 reference/DOI integrity) has a known-good fixture that must pass and a known-bad mutation that must be caught, plus a coverage ratchet that prevents silently losing adversarial coverage.

### Changed

- Corrected stale documentation that described `DomainConstraintEngine` as covering "3 paper types, 26 constraints" (`AGENTS.md`, `memory-bank/architect.md`); it actually covers **7 paper types** with ~69 structured constraints.
- Consolidated duplicated DOI filename-normalization logic: `ReferenceId._normalize_doi` and `ReferenceConverter._normalize_doi` now delegate to the shared `normalize_doi_for_filename` instead of each carrying an identical regex implementation.
- Consolidated four duplicated slug implementations onto the shared slug module: `Project.generate_slug` and `ProjectManager._slugify` now delegate to `slugify_name`, while `ReferenceManager._slugify` and `FoamSettingsManager._slugify` delegate to `slugify_token` (preserving each call site's exact fallback and dot-handling behavior).
- Consolidated the duplicated `_yaml_escape` one-liner onto a new shared `med_paper_assistant.shared.yaml_escape.escape_yaml_value` helper; `ReferenceManager._yaml_escape` now delegates to it and `library_notes.py` imports it directly. Added `tests/test_yaml_escape.py`, which round-trips escaped values through a real YAML parser to lock in the required backslash-then-quote escape order.

### Removed

- Removed two verified dead private helpers with zero call sites across source, tests, and the bundled mirror: `ReferenceManager._create_foam_alias` and the unused `_insert_line_before` in the legacy DOCX exporter.
- Removed five dead `if True:` scaffolding conditionals (behavior-preserving dedents) left over from earlier refactors in the draft/validation MCP tools (`draft/templates.py`, `draft/writing.py`, `validation/concept.py`), dropping vulture's 100%-confidence dead-code findings from 6 to 1.

### Fixed

- Re-synced the bundled Python mirror (`vscode-extension/bundled/tool/med_paper_assistant`) with source, restoring the v0.7.12 continuity-harness changes in `checkpoint_manager.py` and `pipeline_gate.py` that had not been mirrored, so the bundled-mirror parity test passes again.
- Applied `ruff format` to six tracked files that carried committed formatting drift (`infrastructure/persistence/checkpoint_manager.py` plus five hook/ledger/pipeline test modules) and re-synced the bundled mirror, so the release workflow's `ruff format --check src/ tests/` lint gate passes.
- Re-synced the stale `_capability-index.md` bundle copy (`vscode-extension/prompts/_capability-index.md`) with its `.github/prompts` source so the `vsx-bundle-drift` gate (`npm run bundle:check`) reports all bundled assets in sync.
- Restored Hook C14 (claim-evidence alignment) to the meta-learning coverage set: `MetaLearningEngine.EXPECTED_HOOKS` and the declared C-series count in `scripts/check_consistency.py` had not been updated when C14 was introduced, so the L3 hook-coverage analysis silently skipped C14 and the consistency checker reported a spurious 78-vs-79 mismatch. Docs, code, and tooling now consistently declare **79 checks** and `check_consistency.py` is back to 6/6.

## [0.7.12] - 2026-06-11

### Added

- Added a pipeline continuity harness so paused runs return an explicit auto-resume decision: `CheckpointManager.get_continuity_plan()` and an enriched `resume_from_pause()` now report `auto_resume`, `next_action`, and `reason`, wired into the `resume_pipeline` and `request_section_rewrite` MCP reports.
- Added bounded-autonomy safeguards to the continuity harness: a `MAX_CONSECUTIVE_AUTO_RESUMES` budget forces a periodic human checkpoint, and regression states escalate to a human checkpoint once the regression count exceeds the safe threshold.
- Added a full Phase 0→11 end-to-end lifecycle test (`tests/test_e2e_pipeline_lifecycle.py`) that walks every gate FAIL→PASS in order, plus edge cases for prerequisite skipping, corrupted artifacts, out-of-order execution, regression recovery, and partial review loops.

### Changed

- Extended the pause/resume continuity decision into a single shared helper so the peek (`get_continuity_plan`) and resume (`resume_from_pause`) paths cannot drift, and surfaced the auto-resume status in the checkpoint recovery summary.

## [0.7.11] - 2026-05-19

### Added

- Added release-hardening tests for version parity, README authority counts, least-privilege release permissions, frozen dependency installs, and publish-time security gates.
- Added a VSIX package smoke script plus `test:ci` / `sync-assets:check` package scripts for explicit extension release validation.

### Changed

- Hardened Phase 8-11 gates so later phases now require completed Phase 7 artifacts, resolved citation wikilinks, structurally valid DOCX/PDF exports, Phase 10 D1-D9 `analysis_steps`, and clean final-delivery prerequisites before optional Git provenance checks run.
- Packaged built-in templates/CSL/journal profiles into PyPI wheels and taught runtime template resolution to work from repo, VSIX, and installed-wheel layouts.
- Updated GitHub release workflow to least-privilege permissions, pinned `setup-uv` to 0.10.0, switched release installs to `uv sync --frozen --all-extras`, and added a blocking `lint-security` job before publish/release jobs.
- Synced README / README.zh-TW / bundled instructions / skills to facade-first `project_action`, `draft_action`, `inspect_export`, and `export_document` calls, and refreshed tool counts for the 117 full / 22 compact mdpaper surface plus 46 PubMed and 24 CGU tools.
- Updated project skeletons so manuscript and library-wiki projects both create `.audit/` and expose an `audit` path from project metadata.

### Fixed

- Updated GitHub Actions workflows to Node 24-ready action majors (`checkout@v6`, `setup-node@v6`, `setup-python@v6`, `setup-uv@v7`, artifact actions, `github-script@v9`, and `action-gh-release@v3`) and switched Node jobs to Node.js 24.
- Made the paper pre-commit hook skip silently when no draft files are staged, and limit P-series checks to projects with staged draft files so unrelated release commits no longer print research-draft warnings.
- Fixed remote drift parsing for Git provenance checks so `branch.ab +0 -N` is correctly reported as behind upstream instead of "pushed".
- Fixed `project_action(action="create")` with no workflow argument so the facade preserves the manuscript default rather than passing an empty workflow mode.
- Fixed Phase 8 wikilink resolution for legacy flat `references/*.md` projects and tied Phase 10 audit validation to matching `run_meta_learning` evolution-log provenance.

## [0.7.10] - 2026-05-13

### Changed

- Updated Auto-Paper README, guide, prompt, skill, VSX copy, and visual assets to describe the current 13 main gate checkpoints (`Phase 0-11 + Phase 6.5`) plus the independently validated `Phase 2.1` fulltext/source-material sub-gate.
- Synced upstream MCP integration refs and release counts for PubMed Search MCP 0.5.9 (46 tools), Asset-Aware MCP 0.6.30, CGU upstream master, 117 full / 22 compact `mdpaper` tools, and 79 quality hooks.
- Expanded source/VSX harness parity so bundled skills, prompts, agents, and Python mirrors stay aligned with the repository authoring surface.

### Fixed

- Fixed VSX package validation so it selects the `.vsix` matching `package.json` when older local package files are present.

## [0.7.9] - 2026-04-24

### Changed

- Synced VSIX marketplace README wording and tool-surface authority for the bundled CSL templates shipped with v0.7.8.

## [0.7.8] - 2026-04-24

### Added

- Added `vancouver-superscript.csl` and citation-style aliases for BJA/Vancouver superscript export.
- Added FOAM-compatible citation parsing helpers so manuscript citations, knowledge-base anchors, aliases, and embeds are handled by one shared conversion/audit layer.

### Changed

- Updated DOCX export smoke validation to fail raw citation token leaks (`[@`, `[[`, `]]`) after export.
- Updated project workflow paths so manuscript projects include an explicit `exports/` directory and path mapping.
- Updated review-loop cache keys to use resolved project paths instead of slug-only keys, preventing cross-workspace collisions.

### Fixed

- Fixed Vancouver DOCX/PDF exports leaving raw `[@citekey]` tokens when a CSL alias such as `vancouver-superscript` was requested.
- Fixed hand-written References sections being converted into leaked `[@key]` trailers by stripping References before citation conversion across heading levels.
- Fixed FOAM wiki links such as `![[ref#^block]]`, `[[ref#^block]]`, and `[[ref|alias]]` being mistaken for manuscript citations during export, validation, and C-series audit hooks.
- Fixed workspace state initialization so `get_workspace_state_manager()` honors `MEDPAPER_BASE_DIR` when no base path is passed.

## [0.7.7] - 2026-04-24

### Fixed

- Fixed release CI hygiene after v0.7.6 by applying Ruff import/format cleanup, Prettier Markdown formatting, mypy type narrowing, Bandit-safe DOCX XML parsing via `defusedxml`, and synced VSIX bundle mirrors.

## [0.7.6] - 2026-04-24

### Added

- Added Phase 0 source-material intake via `project_action(action="source_materials")`, producing `.audit/source-materials.yaml` and `.audit/source-materials.md` before literature search or drafting.
- Added agent-readable source-material manifests that mark DOCX/XLSX/PDF/PPTX inputs as `pending_asset_aware` and provide concrete `asset_aware_file_paths` for follow-up ingestion.
- Added Phase 0 gate enforcement for `.audit/source-materials.yaml` so user-provided primary materials cannot be silently skipped.
- Added Hook F4 data-anchor provenance validation so `data_anchors` must cite ready source materials, asset-aware docs, tracked data artifacts, or trusted data files.
- Added `project_action(action="record_asset_ingestion")` to write asset-aware ingestion receipts back into `.audit/source-materials.yaml`.
- Added Hook C14 claim-evidence alignment so strong scientific claims require visible literature, source-material, figure/table, or data-artifact backing.
- Added golden mini-project and external MCP contract smoke tests for the source-material ingestion critical path.
- Added `pipeline_action(action="doctor")` as a one-shot agent diagnostic for 11-phase readiness, external MCP declarations, command availability, and cached gate state.
- Added `inspect_export(action="docx_smoke")` / `inspect_export(action="xml_smoke")` for Phase 9 DOCX XML structural smoke checks before final delivery.

### Changed

- Updated Auto-Paper, repository, Copilot, and VSIX documentation to describe Phase 0 as source-material intake plus journal-profile generation.
- Updated the VSIX Marketplace description and keywords to mention source-material intake and asset-aware workflows.
- Clarified Phase 11 as final delivery with Git provenance optional rather than a hard commit/push requirement.
- Tightened Phase 2.1 so primary source materials that remain `pending_asset_aware` block progression until an ingestion receipt is recorded.
- Refined Hook C14 severity by claim type so novelty, causality, superiority, certainty, and magnitude claims can be triaged separately.

### Fixed

- Fixed the workflow design gap where workspace-root DOCX/XLSX/PDF materials could be missed because asset-aware ingestion was only described for reference full text in Phase 2.1.
- Fixed the GIGO gap where agent/concept-derived or un-ingested source-material values could be copied into `data_anchors` and pass because the manuscript and anchor file were consistently wrong.

## [0.7.5] - 2026-04-23

### Fixed

- Synced VS Code bundled assets and Python mirror before release to resolve `bundle:check`/`test_bundled_python_mirror` drift failures.
- Restored `pipeline` and `analysis` asset workflows compatibility for 11-phase execution under release-validated code paths.
- Rebuilt release artifacts after fixing bundled source parity and CI mirror validation.

## [0.7.4] - 2026-04-23

### Added

- Restored figure/table asset workflow entrypoints and alias handling so `analysis_action` routes for `insert_figure`/`insert_table`/`list_assets`/`review_asset` are available.

### Fixed

- Fixed `draft_action(action=\"write\", section=...)` routing so section names map to canonical filenames (例如 `methods` → `drafts/methods.md`) instead of writing to `drafts/.md`.
- Tightened repository-wide filename/path guards for cross-platform safety (Linux/macOS/Windows), including reserved names, traversal, drive/UNC absolute paths, and special-character sanitization.
- Improved data-artifacts pipeline handling so manifest discovery and artifact counting align across canonical and legacy custom manifest shapes.
- Improved tool-surface consistency across documented/runtime `analysis_action`, `draft_action`, and `pipeline_action` flows for all 11 phases.

## [0.7.3] - 2026-04-23

### Added

- **Repository-wide cross-platform path guard**: Added one shared path guard for filename and child-path entrypoints, covering POSIX/Windows absolute paths, drive/UNC paths, traversal, hidden names, reserved Windows device names, invalid filename characters, trailing dot/space names, and case-insensitive collisions
- **Analysis asset facade restoration**: Exposed the compact `analysis_action` surface and restored review/list/insert routes for figure and table assets so Phase 5 asset provenance workflows have real MCP entrypoints instead of documentation-only verbs
- **Path-guard regression coverage**: Added focused tests for draft/storage/library/reference import/diagram/Word export path handling plus bundled-source parity checks for the VS Code extension runtime

### Fixed

- **Draft section write routing**: Fixed `draft_action(action="write", section=...)` so known sections such as `methods` map to `drafts/methods.md` instead of falling through to `drafts/.md`
- **Data artifact provenance manifests**: Made data-artifact validation recognize canonical project, audit, and data-artifact manifest locations, including legacy/custom manifest shapes, so artifact counts no longer collapse to zero when a valid manifest exists
- **Validation facade parity**: Added list/help aliases for `validation_action` and aligned the documented validation types with the implemented `concept`, `literature`, and `wikilinks` routes
- **British English hook locale handling**: Adjusted the A5 language-consistency hook so BJA-style `en-GB` journal profiles do not produce false-positive American spelling warnings

### Changed

- **Authority-driven tool count sync**: Synced repository and VS Code extension documentation to the authoritative `116 full / 22 compact` MCP tool surface with 3 prompts and 3 resources
- **Release validation baseline**: Revalidated source/bundled Python parity, tool-surface authority, repository-count sync, targeted path-guard suites, and the full non-integration pytest suite before tagging

## [0.7.1] - 2026-04-22

### Fixed

- **Foam-visible reversible citations**: Switched synced draft citations and reference anchors to visible wikilinks so Foam graph edges are created again while preserving backward compatibility with legacy HTML-comment reversible citations
- **Cross-line citation parsing**: Centralized reversible citation restoration in the shared citation converter and narrowed whitespace matching to same-line spaces or tabs so stray line breaks are not misread as synced citations
- **Bundle drift false positives**: Updated the VS Code extension bundle drift checker to ignore `__pycache__` and `.pyc` artifacts so local pytest runs no longer produce release-blocking mirror mismatches

### Added

- **Regression coverage for citation resync**: Added tests for legacy reversible draft resync, APA visible reversible resync, newline edge cases, mixed legacy plus visible key extraction, and byte-for-byte Python bundled mirror parity

## [0.6.7] - 2026-04-15

### Fixed

- **Bandit-facing runtime guards**: Replaced release-blocking runtime `assert` usage in writing hook constants plus MCP stats and pipeline gate tools with explicit exceptions so security scans no longer flag `B101 assert_used` on these validation paths
- **VS Marketplace banner rendering**: Switched the extension README banner image to an absolute GitHub raw URL so Marketplace stops rewriting the path against the repository root and dropping the `vscode-extension/` segment

## [0.6.6] - 2026-04-15

### Added

- **Repository visual asset set**: Added overview, architecture, and Auto Paper flow SVG assets under `docs/assets/` so the repository now has first-party graphics for the main README and guide entrypoints
- **VSX branding assets**: Added the MedPaper Assistant icon and marketplace banner assets under `vscode-extension/resources/` to give the extension listing a consistent visual system

### Changed

- **Bilingual documentation entrypoints**: Synced `README.md`, `README.zh-TW.md`, and `docs/auto-paper-guide.md` to use the new overview, architecture, and pipeline visuals instead of relying on text-only entrypoints
- **VS Code extension marketplace presentation**: Updated `vscode-extension/README.md` and `vscode-extension/package.json` so the extension advertises the new icon plus gallery banner configuration in line with the repository visuals

## [0.6.5] - 2026-04-14

### Fixed

- **Release gate normalization**: absorbed repository-wide EOF, Prettier, and Ruff auto-fixes across prompts, skills, tests, and bundle helper scripts so `uv run pre-commit run --all-files` no longer leaves release work in a half-formatted state
- **Hook and harness revalidation**: rechecked the hook guard, embedded hooks, audit hooks, MCP boot verification, install smoke, greedy MCP smoke, full fast pytest suite, and VS Code extension tests before tagging the marketplace build

## [0.6.4] - 2026-04-14

### Changed

- **Compact tool surface default**: `mdpaper` now supports `MEDPAPER_TOOL_SURFACE=full|compact`; default runtime in workspace/VSX paths is compact, exposing 44 tools while retaining 94 tools in full mode
- **Documentation alignment for release**: Synced `README.md`, `README.zh-TW.md`, and `vscode-extension/README.md` to describe full/compact counts and facade-first behavior consistently

## [0.6.3] - 2026-04-11

### Fixed

- **Unsupported macOS runner lane**: Removed the `macos-13` cross-platform smoke lane from CI and release matrices because GitHub Actions resolves it to an unsupported `macos-13-us-default` configuration for this repository, which was forcing otherwise healthy release runs to end as `cancelled`

## [0.6.2] - 2026-04-11

### Fixed

- **Windows release smoke quoting**: Replaced inline `python -c` MCP boot checks in CI/release workflows with the shared `scripts/verify_mcp_server_boot.py` runner so PowerShell quoting and Unicode parsing no longer break the Windows cross-platform smoke job

## [0.6.1] - 2026-04-11

### Fixed

- **Cross-platform hook guard path rebasing**: `scripts/copilot_hook_guard.py` now prefers the full workspace path signature before falling back to repo-name rebasing, preventing duplicated workspace segments such as `.../med-paper-assistant/med-paper-assistant/...` in GitHub Actions workspaces
- **Release smoke guard regressions**: `tests/test_copilot_hook_guard.py` now covers duplicated-workspace-path scenarios for patch parsing, protected-path denial, and nested path extraction so the release smoke suite stays stable across GitHub-hosted runners

## [0.6.0] - 2026-04-10

### Added

- **Facade-first MCP surface**: Added stable public entrypoints for project/workspace, review/pipeline, and export flows via `project_action`, `workspace_state_action`, `run_quality_checks`, `pipeline_action`, `export_document`, and `inspect_export`, plus lightweight MCP resources for workspace state, project catalog, and template catalog
- **Greedy MCP smoke runner**: Added `scripts/greedy_mcp_tool_smoke.py` with isolated fixture setup, CI-friendly JSON v2 output, stable summary formatting, and categorized skip reporting (`interactive`, `external`, `other`) for regression diffs
- **Release-grade smoke coverage**: Added façade routing tests, legacy deprecation guidance tests, real MCP stdio workspace smoke, greedy smoke report tests, and VS Code extension host smoke covering activation, MCP provider registration, and a core command path
- **Runtime mode guard**: Added `.github/hooks/mode-guard.json` and `scripts/copilot_hook_guard.py` so protected-path edits and destructive terminal commands are checked consistently across Windows-safe `apply_patch` and terminal flows

### Changed

- **First-party orchestration guidance**: Updated root prompts, skills, bundled instructions, and extension autopaper guidance so first-party flows prefer façade verbs over legacy compatibility verbs, with explicit deprecation messaging for legacy public tools
- **VS Code extension packaging**: Switched bundle/build validation to a manifest-driven model using `vscode-extension/bundle-manifest.json` plus shared Node-based bundle and validate scripts, and reused the same manifest data in packaging tests and workflow assertions
- **CI and release validation**: Expanded CI/release smoke to cover `ubuntu-latest`, `windows-latest`, `macos-13`, and `macos-14`, added committed bundle drift checks before sync/build steps, and routed `npm run validate` through a platform-aware launcher for cross-platform parity

### Fixed

- **Stable smoke diff normalization**: Normalized Windows path separators and workspace-root substitutions in greedy smoke summaries so CI diffs stay stable across operating systems
- **Cross-platform VSX assertions**: Reworked extension path assertions and packaging checks to use native path handling and shared command manifests, preventing Windows-only false negatives
- **Documentation parity**: Synced repository and VSX documentation with the façade-first MCP surface, stable smoke coverage, and current cross-platform validation flow

## [0.5.2] - 2026-03-18

### Fixed

- **VSX marketplace MCP deduplication**: `vscode-extension/src/extension.ts` now detects when another installed VS Code extension already provides `PubMed Search` or `Zotero Keeper` MCP servers and skips both persistent tool installation and duplicate MCP registration, preventing doubled tool lists in Copilot Chat
- **VSX persistent tool upgrades**: `vscode-extension/src/uvManager.ts` now runs `uv tool upgrade` for already-installed managed tools during activation, so older machine-level installs are refreshed on newer extension releases instead of staying pinned silently
- **VSX documentation alignment**: Synced root `README.md`, `README.zh-TW.md`, and `vscode-extension/README.md` with current MCP counts, 11-phase Auto Paper wording, persistent-install behavior, and external VSX deduplication notes
- **Cross-platform setup reproducibility**: `scripts/setup.sh`, `scripts/setup.ps1`, and `vscode-extension/scripts/build.sh` no longer auto-track remote submodule HEAD during install/build; they now use repository-pinned submodule commits, generate the full repo `.vscode/mcp.json` shape consistently, and verify current MedPaper/CGU startup paths
- **JSONC mcp.json support**: `scripts/migrate_mcp_json.py` now strips `//` comments from `.vscode/mcp.json` before parsing, preventing failures when VS Code leaves JSONC-style comments in the config
- **setup.sh heredoc template corruption**: Rewrote the mcp.json heredoc block with consistent 2-space indentation and all 6 canonical servers, fixing structural corruption from overlapping patches
- **CHANGELOG first-line corruption**: Removed garbage prefix from `CHANGELOG.md` first line that would fail Prettier CI checks
- **Ruff lint/format compliance**: Fixed E402 import ordering and formatting issues in new test files to pass CI checks

### Added

- **MCP progress notifications for long-running tools**: Audit/review pipeline tools now use FastMCP `Context.report_progress()` when the client provides a progress token, covering phase validation, pipeline heartbeat, review-round start/submit, quality audit, meta-learning, data artifact validation, writing hooks, and review hooks
- **Cross-platform migration script** (`scripts/migrate_mcp_json.py`): Non-destructive mcp.json migration — detects missing servers, normalizes JSONC→JSON, creates timestamped backups; shared loader used by `smoke_test.py`
- **Installation smoke test** (`scripts/smoke_test.py`): 13-check cross-platform verification covering environment, core imports, MCP server creation, CGU integration, mcp.json validation, git submodules, and migration dry-run

## [0.5.1] - 2026-03-17

### Added

- **Top 20 anesthesiology journal profiles**: Added `templates/journal-profiles/` with 20 ready-to-use journal YAML presets, `_index.yaml`, README, and `scripts/generate_journal_profiles.py` to regenerate the catalog from source metadata
- **Paper pre-commit hook (P-series)**: New `scripts/hooks/paper_precommit.py` registered in `.pre-commit-config.yaml` — runs P1/P2/P4/P5/P7 quality checks automatically on `git commit`, blocking on CRITICAL issues
- **Embedded post-write hooks**: `write_draft` and `patch_draft` now auto-run A-series hooks (A1–A7, B9, B10, B15) after successful write — agent cannot skip, non-blocking advisory report appended to output
- **B2 protected content guard**: `patch_draft` now blocks modification of 🔒-marked sections in `concept.md` — prevents agent from altering NOVELTY STATEMENT or KEY SELLING POINTS without user approval
- **Weak-model guardrails expansion**: Added Code-Enforced B2/C2/P6 coverage, deprecated `save_reference()` warning + telemetry, and a dedicated weak-model regression suite in `tests/test_weak_model_guardrails.py`
- **Domain constraint expansion**: Added shared anti-AI vocabulary core and broader paper-type coverage for `meta-analysis`, `review-article`, `letter`, and `other`, plus structural/temporal/evidential constraints such as methods-before-results, minimum references, and section-overlap detection

### Fixed

- **Hook batch runner**: `run_post_manuscript_hooks()` now calls C10 (full manuscript validation), C11 (citation distribution), C12 (citation decision audit), C13 (figure/table quality) — previously defined in mixin but not wired into the batch runner
- **MCP hook aliases**: `audit_hooks.py` ALL set now includes A7 (reference sufficiency) and C7B (asset coverage); POST-WRITE +A7, POST-MANUSCRIPT +C7B; docstring corrected from 37→40 hooks
- **Hook effectiveness tracker**: `HOOK_CATEGORIES` now tracks P (pre-commit) and G (git-hooks) event categories
- **Consistency checker accuracy**: `scripts/check_consistency.py` now understands sub-hooks like `A3b`, counts 78 hooks correctly, and validates P/G hook categories instead of misreporting false failures
- **Documentation alignment**: AGENTS.md, `.github/copilot-instructions.md`, `vscode-extension/copilot-instructions.md`, and `vscode-extension/README.md` now reflect 78 hooks / 55 Code-Enforced / 23 Agent-Driven and 88 MCP tools consistently
- **VSX bundled parity**: Re-synced bundled Python sources and bundled skills with workspace source so local `vitest` sync checks and packaged extension content match the repository state

## [0.5.0] - 2026-03-11

### Added

- **Hook A3c: Voice Consistency Detector (Anti-AI 語體一致性偵測)**:

  - New Code-Enforced hook `check_voice_consistency()` in `_post_write.py` — detects paragraph-level style breaks via z-score outlier analysis
  - Per-paragraph metrics: avg_sent_len, avg_word_len, type_token_ratio, punct_complexity
  - Document baseline computation (mean + std per metric)
  - Outlier detection (z-score > 1.8) + vocabulary sophistication gap (max−min avg_word_len > 1.2)
  - Catches the #1 human-reviewer signal: ESL paragraphs suddenly switching to polished corporate-academic prose
  - Registered in WritingHooksEngine batch runner (`run_post_write_hooks`) and pre-commit P2c delegation
  - Integrated into R5 post-review anti-AI gate (now runs A3 + A3b + A3c)
  - MCP dispatch: `run_writing_hooks(hooks="A3C")` available in ALL and POST-WRITE hook sets
  - 18 new tests covering uniform text, mixed voice detection, sophistication gap, custom thresholds, markdown handling, and batch integration
  - Hook count: 77 → 78 (36 Code-Enforced / 42 Agent-Driven)

- **Dual-Subagent Anti-AI Cross-Audit Protocol (Stage C3)**:

  - SKILL.md Stage C3 rewritten: three-layer code scan (A3+A3B+A3C) → agent self-review (6 criteria incl. voice breaks) → dual-subagent cross-audit → verification
  - Concept-Challenger: legacy style-surface scanner role (blacklist + structural signals; detector-risk scoring is retired)
  - Domain-Reviewer: new Voice Analyst role (per-paragraph AI probability scoring 1-5, ESL baseline analysis, TOP 5 suspicious sentences)
  - Cross-comparison protocol: 🔴 both flag → must rewrite, ⚠️ one flags → judge, ✅ both safe → pass

- **Asset Review Receipt Hard Gate for Figures/Tables**:

  - New analysis tool `review_asset_for_insertion()` records auditable review receipts in `.audit/data-artifacts.yaml`
  - `insert_figure()` / `insert_table()` now BLOCK caption registration unless a matching review receipt exists first
  - Phase 5 gate now validates planned figure/table captions are backed by review receipts
  - Hook F / `validate_data_artifacts()` now report missing or incomplete asset review receipts as gate-blocking issues
  - 1 new targeted tool test file + expanded Phase 5 / Hook F coverage

- **Paper-Type-Aware Reference Minimum Enforcement (Hook A7 + Phase 2 Gate)**:
  - New Hook A7 `check_reference_sufficiency()` — Code-Enforced pre-write gate that blocks writing when reference library is insufficient
  - Phase 2 Gate now paper-type-aware: reads `paper.type` from `journal-profile.yaml`, resolves minimum via 3-tier chain
  - Per-type minimums: original-research (20), review-article (30), systematic-review (40), meta-analysis (40), case-report (8), letter (5), fallback (15)
  - `journal-profile.template.yaml`: new `minimum_reference_limits` field for per-project override
  - `DomainConstraintEngine`: B003 `minimum_references` BOUNDARY constraint added to all 3 paper types
  - Phase 3+ prerequisite checks also paper-type-aware (can't bypass by skipping Phase 2)
  - 8 new A7 hook tests + 7 new Phase 2 gate tests (839 tests total)
  - Hook count: 76 → 77 (35 Code-Enforced / 42 Agent-Driven)
- **Humanizer Anti-AI Enhancement**:
  - `ANTI_AI_PHRASES`: 76 → 133 phrases across 12 semantic categories (overly_formal, unnecessary_hedging, ai_conclusions, filler_boosters, generic_linking, hollow_emphasis, ai_structuring, inflated_academic, ai_discourse, passive_deflectors, nominalised_verbs, hollow_intensifiers)
  - `AI_TRANSITION_WORDS`: 25 → 33 (added: Nevertheless, Conversely, Correspondingly, Notably, Importantly, Significantly, Fundamentally, Substantially)
  - 4 new A3b structural pattern checks: #6 negative parallelism, #7 copula avoidance, #8 em dash overuse, #9 false ranges (X to Y)
  - 12 new tests for anti-AI detection (826 Python tests total)
- **VS Code Copilot Lifecycle Hooks**:
  - 7 hook scripts: `session-init.sh`, `prompt-analyzer.sh`, `pre-tool-guard.sh`, `post-tool-check.sh`, `pre-compact-save.sh`, `subagent-init.sh`, `session-stop.sh`
  - `.github/hooks/mdpaper-lifecycle.json` configuration
  - Design doc: `docs/design/copilot-lifecycle-hooks.md`
  - State communication via `.github/hooks/_state/` (gitignored)
  - Graceful degradation when jq is not installed

### Fixed

- **Asset Review Receipt — Caption Normalization & Auto-Review**:
  - Caption comparison now uses `_normalize_caption()` — strips trailing punctuation, whitespace, and lowercases before matching (fixes brittle exact-match failures)
  - `insert_table()` with inline `table_content` now auto-records review receipt (agent has full content access), eliminating redundant `review_asset_for_insertion()` call
  - File-based tables (no `table_content`) still require explicit review receipt (hard gate preserved)
  - 5 new tests: `TestCaptionNormalization` (4 unit tests) + auto-review integration test
- **MCP Instructions**: Removed ghost tool `save_diagram_standalone` (merged into `save_diagram`), added missing `insert_figure`/`insert_table`/`list_assets` to DATA ANALYSIS section, updated DIAGRAM WORKFLOW
- **Tool count drift**: 85 → 86 tools (review/ 21 → 22), synced across 5 files via `sync_repo_counts.py --fix`

### Changed

- **Tool count**: 86 → 88 tools (analysis/ 9 → 10: `review_asset_for_insertion`, review/ 22 → 23: `approve_concept_review`)
- **Hook count**: 76 → 78 (34 → 36 Code-Enforced): added A3c Voice Consistency + A7 Reference Sufficiency
- **VSX Extension**: Synced `copilot-instructions.md` + `auto-paper/SKILL.md`, added 3 research skills (`memory-checkpoint`, `memory-updater`, `project-init`)

## [0.4.6] - 2026-03-02

### Added

- **VSX Zero-Config Marketplace Mode**:
  - `uvManager.ts` — cross-platform uv auto-detection + headless installation (Windows PowerShell / Unix curl)
  - `ensureUvReady()` — auto-install uv on activation with VS Code progress notification
  - Marketplace mode uses `uvx med-paper-assistant` from PyPI (complete isolation, no PYTHONPATH contamination)
  - CGU marketplace mode uses `uvx creativity-generation-unit`
- **VSX Testability Refactor**:
  - `extensionHelpers.ts` — 6 pure functions extracted from `extension.ts` (no vscode API dependency): `shouldSkipMcpRegistration`, `isDevWorkspace`, `isMedPaperProject`, `determinePythonPath`, `countMissingBundledItems`, `buildDevPythonPath`
  - `extensionHelpers.test.ts` — 30 tests covering all extracted helpers
  - `packaging.test.ts` — 21 tests for manifest schema, `.vscodeignore`, module structure, version consistency
  - `uvManager.test.ts` — 20 tests (expanded from 17) including async `findUvPath` tests

### Fixed

- **Critical**: `shouldSkipMcpRegistration()` now checks both `"mdpaper"` server name AND `med_paper_assistant` module path — prevents skipping when user has unrelated `mcp.json` entries
- **Critical**: `determinePythonPath()` only returns `'uv'` fallback for `med-paper-assistant` pyproject.toml — prevents wrongly treating any `pyproject.toml` as a valid Python path

### Changed

- VSX vitest: 52 → **106 passed** (+54 new tests across 4 test files)
- CGU bundled tools updated to latest version

## [0.4.5] - 2026-03-02

### Fixed

- **Critical**: `_strip_references_section()` greedy regex (`.*` with `re.DOTALL`) deleted all content after `## References` — any sections like `## Appendix` or `## Supplementary Materials` were silently lost during export. Fixed to non-greedy `.*?(?=\n## |\Z)` with lookahead.
- 2 regression tests added for post-References content preservation

## [0.4.4] - 2026-03-02

### Added

- **Pre-export citation gate (C5 HARD GATE)**: `export_docx()` and `export_pdf()` now run Hook C5 (Wikilink Resolvable) as a blocking gate — export is refused if any `[[wikilink]]` citations cannot be resolved to saved references
- **Strict mode for `prepare_for_pandoc()`**: New `strict=True` parameter raises `ValueError` on unresolved citation keys (used by `export_docx/pdf` internally as second defense layer)
- **Word export residual wikilink warning**: `save_document()` scans the final Word document for any remaining `[[...]]` patterns and warns the user
- 9 new tests covering all three defense layers

## [0.4.3] - 2026-03-02

### Fixed

- **Critical**: MCP server now uses `MEDPAPER_BASE_DIR` env var (set by VSX extension to workspace folder) instead of CWD for `projects/` and `logs/` paths — fixes end-user issue where output went to extension install directory instead of workspace

## [0.4.2] - 2026-03-02

### Fixed

- **CI**: Add `# nosec B110` to `checkpoint.py` — bandit false positive on intentional try/except/pass causing CI failure

## [0.4.1] - 2026-03-02

### Fixed

- **Dashboard ThemeProvider**: Replace `setState`-in-effect with `useSyncExternalStore` for hydration detection (ESLint `react-hooks/set-state-in-effect`)
- **Dashboard DrawioEditor**: Fix `ExportFormats` type mismatch (`xml` → `xmlsvg`), remove unsupported `style` prop
- **Dashboard stats/route.ts**: Next.js 16 `params` type changed to `Promise<>` with `await`
- **sync_repo_counts.py**: Remove unused `warnings` variable (ruff F841)
- **Bundled Python sync**: Fix rsync target to correct `bundled/tool/` path

## [0.4.0] - 2026-03-02

### Added

- **VSX Extension Completeness**:
  - `agents/` directory with 9 bundled `.agent.md` files (concept-challenger, domain-reviewer, literature-searcher, meta-learner, methodology-reviewer, paper-reviewer, reference-analyzer, review-orchestrator, statistics-reviewer)
  - `autoScaffoldIfNeeded()` — auto-detect missing skills/agents/prompts and prompt user
  - `build.sh` step 2d — agent bundle copy
  - `validate-build.sh` V3c — agent sync validation
  - `validateBundledAgents()` utility function
  - `mdpaper.audit` bundled prompt
  - Agent sync tests (vitest)
- **macOS / VS Code Insiders Compatibility**:
  - MCP environment inherits `PATH`, `HOME`, `SHELL`, `LANG`, `USERPROFILE` — fixes homebrew `uv`/`uvx`/`git` discovery on macOS
  - `getPythonArgs` supports versioned Python names (`python3.12`, `python3.11`) via regex
  - New test: versioned Python (homebrew/macOS) path matching
- **Dynamic Count Sync Script** (`scripts/sync_repo_counts.py`): AST-based counting of all repo metrics, auto-sync into 7 docs, 43 stale counts auto-fixed
- **ReviewHooksEngine** (`R1-R6`): Review report depth, author response completeness, EQUATOR compliance, review-fix traceability, post-review anti-AI, citation budget
- **EXPECTED_HOOKS**: 40→58 (added B9-B16, C10-C13, R1-R6)
- **`reset_review_loop` MCP tool**: Stuck review state recovery
- **`citeproc-py`**: Moved to core dependencies (previously optional)

### Fixed

- **Bug 1 (Critical)**: `_compute_manuscript_hash()` now hashes ALL `.md` files in `drafts/` via sorted glob — resolves review pipeline deadlock when using multi-file drafts
- **Bug 2 (Critical)**: `citeproc-py` import failure crashes — added try/except lazy import with `_CITEPROC_AVAILABLE` flag at all 3 usage points
- **Bug 3 (Medium)**: `start_document_session` required `template_name` even when no templates available — now optional, creates blank document when omitted
- **Bug 4 (Medium)**: Writing Hooks false positives:
  - A1: Added `_strip_frontmatter()` to exclude YAML frontmatter from word counts
  - A6: Added statistical notation regex exclusion (F-tests, p-values, η²p, CI, OR/HR/RR, β, SD/SE) from n-gram overlap detection
- **Bug 5 (Minor)**: `export_pdf` citeproc crash chain — covered by Bug 2 lazy import guards
- **MCP server env**: Child processes (uv/uvx/git) now inherit system PATH on macOS — prevents "command not found" errors
- **Hash mismatch error messages**: Added diagnostic info showing current vs expected hashes

### Changed

- MCP tools: **85** (review/ 20→21 with reset_review_loop)
- Hook architecture: **76 checks** (34 Code-Enforced / 42 Agent-Driven)
- Python tests: 698 → **730 passed** (excl. external-dep tests)
- VSX vitest: 34 → **35 passed**
- VSIX package: `medpaper-assistant-0.4.0.vsix` (615 KB, 224 files, 9 agents)
- 4 outdated bundled skills synced from source

## [0.3.12] - 2026-02-27

### Added

- **B9-B16 Section-Specific Writing Quality Hooks** (8 new Code-Enforced):
  - B9 Tense consistency — validates verb tense per section (past for Methods/Results, present for Discussion)
  - B10 Paragraph quality — minimum sentences, max length, transition word density
  - B11 Results objectivity — flags interpretive language in Results section
  - B12 Introduction structure — validates funnel structure (broad → specific → gap → aim)
  - B13 Discussion structure — validates interpretation → comparison → limitations → implications
  - B14 Ethical statements — checks for IRB/ethics approval and consent statements
  - B15 Hedging density — flags over-hedging (>15%) or under-hedging (<3%)
  - B16 Effect size reporting — checks for effect sizes alongside p-values
- **Self-Evolution Infrastructure (L2 complete)**:
  - `ToolInvocationStore` — tool telemetry persistence to `.audit/tool-telemetry.yaml`
  - `PendingEvolutionStore` — cross-conversation evolution persistence to `.audit/pending-evolutions.yaml`
  - `guidance.py` — `build_guidance_hint` + `build_startup_guidance` (auto-prompt pending evolutions on new conversations)
  - `tool_health.py` — `diagnose_tool_health` + flush health alerts to PendingEvolutionStore
- **Pipeline Flexibility (4 new MCP tools)**:
  - `request_section_rewrite` — Phase rollback with regression count guard
  - `pause_pipeline` / `resume_pipeline` — Pipeline suspend/resume with draft hash tracking
  - `approve_section` — Section-level approval gate (autopilot or manual)
- **Autonomous Audit Loop**: `autonomous_audit_loop.py` — structured audit loop execution
- **CheckpointManager enhancements**: Section approval tracking, pause/resume state, rollback history
- **WritingHooksEngine expansion**: +1120 lines — Anti-AI pattern detection, data claim alignment, supplementary crossref, language consistency, overlap detection, data artifact validation
- **MetaLearningEngine**: pending evolution flush (`_flush_meta_learning_evolutions`) for cross-conversation persistence
- **GitHub Actions**: `evolution-health.yml` weekly health check workflow
- **Tool Logging**: `tool_logging.py` — automatic tool invocation telemetry via decorator
- **New MCP tools**: `apply_pending_evolutions`, `diagnose_tool_health`, `run_autonomous_audit`, `get_tool_telemetry` + 5 pipeline flexibility tools
- **CONSTITUTION v1.6.0**: 新增第九章「核心哲學 — 逐步多輪演進」(§25-26)
- **Tests**: +163 tests (test_writing_hooks +636 lines, test_meta_learning +191 lines, test_guidance, test_pending_evolution_store, test_pipeline_flexibility, test_tool_health, test_tool_invocation_store)

### Fixed

- **C6 Word Count (ICMJE Convention)**: Body-only counting — excludes Abstract, References, Tables (markdown `| |` rows), Figure legends, Acknowledgments, Author info. New helpers: `BODY_SECTIONS` constant (12 sections), `_strip_markdown_tables()`, `_extract_body_word_count()`. Journal profile override via `counts_toward_total` flag.
- **count_words MCP tool**: Rewritten to show Body? column (✅/—), ICMJE-labeled manuscript total
- **Deep review round 2**: Defensive guards, assert removal, input validation
- **Code review**: Input validation, regex robustness, safety guards across 6 files
- **Writing hooks**: Word boundary regex for supplementary file matching, `rglob` for dir traversal, code block state tracking, wikilink stripping
- **Pipeline gate validator**: Reference counting by PMID subdirs

### Changed

- MCP tools: 77 → **81** (pipeline flexibility + self-evolution tools)
- Hook architecture: 23 Code-Enforced / 42 Agent-Driven (65 total)
- Three-tier evolution: L1 Event-Driven Hooks ⚠️ / L2 Code-Level Enforcement ✅ / L3 Autonomous Self-Evolution ⚠️
- Test count: 525 → **738 passed** (42 test files)
- AGENTS.md, copilot-instructions.md: complete rewrite reflecting actual implementation status

## [0.3.11] - 2026-02-26

### Added

- **Journal Support**: medRxiv, JAMIA, JBI added to `JOURNAL_REQUIREMENTS` (total: 11 journals)
- **Pipeline Gate Validator**: `pipeline_gate_validator.py` for phase-gate validation with reference counting fix (PMID subdirs)
- **Audit Hooks MCP Tool**: `audit_hooks.py` for Hook D meta-learning integration

### Fixed

- **`check_formatting` crash**: `'Drafter' object has no attribute 'read_draft'` — replaced with direct file reading via `get_drafts_dir()`
- **Pipeline gate**: Added `Path` import, fixed `_get_or_create_loop` signature, removed unused variables
- **Pipeline gate**: 29 API mismatches resolved in `pipeline_gate.py`
- **Gate validator**: Count PMID subdirs instead of flat `.md` for reference counting

### Changed

- **DRY refactor**: Extracted 7 duplicate helper functions into `_shared/project_context.py` (`get_project_path`, `get_drafts_dir`, `get_concept_path`, `validate_project_for_tool`)
- **VSX bundled code**: Full rsync from `src/` — 38 files updated, 5 new files added
- **Auto-paper SKILL.md**: Synced to VSX extension

## [0.3.10] - 2026-02-25

### Added

- **Author Info System**: `Author` frozen dataclass value object with structured affiliations, ORCID, corresponding author flag
  - `generate_author_block()` produces markdown with superscript affiliations + corresponding author notation
  - `update_authors` MCP tool for managing project author metadata
  - `create_project` now accepts `authors_json` parameter for structured author input
  - `get_current_project` displays formatted author information
  - `draft_section` auto-injects author block for Title Page sections
  - `journal-profile.template.yaml` updated with `authors:` section template
- **Data Artifact Provenance**: `DataArtifactTracker` persistence class for tracing data analysis artifacts
  - `validate_data_artifacts` MCP tool for cross-referencing data artifacts against drafts
  - All 4 analysis MCP tools (`run_statistical_test`, `analyze_dataset`, `create_plot`, `generate_table_one`) record provenance automatically
  - Phase 5/6 gate validators check data artifact completeness
  - CONSTITUTION §23.2 數據產出物溯源與交叉驗證 (v1.5.0)
- **Hook F1-F4**: Data artifact validation hooks (溯源追蹤、manifest↔檔案一致、draft↔manifest 交叉引用、統計宣稱驗證)

### Fixed

- **Full project ruff lint cleanup**: 60 errors → 0 (unused imports, f-string placeholders, ambiguous variable names, import ordering, unused assignments, duplicate dict keys)
- **Pre-existing duplicate `project_path` key** in `get_project_info()` dict literal (F601)

### Changed

- Hook count: 48 → 52 checks (added F1-F4 data-artifacts)

## [0.3.9] - 2026-02-24

### Added

- **Multi-Stage Review Architecture**: 設計文件 `docs/design/multi-stage-review-architecture.md`，記錄 4 層審查機制（Prompt 15 + Skill 26 + Hook 42 + Agent Mode）
- **42 Hooks 完整實作**: Hook 系統從 38 → 42 checks
  - Hook C8 (Temporal Consistency Pass): post-manuscript 時間一致性檢查
  - Hook B5 (Methodology Audit): 方法學驗證
  - Hook B6 (Writing Order): 寫作順序強制
  - Hook B7 (Section Brief Compliance): Section Brief 合規
  - Hook D7 (Review Retrospective): 自我改進回顧
- **11-Phase Pipeline (Phase 0-10)**: auto-paper 從 9-Phase 升級至 11-Phase
- **Auto-Paper Guide**: `docs/auto-paper-guide.md` 完整操作手冊
- **VSX Template Bundling**: `journal-profile.template.yaml` 打包進 VSX extension
  - `setupWorkspace` 自動複製 templates（含內容比對 auto-update）
  - `mdpaper.autoPaper` runtime safeguard（template 缺失時警告 + 一鍵修復）
  - `validateBundledTemplates()` 驗證函式 + 2 個新 unit tests
- **Citation Section**: README.md + README.zh-TW.md 加入 BibTeX 引用區塊

### Fixed

- **Bash Arithmetic Bug**: `build.sh` / `validate-build.sh` 中 `((VAR++))` 在 `set -e` 下 VAR=0 時回傳 exit code 1 → 改用 `VAR=$((VAR + 1))`
- **V6 Vitest Detection**: `validate-build.sh` 測試結果擷取修復（vitest v4 輸出格式變更）
- **Integration Test Async**: 6 個 integration tests 修正為 `async def` + `await`（`searcher.search()` 已改為 async）
- **Integration Test CWD**: `test_drafter` / `test_insertion` 改用 `tmp_path` fixture 避免 CWD 相依路徑問題
- **CI VSX Template Sync**: `ci.yml` + `release.yml` 的 VSX sync step 加入 templates 同步
- **project_path resolution bug**: `get_project_info()` 返回值缺少 `project_path` key

### Changed

- **pytest default config**: `addopts = "-m 'not integration and not slow'"` — 本地 `pytest` 預設只跑 unit tests（與 CI 行為一致）
- **VSX autopaper 描述**: "9-Phase Pipeline + Hooks" → "11-Phase Pipeline + 42 Hooks"
- **Hook C7 (Temporal Consistency)**: 新增 post-manuscript hook 修正過時引用

## [0.3.8] - 2026-02-20

### Fixed

- **Lazy Import**: `matplotlib`、`seaborn`、`scipy` 改為方法內 lazy import，修復 `uvx` 安裝時 `ModuleNotFoundError: No module named 'matplotlib'`（這些是可選依賴，核心 MCP server 啟動不應依賴）

## [0.3.7] - 2026-02-20

### Fixed

- **PyPI Entry Point**: 加入 `[project.scripts]` 讓 `uvx med-paper-assistant` 正確啟動 MCP server（v0.3.6 缺少 CLI entry point 導致 `Package does not provide any executables` 錯誤）

## [0.3.6] - 2026-02-20

### Added

- **`MedPaper: Setup Workspace` 命令** ✅
  - 一鍵將 bundled skills (14)、prompts (12)、copilot-instructions.md 複製到 workspace
  - 只複製不存在的檔案（不覆寫已客製化的內容）
  - 完成後提示「重新載入」以啟用全部功能
  - Marketplace 安裝後執行一次即可獲得完整 Agent Mode 體驗

### Fixed

- **CI Pipeline**: test-vsx / publish-vsx 加入 skills/prompts/copilot-instructions.md 同步步驟
- **PyPI 重複發佈**: publish-pypi 加入 `skip-existing: true`（v0.3.5 已上 PyPI）

### Removed

- **Dead Code 清理**: 移除 `MDPAPER_INSTRUCTIONS`、`MDPAPER_EXTENSION_PATH` 環境變數（Python MCP server 從未讀取）
- **Dead Code 清理**: 移除 `registerMcpServerProvider` 中的 `loadSkillsAsInstructions()` 呼叫

## [0.3.5] - 2026-02-20

### Added

- **Figure/Table Archive + Insert Tools** ✅
  - Hook: `_check_figure_table_archive` 一致性驗證
  - 3 個新工具: `insert_figure`, `insert_table`, `list_assets`（54 → 57 tools）
- **GitHub Repo Metadata + Doc-Update Hook (G8)** ✅
  - Repo description, 15 topics, 9 custom labels
  - `scripts/check-doc-updates.py`: 13 條規則映射檔案變更至文檔依賴
  - Pre-commit hook #15: doc-update-reminder (warn-only)
  - Hook 計數: 37 → 38 checks (G1-G8)
- **Prettier Markdown Formatter** ✅
  - Pre-commit hook #14: `mirrors-prettier v3.1.0`
  - 格式化所有 121 個 .md 檔案
- **CI/CD Pipeline Upgrade** ✅
  - CI: 2 → 5 jobs (python-lint, python-test, vsx, dashboard, markdown)
  - Release: 5-stage pipeline (validate → test → publish-pypi + publish-vsx → github-release)
  - Branch protection: 5 required CI checks, strict mode
  - 移除 Dependabot 配置

### Fixed

- **README Submodule Links**: 子模組相對路徑 404 → 改用 GitHub 絕對連結
- **VSX One-Click Install** ✅
  - 移除 `extensionDependencies` 硬依賴（`vscode-zotero-mcp` 未上架會阻擋安裝）
  - Python fallback 改為 `uvx`（PyPI 已發布即可自動下載執行）
  - CGU MCP server 改為條件註冊（偵測到才啟用，避免錯誤訊息）

### Documentation

- README/README.zh-TW: 更新所有工具/Hook 計數（20 處：57 tools, ~107 total, 15 hooks）

### Added

- **Placeholder Tools Implementation (Phase 8)** ✅
  - 9 個佔位工具升級為完整實作（74→83 tools）
  - Analysis: `analyze_dataset`, `detect_variable_types`, `list_data_files`, `create_plot`, `run_statistical_test`, `generate_table_one`
  - Review: `check_manuscript_consistency`, `create_reviewer_response`, `format_revision_changes`
- **Tool Layer Architecture Audit (Phase 9)** ✅
  - 7 個模板型工具（debate, critique, idea-validation）轉為 3 個 Skill 檔案
  - 新增 `.claude/skills/academic-debate/SKILL.md`
  - 新增 `.claude/skills/idea-validation/SKILL.md`
  - 新增 `.claude/skills/manuscript-review/SKILL.md`
  - 工具數量：83→76
- **Comprehensive Tool Consolidation (Phase 10)** ✅
  - 6 大策略精簡 76→53 tools（-30%）
  - **Strategy A: 移除無用工具** — `close_other_project_files`, `export_word`（legacy）
  - **Strategy B: 簡單合併** — `validate_for_section`, `get_project_paths`, `check_reference_exists` 併入現有工具
  - **Strategy C: 參數合併** — 6 組工具對合併（validate_concept +structure_only, get_current_project +include_files, update_project_settings +status/citation_style, save_diagram +output_dir, sync_workspace_state +clear, suggest_citations +claim_type/max_results, verify_document +limits_json）
  - **Strategy D: 功能吸收** — consistency 檢查 + submission checklist 併入 `check_formatting`
  - **Strategy E+F: Skill 轉換** — 7 個工具轉為 skill 知識（get_section_template, generate_cover_letter, list_supported_journals, generate_highlights, check_submission_checklist, create_reviewer_response, format_revision_changes）
  - 新增 `.claude/skills/submission-preparation/SKILL.md`（cover letter、highlights、journal requirements、reviewer response 模板）
  - 更新 `draft-writing/SKILL.md`、`project-management/SKILL.md` 反映工具變更
  - 測試驗證：35 passed / 21 pre-existing failures / 0 regressions
- **Citation-Aware Editing Tools (Layer 1+2)** ✅
  - `get_available_citations()` — 列出所有可用 `[[citation_key]]`，含 PMID/作者/年份/標題表格
  - `patch_draft(filename, old_text, new_text)` — 部分編輯草稿，自動驗證所有 wikilinks
    - 唯一匹配檢查（防止模糊替換）
    - Wikilink 格式自動修復（`[[12345678]]` → `[[author2024_12345678]]`）
    - 引用存在驗證（拒絕 hallucinated citations）
  - 解決 Agent 使用 `replace_string_in_file` 繞過 MCP 驗證管線的核心問題
  - 14 個測試（3 test classes: GetAvailableCitations, PatchDraft, EditingIntegration）
  - SKILL.md 新增 Flow D: Citation-Aware 部分編輯
  - copilot-instructions.md 新增草稿編輯引用規則
- **Infrastructure & Quality Cleanup (Phase 3.5)** ✅
  - Pre-commit hooks: 13 hooks（ruff, ruff-format, mypy, bandit, pytest, whitespace, yaml, json, toml, large files, merge conflicts, debug statements）全部通過
  - DDD Import 遷移：19 個測試檔從 `core.*` 遷移至 DDD 路徑
  - Test Isolation：所有測試改用 `tmp_path` fixture，不再污染專案根目錄
  - ARCHITECTURE.md 重寫：從 448 行過時文檔重寫為 ~240 行精確 DDD 架構文檔
  - Legacy Cleanup：刪除空的 `core/` 目錄、多餘腳本、散落檔案
  - Copilot Hook 修復：AGENTS.md 補齊 7 skills + 8 prompts，修正 capability index
  - Coverage Baseline：32 passed / 1 skipped / 26 integration-deselected
  - 架構方向決策：選定 **Direction C: Full VSX + Foam + Pandoc**
- **Prompt Files 機制**
  - 新增 `.github/prompts/` 目錄，包含 9 個 prompt files
  - `/mdpaper.project` - 專案設置與切換
  - `/mdpaper.concept` - 研究概念發展（含 novelty 驗證）
  - `/mdpaper.search` - 智能文獻搜尋（情境 A/B 判斷）
  - `/mdpaper.draft` - 草稿撰寫（需先通過 concept 驗證）
  - `/mdpaper.strategy` - 搜尋策略配置
  - `/mdpaper.analysis` - 資料分析與 Table 1
  - `/mdpaper.clarify` - 內容改進與潤飾
  - `/mdpaper.format` - Word 匯出
  - `/mdpaper.help` - 指令說明
  - 參考 copilot-capability-manager 架構設計
- **犀利回饋模式 (Sharp Reviewer Feedback)**
  - `concept_validator.py`: 新增 `_generate_novelty_feedback()` 方法
  - 回饋格式：verdict / critical_issues / questions / actionable_fixes
  - CGU 創意工具整合建議
  - 像頂尖期刊 Reviewer 一樣審查：直指問題、用證據說話
- **檔案保護模式 (File Protection)**
  - `.copilot-mode.json`: 新增 `protected_paths` 設定
  - Normal/Research 模式下禁止修改開發檔案
  - 受保護路徑：`.claude/`, `.github/`, `src/`, `tests/`, `integrations/`
- **Session 檢視工具**
  - `scripts/view_session.py`: 顯示 pubmed-search 搜尋紀錄
  - 可供人工驗證 Agent 確實執行了搜尋
- **已知問題追蹤 (Known Issues)**
  - ROADMAP.md 新增 4 個 Critical Issues
  - 新增 Phase 3.5: 學術品質保證系統

### Changed

- **Novelty Check 改為 Advisory（不阻擋）**
  - `writing.py`: `_enforce_concept_validation()` 改為建議性質
  - 用戶可選擇：直接寫 / 修正問題 / 用 CGU 發想
  - 仍然檢查結構完整性（NOVELTY STATEMENT, KEY SELLING POINTS）
- **concept-development SKILL 大幅更新**
  - 新增犀利回饋原則和模板
  - 新增 CGU 工具使用指南
  - 新增危險信號處理流程
- **Pydantic V2 遷移**
  - `SearchCriteria`: `class Config` → `model_config = ConfigDict(frozen=True)`
  - 消除 `PydanticDeprecatedSince20` 警告

### Fixed

- **wikilink_validator.py**: 移除未使用的 `match.group(1)` 呼叫
- **list_drafts / read_draft**: 路徑解析改用 `_get_drafts_dir()` 取得專案路徑，與 `patch_draft` 一致

### Documentation

- **AGENTS.md**: 新增 Novelty Check 規則和 CGU 整合
- **copilot-instructions.md**: 新增犀利回饋做法
- **pubmed-search-mcp ROADMAP.md**: 新增 Phase 5.5 搜尋紀錄驗證機制

---

## [0.2.2] - 2025-12-18 (Previous)

### Added

- **完整靜態分析工具鏈**
  - Ruff linter/formatter: 修復 1839 個錯誤
  - Mypy 類型檢查: 修復 49 個類型錯誤
  - Bandit 安全掃描: 7 個 Low severity 已加 `# nosec` 註解
  - Vulture 死代碼檢測: 0 個問題
- **開發模式切換功能** (`.copilot-mode.json`)
  - `development`: 完整功能（所有 skills、Memory Bank 同步、靜態分析）
  - `normal`: 一般使用（僅研究技能）
  - `research`: 專注寫作（只同步專案 .memory/）
- **test-generator SKILL 擴展**
  - 新增 Bandit/Vulture 工具文檔
  - 新增 `# nosec` 註解使用指南
  - 完整執行流程說明

### Changed

- **代碼品質改進**
  - 所有 `import *` 改為明確導入
  - 所有 `except:` 改為 `except Exception:`
  - 統一使用 ruff format 風格
  - 修復所有 Optional type hints
- **pyproject.toml** - 新增 dev 依賴: `bandit>=1.9.2`, `vulture>=2.14`

### Fixed

- **類型錯誤修復**
  - `concept_validator.py`: 修正 `result` 變數衝突
  - `project_context.py`: 使用 `get_project_info()` 替代 `get_current_project()`
  - `writing.py`: 修正 `Optional[str]` 回傳類型
  - 多處 `dict/list` 變數加入明確類型註解

---

## [0.2.1] - 2025-12-18 (靜態分析大掃除)

### Added

- **MCP-to-MCP Direct Communication Architecture** ✅ 已實作
  - pubmed-search 新增 HTTP API endpoints:
    - `GET /api/cached_article/{pmid}` - 取得單一文章
    - `GET /api/cached_articles?pmids=...` - 批量取得
    - `GET /api/session/summary` - Session 狀態
  - mdpaper 新增 `PubMedAPIClient` HTTP 客戶端
  - 新工具 `save_reference_mcp(pmid, agent_notes)`:
    - Agent 只傳 PMID，無法修改書目資料
    - mdpaper 直接從 pubmed-search API 取得驗證資料
    - 防止 Agent 幻覺（hallucination）書目資訊
  - **分層信任 (Layered Trust)** 參考檔案格式:
    - `🔒 VERIFIED`: PubMed 資料（不可修改）
    - `🤖 AGENT`: AI 筆記（AI 可更新）
    - `✏️ USER`: 人類筆記（AI 絕不碰觸）
- **stdio + HTTP API 同時啟動**
  - pubmed-search 在 stdio MCP 模式下自動啟動背景 HTTP API
  - `start_http_api_background()` 在 daemon thread 運行
  - 解決 VS Code MCP (stdio) 無法同時提供 HTTP API 的問題
- **Skill 文檔完整更新**
  - `literature-review/SKILL.md` 完整重寫，含完整工具列表和 PICO 工作流
  - `parallel-search/SKILL.md` 新增工具表格和 Session 管理說明
  - `concept-development/SKILL.md` 擴展工具列表和 FAQ
  - 所有 skill 明確標示 `save_reference_mcp` 為 PRIMARY 方法

### Changed

- **Reference 內容順序優化** - Abstract 移到 Citation Formats 之前
  - Foam hover preview 現在優先顯示 Abstract（更實用）
- **Foam settings 更新** - `foam.files.ignore` 改為 `foam.files.exclude`
- **sync_references Tool** - Markdown 引用管理器
  - 掃描 `[[wikilinks]]` 自動生成 References 區塊
  - 可逆格式：`[1]<!-- [[citation_key]] -->`，支援重複同步
  - 按出現順序編號，支援 Vancouver/APA 等格式
- **Foam Project Isolation** - 專案隔離功能
  - `FoamSettingsManager` 服務：動態更新 `foam.files.ignore`
  - `switch_project()` 整合：切換專案時自動排除其他專案
  - Whitelist 邏輯：只顯示當前專案的 `references/`
- **Reference Title Display** - Foam 自動完成顯示文章標題
  - frontmatter 加入 `title` 欄位
  - `foam.completion.label: "title"` 設定
- **MCP Tool Logging System** - 統一的工具日誌記錄
  - `tool_logging.py`: log_tool_call, log_tool_result, log_agent_misuse, log_tool_error
  - 日誌存放在專案目錄 `logs/YYYYMMDD.log`（跨平台支援）
  - 已整合至 draft/writing.py, project/crud.py, validation/concept.py, reference/manager.py
- **ReferenceConverter Domain Service** - 支援多來源參考文獻
  - 支援 PubMed, Zotero, DOI 來源
  - ReferenceId Value Object 確保唯一識別符
  - Foam [[wikilink]] 整合
- **Reference Entity 更新** - 新增多來源識別符欄位
  - unique_id, citation_key, source 欄位
  - `from_standardized()` 類別方法

### Changed

- **授權變更** - 從 MIT 改為 Apache License 2.0
- **日誌位置遷移** - 從系統 temp 目錄改為專案目錄 `logs/`
- **README.md** - 新增 MCP 協調架構說明、更新工具列表
- **ARCHITECTURE.md** - 新增 MCP Orchestration 架構圖
- **Prompts 更新** - `/mdpaper.concept` 和 `/mdpaper.search` 增加 MCP 協調流程說明
- **copilot-instructions.md** - 簡化為參照 AGENTS.md，避免重複

### Fixed

- **save_reference JSON 解析** - 處理 MCP 傳遞 JSON 字串的情況
  - 新增 `Union[dict, str]` 型別支援
  - 自動偵測並解析 JSON 字串輸入

### Deprecated

- `save_reference_by_pmid` - 改用 `save_reference(article=metadata)`

## [0.2.0] - 2025-12-17

### Added

- MCP 解耦架構：mdpaper 不再直接依賴 pubmed-search
- 多 MCP 協調模式：Agent 協調 mdpaper + pubmed-search + drawio
- 文獻探索工作區：`start_exploration()` / `convert_exploration_to_project()`
- Concept 驗證系統：novelty scoring (3 rounds, 75+ threshold)
- Paper type 支援：original-research, systematic-review, meta-analysis 等

### Changed

- Python 版本需求升級至 3.11+
- ReferenceManager 重構：接受 article metadata dict 而非 PMID
- 專案結構採用 DDD (Domain-Driven Design)

### Removed

- `infrastructure/external/entrez/` - 文獻搜尋移至 pubmed-search MCP
- `infrastructure/external/pubmed/` - 同上
- `services/strategy_manager.py` - 搜尋策略移至 pubmed-search MCP
- `tools/search/` - 搜尋工具改為 facade 委派

## [0.1.0] - 2025-12-01

### Added

- 初始版本
- MCP Server 框架 (FastMCP)
- 46 個 MCP 工具
- Word 匯出功能
- 參考文獻管理
- 草稿撰寫流程

[0.3.5]: https://github.com/u9401066/med-paper-assistant/compare/v0.3.1...v0.3.5
[0.2.2]: https://github.com/u9401066/med-paper-assistant/compare/v0.2.0...v0.2.2
[0.2.0]: https://github.com/u9401066/med-paper-assistant/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/u9401066/med-paper-assistant/releases/tag/v0.1.0
