# Progress (Updated: 2026-12-17)

## Phase A3c · 宿主示意圖

已測試宣告缺席、拒絕、授權與揭露不合格、圖片損壞、雜湊換版與重新審圖。使用本機合成圖檔，未向外部服務傳送資料。A4 接續處理估計值、分母、組別和時間窗。A6 驗證真實宿主及委派。

## Phase A3c · 全文

同一 PMID 換版保留引用鍵和舊資料。以鎖版 Asset-Aware v1.4.1 解析兩個合成 PDF，核對第 1 頁至第 2 頁的定位移動，拒收跨版 manifest、segmentation 及 blocks。另經 compact stdio 重讀與重審。舊單檔雜湊分析須重審。

## Local development

Use the staged-only policy in AGENTS.md and .githooks. Keep research-specific checks, separate topic branches and record the exact scope of local checks.

## Phase A3b · 來源與身分

已用 compact stdio、PubMed 本機 HTTP 快取和隔離安裝的 Zotero Keeper get_item 重播兩種匯入順序。同一份快取的原始回應摘要一致。衝突、人工編修與撤稿警示列入回歸。實跑方式見[相依與資料模型](../docs/design/dependencies-and-models.md)。

## Phase A · 啟動與交付基準

已核對 4 個 gitlink、5 個鎖版 archive、10 份技能、21 個跨語言結構與語義案例。核心與各產品測試見[執行範圍](../docs/design/dependencies-and-models.md)。RDE 嚴格合成回歸報告與重啟成功。未執行真實文獻庫寫入、宿主生圖交稿或跨產品轉稿。

## Phase A · 共同規格與局部防護

已建立離線 v1 規格、雙路線合成測例、全文與預審的依能力分工，以及 Phase 5 和 9／11 回歸。初次核對 Workbench 與 RDE 的目錄及封存樣例，未在兩端部署轉稿。

選測 249 項通過。以隔離的合成專案透過 compact MCP 呼叫 Pandoc 實際輸出 DOCX 及 PDF，Phase 9、11 均核對到指定檔案。發現 XeLaTeX 壓縮物件使純文字掃描誤判，已改查解析後目錄與頁樹。這是匯出驗收，未進行人類背書或跨宿主實測。

## 跨 repo 自動成稿稽核（修正前基準）

已盤點九個 repo，重現 Phase 5 的數值來源缺口與 Phase 9／11 的交付版本缺口。[稽核與驗收方案](../docs/design/academic-loop-audit.md)已列出對照實驗。尚未修改關卡、接入 RDE 或替換繪圖提供者。

## v1.5.0 · 回查來源重疊

結果引用與 protocol 的同一段文字重疊時，重標來源角色仍會提示缺少觀察證據。同檔案內獨立的結果段落可用。稿件指引提供應採取的修訂 action。

## v1.5.0 · 發版檢查分層

日常與 tag 採可辨識失敗的 smoke／edge。保留版本一致性、跨平台與實際安裝驗證。需檢查跨層退化時才明確執行完整 Python 回歸。

## v1.5.0 · 科學推論與結果漏報

兩種 MCP 介面的相同資料均可重現漏報、方法來源冒充觀察、版本修訂與缺測揭露。已通過 10 個直接涵蓋本次與 v1.4 相容性的 smoke／edge 案例，也以既有已審閱教學稿從正式 Word 工具重新匯出並重讀。

## 2026-12-03 · v1.4.0 單一 agent 全稿寫作

新增主張登錄及段落連結、讀者順序全稿檢視與逐段逆向大綱。測試材料包含一整篇虛構的前後期研究、結果表及研究設計。

實際審讀揭露兩個判定差異。Word 與 PDF 匯出現會檢查已登錄主張之稿件的完整 Phase 7。概念驗證、起草與審讀會依稿型處理必要內容，原著的創新性要求與學生論文的研究問題要求皆有回歸驗證。

## 2026-11-30 · v1.3.0 論文流程圖共編

完成原生畫布建立、讀回與版本快照。以配對編輯器實測修改標籤與位置後匯出 PNG，並將匯出物加入回歸測試。

## Done

- **v1.2.0 Agent-First & Cognitive Writing Harness (2026-11-27)**:

  - Empirical end-to-end dogfooding of the 12-tool compact MCP surface uncovered 10 concrete agent-friction defects (`report_tool_progress` `ValueError` outside request context, empty project name creating `untitled`, `writing_hooks` hardcoding `manuscript.md`, `analysis_save` rejecting `list[str]`, 15 KB `doctor` dump, 19 full-only leaks + 4 wrong actions in `SERVER_INSTRUCTIONS`, leaks across all 9 bundled agents and 7 lifecycle hooks, and `development`-mode hook noise).
  - Added six high-leverage harness actions within the unchanged 118 full / 12 compact surface: `pipeline_action(action="next")` (GPS next-step navigator), `reference_action(action="evidence_pack")` (single-call drafting evidence digest), `draft_action(action="brief")` (5-layer cognitive drafting brief), `draft_action(action="thread")` (`NarrativeThreadStore` `.memory/narrative-thread.yaml` with auto-refreshed section handoffs), `run_quality_checks(action="coherence")` (`COH-1..3` prose flow/echo/terminology + `THR-1..3` novelty/selling-point/aim-answer/abstract-numeric threading), and `run_quality_checks(action="repair_plan")` (prioritized patch loop).
  - Dogfooding smoke caught a real signal-to-noise collision where 6-gram `COH-2` penalized legitimate 7-word canonical medical phrases enforced by `COH-3`; refined `COH-2` to 8-gram verbatim clauses (`>=2` overlapping) with matched-snippet reporting.
  - Achieved zero full-only tool leaks across `SERVER_INSTRUCTIONS`, all 9 bundled research/review agents, `guidance.py`, `writing_gates.py`, `_recovery.py`, and all 7 `mdpaper_hooks` + `antigravity_dispatch.py`; added `library_action(action="help")`, fuzzy `"Did you mean?"` errors, section-aware `writing_hooks`, inline auto-hook previews, and `install-smoke.cjs` Electron exit-134 retry resilience.
  - Reduced `code-quality-authority.json` exceptions from 102 to **99** across 472 Python files; added `tests/test_agent_harness_ergonomics.py` and `tests/test_cognitive_writing_smoke.py`; verified full pre-release pytest **2,119 passed / 0 failed**, compact greedy smoke 0 errors, mypy (472 files), ruff, bandit, vulture, authorities, and bundle parity.

- **v1.1.1 Antigravity native plugin + Foam 0.47 MCP + critical-only CI (2026-11-26 — Published: PyPI + GitHub Release)**:

  - Converged all local/remote branches onto `master` (`revamp/p2-plugin` `408fe99` fast-forwarded; verified all other branches are already ancestors) and cleaned machine-specific paths out of `.vscode/mcp.json`.
  - Extended `scripts/build_agent_plugin.py` to generate Antigravity-native `plugins/med-paper-assistant/mcp_config.json`, `rules/AGENTS.md`, 9 `agents/*.md` subagents, `.agents/plugins.json`, and `.agents/skills.json` (75 generated files total). Live-verified via Antigravity Language Server `GetAllPlugins`: 6 MCP servers, 25 skills, 9 agents, and plugin rules discovered cleanly.
  - Added `.agents/hooks.json` and pure-stdlib fail-open `scripts/hooks/antigravity_dispatch.py` (with `copilot_hook_guard.py` updated for `run_command`/`write_file`/`toolCall`), plus `tests/test_antigravity_hooks.py`. Trimmed `AGENTS.md` from 24,021 bytes to ~20.4 KB to stay safely under Antigravity's 24,000-byte rule cap.
  - Finished Foam 0.47 modularization (`foam_graph_views.py`, `shared/foam_queries.py`; ratchet 105 → 102) and read-only Foam MCP (`vscode-extension/src/foamMcp.ts` + `node_integrations.foam` in `mcp-integration-lock.json` + `foamMcp.test.ts`).
  - Narrowed push/PR `.github/workflows/ci.yml` to critical gates only (`ruff check`, `bandit`, authority/plugin drift, `contract|mcp|smoke` pytest, MCP boot, compact smoke, VSX compile/test, docs structure) while moving formatting/static analysis/full pytest/full greedy smoke/VSX validate/dashboard lint into `.pre-commit-config.yaml` (33 hooks) and weekly/manual/release runs; codified targeted-only development testing across docs.

- **Tiered CI + pre-commit parity + dedup (2026-11-05)**:

  - `scripts/ci_changed_areas.py` (stdlib, fail-open) feeds a `Detect Changed Areas` job; every `ci.yml` job is gated by a job-level `if:` on its area (`python`/`vsx`/`dashboard`/`markdown`/`sdk2`) so required-check names never change. The smoke OS matrix runs on all three platforms for OS-sensitive paths, on Windows only for other `src`/`tests` edits, and is empty otherwise. It also adds a weekly full cron and a concurrency group, and `check_consistency.py` now runs in CI.
  - `.pre-commit-config.yaml` rewritten: commit tier ≈15 s (ruff/format/mypy/vulture/drift/ratchet/consistency/VSX bundle/npm lock) and pre-push tier ≈3 min (Bandit, tool-surface, pytest, MCP boot, greedy compact/full, VSX lint/test). Before this change pre-commit had never been installed in `.git/hooks`.
  - CI history before this change: 127 runs, 54 green / 72 red; failure classes were lint/format, count/doc drift and bundle drift, all now caught by the commit tier.
  - Dedup: `guard_manuscript_tool` replaces 3 guard functions plus 1 inline guard; the application and infrastructure content-integrity copies now delegate to `domain/services/content_integrity_inspection.py` (−212 lines); the export smoke preamble and the Foam page iterator are shared. jscpd for `src` is ≈0.4%, and the remaining clones are mostly declarative constraint data.
  - Tests: removed 7 trivial `test_base_has_*` tests and added classifier + workflow/pre-commit parity contracts. Test mix: ≈60% behavioural, 22% edge, 11% smoke/E2E, 4% simple, 3% repo-text contract.
  - Fixed the greedy smoke misclassifying the export gate's `review loop not completed` as a failure; it only appeared on machines with pandoc.

- **v1.1.0 revamp released (2026-11-04)**:

  - Released from `master` `bc84fc9` (annotated `v1.1.0`, exact-SHA CI `41855834723` green). Release run `41856686869`: authority, three-platform smoke, Python, lint/security, SDK2 archives, bundle drift, build + isolated wheel/VSIX install smoke, PyPI 1.1.0 and the GitHub Release all passed. Release asset SHA-256: VSIX `5f6a8b2e…5978`, wheel `d54c0d21…e208`, sdist `3cd5a1ea…06ee`.
  - The first `v1.1.0` attempt (`2792249`, run `41853307314`) stopped at the VSIX install smoke before any publish job because it still expected CGU's removed `cgu/server.py`; fixed in `bc84fc9` with a CI-time regression test, then the unpublished tag was moved.
  - VS Marketplace is still pending (degraded path shown in the GitHub Release). The OIDC job failed its `npm audit` gate (pinned Aug vsce → `@azure/msal-node` 6.0.1, GHSA-xcx6-jx8p-x3h5); `release.yml` now builds vsce v4.1.0 `33c66df` with `@azure/identity@4.14.1`. `marketplace-recovery.yml` run `41860452886` verified the asset but Marketplace rejected the repo `VSCE_PAT` (expired/revoked). Needs the publisher owner to renew `VSCE_PAT` (then dispatch recovery with the VSIX SHA-256) or add a Marketplace trusted-publishing policy for `release.yml`.
  - P2 Agent Plugins package generated by `scripts/build_agent_plugin.py` (compact mdpaper + 5 companion MCPs, skills, agents, three marketplaces) and checked in CI/release.
  - Lifecycle hooks ported to stdlib Python run in-process by `hook_dispatch.py`; Windows entries use `pythonw.exe` with explicit `powershell`/`bash` commands, fixing focus stealing and WSL-bash denials.
  - P5 companion pins refreshed (asset-aware 1.4.1, pubmed-search 0.8.0, CGU 0.9.0, zotero-keeper 2.4.0); CGU/pubmed breaking renames propagated to skills, agents, prompts, docs, server instructions, concept validator and extension help. Vendored PubMed skills now sync verbatim via `scripts/sync_companion_skills.py --check` (CI + release).
  - Modular refactor of persistence engines/managers, drafter, citation assistant, export pipeline, concept validator and project/reference/review/draft/analysis/export MCP tools into packages; code-quality ratchet 388 → 144 → 108 exceptions with an unchanged 118/12 tool surface.
  - P4: the VSIX contributes bundled skills/agents/prompts natively (`chatSkills`/`chatAgents`/`chatPromptFiles`, VS Code 1.109+) with per-asset workspace-override `when` clauses.
  - P3: explicit workspace binding — `workspace_state_action(action="bind", workspace_dir=...)` / `get_workspace_state(workspace_dir=...)` rebinds ProjectManager, WorkspaceStateManager and tool telemetry; responses report `workspace.root`/`source` (`bound`/`env:*`/`plugin_data`/`cwd`) plus a `binding_hint` when the root looks like the plugin install.
  - Validation: full pytest 2061 passed; Ruff, format, mypy (461 files), vulture, tool-surface/count authorities, bundle parity and agent-plugin check all green.

- **v1.0.3 Phase gate alignment release (2026-09-01)**:

  - Synchronized all public version surfaces to 1.0.3 and updated CHANGELOG, README EN/zh-TW, ROADMAP, website navigation, technical design, human guidance, and bundled VSIX mirrors.
  - Passed Python fast 1691/1691, contract 36/36, MCP 43/43, targeted pipeline/docs 209/209, basic smoke 14/14, watermark 3/3, and all five immutable SDK2 archive smokes.
  - Passed tool-surface/code-quality/consistency authorities, Ruff, format, mypy, Bandit, vulture, strict 36-page MkDocs, and scoped Markdown/diff checks without increasing the existing code-size debt ratchet.
  - Under Node 24, passed VSIX lint, 174/174 tests, bundle parity, 92/92 validate, package build, zero production audit findings, and a real isolated install into the pinned VS Code 1.101.2 CLI; Dashboard lint/build/audit also passed.
  - Published five segmented release commits and annotated `v1.0.3` at exact source `c2c944d68855a5ace18ccdaabef81a0f893fb01c`; exact-SHA CI `33489369223` and Pages `33489369227` passed.
  - Published PyPI 1.0.3 and the GitHub Release. Independently downloaded public SHA-256: wheel `147bfe361eca570c47bb012e026e9991eeb92367943b957863c636fc3483091f`, sdist `b465e5cadf83be7f6ad5a9145bcae9b46257dffed6e6639644b4935ca235a0a9`, VSIX `fd8853436da9ad3f2657e4bb8b87eaae9188d552c3cfd8d69379589c6a325ef7`.
  - Verified both PyPI publish-v1 attestation subjects and their GitHub `u9401066/med-paper-assistant` / `release.yml` publisher identity. The public pipeline page returns HTTP 200.
  - Release workflow `33490110941` passed authority, three-platform smoke, external archives, Python, lint/security, bundle, build, isolated wheel/VSIX install, PyPI, and GitHub Release. VS Marketplace alone failed after one safe retry because Microsoft's `/_apis/gallery/token` returned 404; the verified VSIX remains attached as the fail-closed fallback.

- **Phase gate design/code/website truth alignment (2026-09-01)**:

  - Audited all 14 code phase values (`0, 1, 2, 21, 3, 4, 5, 6, 65, 7, 8, 9, 10, 11`) against `PipelineGateValidator`, Auto-Paper workflow/design documents, and the public MkDocs site.
  - Added a technical phase-gate contract that distinguishes CRITICAL code enforcement, workflow obligations, and WARNING/INFO advisories, with a concrete recovery path for every phase.
  - Rewrote the public pipeline page in plain language around “what you get / what really blocks / how to fix it / what needs human judgment”.
  - Corrected overclaims around Phase 4 approval coverage, Phase 6 unresolved-critical enforcement, Phase 8 formatting/budget checks, and Phase 11 completion markers; corrected C7 to the implemented C7a counts, C7b asset coverage, and C7d cross-references.
  - Added a contract test deriving phase coverage from the code authority and requiring both design and human documentation for every phase. Validation: 100 targeted docs/pipeline tests passed; 36-page/52-Mermaid/8-SVG site validation, strict MkDocs, Ruff, Prettier, and local-link checks passed.

- **v1.0.2 SDK2 migration audit and release preflight (2026-09-01)**:

  - Confirmed the root remains SDK2-only with 118 full / 12 compact tools and no FastMCP/SDK1 fallback; initialized all submodules and preserved their immutable authority revisions.
  - Upgraded compatible stable dependencies and lockfiles, including MCP 2.1.1, C2PA 0.37.8, remove-ai-watermarks 0.36.0, Node 24 build baselines, Next.js 16.3.4, and current compatible VSIX tooling. Kept ESLint 9.39.5 because the current Next plugin stack crashes under ESLint 10.
  - Removed low-value fake, print-only, exception-swallowing, manual, and permanently skipped tests. Added contract/MCP/smoke markers plus `tests/README.md` so release-relevant layers are independently runnable.
  - Actual root MCP runs passed: basic smoke 14/14; compact 11 ok + 1 designed external skip; full 113 ok + 3 expected preconditions + 2 designed skips; 0 broken / 0 unexpected errors. Exact archive SDK2 smokes passed for all five external MCPs.
  - Final local gates passed: Python fast 1690 passed / 7 skipped / 25 deselected; contract 35/35; MCP 43/43; watermark integration 3/3; external archive 5/5; Ruff, format, mypy, Bandit, vulture, authority/consistency, strict MkDocs, wheel/sdist build, VSIX Node 24 lint + 174 tests + bundle/package, Dashboard Node 24 lint/build, npm audit, and `git diff --check`.
  - Synchronized README EN/zh-TW, VSIX/Dashboard development requirements, MCP2 content-integrity documentation, workflow references, CHANGELOG, lock/version assertions, and bundled Python parity without overwriting unrelated user work.
  - Synchronized all public version surfaces to 1.0.2 and built the local release artifacts. Full-suite coverage is reported honestly at 66.43%; the release guidance now follows the executable CI gates and forbids inflating coverage with tests that do not exercise production behavior.
  - Published four intentional release commits plus one Markdown authority fix; annotated `v1.0.2` points to `43a74f85e767561c7fc883717805231ba5b0c921`, and exact-SHA CI `33484784062` passed every platform and quality job.
  - Published PyPI 1.0.2 and GitHub Release wheel/sdist/VSIX. SHA-256: wheel `29d74fc971e78bd400efaf03f441f54307749e340ada074e1ece5b17f804857b`, sdist `ea3e10574b44d20fb8f76573765fa66b0907e77a8ee9de5e12eca0c3acaed35e`, VSIX `65c346e907c667b38d92b0d951d87c398c04e42775f5fb9a233eb9f657f88e22`; both PyPI provenance subjects match the public artifacts and `release.yml` publisher.
  - Release workflow `33485127367` passed release authority, three-platform smoke, Python/security/archive/bundle/build/install, PyPI publish, and GitHub Release. VS Marketplace OIDC alone failed twice because Microsoft's endpoint returned 503; the release remains fail-closed and supplies the verified VSIX fallback.

- **v1.0.1 trust, reproducibility, and public release (2026-08-18)**:

  - Published five intentional root commit groups plus release-workflow hardening to `master`; annotated `v1.0.1` points to release source `b4ef4c7` and current `master` is `6766ddd`.
  - Passed tag-source CI `32039614054`, post-hardening CI `32041426671`, Pages `32039237364`, three-platform smokes, 1,698-test remote Python suite, VSIX 174/174, full/compact MCP, watermark, security, bundle, wheel-install, real VS Code install, and five immutable SDK2 archive gates.
  - Published PyPI 1.0.1 wheel/sdist and GitHub Release wheel/sdist/VSIX. Public SHA-256 values are wheel `8425bbb9…7918`, sdist `c7763c3c…3f9`, and VSIX `391ebc2d…050c`; PyPI publish attestations match the downloadable GitHub files byte-for-byte.
  - Release attempt 8 succeeded in every job except VS Marketplace. Microsoft Marketplace still returns 404 for `/_apis/gallery/token`; the public listing remains 0.7.10, while the v1.0.1 release explicitly reports the degraded channel and supplies the verified VSIX.
  - Added exact-SHA successful-CI archive-evidence reuse to prevent GitHub codeload outages from weakening or indefinitely blocking an already-proven release; fallback direct archive smokes remain fail-closed.

- **v1.0.0 SDK2-only + auditable academic-writing release (2026-08-17)**:

  - Migrated the root server and all five managed integrations to official MCP SDK2 contracts; removed FastMCP/SDK1, floating `uvx`, arbitrary PATH reuse, and the Draw.io npm fallback.
  - Added immutable integration authority, direct/stdio/archive smokes, compact/full exact-count boot gates, and Marketplace definitions for all managed servers including Asset-Aware.
  - Compressed the default surface to 12 workflow tools while retaining 118 advanced tools plus three prompts/resources.
  - Added fail-closed PubMed VERIFIED provenance and read-only content-integrity receipts with C2PA support and human review for uncertain raster assets.
  - Refreshed dependencies, dashboard async React state, docs/harness/site/governance, release scripts, wheel smoke, real VSIX install smoke, and Marketplace OIDC publishing.
  - Prepared synchronized v1.0.0 version surfaces and changelogs; completed local Python 1605-test, VSIX 150-test, full/compact greedy, archive, wheel, package, docs, security, and authority gates.
  - Applied the GitHub description, five governance topics, and 15 structured labels while retaining existing labels and the `master` default branch.
  - Published seven segmented root commits and tag `v1.0.0` at `340b0a4`; root CI run `32025463212` and all code/build/install jobs in the release workflow passed.
  - Published PyPI 1.0.0 and GitHub Release wheel/sdist/VSIX with matching SHA-256 digests; GitHub Pages remains green.
  - Exercised Marketplace OIDC publishing, which failed at Microsoft's `/_apis/gallery/token` endpoint with 404. The public Marketplace remains on 0.7.10, while the release page exposes the verified VSIX and explicitly reports the degraded Marketplace status.
  - Closed badge-only PR #14 because it lacked reproducible assessment evidence; deleted two stale branches after confirming both had zero commits not already reachable from `master`.

- **GitHub Pages Wiki + visual architecture (2026-07-15)**:

  - Replaced the dependency-free 13-page card index with a 32-page MkDocs Material Wiki at `u9401066.github.io/med-paper-assistant`
  - Added 11 topic-oriented Wiki guides spanning repo orientation, research pipeline, evidence, 13 outputs, cross-agent architecture, MCP, workspace state, quality, release operations, and a visual atlas
  - Added 48 native Mermaid diagrams and five new SVG maps; updated three legacy SVGs and validated all eight for XML/accessibility plus rendered readability
  - Added locked GitHub Pages build/deploy workflow and source contract tests for navigation completeness, links, diagrams, SVG accessibility, and deploy ordering
  - Local gates passed: docs source validator, 7 targeted tests, Ruff, and `mkdocs build --strict`
  - Published commit `153e3b0` to `master`, enabled workflow-based GitHub Pages, set the repository homepage, and verified six public routes with HTTP 200
  - Remote `Documentation Pages` run `29381248488` and main CI run `29381248501` passed, including three-platform smoke, Python, VSIX, lint/security, Markdown, and Dashboard gates

- **v0.9.0 formal-output and production harness (2026-07-14)**:

  - Expanded the canonical domain registry from 7 to 13 output profiles and DomainConstraintEngine from 69 to 110 base constraints
  - Added full concept templates and writing prerequisites for proposal, closeout, student, conference, thesis/dissertation, and arXiv/preprint outputs
  - Made concept validation profile-aware, including novelty opt-out and validation-mode cache isolation
  - Added a tamper-detecting exemplar-use audit store and consolidated MCP facade action with hard non-evidence/non-citation/non-copy policy
  - Removed Application→Infrastructure imports through application-owned Protocol ports and added static DDD boundary tests
  - Reached zero vulture findings at 80% confidence and fixed legacy reference-analysis migration plus greedy-smoke data fixture failures
  - Added a dependency-free documentation hub, validated 13-page manifest, formal profile guide, and Mermaid production/DDD diagrams
  - Greedy MCP smoke: 118 total, 116 ok, 2 designed skips, 0 broken/error; basic install smoke: 14/14
  - Packaged and install-smoked `medpaper-assistant-0.9.0.vsix`; VSIX tests 169/169 and validate 92/92
  - Final release matrix: Python 1523 passed / 8 skipped / 26 deselected; Ruff, format, mypy, Bandit, vulture, consistency, tool authority, docs build, MCP boot, npm audit, bundle parity, wheel/sdist content, and VSIX install smoke all passed
  - Closed release-runner drift found by the first remote dry run: npm 11 lockfile now includes optional `@emnapi` packages, clean `npm ci` passes, and all tracked Markdown passes CI-pinned Prettier 3.1
  - Published annotated `v0.9.0` at `4d1bec7`; master CI passed, PyPI trusted publishing succeeded, and GitHub Release carries the VSIX, wheel, and sdist
  - VS Marketplace publish remains externally blocked by `TF400813` for the configured `VSCE_PAT`; the VSIX itself packages, validates, installs, and is available on GitHub Release

- **Cross-agent production refresh foundation (2026-07-14)**:

  - Added native Claude Code plus shared Codex/OpenClaw skill entrypoints and a platform-neutral academic-writing workflow
  - Added proposal/closeout/student/preprint and exemplar role contracts before code-level profile expansion
  - Fixed URL-safe JSONC parsing across MCP smoke, Foam settings, and pipeline doctor
  - Repaired five invalid/missing skill frontmatters and added all-skill discovery tests
  - Restored a real VSIX ESLint gate and synchronized managed Python/skill bundles
  - Merged upstream v0.8.0 with its constraint ledger, hook applicability, adversarial tests, DOI validation, and current pinned integrations
  - Upgraded ESLint/typescript-eslint/VSCE/Vitest and lockfile dependencies; npm audit reduced from 22 vulnerabilities to zero
  - Validation: Python 1475 passed; VSIX 169 passed; smoke 14/14; validate 92/92; ruff, format, mypy, bandit, bundle, npm audit, and VSIX install smoke passed

- **v0.7.11 Phase gate + release hardening (2026-05-19)**:

  - Completed six-agent-per-phase formal review follow-up for the 13 checkpoint surface and implemented the release-blocking fixes found in Phase 8-11.
  - Hardened Phase 8 reference sync, Phase 9 export integrity, Phase 10 D1-D9 meta-learning provenance, and Phase 11 final-delivery prerequisites.
  - Added DOCX/PDF post-export validation in `ExportPipeline`; corrupt/missing export files no longer report success.
  - Added structured `analysis_steps` to `MetaLearningEngine` audit records and made Phase 10 reject count-only audit YAML without matching `run_meta_learning` event provenance.
  - Packaged runtime templates/CSL/journal profiles into the PyPI wheel and added cross-surface template path resolution.
  - Fixed Git ahead/behind parsing for final provenance checks and G9 hook warnings.
  - Updated project skeletons so manuscript/library-wiki projects create `.audit/` and expose `paths.audit`.
  - Hardened release workflow: least-privilege permissions, pinned `setup-uv` 0.10.0, frozen installs, `lint-security` publish dependency, package.json version validation without Node pre-setup.
  - Scoped Hatch sdist includes after detecting a 590 MB accidental sdist; rebuilt sdist is 772 KB and wheel is 656 KB with templates included.
  - Updated README EN/zh-TW, CHANGELOG, ROADMAP, auto-paper guide, MCP instructions, source/VSIX skills, and bundled Python mirror to facade-first guidance.
  - Packaged `vscode-extension/medpaper-assistant-0.7.11.vsix` (1.9 MB).
  - Verification passed: Python 1305 passed / 1 skipped / 26 deselected; VSIX 169 passed; `npm run validate -- --skip-tests` 92 passed; ruff, ruff format, mypy, bandit, MCP boot, tool-surface authority, uv build, VSIX smoke, wheel-template smoke, npm audit, and `git diff --check` passed.
  - Published segmented commits and annotated tag `v0.7.11` to GitHub. CI passed on `master`; release workflow passed validate/smoke/test/security/build/PyPI, but VS Marketplace publish failed because `VSCE_PAT` was not authorized. GitHub Release was manually created with VSIX, wheel, and sdist assets.

- **v0.7.10 upstream dependency + docs/harness release prep (2026-05-13)**:

  - Rebasing completed on top of upstream `origin/master` `8db10ed` (`v0.7.9`), using remote latest as conflict authority.
  - Updated external MCP contracts: PubMed Search MCP 0.5.9 / 46 tools, Asset-Aware MCP 0.6.30, CGU upstream master, regenerated `uv.lock`.
  - Updated setup/migration/VSX runtime for PubMed `NCBI_EMAIL`, `pubmed_search.presentation.mcp_server`, and `uvx pubmed-search-mcp`.
  - Updated README EN/zh-TW, Auto-Paper guide, multi-stage review design, skill/prompt assets, SVG/banner, VSX README/package wording, and repo counts to 117 full / 22 compact, PubMed 46, total ~176 tools, 79 hooks, and 13 pipeline checkpoints.
  - Corrected VSIX bundle scope back to authority-defined curated surface: 14 skills, 13 prompt workflows, 9 agents, 4 templates, 7 support files, 10 chat commands, 11 palette commands.
  - Added tests for 13 checkpoint docs, PubMed harness currency, tool-surface authority, source/bundle mirror sync, and PubMed migration/runtime entrypoint behavior.
  - Added pre-commit/ruff exclusions for external mirrored code under `integrations/` and `vscode-extension/bundled/` so source/bundle parity is not broken by root formatters.
  - Fixed Windows CI path/config tests by making UTF-8 text decoding explicit in `tests/test_config_paths.py`.
  - Packaged `vscode-extension/medpaper-assistant-0.7.10.vsix` (1.9 MB).
  - Verification passed: `uv lock --check`; `uv run ruff check .`; `uv run mypy src --ignore-missing-imports`; `uv run pytest` (1285 passed / 1 skipped / 26 deselected); `uv run python scripts/sync_repo_counts.py --check`; `uv run python scripts/smoke_test.py` (14 checks); `npm run bundle:check`; `npm test` (169 passed); `npm run validate` (92 passed / 0 warnings / 0 failed); `git diff --check`.
  - Published `v0.7.10`; release workflow and CI completed successfully after the CI follow-up commit/tag alignment.

- **Post-v0.7.10 CI/hook hygiene follow-up (2026-05-13)**:

  - Updated GitHub Actions workflows to Node 24-ready major actions and switched Node jobs to Node.js 24 to address deprecation warnings.
  - Changed `scripts/hooks/paper_precommit.py` so non-draft commits skip silently and staged draft commits only scan projects with staged draft files.
  - Added workflow contract tests and paper-precommit regression tests for the new behavior.
  - Validation passed: `tests/test_embedded_hooks.py`, `tests/test_ci_workflows.py`, targeted `ruff check/format`, `paper_precommit.py`, and `git diff --check`.

- **v0.7.9 Vancouver export + FOAM compatibility release prep (2026-04-24)**:

  - Fixed Vancouver/BJA superscript DOCX/PDF export raw `[@citekey]` leakage by always enabling Pandoc citeproc when bibliography data is present and adding `vancouver-superscript.csl`
  - Stripped hand-maintained References sections before citation conversion so reference-list `[[ref_key]]` trailers cannot contaminate exported references
  - Added DOCX XML raw citation token smoke checks for `[@`, `[[`, and `]]`
  - Split manuscript citation conversion from FOAM library-wiki links/embeds/anchors/aliases and aligned C5/C10/C11/C14 hooks to the shared parser
  - Folded remaining `codex/check-design-errors` branch fixes into master: `exports/` paths, workspace state `MEDPAPER_BASE_DIR`, and resolved project-path audit loop cache keys
  - Targeted validation passed: citation converter, wikilink validator, export pipeline, Pandoc exporter, C5, and FOAM citation hook compatibility

- **v0.7.6 agent-friction release prep (2026-04-24)**:

  - Added Phase 0 source-material intake, asset-aware ingestion receipt recording, Phase 2.1 pending-source blocking, and F4 data-anchor provenance validation
  - Added C14 claim-evidence alignment with claim-type severity for novelty, causality, superiority, magnitude, and certainty claims
  - Added `pipeline_action(action="doctor")` for one-shot 11-phase readiness, external MCP, and recent gate diagnostics
  - Added Phase 9 DOCX XML smoke via `inspect_export(action="docx_smoke"|"xml_smoke")`
  - Updated authority-driven docs/counts to 117 full / 22 compact + 3 prompts + 3 resources
  - Validation completed: targeted facade/export/C14 tests 69 passed; tool-surface authority 2 passed; full pytest 1254 passed / 17 skipped / 1 deselected; bundle check and VSIX TypeScript compile passed

- **v0.7.3 path guard + MCP surface release prep (2026-04-23)**:

  - Added central cross-platform filename/path guard and applied it across draft, analysis assets, data artifacts, validation, project/library/reference/export/storage/review entrypoints
  - Fixed `draft_action(write section=...)` empty filename regression, restored compact `analysis_action` asset routes, repaired data-artifact manifest detection, aligned `validation_action` aliases, and removed BJA/en-GB A5 false positives
  - Synced source and VS Code bundled Python runtime with zero mirror drift
  - Updated authority-driven docs/counts to 115 full / 22 compact + 3 prompts + 3 resources
  - Validation completed: compileall, tool-surface authority, repo count sync, source/bundled parity, targeted path-guard suite 479 passed, full non-integration suite 1208 passed

- **v0.6.4 release prep (2026-04-14)**:

  - main mdpaper tool surface compactification landed (full 94 / compact 44 default)
  - workspace and setup defaults now inject `MEDPAPER_TOOL_SURFACE=compact`
  - VSX runtime defaults to compact surface and tests assert env behavior
  - root/zh-TW/VSX documentation aligned to full vs compact counts
  - changelog + version bump prepared for segmented commit/push/tag flow

- v0.4.6: uvManager.ts — cross-platform uv auto-detection + headless installation for zero-config marketplace mode
- v0.4.6: extensionHelpers.ts — 6 pure functions extracted from extension.ts for testability
- v0.4.6: Marketplace mode uses uvx med-paper-assistant (PyPI isolation, no PYTHONPATH)
- v0.4.6: Test expansion 52 → 106 vitest (extensionHelpers 30, packaging 21, uvManager 20, extension 35)
- v0.4.6: Fixed mcp.json skip check (require both mdpaper + med_paper_assistant)
- v0.4.6: Fixed getPythonPath only returning uv for med-paper-assistant pyproject.toml
- v0.4.6: CHANGELOG, ROADMAP, version bump completed
- v0.4.6: git add + commit + push + tag — released
- Humanizer anti-AI update: ANTI_AI_PHRASES 76→133 (12 categories), AI_TRANSITION_WORDS 25→33, 4 new A3b structural checks (#6 negative parallelism, #7 copula avoidance, #8 em dash, #9 false ranges), 12 new tests
- VS Code Copilot Lifecycle Hooks: 7 hook scripts (session-init, prompt-analyzer, pre-tool-guard, post-tool-check, pre-compact-save, subagent-init, session-stop) + config + design doc
- MCP instructions fix: removed ghost save_diagram_standalone, added insert_figure/insert_table/list_assets to DATA ANALYSIS, updated DIAGRAM WORKFLOW
- Tool count sync: 85→86 tools (review/ 21→22), sync_repo_counts.py --fix across 5 files (22 stale counts fixed)
- **Paper-type-aware reference minimum enforcement**: Hook A7 + Phase 2 Gate paper-type-aware + B003 constraints + journal-profile minimum_reference_limits + 15 new tests (839 total)
- **VSX Phase 2+3**: runWithTools() 5-round tool-calling loop + 8 command-specific tool filters + DrawioPanel WebviewPanel + /drawio command + 77 Hooks
- **Governance Review Stack**: Concept Review Gate (novelty<75 block) + Pipeline Gate Validator (Phase 4/7/9/11) + C12/C13 hooks + template
- **Draw.io submodule doc**: MEDPAPER_INTEGRATION.md in integrations/next-ai-draw-io (d289938)
- **Stale project state bug fixed**: unified ProjectManager singleton + MEDPAPER_BASE_DIR path resolution; fixed VSX wrong-project reads
- **AutoPaper execution hardening**:
  - VSX `/autopaper` now executes MCP tool loop instead of static markdown-only flow
  - Added `TOOL_FILTERS.autopaper` + `buildAutopaperExecutionPrompt()`
  - Phase 5 `section_approval` is now a real hard gate (checkpoint + approved required sections mandatory)
  - Synced bundled `auto-paper` skill with source workspace skill
  - Tests: Python 876 passed, VSX 126 passed
- **Asset review receipt hard gate for figures/tables**:
  - New `review_asset_for_insertion()` tool records auditable review receipts before captioning/insertion
  - `insert_figure()` / `insert_table()` now refuse captions without matching receipts
- **Enforcement gap closure (P0–P1)**:
  - P0: `scripts/hooks/paper_precommit.py` registered in `.pre-commit-config.yaml` — runs P1/P2/P4/P5/P7 on `git commit`
  - P1: `write_draft` and `patch_draft` now auto-run A-series hooks (embedded, agent cannot skip)
  - B2: `patch_draft` blocks modification of 🔒-protected content in `concept.md`
  - 11 new tests, 916 total passing
  - Phase 5 + Hook F validate caption/asset review linkage
  - Tests: Python fast suite 881 passed
- **Hook mechanism full audit + fix (2026-03-17)**:
  - Complete audit of all Code-Enforced hooks (A/B/C/D/F/P/G/R series)
  - Fixed `run_post_manuscript_hooks()` missing C10-C13 in batch runner
  - Fixed MCP `run_writing_hooks` aliases: ALL missing A7+C7B, POST-WRITE missing A7, POST-MANUSCRIPT missing C7B
  - Fixed `HOOK_CATEGORIES` missing P (pre-commit) + G (git-hooks) entries
  - Updated MCP tool docstring to list all 40 hooks
  - Updated Engine class docstring (A-series A1–A7, F not F1–F4, P-series P1/P2/P4/P5/P7)
  - Corrected hook count: 36→52 Code-Enforced / 42→26 Agent-Driven (total still 78)
  - AGENTS.md + copilot-instructions.md tables fully aligned with code
  - 905 tests all passing, 0 regressions
- **Weak model resilience — 3 hooks Code-Enforced (2026-03-18)**:
  - Converted B2 🔒保護內容, C2 投稿清單, P6 記憶同步 from Agent-Driven to Code-Enforced
  - B2: delegates to P5 with hook_id remapped; runs in post-write batch
  - C2: check_submission_checklist() reads journal_profile required_documents; 8 doc type patterns; runs in post-manuscript batch
  - P6: check_memory_sync() checks .memory/ and memory-bank/ mtimes (7200s threshold); runs in precommit batch
  - save_reference() deprecation guardrail with log_agent_misuse()
  - 17 new tests (B2×4, C2×8, P6×5) + 21 weak model simulation tests — all passing
  - Hook count: 52→55 Code-Enforced / 26→23 Agent-Driven (total still 78)
  - All docs synced: AGENTS.md, .github/copilot-instructions.md, vscode-extension/copilot-instructions.md, memory-bank/activeContext.md

## Doing

- **VS Marketplace recovery**：v1.0.3 的 PyPI、GitHub Release 與 attached VSIX 已完成；Marketplace OIDC token endpoint 目前回 404。Recovery workflow 已具 tag/version/SHA/install/PAT/gallery fail-closed checks，但需 Microsoft 恢復 OIDC endpoint、owner 使用有效短期 `VSCE_PAT`，或由 portal 上傳同一份已驗證 VSIX。

## Next

- Implement ranked evidence-context ledger, perspective question map, and bounded branch audit artifacts
- 依 `code-quality-authority.json` 逐步拆分 391 項 legacy size exceptions；每次只允許縮減，不允許新增或成長
- Configure a Marketplace-supported workload identity/trusted-publishing policy, rotate a short-lived authorized PAT for the guarded recovery workflow, or use the publisher portal to upload the already verified v1.0.3 VSIX; do not reuse the unauthorized legacy PAT.
- Build a code-level autopaper orchestrator (reduce reliance on SKILL-only sequencing)
- Add semantic repair loop after hook failures (patch -> rerun hooks -> converge/regress/escalate)
- Phase 5c TreeView/CodeLens/Diagnostics features
- Dashboard Webview embedding
- CI/CD pipeline for automated VSIX publish
