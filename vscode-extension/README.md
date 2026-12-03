# MedPaper Assistant - VS Code Extension

Compact-first MCP research workspace for manuscript and library-wiki workflows, with Phase 0 source-material intake, managed tools, prompts, Foam graph views, and bundled guides.

![MedPaper Assistant marketplace banner](https://raw.githubusercontent.com/u9401066/med-paper-assistant/master/vscode-extension/resources/marketplace-banner.png)

## Features

- 🧭 **Dual Workflow Workspace** - Manuscript Path + Library Wiki Path with the same `@mdpaper` entrypoint
- **Auto Paper** - 全自動 13 main gate checkpoints + Phase 2.1 sub-gate 論文撰寫 + 3 層 Audit Hooks
- **Source Material Intake** - Phase 0 掃描用戶提供的 DOCX/XLSX/PDF/CSV，並提示哪些檔案要先走 asset-aware
- 🔍 **PubMed Literature Search** - Search and save references
- ✍️ **Draft Writing** - Write paper sections with citation-aware editing
- 💡 **Concept Development** - Develop and validate research novelty
- 📊 **Data Analysis** - Statistical tests, Table 1, visualizations
- 📄 **Word Export** - Export to journal-ready Word documents
- 📚 **LLM Wiki / Library Wiki Path** - inbox/concepts/projects note triage, dashboards, and managed Foam graph views
- 🔔 **Dual-Hook Architecture** - 79 個品質檢查（56 Code-Enforced / 23 Agent-Driven）

Writers can ask the agent to compare the study protocol with the saved manuscript. It identifies omitted outcomes, keeps exploratory questions visible, and points to the result or missing-data disclosure that needs revision before Word or PDF export. [Worked scientific manuscript](https://github.com/u9401066/med-paper-assistant/blob/v1.5.0/tests/fixtures/outcome_reporting/report.md)

## What This VSIX Actually Ships

This extension is the packaged end-user surface, not the entire monorepo authoring workspace.

| Included in the VSIX      | Details                                                                                                                                           |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MCP runtime**           | `mdpaper` compact-first surface by default: 12 tools, with optional full 118-tool mode                                                            |
| **Bundled setup surface** | 14 curated skills, 13 prompt workflows, 9 reviewer/analysis agents, 4 templates (1 journal profile + 3 CSL styles), and 7 support/reference files |
| **Workspace UX**          | `@mdpaper`, 10 palette commands, managed Foam graph views, setup command, and bundled LLM wiki docs                                               |
| **Not the full repo**     | Repo-only authoring assets, maintenance scripts, and extra internal skills stay in the repository rather than the packaged setup surface          |

## Installation

### From VSIX

```bash
code --install-extension medpaper-assistant-<version>.vsix
```

Or in VS Code: `Ctrl+Shift+P` → `Extensions: Install from VSIX...`

## Requirements

- VS Code 1.101.0 or higher (the first stable API surface used by the MCP server provider)
- GitHub Copilot (for Agent Mode)
- Python 3.12+ for a full repository development checkout. Marketplace installs manage a checksum-pinned `uv`/`uvx` 0.12.5 runtime automatically; CGU itself supports Python 3.11+.
- Node.js 24+ only when building or testing the extension from source; packaged Marketplace/VSIX use does not require a local Node.js runtime.

## MCP Installation Behavior

- Marketplace MCP runtimes use isolated, exact SDK2 sources. The core package version always matches the VSIX version; PubMed, CGU, Zotero Keeper, Asset-Aware, and Draw.io use immutable integration-lock revisions.
- The core runtime installs its exact `[provenance,watermark]` extras: C2PA validation plus the pinned, offline `remove-ai-watermarks` per-detector check. It never writes a cleaned derivative or treats a negative detector result as proof of absence.
- MedPaper never reuses an arbitrary same-named executable from `PATH`, never falls back to an MCP SDK1 package, and does not let fuzzy third-party extension metadata suppress its verified SDK2 definitions.
- A workspace-level `.vscode/mcp.json` still has highest priority. If the workspace already manages `mdpaper` itself, MedPaper skips auto-registration.
- CGU is registered only when bundled CGU code or a workspace `integrations/cgu` submodule is present. If CGU is absent, MedPaper continues without it.
- Draw.io uses the SDK2 Python server from the workspace submodule or its immutable archive; there is no npm/SDK1 fallback.

## Quick Start

### 🚀 全自動寫論文 (Auto Paper)

1. 安裝擴充功能
2. 在 Agent Mode 輸入：「全自動寫論文」
3. 系統自動執行 13 main gate checkpoints，並在 Phase 2 後插入 Phase 2.1 fulltext/source-material sub-gate：

| Phase | 名稱           | 說明                                             |
| ----- | -------------- | ------------------------------------------------ |
| 0     | 前置規劃       | source-materials.yaml + journal-profile.yaml     |
| 1     | 專案設定       | 專案結構與 workflow config                       |
| 2     | 文獻搜索       | 並行搜尋 + reference_action / save_reference_mcp |
| 2.1   | 全文/素材解析  | asset-aware + fulltext + source materials        |
| 3     | 概念發展       | concept.md 撰寫與 novelty framing                |
| 4     | Novelty 驗證   | 三輪評分 ≥ 75                                    |
| 5     | 逐節撰寫       | Introduction → Discussion                        |
| 6     | Audit          | quality-scorecard + hooks                        |
| 6.5   | Evolution Gate | baseline snapshot                                |
| 7     | 同行審查       | min_rounds=2 + R1-R6 gates                       |
| 8     | 引用同步       | sync_references                                  |
| 9     | 匯出           | docx + pdf（CRITICAL Gate）                      |
| 10    | Retrospective  | pipeline-run artifact + meta-learning            |
| 11    | Final Delivery | final artifacts；Git provenance is optional      |

## Usage

### Chat Commands (@mdpaper)

| 指令                  | 說明                               |
| --------------------- | ---------------------------------- |
| `@mdpaper /autopaper` | 🚀 全自動寫論文                    |
| `@mdpaper /search`    | 搜尋 PubMed 文獻                   |
| `@mdpaper /draft`     | 撰寫論文章節                       |
| `@mdpaper /concept`   | 發展研究概念                       |
| `@mdpaper /project`   | 管理研究專案                       |
| `@mdpaper /format`    | 匯出 Word 文件                     |
| `@mdpaper /drawio`    | 依研究數字建立流程圖，交給作者編修 |
| `@mdpaper /analysis`  | 資料分析與統計                     |
| `@mdpaper /strategy`  | 搜尋策略設定                       |
| `@mdpaper /help`      | 顯示所有指令                       |

### 在聊天旁編修圖表

1. 在同一個 VS Code 視窗安裝 Draw.io Integration（`hediet.vscode-drawio`），開啟含 MedPaper 專案的資料夾。
2. 在 `@mdpaper /drawio` 提供已核對的收案、排除及納入人數，點 **Open Diagram Canvas** 開啟 Agent 建立的圖。
3. 在畫布調整配置與文字，用 **Draw.io: Convert To...** 選 **.drawio.png**，儲存後把檔名交給 Agent。
4. Agent 用 `snapshot_canvas` 擷取這次儲存的版本，再以 `review_asset` 審圖、`insert_figure` 放入草稿，供 Word 匯出。

[繁中指南與可編輯範例](https://u9401066.github.io/med-paper-assistant/wiki/diagram-canvas/) · [English guide](https://u9401066.github.io/med-paper-assistant/wiki/diagram-canvas-en/)

### Command Palette (Ctrl+Shift+P)

| 指令                                  | 說明                                                                                                |
| ------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `MedPaper: Auto Paper`                | 全自動寫論文                                                                                        |
| `MedPaper: Show Status`               | 顯示擴充功能狀態                                                                                    |
| `MedPaper: Setup Workspace`           | 複製 skills、prompts、agents、support docs/files、templates 到 workspace（供其他 agent 共用或自訂） |
| `MedPaper: Open Diagram Canvas`       | 開啟目前工作區中專案的原生 draw.io 圖或可編輯 PNG                                                   |
| `MedPaper: Open LLM Wiki Guide`       | 直接開啟 `docs/how-to/llm-wiki.md`                                                                  |
| `MedPaper: Show Foam Graph: Default`  | 開啟預設 Foam 圖譜切片                                                                              |
| `MedPaper: Show Foam Graph: Evidence` | 開啟 evidence 導向圖譜切片                                                                          |
| `MedPaper: Show Foam Graph: Writing`  | 開啟 writing 導向圖譜切片                                                                           |
| `MedPaper: Show Foam Graph: Assets`   | 開啟 figure/table 資產圖譜切片                                                                      |
| `MedPaper: Show Foam Graph: Review`   | 開啟 review / pending 狀態圖譜切片                                                                  |

### Native Skills, Agents & Prompts (VS Code 1.109+)

The extension registers its bundled skills, custom agents, and prompt files through the `chatSkills`, `chatAgents`, and `chatPromptFiles` contribution points, so they are available in Copilot Chat right after installation — no workspace copy required.

- A workspace copy always wins: if `.claude/skills/<name>/`, `.github/skills/<name>/`, `.agents/skills/<name>/`, `.github/agents/<name>.agent.md`, `.claude/agents/<name>.md`, or `.github/prompts/<name>.prompt.md` exists, the extension hides its own copy of that asset (per-asset `mdpaper.workspaceAsset.*` context keys) to avoid duplicates.
- `MedPaper: Setup Workspace` is still available to materialise the files for customisation or for other agents (Claude Code, Codex, Cline) that read the workspace directly. On 1.109+ the startup reminder only covers support docs/files.
- On VS Code 1.101–1.108 the contribution points are ignored and the workspace-copy flow behaves as before.

### Agent Mode 自然語言

直接在 Agent Mode 輸入：

- 「全自動寫論文」「一鍵寫論文」→ Auto Paper Pipeline
- 「找論文」「搜尋 PubMed」→ 文獻搜尋
- 「寫 Introduction」→ 草稿撰寫
- 「驗證 novelty」→ 概念驗證

### Workflow Modes

- **Library Wiki Path**：建立 `workflow_mode="library-wiki"` 專案後，先做文獻保存、筆記 triage、dashboard 與 Foam graph 巡覽。
- **Manuscript Path**：建立 `workflow_mode="manuscript"` 專案後，走 concept → draft → review → export。
- 建議順序：先用 Library Wiki Path 累積與整理知識，再切去 Manuscript Path 正式寫稿。

If you want the broader repository workflow surface, use the main repository checkout. The VSIX is intentionally the narrower packaged path.

## Foam + Copilot Knowledge Base

MedPaper uses Foam as the reading and graph layer, while Copilot handles ingest, identity resolution, knowledge-map and synthesis generation, evidence-anchor materialization, and the managed Foam graph views.

The current Foam/Copilot layer now includes orphan / placeholder cleanup loops, template-driven capture into `inbox/`, `review/`, and `daily/`, richer `foam-query` dashboards, publish-safe wikilink reference packs under `notes/publish/`, and project-specific `graph_views_json` slices.

Docs shipped with `MedPaper: Setup Workspace`:

- [docs/how-to/llm-wiki.md](docs/how-to/llm-wiki.md)
- [docs/reference/foam.md](docs/reference/foam.md)

You can also open the main guide directly with `MedPaper: Open LLM Wiki Guide`.

The bundled LLM Wiki guide now includes a ready-to-paste `graph_views_json` example for an ICU sedation / delirium review workflow.

## Architecture

```text
Capability → Skill → Hook → MCP Tool
```

### 🔔 Hook Architecture（79 checks — 56 Code-Enforced / 23 Agent-Driven）

| Hook             | 時機            | 功能                                         |
| ---------------- | --------------- | -------------------------------------------- |
| Copilot A1-7+A3b | 每段寫完        | 字數、引用密度、Anti-AI、語言一致、B2 🔒保護 |
| Copilot B1-16    | 每節寫完        | 概念一致、統計、時態、段落品質               |
| Copilot C1-13    | 全稿完成        | 全稿一致性、C2 投稿清單、引用分布、圖表品質  |
| Copilot D1-D9    | Phase 10        | MetaLearningEngine 自我改進                  |
| Copilot E1-5     | Phase 7 每輪    | EQUATOR 報告指引                             |
| Copilot F1-4     | post-manuscript | DataArtifactTracker                          |
| Review R1-R6     | Phase 7 submit  | ReviewHooksEngine 審查品質 HARD GATE         |
| General G9       | pre-commit      | Git 狀態檢查                                 |
| Pre-Commit P1-P8 | Git commit 前   | Safety net + P6 記憶同步                     |
| General G1-G8    | Git commit 前   | Memory、README、CHANGELOG 等                 |

### Bundled Assets

The marketplace package bundles **14 skills**, **13 prompt workflows**, **9 reviewer/analysis agents**, **4 templates** (1 journal profile + 3 CSL styles), **7 support/reference files**, **10 chat commands**, and **10 palette commands**. The full repository still contains a broader authoring and maintenance surface.

These counts are release-gated against `bundle-manifest.json` and `tool-surface-authority.json`, so the marketplace docs stay aligned with the packaged surface.

| 類別       | Skills                                                                                       |
| ---------- | -------------------------------------------------------------------------------------------- |
| 核心       | auto-paper, draft-writing, project-management                                                |
| 搜尋       | literature-review, parallel-search, reference-management                                     |
| 概念與審查 | concept-development, concept-validation, academic-debate, idea-validation, manuscript-review |
| 交付       | word-export, submission-preparation                                                          |
| 安全       | git-precommit                                                                                |

Bundled prompt workflows: `mdpaper.write-paper`, `mdpaper.literature-survey`, `mdpaper.manuscript-revision`, `mdpaper.search`, `mdpaper.concept`, `mdpaper.draft`, `mdpaper.project`, `mdpaper.format`, `mdpaper.strategy`, `mdpaper.analysis`, `mdpaper.clarify`, `mdpaper.help`, `mdpaper.audit`.

Bundled reviewer/analysis agents: `concept-challenger`, `domain-reviewer`, `literature-searcher`, `meta-learner`, `methodology-reviewer`, `paper-reviewer`, `reference-analyzer`, `review-orchestrator`, `statistics-reviewer`.

Bundled support/reference files: `.github/prompts/_capability-index.md`, `.github/copilot-instructions.md`, `.copilot-mode.json`, `docs/reference/foam.md`, `docs/reference/llm-wiki.md`, `docs/how-to/llm-wiki.md`, `docs/assets/medpaper_llm_wiki_workflow_clean.png`.

That means a VSIX-only user can now run `MedPaper: Setup Workspace` and receive the Foam dependency reference, the LLM wiki reference/how-to docs, and the workflow figure directly under `docs/` in their workspace.

### MCP Tools (118 full / 12 compact default)

The 118/12 tool counts plus the 3 MCP prompts and 3 MCP resources are runtime-validated through `tool-surface-authority.json` during validate/release gates.

自動註冊 MCP Server：

- **MedPaper Assistant** - 預設 compact 12 工具（可切換 full 118），另含 3 個 MCP prompts 與 3 個 MCP resources
- **CGU Creativity** - 創意發想工具
- **PubMed Search** - 由 integration lock 固定版本的文獻搜尋工具
- **Zotero Keeper** - 由 integration lock 固定版本的 Zotero 文獻工具
- **Asset-Aware Documents** - 使用者素材與全文解析工具
- **Draw.io Diagrams** - 圖表繪製

預設 `compact` 走 facade-first surface，保留 `project_action`、`library_action`、`reference_action`、`save_reference_mcp`、`draft_action`、`analysis_action`、`validation_action`、`run_quality_checks`、`pipeline_action`、`export_document`、`inspect_export` 等高階入口。`reference_action` 負責一般文獻操作；verified PubMed 儲存仍走直接的 `save_reference_mcp(pmid)`。若你要在 VSIX 版直接跑 full-surface 的 agent wiki workflow，請把 `mdpaper.toolSurface` 切成 `full`；這會額外暴露 `import_local_papers`、`ingest_web_source`、`ingest_markdown_source`、`resolve_reference_identity`、`build_knowledge_map`、`build_synthesis_page`、`materialize_agent_wiki` 等 granular orchestration 工具。

MCP prompts: `project_bootstrap`, `draft_section_plan`, `word_export_checklist`.

MCP resources: `medpaper://workspace/state`, `medpaper://workspace/projects`, `medpaper://templates/catalog`.

## Configuration

| Setting               | Description     | Default                          |
| --------------------- | --------------- | -------------------------------- |
| `mdpaper.pythonPath`  | Python 執行路徑 | Auto-detect (uv > venv > system) |
| `mdpaper.toolSurface` | MCP 工具面      | compact                          |

## Development

```bash
# Clone
git clone https://github.com/u9401066/med-paper-assistant
cd med-paper-assistant/vscode-extension

# Install & Build
npm install
./scripts/build.sh    # Copies skills, prompts, Python source, compiles, packages

# Manual steps
npm run compile       # TypeScript only
npm run validate      # Cross-platform bundle sync / package consistency checks
npm run package       # Generate .vsix
```

`npm run validate` automatically selects the PowerShell validator on Windows and the shell validator on Unix-like systems, so the same command can be used locally and in CI.

## License

Apache-2.0
