# Active Context

## Phase A3c · 宿主示意圖

已測試宣告缺席、拒絕、授權與揭露不合格、圖片損壞、雜湊換版與重新審圖。使用本機合成圖檔，未向外部服務傳送資料。A4 接續處理估計值、分母、組別和時間窗。A6 驗證真實宿主及委派。

## Phase A3c · 全文

同一 PMID 換版保留引用鍵和舊資料。以鎖版 Asset-Aware v1.4.1 解析兩個合成 PDF，核對第 1 頁至第 2 頁的定位移動，拒收跨版 manifest、segmentation 及 blocks。另經 compact stdio 重讀與重審。舊單檔雜湊分析須重審。

## Local development

Use the staged-only policy in AGENTS.md and .githooks. Keep research-specific checks, separate topic branches and record the exact scope of local checks.

## Phase A3b · 文獻交接

雙路徑已用鎖版提供者與合成資料重播。後續全文換版見 A3c。線上查詢、Zotero 真實館藏及其自行抓取 PubMed 的路徑未驗。

## Phase A · 依賴與資料模型

依[相依盤點](../docs/design/dependencies-and-models.md)先核對 PubMed 直接與 Zotero 間接匯入的來源和結果。保留兩條產品線獨立發版。示意圖可走合規宿主，資料圖、流程圖與審圖各有驗收。

## Phase A · 兩條獨立主線

mdpaper 從既有證據到預審稿；RDE 與 Workbench 完成獨立報告。詳見[共同契約](../docs/design/research-ecosystem.md)。下一步驗證結果身份、完整依賴、人工確認與跨宿主復原。

## 跨 repo 自動成稿稽核

以 mdpaper 的可追溯成稿為驗收目標。比對 Research Data Explorer 的交接包、論文中的數值主張與交付檔案，並將 Draw With You 的替換設計分開驗收。詳見[整合規劃](../docs/design/academic-loop-audit.md)。

## v1.5.0 · 發布驗證

中英 README 與 GitHub About 使用研究問題到可核對成稿的定位。已驗證同一段計畫文字改標為資料仍無法取得結果信用，並區分同檔內獨立觀察。例行推送採一次 master push 和正式 tag 觸發。

## v1.5.0 · 研究計畫與成稿核對

從研究計畫獨立登錄主要、次要及探索性問題。單一 coding agent 依次核對觀察、設計允許的推論、替代解釋與正文。測試材料是兩期各完成 8/10 件任務及未記錄的耗時。

## 2026-12-03 · v1.4.0 單一 agent 全稿寫作

用 `draft_action(action="manuscript")` 恢復寫作。當前研究問題、證據、作者措辭限制與受影響的段落可在同一個專案重讀。

## 2026-11-30 · v1.3.0 論文流程圖共編

VS Code 的 `@mdpaper /drawio` 已接上原生畫布。Agent Plugin 可讀回作者的修訂，再用同一版 PNG 建立審圖紀錄。中英操作指南附可編輯範例。

## User Preferences

- **Git Identity**: u9401066 <u9401066@gap.kmu.edu.tw>

## 當前焦點 (2026-11-27)

> **2026-11-27 v1.2.0（Agent-First & Cognitive Writing Harness）**：
>
> - **Part A — 實測 Dogfooding 驅動 Compact Ergonomics**：透過預設 12-tool compact surface 實測並根除 10 項 Agent 摩擦（full-only 幽靈工具名洩漏、15 KB `doctor` 雜訊、`writing_hooks` 寫死 `manuscript.md` 與 `report_tool_progress` context 崩潰、`development` 模式 hook 誤報等）；新增 `pipeline_action(action="next")`（GPS）、`reference_action(action="evidence_pack")`、`run_quality_checks(action="repair_plan")` 與 `library_action(action="help")`。
> - **Part B — 認知寫作支架、文辭連貫與全文概念貫穿**：
>   - 新增 `NarrativeThreadStore`（`.memory/narrative-thread.yaml`）與 `draft_action(action="thread")`，將 `central_thesis`、canonical terminology、`selling_point_map` 與各章節自動抽取的 handoff card（首尾段、數值錨點、縮寫、引用 key）結構化持久化，每次 `write`/`patch` 自動更新。
>   - 新增 `draft_action(action="brief")`：寫前一次載入 5 層認知簡報（Golden Thread、`manuscript-plan.yaml` 段落/圖表藍圖、section 過濾後的 `analysis.json` 證據、依閱讀順序定位的非線性上游/下游章節交接卡、該章節專屬蘇格拉底式思考提問與 Given→New 連貫原則），取代過去 15 行靜態 prompt。
>   - 新增 `run_quality_checks(action="coherence")`：6 項確定性檢查（`COH-1` Given→New 銜接與機械過渡詞、`COH-2` Results→Discussion 8-gram 防照抄且回報命中片語、`COH-3` 規範術語漂移、`THR-1` 🔒 NOVELTY STATEMENT 實質落地、`THR-2` 🔒 KEY SELLING POINTS 跨章節覆蓋矩陣、`THR-3` Intro 尾段研究目標 ↔ Discussion 首段回應與 Abstract ↔ Results 數據對齊）；並補齊 `tests/test_cognitive_writing_smoke.py` 與修正 `test_writing_session_checkpoint.py` 斷言。
> - **預發布驗證與技術債**：全量預發布測試 **2,119 passed / 0 failed**、compact greedy smoke 0 error、MCP 118/12/3/3 不變、`code-quality-authority.json` 維持 **99**（472 檔、`draft/facade.py` 行數不增反減）。
> - **v1.1.1 發布結果**：tag `v1.1.1`（`a0fae8d`）CI 10/10 綠燈、Pages 綠燈；Release `45852366656` 首次因 headless Electron SIGABRT (exit 134) 中斷於 VSIX install smoke，重跑 failed job 後 PyPI `med-paper-assistant==1.1.1` 與 GitHub Release `v1.1.1` 皆成功發布（VS Marketplace 維持既知 OIDC 404 degraded 狀態）；已在 `v1.2.0` 的 `install-smoke.cjs` 加入 60s timeout 與 transient exit-134 重試。

> **2026-11-26 v1.1.1 修正版（Antigravity 原生整合 + Foam 0.47 MCP + Critical-Only CI）**：
>
> - **分支收斂**：將 `revamp/p2-plugin` (`408fe99`) fast-forward 合併回 `master`，驗證其餘本地與遠端分支均已納入 `master`，並清回 `.vscode/mcp.json` 中不應追蹤的本機硬編碼路徑。
> - **Google Antigravity 原生整合**：`scripts/build_agent_plugin.py` 同步產出 `plugins/med-paper-assistant/mcp_config.json`、`rules/AGENTS.md`、9 個 Antigravity `agents/*.md` 與 `.agents/plugins.json`／`.agents/skills.json`（75 檔）；新增 `.agents/hooks.json` 與純 stdlib fail-open `scripts/hooks/antigravity_dispatch.py`（並讓 `copilot_hook_guard.py` 支援 `run_command`/`write_file`/`toolCall`）；將 `AGENTS.md` 瘦身至 ~20.4 KB（解決 24,021 bytes 超過 Antigravity 24 KB 截斷問題）。經 Antigravity Language Server `GetAllPlugins` 實測，即時探索到全部 6 個 MCP server、25 skills、9 subagents 與 `rules/AGENTS.md`。
> - **Foam 0.47 重構與官方 Foam MCP**：完成 `foam_settings.py` 拆分為 `foam_graph_views.py` 與 `shared/foam_queries.py`（code-quality ratchet 105 → 102），補齊 `mcp-integration-lock.json` 的 `node_integrations.foam`（`foam-cli@0.47.0 mcp` read-only）與 `foamMcp.test.ts`／鎖定契約測試。
> - **CI 僅跑關鍵把關 + 全量下沉 pre-commit／pre-push + 開發期 targeted tests**：push/PR `ci.yml` 僅跑關鍵 gate（`ruff check`、`bandit`、authority/plugin drift、`contract|mcp|smoke` 測試、MCP boot、compact smoke、VSX compile/test、docs structure），其餘移入 `.pre-commit-config.yaml`（33 hooks）與每週排程／`workflow_dispatch`／`release.yml`。

> **2026-11-05 CI 分層**：CI 依變更區域執行（`scripts/ci_changed_areas.py`），合併重複實作（manuscript guard、content-integrity、export smoke、Foam iterator），並將 `check_consistency.py` 納入驗證。

> **2026-11-04 revamp → v1.1.0（已發布：PyPI + GitHub Release；VS Marketplace 待補發）**：分階段翻修為新式 agent 介面。已完成 P0 sync/hook fail-open、P1 audit 缺陷修正、P2 Agent Plugins 套件（`plugins/med-paper-assistant/`，Copilot/Claude Code/Codex marketplaces）、P3a dev agents/README 多 client、P3 明確 workspace binding（`workspace_state_action(bind)`，因 MCP roots 已 deprecated）、P4 VSIX native `chatSkills`/`chatAgents`/`chatPromptFiles`、Copilot lifecycle hooks 改為 in-process Python（`hook_dispatch.py` + `pythonw`，不再搶 VS Code 焦點）、auto-paper skill progressive disclosure、P5 companion pins（asset-aware 1.4.1、pubmed-search 0.8.0、CGU 0.9.0、zotero 2.4.0；CGU 與 pubmed 皆有 breaking tool rename），以及兩波模組化重構（ratchet 例外 388 → 108，MCP surface 118/12 不變，full pytest 2061 passed）。P6：`bump-version.sh 1.1.0` → PR #15 CI → master `bc84fc9` exact-SHA CI → tag `v1.1.0` → release run `41856686869`：PyPI 1.1.0 與 GitHub Release（含 VSIX）已發布。VS Marketplace 尚未上架：release OIDC job 卡在舊 vsce 的 `npm audit`（已改為 vsce v4.1.0 + `@azure/identity@4.14.1`），`marketplace-recovery.yml` 則因 `VSCE_PAT` 失效被拒；需 publisher owner 更新 `VSCE_PAT` 後以 VSIX SHA-256 `5f6a8b2e92d9fed1ba4a1ca21fdd2d23608f0d88694759e38c6f541fb35e5978` 重跑 recovery，或在 Marketplace 設定 `release.yml` 的 trusted-publishing policy。後續重構候選見 decisionLog 2026-11-04。

### 當前狀態

| 項目                  | 數量/狀態                                                                                                                                                       |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| MCP Tools             | **118 full / 12 compact (default)** + 3 prompts + 3 resources                                                                                                   |
| External MCP Surface  | PubMed **41** (v0.8.0) + CGU **11** (v0.9.0) + Asset-Aware **30** (v1.4.1) + Draw.io Python **23** + Zotero Keeper **50** (v2.4.0) + optional Foam **0.47.0**   |
| Repo Skills / Prompts | **38 Claude/workflow skills + 1 shared agent skill / 15 prompt workflows**                                                                                      |
| Agent Plugin Surface  | **75 generated files**: 6 MCPs (`mcp.json` / `.mcp.json` / `mcp_config.json`), 25 skills, 9 Copilot + 9 Antigravity agents, `rules/AGENTS.md`, 4 client configs |
| VSIX Bundled Surface  | **14 skills / 13 prompts / 9 agents / 4 templates / 7 support files / 9 palette / 10 chat**                                                                     |
| Hooks                 | **79 checks** (56 Code-Enforced / 23 Agent-Driven) + Copilot & Antigravity lifecycle hooks + **33** pre-commit/pre-push hooks                                   |
| Pipeline Docs         | **13 main gate checkpoints** (`Phase 0-11 + 6.5`) + **Phase 2.1** fulltext/source-material sub-gate                                                             |
| Code-Quality Ratchet  | **99 exceptions** (5 file / 5 class / 89 function across 472 files; down from 388)                                                                              |
| Validation Gate       | Critical-only push/PR CI + full local pre-commit/pre-push parity + weekly/release full matrix                                                                   |
| Documentation         | [公開 Wiki](https://u9401066.github.io/med-paper-assistant/)；**36 pages / 52 Mermaid / 8 accessible SVG**；Phase gate design/code/human contract tests         |

> 下方條目保留為近期演進記錄；以本節與 `tool-surface-authority.json` 作為目前 surface 判斷依據。

### 三層演進架構實作狀態

| 層級                         | 狀態                   | 說明                                                                   |
| ---------------------------- | ---------------------- | ---------------------------------------------------------------------- |
| L1 Event-Driven Hooks        | ✅ 56/79 Code-Enforced | 23 個 Agent-Driven 由 SKILL.md 與契約測試治理                          |
| L2 Code-Level Enforcement    | ✅ 完整                | 13 profiles / 110 constraints + telemetry/evolution                    |
| L3 Autonomous Self-Evolution | ⚠️ 大部分完成          | EvolutionVerifier + weekly health 已上線；缺 git post-commit / Auto-PR |

### 最近變更

#### Phase Gate Design / Code / Website Alignment (2026-09-01)

- 新增 `docs/design/phase-gate-contract.md`，逐 Phase 記錄 code hard gate、workflow obligation、advisory 與修正路徑。
- 將公開 pipeline 頁重寫為研究者可直接理解的「真正擋關／沒通過怎麼修」，完整涵蓋 14 個 code phase values。
- 修正 Auto-Paper guide/skill 與歷史 multi-stage design 的錯誤宣稱：C7b 是 asset-plan coverage；C6/C5/R6 分別負責字數、Wikilink、引用預算。
- 修正 Phase 5 gate 的人類用語，recorded approval 可由 manual 或有 audit 的 autopilot 產生，不再錯寫成一律 user-approved。
- 新增 code phase 對 design + human docs 的 contract test；targeted pipeline/docs tests、site validator、Prettier 與 strict MkDocs build 全綠。
- 分五段提交 code、docs、contract test、release metadata 與 preflight memory；annotated `v1.0.3` 的 exact-SHA CI 與 Pages 全綠。
- PyPI 1.0.3 與 GitHub Release 已公開；wheel `147bfe36…3091f`、sdist `b465e5ca…5a0a9`、VSIX `fd885343…5ef7` 經公開下載重算相符，PyPI attestations 指向本 repo 的 `release.yml`。
- Release workflow `33490110941` 除 VS Marketplace 外均成功；Marketplace OIDC 在公開 PyPI smoke 通過後回 404，維持 fail-closed 並提供同一份已驗證 VSIX。

#### v1.0.2 SDK2 Dependency, Smoke, Test, and Docs Release Prep (2026-09-01)

- 實際啟動 root MCP stdio server：基本 smoke 14/14，compact 12 tools 與 full 118 tools 均完成 discovery/call/shutdown；僅 live PubMed、互動 elicitation 與缺 Pandoc/Phase 7 前置條件按契約分類，0 broken / 0 unexpected error。
- 以 exact archive 啟動 PubMed、CGU、Asset-Aware、Draw.io 與 Zotero Keeper，五套 SDK2 initialize/list/representative call 全部通過。
- 更新 Python 與 Node stable dependencies、lockfiles及版本權威；ESLint 保留 9.39.5，因 Next.js 現行 plugin 在 ESLint 10 實測崩潰，待 upstream 相容後再升級。
- 移除只測自建 fake、print-only、吞例外與永久 skip 的低價值 tests；新增 test layer markers 與 `tests/README.md`，保留真實邊界、contract、transport、integration 與 regression coverage。
- README、zh-TW、VSIX/Dashboard 開發說明、MCP2 content-integrity、workflow、CHANGELOG 與 35-page strict MkDocs site 已同步。
- 版本權威同步至 1.0.2，local wheel/sdist 與 1.98 MB VSIX 已建立；release-prep 指引已與實際 CI authority 對齊，不以 repo 未設定的 coverage 門檻誘發無意義 unit tests。
- 分四段 release commits 推送並以 `43a74f85e767561c7fc883717805231ba5b0c921` 建立 annotated `v1.0.2`；exact-SHA CI `33484784062` 全綠。
- PyPI 1.0.2 與 GitHub Release 已公開，wheel/sdist 的 PyPI attestations 與公開 SHA-256 完全相符；Release workflow `33485127367` 除 VS Marketplace 外全部成功。
- Marketplace OIDC 首次與一次安全重跑都由 Microsoft endpoint 回 503；不再盲目重試，release notes 明示 degraded channel 並提供通過隔離安裝 smoke 的 VSIX。

#### v1.0.1 Trust + Reproducibility Hardening (2026-08-17)

- Phase 2 拒絕 citation-key-only、重複 PMID 與缺 raw verified payload/hash 的偽造 reference；Phase 2.1 重算 artifact hash/size/source revision 並要求實質分析欄位。
- Phase 3/7 的 sub-threshold human override 只接受外部簽署的 v3 Ed25519 receipt；MCP 只可查詢/撤銷，不能自行鑄造 approval。Phase 7 固定安全門檻並重跑 R1-R6、state/verdict/score/hash chain 與 current manuscript hash。
- content-integrity receipt 升級為 per-detector、MIME/pixel/decode/capability fail-closed contract；persistence 會對目前 bytes 重新檢查，PNG/JPEG 未判定一律 HUMAN_REVIEW。
- VSIX 移除浮動 uv installer、假 start/stop commands 與兩個未讀設定；固定 uv/uvx 0.12.5 官方 artifact digest，安全解壓並防 symlink/junction 與並行安裝競態。
- CI/release 新增五套 immutable archive SDK2 initialize/list/call smoke、code-quality 400/300/50 debt ratchet 與 vulture 80%+ orphan gate；已移除 5 個零引用符號。
- 所有 GitHub Actions 更新至最新穩定版並 pin full commit SHA；Python/npm dependency audit 皆為 0 known vulnerabilities，submodule license metadata 已對齊 Apache-2.0。
- 分段 commits 已推送至 `master`，annotated tag `v1.0.1` 指向 release source `b4ef4c7`；tag source CI `32039614054` 與 post-release workflow-hardening CI `32041426671` 均全綠。
- PyPI 1.0.1 與 GitHub Release 已公開：wheel SHA-256 `8425bbb9…7918`、sdist `c7763c3c…3f9`、VSIX `391ebc2d…050c`；PyPI publish-v1 attestations 的 subjects 與 GitHub assets 完全相符。
- Release attempt 8 除 Marketplace 外全部成功；Marketplace VSCE OIDC token exchange 再次由 Microsoft endpoint 回 404，GitHub Release body 已記錄 `failure` 並提供經真實安裝 smoke 的 VSIX 手動安裝路徑。

#### v1.0.0 MCP SDK2 + Auditable Writing Harness (2026-08-17)

- Root、Asset-Aware、PubMed Search、CGU、Draw.io Python/TypeScript 與 Zotero Keeper 全部鎖定 MCP SDK2；Marketplace 只使用 VSIX 同版本核心與 immutable integration revisions。
- compact surface 由 22 收斂為 12 個 workflow facades，reference verbs 合併到 `reference_action`，但 provenance-sensitive `save_reference_mcp` 保留直接入口；full surface 維持 118。
- 修復 VERIFIED 引用信任鏈：PubMed envelope、source、PMID、title 與 canonical hash 任一不符即拒絕，domain/converter/persistence 完整保存 provenance，普通 agent save 無法偽造 verified。
- 新增 DDD `ContentIntegrityInspector` 與 CI receipts：保留原始 bytes/hash、可選 C2PA manifest 驗證、可見 watermark 保守訊號，未知 raster 必須人工審閱；不提供破壞 provenance 的自動移除工具。
- 翻新 academic-writing harness、evaluation contract、35-page MkDocs site、benchmark roadmap、README/中英文件、release/governance/security 文件與 8 張 SVG。
- Release automation 改成 fail-closed version authority、recursive submodules、built-wheel smoke、real isolated VSIX install、PyPI/Marketplace OIDC 與 GitHub Release wheel/sdist/VSIX artifacts。
- GitHub repository description、五個 research-governance topics 與 15 個結構化 labels 已透過 API 套用；既有 labels 與 `master` default branch 保留。
- 分七個 root commits 推送至 `master`，final CI run `32025463212` 全綠；tag `v1.0.0` 指向 `340b0a4`，release gate 的三平台 smoke、SDK2 archive、完整 Python、security、bundle、wheel 與 VSIX install jobs 全部成功。
- PyPI 1.0.0 與 GitHub Release 已發布；GitHub assets 的 SHA-256 為 VSIX `56335e9c…9666c`、wheel `51ea0d49…b6aa2`、sdist `3816ba0f…b4a52`。
- VS Marketplace OIDC 已由 tag workflow 實際觸發，但 Marketplace `/_apis/gallery/token` 回 `404 Not Found`；公開 Marketplace 因此外部維持 0.7.10。Release notes 明示 degraded status，使用者可安裝已驗證的 attached VSIX，未以綠燈掩蓋發布失敗。
- 關閉無可重現評估證據的第三方 badge PR #14；刪除兩個相對 `master` 無獨有 commit 的 stale branches，remote 僅保留 `master`。

#### GitHub Pages Wiki + Visual Architecture (2026-07-15)

- 以 `mkdocs.yml` 與 MkDocs Material 取代舊 `docs/index.html`、manifest 與 generated JavaScript，建立主題式 Wiki 導覽、全文搜尋、深淺色模式與響應式首頁。
- 新增 Repo、quickstart、pipeline、outputs、evidence、harness、MCP、workspace、quality、development 與 visual atlas 頁；全站目前 32 頁、48 張 native Mermaid 圖。
- 新增五張 Wiki SVG，並校正三張舊 SVG 的跨 Agent、118-tool、DDD inward dependency 與 Phase 2.1/6.5/11 敘事；八張 SVG 均有 title/desc/ARIA。
- 新增文件 source validator 與 tests，檢查 orphan pages、broken local links、Mermaid/SVG 覆蓋、SVG accessibility、legacy-site removal 與 Pages deploy ordering。
- 新增 `.github/workflows/pages.yml`：PR 執行 locked strict build，`master` 經 official Pages artifact/deploy actions 發布。
- GitHub Pages 已設為 workflow build、repository homepage 已指向 Wiki；Pages run `29381248488` 與主 CI run `29381248501` 成功，六個公開 smoke endpoints 均為 HTTP 200。

#### Cross-Agent Production Refresh — Foundation (2026-07-14)

- 新增 `CLAUDE.md` 與 `.agents/skills/academic-writing-harness`；最新 Codex/OpenClaw 共用 `.agents/skills`，Claude Code 使用 `.claude/skills` 薄入口。
- 新增 `docs/harness/academic-writing-workflow.md`，定義 proposal、closeout、student paper、preprint 與 exemplar role separation。
- 新增共享 JSONC parser，修復 `http://` 被誤刪並套用到 Foam 與 pipeline doctor。
- 修復 5 個無效 skill frontmatter，新增所有 repo skills 的 discovery contract test。
- 補上 VSIX ESLint 設定、清除 lint 發現的 unused imports/parameters，完成 bundle mirror 同步。
- 同類專案 benchmark 已記錄 PaperQA、STORM、AI-Scientist-v2、Quarto 的採納與拒絕邊界。
- 安全整合 upstream v0.8.0；保留 constraint ledger、article-type applicability、adversarial harness 與本輪跨 Agent 改造。
- 將 VSIX 工具鏈升級至 ESLint 10 flat config、typescript-eslint 8.64、VSCE 3.9、Vitest 4.1；`npm audit` 由 22 個漏洞降為 0。
- 重建並通過 `medpaper-assistant-0.8.0.vsix` install smoke；post-merge Python/VSIX/smoke/validate 全部通過。

#### v0.9.0 Formal Output + Production Harness (2026-07-14)

- 新增 research proposal、project closeout、student paper、conference paper、thesis/dissertation、arXiv/preprint 六種 code-level profiles；總計 13 profiles / 110 base constraints。
- Concept validator 改為依 profile 動態判斷必填 section 與 novelty，並修正 validation-mode cache collision。
- 新增 `.audit/exemplar-usage.yaml` 與 compact facade action；exemplar 永遠不能取得 evidence/citation credit 或逐字複製資格。
- Application layer 以 Protocol ports 取代 Infrastructure 反向 import，並新增 DDD 靜態 boundary tests。
- vulture 高可信度掃描零發現；118-tool greedy smoke 為 116 ok、2 designed skip、0 broken/error，並修復 legacy metadata `unique_id` migration bug。
- 新增 dependency-free docs site、13-page manifest、formal output guide 與 Mermaid production architecture。
- 版本已提升至 0.9.0；Python 1523 passed / 8 skipped / 26 deselected，VSIX 169/169 tests、install smoke 與 92/92 validate 通過。
- wheel、sdist 與 `medpaper-assistant-0.9.0.vsix` 已建立；封裝內容檢查確認六種新 concept templates 與 journal profile 均存在。
- 首次遠端 release dry run 發現 npm 11 optional dependency lock 漂移與 19 個 Markdown 格式問題；已補齊 `@emnapi` lock entries、以 CI-pinned Prettier 3.1 正規化並以乾淨 `npm ci` 重現通過。
- `master` CI 全綠；annotated tag `v0.9.0` 指向 `4d1bec7`，PyPI trusted publish 成功，GitHub Release 已附 2,031,016-byte VSIX、wheel 與 sdist。
- VS Marketplace publish 仍因既有 `VSCE_PAT` 身分未獲授權而回報 `TF400813`；屬外部 Marketplace 權限，非 package/build failure。

#### v0.7.11 Phase Gate + Release Hardening (2026-05-19)

- **Phase 8-11 gates hardened**: later phases now require completed Phase 7 artifacts/review events, resolved citation wikilinks, valid DOCX/PDF structure, Phase 10 D1-D9 `analysis_steps`, and Phase 10 pass before final delivery.
- **Export integrity**: `ExportPipeline.export_docx()` now fails missing/corrupt DOCX immediately; `export_pdf()` adds PDF header/trailer smoke validation and returns post-export checks.
- **Meta-learning provenance**: `MetaLearningEngine` writes `schema`, `source_tool`, and structured D1-D9 `analysis_steps`; Phase 10 rejects count-only hand-authored audit YAML and requires matching `run_meta_learning` evolution-log provenance.
- **Release workflow**: `.github/workflows/release.yml` uses global `contents: read`, job-local release write permissions, pinned `setup-uv` 0.10.0, `uv sync --frozen --all-extras`, manual dispatch version/tag guard, and `lint-security` before publish/release jobs.
- **Packaging**: sdist scoped via Hatch include list after discovering an oversized 590 MB sdist; runtime templates/CSL/journal profiles are bundled into the wheel and verified via wheel unpack smoke.
- **Docs/VSIX**: README EN/zh-TW, CHANGELOG, ROADMAP, auto-paper guide, MCP instructions, source skills, and VSIX bundled skills/Python mirror aligned to facade-first project/draft/export guidance and D1-D9.
- **Verification**: `uv run pytest tests/ -q --timeout=60 -m "not integration and not slow"` → 1305 passed / 1 skipped / 26 deselected; `npm run test:ci` → 169 passed; `npm run validate -- --skip-tests` → 92 passed; ruff/mypy/bandit/uv build/VSIX smoke/tool authority/MCP boot/wheel-template smoke all pass.
- **Publication**: `origin/master` and tag `v0.7.11` pushed at commit `8df4531`; GitHub Release exists with VSIX, wheel, and sdist assets; PyPI trusted publish succeeded in Actions.
- **External publish caveat**: VS Marketplace publish failed in Actions with `TF400813` authorization error for the configured `VSCE_PAT`; this is an external secret/Marketplace permission issue, not a repository package/build failure.

#### v0.7.10 Upstream Dependency + 13-Phase Docs Release (2026-05-13)

- **Remote-first sync**: rebased local work onto upstream `origin/master` `8db10ed` (`v0.7.9`) and kept remote as authority when conflicts appeared.
- **External MCP updates**: aligned submodules to upstream PubMed Search MCP 0.5.9 (46 tools), Asset-Aware MCP 0.6.30, and CGU upstream master; regenerated `uv.lock`.
- **PubMed harness**: setup/migration/VSX runtime now uses `NCBI_EMAIL` and the current `pubmed_search.presentation.mcp_server` entrypoint; `uvx` maps to `pubmed-search-mcp`.
- **Auto-Paper docs**: README, zh-TW README, auto-paper guide, multi-stage review design, skill/prompt assets, SVG/marketplace banner, and VSX package wording now use the 13 main checkpoint + Phase 2.1 sub-gate model.
- **VSIX authority corrected**: removed the attempted all-harness bundle expansion; package/validation remain at the curated authority surface (14 skills / 13 prompts / 9 agents).
- **External mirror guard**: root ruff/pre-commit now excludes mirrored external code under `integrations/` and `vscode-extension/bundled/`, preserving byte-for-byte source/bundle sync.
- **Reviewer/local edit workflow note**: reviewer-driven partial revisions can use focused `pipeline_action` review/gate checks plus targeted tests; they do not require rerunning the whole Auto-Paper pipeline unless phase prerequisites or exported artifacts are invalidated.
- **Post-release CI/hook hygiene**: updated GitHub Actions to Node 24-ready action majors and changed `paper_precommit.py` to skip silently unless staged draft files exist, then scan only those staged draft projects.

#### v0.7.9 Vancouver Export + FOAM Compatibility Release (2026-04-24)

- **Vancouver citeproc export**: `export_document(action="docx"|"pdf")` now always runs Pandoc citeproc when a bibliography is present, supports `vancouver-superscript`/BJA aliases, and includes `vancouver-superscript.csl`.
- **References cleanup**: Hand-maintained References sections are stripped before citation conversion across heading levels so `[[ref_key]]` trailers cannot become leaked `[@key]` tokens.
- **Export smoke hardening**: DOCX XML smoke now fails raw citation tokens (`[@`, `[[`, `]]`) after export.
- **FOAM/manuscript split**: Shared parsing now distinguishes renderable manuscript citations from FOAM embeds, anchors, aliases, and internal wiki links; C5/C10/C11/C14 use the same semantics.
- **Branch convergence**: Folded the unmerged `origin/codex/check-design-errors` fixes into master: explicit `exports/` path mapping, `MEDPAPER_BASE_DIR` workspace-state initialization, and resolved-path review-loop cache keys.

#### v0.7.6 Agent-Friction Release (2026-04-24)

- **Pipeline doctor**: 新增 `pipeline_action(action="doctor")`，一次回傳 11-phase readiness、外部 MCP declaration/command availability、最近 gate cache，讓 agent 不必用多輪 trial-and-error 自省。
- **Source-material intake**: Phase 0 新增 `project_action(action="source_materials")`，掃描 workspace root DOCX/XLSX/PDF/PPTX/CSV，產出 `.audit/source-materials.yaml/.md` 並標示 `pending_asset_aware`。
- **Asset-aware receipt**: 新增 `project_action(action="record_asset_ingestion")`，讓外部 asset-aware MCP 回填 doc_id/sections/artifacts，Phase 2.1 可阻擋 primary source 尚未 ingest 的情況。
- **Data provenance**: F4 data anchors 必須引用 ready source material、asset-aware doc、tracked data artifact 或 trusted data file，避免 concept/agent 推測數字變成真實 anchor。
- **Claim evidence**: C14 hook 新增 claim-evidence alignment，並依 novelty/causality/superiority/magnitude/certainty 分類 severity。
- **Phase 9 export smoke**: 新增 `inspect_export(action="docx_smoke"|"xml_smoke")`，檢查 DOCX zip/XML 結構、`word/document.xml`、段落與可見文字。
- **Release validation**: targeted facade/export/C14 tests `69 passed`；tool-surface authority `2 passed`；full pytest `1254 passed, 17 skipped, 1 deselected`；VSIX bundle check and TypeScript compile passed.

#### v0.7.3 Path Guard & MCP Surface Release (2026-04-23)

- **Central path guard**: 新增共享 filename/child-path guard，統一阻擋空檔名、hidden names、POSIX/Windows absolute paths、drive/UNC paths、traversal、invalid characters、reserved device names、trailing dot/space、case-insensitive collisions
- **Bug 1 fixed**: `draft_action(action="write", section="methods")` 正確寫入 `drafts/methods.md`，不再落到 `drafts/.md`
- **Bug 2 fixed**: compact surface 暴露 `analysis_action`，並恢復 figure/table asset review/list/insert 路由，Phase 5 data-artifacts provenance 不再只有文件入口
- **Bug 3 fixed**: data-artifacts validation 可讀 canonical/legacy/custom manifest 位置與 schema，避免 valid manifest 被算成 `total_artifacts: 0`
- **Bug 4 fixed**: `validation_action` 補上 list/help aliases，文件與實作的 validation type 對齊到 `concept`, `literature`, `wikilinks`
- **Locale false positive fixed**: A5 hook 讀取 `en-GB` journal profile，避免 BJA British spelling 被誤判
- **Release validation**: source/bundled mirror parity `missing=0, extra=0, different=0`；tool-surface authority passed；repo count sync passed；targeted suite `479 passed`；full non-integration suite `1208 passed`

#### Enforcement Gap Closure (2026-03-17)

- **P0: `scripts/hooks/paper_precommit.py`** — 新 git pre-commit hook，自動掃描 `projects/` 下有草稿的專案，呼叫 `WritingHooksEngine.run_precommit_hooks()`，CRITICAL 時阻擋 commit
- **P1: Embedded post-write hooks** — `write_draft` 和 `patch_draft` 寫入後自動跑 A-series hooks，結果嵌入回應（agent 無法跳過）
- **B2: Protected content guard** — `patch_draft` 偵測 `🔒` 標記，阻擋對 concept.md 中受保護區段的修改
- **Tests**: 11 new → 916 total passed

#### Hook Mechanism Full Audit + Fix (2026-03-17)

- **Full audit scope**: WritingHooksEngine (A/B/C/F/P/G), ReviewHooksEngine (R1-R6), MetaLearningEngine (D1-D9), DomainConstraintEngine, HookEffectivenessTracker, MCP tool layer
- **Code fixes applied**:
  - `_engine.py`: `run_post_manuscript_hooks()` added C10-C13 (4 missing hooks)
  - `audit_hooks.py`: ALL alias +A7+C7B, POST-WRITE +A7, POST-MANUSCRIPT +C7B; docstring updated to 40 hooks
  - `hook_effectiveness_tracker.py`: HOOK_CATEGORIES +P (pre-commit) +G (git-hooks)
- **Documentation alignment**: AGENTS.md + copilot-instructions.md Code-Enforced count 36→52, Agent-Driven 42→26
- **Engine docstring**: A1–A7 (not A1–A6), F (not F1–F4), P1/P2/P4/P5/P7 (not just P5/P7)
- **Tests**: 905 passed, 0 regressions

#### Asset Review Receipt Hard Gate (2026-03-11)

- **VSX `/autopaper`**: 不再是 static docs-only flow，改為直接走 `runWithTools()`
  - 新增 `TOOL_FILTERS.autopaper`
  - 注入 `buildAutopaperExecutionPrompt()`，明確要求 `validate_phase_gate()` / `approve_section()` / `start_review_round()` / `submit_review_round()` / `pipeline_heartbeat()`
  - tool loop 回合數 5 → 12（僅 autopaper）
- **Phase 5 hard gate strengthened**: `section_approval` 不再是可選檢查
  - manuscript 存在時，required sections 必須在 `.audit/checkpoint.json` 中有 explicit approval entries
  - 缺少 checkpoint、缺少 entry、或未 approved 都會直接 fail `validate_phase(5)`
- **VSX bundled skill synced**: `vscode-extension/skills/auto-paper/SKILL.md` 與 source `.claude/skills/auto-paper/SKILL.md` 重新同步
- **Tests**:
  - Python: 876 passed, 10 skipped, 1 deselected
  - VSX: 126 passed

#### Code-Enforced Reference Sufficiency & Review Loop (2026-03-11)

- **\_enforce_reference_sufficiency()**: 寫作前硬性檢查文獻數量，不足時返回結構化 REMEDIATION_REQUIRED 指令（unified_search + save_reference_mcp）
  - 接入 `write_draft` 和 `draft_section`，與 concept validation 同層級
  - 讀取 journal-profile.yaml 取得 paper_type 對應最低門檻
  - 從 concept.md 標題提取搜尋 topic hint
- **\_check_review_completed()**: PipelineGateValidator 新方法，驗證 Phase 7 review loop 完成
  - 檢查 audit-loop-review.json 存在、min_rounds 達標、verdict 合法
  - 接入 `_check_prerequisites()` 作為 `prereq:review_completed`（phase >= 8, != 65）
- **\_run_pre_export_review_gate()**: export_docx/export_pdf 直接阻擋未完成 review
- **修復 5 個既有測試**: 補上缺少的 concept-review.yaml 前置條件（Phase 4+ 需求）
- **Tests**: 871 passed（51 pipeline gate, 39 audit hooks）

#### VSX Extension Phase 2+3: runWithTools + DrawioPanel (2026-03-04)

- **runWithTools()**: 5-round tool-calling loop using LanguageModel API (sendRequest + invokeTool)
- **8 command-specific tool filters**: search/draft/concept/project/format/analysis/strategy/drawio
- **/autopaper 和 /help 維持 static**；其他命令皆走 runWithTools
- **DrawioPanel**: WebviewPanel 單例模式, iframe to localhost:6002, CSP, 3s polling
- **package.json**: 新增 /drawio 命令, hook count 76→77
- **Follow-up provider**: 新增 📐 Draw.io 選項

#### Governance Review Stack (2026-03-04)

- **Concept Review Gate**: validate_concept 阻擋 novelty < 75 的寫作
- **Pipeline Gate Validator**: Phase 4/7/9/11 Hard Gates
- **Writing Hooks**: C12 citation relevance audit, C13 figure/table quality
- **concept-review-report.template.yaml**: 結構化審查報告模板

#### Draw.io Submodule

- 整合文件: `integrations/next-ai-draw-io/docs/MEDPAPER_INTEGRATION.md`
- Submodule ref: `d289938`

#### Humanizer Anti-AI 強化

- **ANTI_AI_PHRASES**: 76→133 (12 categories: overly_formal, unnecessary_hedging, ai_conclusions, filler_boosters, generic_linking, hollow_emphasis, ai_structuring, inflated_academic, ai_discourse, passive_deflectors, nominalised_verbs, hollow_intensifiers)
- **AI_TRANSITION_WORDS**: 25→33 (8 新增: Nevertheless, Conversely, Correspondingly, Notably, Importantly, Significantly, Fundamentally, Substantially)
- **A3b 新增 4 個結構檢查**: #6 negative parallelism、#7 copula avoidance、#8 em dash overuse、#9 false ranges (X to Y)
- **Tests**: 12 新測試, 826 Python tests passed

#### VS Code Copilot Lifecycle Hooks

- 7 個 hook 腳本：session-init / prompt-analyzer / pre-tool-guard / post-tool-check / pre-compact-save / subagent-init / session-stop
- 設計文件：`docs/design/copilot-lifecycle-hooks.md`
- 狀態通訊：`.github/hooks/_state/`（已加入 .gitignore）
- 依賴 jq（無 jq 時 graceful degradation）

#### MCP Instructions 修正

- 移除幽靈工具 `save_diagram_standalone`（已合併進 `save_diagram`）
- 新增 `insert_figure` / `insert_table` / `list_assets` 至 DATA ANALYSIS section
- 更新 DIAGRAM WORKFLOW 加入 figure registration 步驟
- 工具計數 85→86（review/ 21→22），`sync_repo_counts.py --fix` 修復 22 個過時計數

### 已知問題

- `application/__init__.py` 的 import chain（missing pubmed modules）— 測試用 sys.modules mock 繞過
- 部分 test files 需外部模組（pubmed_search, matplotlib）— 已 ignore
- jq 未安裝 — Copilot Lifecycle Hooks 會 graceful degradation
- VS Marketplace trusted-publishing backend/policy 仍需 publisher owner 與 Microsoft 端確認：v1.0.1 使用官方 VSCE OIDC 流程，但 token exchange endpoint 回 404；舊 `VSCE_PAT` 先前亦因 `TF400813` 無權限，不能作為可信 fallback。

## 下一步

- [x] Push segmented v1.0.0 commits、tag、PyPI 與 GitHub Release
- [x] 完成 repository metadata、PR 與 stale branch cleanup
- [x] Push segmented v1.0.1 commits、tag、PyPI 與 GitHub Release，並核驗公開 artifacts/attestations
- [ ] 由 publisher owner 設定 Marketplace 支援的 workload identity / trusted-publishing policy，或於 portal 手動上傳 v1.0.1 VSIX
- [ ] Phase 5c TreeView/CodeLens/Diagnostics features
- [ ] Dashboard Webview 內嵌（取代 Simple Browser）
- [ ] CI/CD pipeline for automated VSIX publish
- [ ] Run actual project pipeline to generate evolution data
- [ ] Consider grammar checker (language-tool-python as A7)
- [ ] VSX packaging test 更新（新增 drawioPanel.ts 和 /drawio command）

2026-03-04
