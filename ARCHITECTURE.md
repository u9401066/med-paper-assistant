# MedPaper Assistant — Architecture

## Overview

MedPaper 是研究者主導、由 Agent 協助的生醫論文工作區。研究者指定研究問題、可使用的材料和授權範圍，Agent 整理文獻與分析、製圖、撰稿、預審和修訂。作者核對結論、批准確切版本，決定是否投稿。使用者可以從既有資料表、分析報告、文獻或草稿開始，無須先安裝 Research Data Explorer（RDE）或 Research Workbench。

[手機版雙主線圖](docs/assets/research-paths-zh-TW.png) · [相依、資料模型與驗收](docs/design/dependencies-and-models.md)

每一類事實由原始產生端維護。工具間重用既有協定，研究者選擇交接時再產生最小交換快照。原生資料、執行結果與交換格式各有版本。宿主能交付可驗收的示意圖時可直接採用。流程圖保留可編輯模型，統計圖保留計算來源。

### 從研究者的責任反推設計

| 原理 | 設計決定 | 可以推翻設計的反例 |
| --- | --- | --- |
| 第一性原理 | 最後背書者必須能從主張查回觀察、版本、方法與限制，也能從核定計畫追到已報告或缺測的項目 | 只看 AI 總分無法知道漏報哪個次要結果 |
| 單一責任與最小耦合 | 各產品以自己的成果驗收，只交換研究者選定的版本 | 沒有稿件就不能完成研究報告，或沒有 Workbench 就不能寫稿 |
| 最小權限 | 逐人資料留在受控環境。跨宿主只傳允許的摘要和必要定位，未授權不外傳 | 子 Agent 或外部畫布收到未核准的病例文字 |
| 可證偽性與獨立核對 | 凍結版本後以確定性工具重算，保留反例、失敗與未解分歧。語意與科學判斷交還研究者 | 同模型換角色就宣稱完成雙人獨立裁決 |
| 影響範圍分析 | 主張、圖、審閱與決策指向具體版本。來源改版只重開受影響的工作，保留歷史 | 研究者改圖或換母群後，舊批准仍套用在新檔 |

### 產品與資料邊界

拔掉另一條產品線，使用者還能完成什麼？實線為各自工作，虛線為選配的交換設計。RDE 也能單獨以 MCP 使用。

```mermaid
flowchart LR
    H[研究者] --> M[mdpaper]
    S[文獻、既有分析、草稿] --> M
    M --> P[預審與多輪修訂] --> A[作者核對的稿件]
    H --> W[Research Workbench]
    W --> R[RDE]
    H --> R
    R --> F[完整研究報告與分析紀錄]
    F -.選定成果並授權.-> X[可選交換快照]
    X -.重新驗證與映射.-> M
```

- **論文主線**由 mdpaper 編排。原始研究以研究計畫、分析母群與觀察值為中心。系統性回顧和統合分析分開追蹤 record、report、study，保存搜尋策略、篩選分歧、萃取來源與效果方向。多篇報告可指向同一研究。人類負責爭議裁決、偏差風險與證據確定性。統計引擎可選，必須核對其結果來源。
- **研究報告主線**由 RDE 執行資料探索、計畫鎖定、分析、偏差紀錄與報告稽核。Workbench 管理工作區、資料版本、研究執行與呈現。成功交付完整報告即完成，包含失敗分析、限制及探索分支。無須論文、期刊、投稿、mdpaper Phase 7 或轉稿。
- **交接**僅在研究者選擇時進行。來源與目的專案保有各自 ID、版本、權限和進度。mdpaper 不推進 RDE 階段，RDE 的 audit 不核准論文。共用的[六類契約、各 repo 分工與開發規範](docs/design/research-ecosystem.md)描述交換邊界。現有 RDE handoff 尚未自動匯入。

### 宿主與作者審閱

換掉 VS Code 或失去平行能力，哪些工作仍須完成？以下是設計與技能規範，實際程式保障的範圍見 [Phase gate 契約](docs/design/phase-gate-contract.md)。

```mermaid
flowchart TD
    S[確認工作區、可用工具、權限與版本] --> D{宿主允許且任務可隔離？}
    D -->|否或未知| O[單 Agent 逐項處理與存檔]
    D -->|是| T[子任務唯讀同一版本，各自回報]
    T --> C[主 Agent 核對來源、缺項、版本與衝突]
    O --> C
    C -->|缺證據或須裁決| H[列出位置、理由與選項供人決定]
    C -->|證據齊備| R[預審 → 作者回應 → 修訂 → 複查]
    R -->|未達最低兩輪或仍可修正| R
    R -->|停滯、超預算或重大分歧| H
    H -->|決定後重開受影響工作| S
    R -->|通過技術檢查| P[可供人工審閱的稿件]
    P -->|作者確認確切版本| A[作者決定是否對外提交]
    P -->|退修| S
```

MCP 提供工具，Skills 定義步驟，Plugin 封裝宿主需要的配置。單 Agent 是基線。能否委派取決於宿主、使用者授權與材料權限。無 MCP 只能整理可存取材料及未完成清單，不得宣稱關卡通過。角色分工、實際模型數、獨立程式驗證與人類審核分別記錄。單一整合者負責寫入共享稿件。Phase 7 例外收據只代表該關卡的人工裁決，與最終作者背書分開。

目前六個受管 MCP 見下表。VS Code、Copilot、Foam 與 Dashboard 是可選用的操作介面；可攜專案資料保存在研究者指定的工作區。

---

## MCP Server（DDD Architecture）

主要的 Python MCP Server，full surface 提供 118 個 tools，另暴露 3 個 prompts 與 3 個 resources；compact default 採 facade-first surface，暴露 12 個 tools。這些公開數量由 `tool-surface-authority.json` 與 validation/release gates 驗證。

### 層級結構

```
src/med_paper_assistant/
├── domain/                          # 領域層：純業務邏輯，無外部依賴
│   ├── entities/                    # 實體
│   │   ├── project.py              #   Project（專案）
│   │   ├── reference.py            #   Reference（文獻）
│   │   └── draft.py                #   Draft（草稿）
│   ├── value_objects/               # 值物件
│   │   ├── reference_id.py         #   ReferenceId（PMID > Zotero > DOI）
│   │   ├── citation.py             #   Citation
│   │   ├── content_integrity.py    #   C2PA/watermark/gate receipt 與純 policy
│   │   └── search_criteria.py      #   SearchCriteria（Pydantic）
│   ├── services/                    # 領域服務
│   │   ├── reference_converter.py  #   多來源文獻轉換
│   │   ├── novelty_scorer.py       #   新穎性評分
│   │   ├── citation_formatter.py   #   引用格式化
│   │   ├── wikilink_validator.py   #   [[wikilink]] 驗證
│   │   └── pre_analysis_checklist.py
│   └── paper_types.py              # 論文類型定義
│
├── application/                     # 應用層：Use Case 編排
│   ├── content_integrity.py       # 只讀內容來源/原檔完整性編排
│   ├── export_pipeline/           # DOCX/PDF/HTML 匯出管線（ports + exporters）
│   └── use_cases/
│       ├── save_reference.py       #   儲存文獻（MCP-to-MCP 驗證流程）
│       └── create_project.py       #   建立專案
│
├── infrastructure/                  # 基礎設施層：外部世界的實作
│   ├── persistence/                 # 持久化
│   │   ├── project_manager/        #   專案 CRUD + Exploration（mixin 套件）
│   │   ├── checkpoint_manager/     #   Pipeline checkpoint + 回退/暫停 + Section Approval
│   │   ├── reference_manager/      #   文獻存儲（mixin 套件，_manager.py 組合）
│   │   ├── project_repository.py   #   專案 Repository
│   │   ├── reference_repository.py #   文獻 Repository
│   │   ├── file_storage.py         #   檔案儲存抽象
│   │   ├── workspace_state_manager/    # 跨 Session 狀態
│   │   ├── project_memory_manager.py   # AI 記憶管理
│   │   ├── pipeline_gate_validator/    # Phase Gate 驗證器（每 phase 一個模組）
│   │   ├── quality_scorecard.py        # 品質計分卡（8 維度）
│   │   ├── hook_effectiveness_tracker.py # Hook 效能追蹤
│   │   ├── meta_learning_engine/       # D1-D9 自我學習引擎
│   │   ├── evolution_verifier.py       # 跨專案演化驗證
│   │   ├── writing_hooks/              # 寫作 Hooks 套件
│   │   │   ├── _constants/             #   常數 + Anti-AI 詞庫 + 拼字表
│   │   │   ├── _models.py              #   HookIssue / HookResult
│   │   │   ├── _text_utils.py          #   文字處理 Mixin
│   │   │   ├── _journal_config.py      #   期刊設定 Mixin
│   │   │   ├── _post_write/            #   A 系列 Hooks (A1-A7, A3b, A3c)
│   │   │   ├── _section_quality/       #   B 系列 Hooks (B8-B16)
│   │   │   ├── _manuscript/            #   C 系列 Hooks (C2-C14)
│   │   │   ├── _data_artifacts.py      #   F 系列 Hooks (F1-F4)
│   │   │   ├── _precommit/             #   P 系列 Hooks (P5-P7)
│   │   │   ├── _git.py                 #   G 系列 Hooks (G9)
│   │   │   └── _engine.py              #   WritingHooksEngine 組合類
│   │   ├── data_artifact_tracker/      # 資料 receipt + injected current-byte reinspection
│   │   ├── autonomous_audit_loop/      # 結構化自主審計迴圈
│   │   └── review_hooks/               # R1-R6 審查品質 Hook（Phase 7 HARD GATE）
│   ├── services/                    # 外部服務
│   │   ├── drafter/                #   草稿撰寫 + wikilink 引用
│   │   ├── formatter.py            #   引用格式化（Vancouver/APA/...）
│   │   ├── analyzer.py             #   統計分析 + Table 1
│   │   ├── concept_validator/      #   概念驗證（Three Reviewers Model）
│   │   ├── word_writer.py          #   Word 文件操作
│   │   ├── template_reader.py      #   Word 模板解析
│   │   ├── exporter.py             #   Legacy Word 匯出
│   │   ├── foam_settings.py        #   Foam 設定動態更新
│   │   ├── pubmed_api_client.py    #   MCP-to-MCP HTTP client
│   │   ├── citation_assistant/     #   引用助手
│   │   ├── concept_template_reader.py
│   │   └── prompts.py              #   Section 寫作指引
│   ├── external/                    # read-only C2PA + visible/open-DWT adapters
│   │   └── content_integrity.py    # pinned detector、MIME/pixel guard、live reinspection
│   ├── config.py                    # 配置
│   └── logging.py                   # 日誌
│
├── interfaces/                      # 介面層：MCP Protocol 對接
│   └── mcp/
│       ├── server.py               #   create_server() → MCP SDK 2 MCPServer
│       ├── __main__.py             #   Entry point（python -m）
│       ├── config.py               #   SERVER_INSTRUCTIONS
│       ├── instructions.py         #   動態指令生成
│       ├── prompts/                #   MCP Prompts
│       ├── resources.py            #   MCP Resources
│       └── tools/                  #   118 full / 12 compact（預設）MCP tools
│           ├── project/            #     CRUD, settings, exploration, diagrams
│           ├── reference/          #     save, search, format, citations
│           ├── draft/              #     write, read, cite, templates
│           ├── validation/         #     concept validation, novelty
│           ├── analysis/           #     stats, Table 1, plots
│           ├── review/             #     audit hooks, pipeline gates, writing hooks
│           ├── export/             #     Word document pipeline
│           ├── discussion/         #     debate/discussion tools
│           └── _shared/            #     共用 helpers
│
└── shared/                          # 共用
    ├── constants.py
    ├── export_integrity.py        # DOCX/PDF layer-neutral structural smoke
    └── exceptions.py
```

### 依賴方向

```
interfaces → application → domain ← infrastructure
     │              │          ↑           │
     │              │          │           │
     └── MCP ───────┘    純邏輯/無依賴  ───┘
```

- **Domain** 不依賴任何外部套件（除 Pydantic）
- **Application** 只依賴 Domain
- **Infrastructure** 實作 Domain 定義的介面
- **Interfaces** 將 MCP Protocol 對接到 Application/Infrastructure

### Code-quality debt ratchet

新程式碼受 `.github/bylaws/ddd-architecture.md` 的 400 行/file、300 行/class、50 行/function 門檻約束。v1.1.0 已將 reference manager、phase gates、writing/review hooks、constraint/meta-learning engines、concept validator、project/checkpoint/workspace-state managers、data artifact tracker、autonomous audit loop、drafter、citation assistant、export pipeline 與 project/reference/review/draft/analysis/export MCP tools 拆成套件（例外由 388 項降至 108 項）；`code-quality-authority.json` 明列當前 6 個 file、6 個 class、96 個 function 例外，`scripts/check_code_quality_authority.py` 會拒絕新增例外、既有例外成長或門檻漂移，並要求每次縮減後同步收緊 authority。CI 另以 `vulture --min-confidence 80` 阻擋高信心孤兒程式碼。這是一個不可倒退的移除路徑，不代表剩餘 108 項債務（最大檔案為 `domain/paper_types.py`，最大函式為 `register_concept_validation_tools`）已被合理化或完成重構。

---

## Self-Evolution Architecture（CONSTITUTION §22-23）

系統具備**可審計的閉環自我改進能力**，透過 Hook D（Meta-Learning）在每次 pipeline 完成後分析品質數據，自動調整閾值和累積經驗。

### 循環架構

```
Pipeline Run（13 gate checkpoints: Phase 0-11 + 6.5）
    │
    │  Hook A/B/C/E/F 在寫作過程中即時觸發
    │  record_hook_event() 記錄每次 hook 的 trigger/pass/fix/false_positive
    │
    ▼
Phase 6: Quality Audit
    │  run_quality_audit() → 8 維度品質計分（0-10）
    │  generate_report() → quality-scorecard.yaml + .md
    │
    ▼
Phase 10: Meta-Learning（Hook D1-D9）
    │  run_meta_learning() → 分析 hook 效能 + 品質數據
    │  D1: Hook 效能統計分析
    │  D2: 品質計分卡趨勢
    │  D3: 閾值自動調整（±20%，CONSTITUTION §23）
    │  D4-D5: SKILL.md / AGENTS.md 改進建議
    │  D6: Audit trail 生成
    │  D7: Review 回顧性分析
    │  D8: EQUATOR 合規回顧
    │  D9: 品質趨勢分析
    │
    ▼
verify_evolution() → 跨專案演化驗證
    E1: 閾值自我調整證據
    E2: 經驗累積（Lessons Learned）
    E3: Hook 覆蓋廣度
    E4: 品質量測存在性
    E5: 跨專案比較可能性
```

### 元件責任

| 元件                         | 檔案                            | 職責                                                                                                    |
| ---------------------------- | ------------------------------- | ------------------------------------------------------------------------------------------------------- |
| **QualityScorecard**         | `quality_scorecard.py`          | 8 維度品質評分持久化（citation, methodology, text, concept, format, figure, equator, reproducibility）  |
| **HookEffectivenessTracker** | `hook_effectiveness_tracker.py` | 追蹤 79 個 Hook 的 trigger/pass/fix/FP 事件，計算效能指標                                               |
| **MetaLearningEngine**       | `meta_learning_engine/`         | D1-D9 分析引擎：統計分析 → 閾值建議 → 經驗萃取 → 審計紀錄 → 品質趨勢                                    |
| **WritingHooksEngine**       | `writing_hooks/` (package)      | Code-enforced hooks：A/B/C/F/G/P 系列，Mixin 架構；12 子模組                                            |
| **ReviewHooksEngine**        | `review_hooks/`                 | R1-R6 審查品質 Hook：報告深度、回應完整、EQUATOR、追蹤性、Anti-AI、引用預算（Phase 7 HARD GATE）        |
| **EvolutionVerifier**        | `evolution_verifier.py`         | 跨專案演化驗證：收集所有專案 `.audit/` 數據，產生演化證據報告                                           |
| **DomainConstraintEngine**   | `domain_constraint_engine/`     | Triad-inspired JSON 約束系統：per paper type 結構化約束、Sand Spreader 驗證、約束演化                   |
| **PipelineGateValidator**    | `pipeline_gate_validator/`      | Phase Gate 驗證器：以 unique evidence、artifact hash、current manuscript 與 review receipt 驗證階段轉移 |
| **WorkspaceStateManager**    | `workspace_state_manager/`      | 跨 Session 狀態管理：writing_session 自動存檔、recovery summary、checkpoint_writing_context             |

### 自我改進邊界（CONSTITUTION §23）

| 層級           | 行為                                                                              | 限制                   |
| -------------- | --------------------------------------------------------------------------------- | ---------------------- |
| L1 Skill       | 更新 SKILL.md Lessons Learned                                                     | 自動，無需確認         |
| L2 Hook        | 調整 Hook 閾值                                                                    | ±20%，記錄 audit trail |
| L3 Instruction | 事實性內容修改                                                                    | 記錄 decisionLog       |
| **禁止**       | 修改 CONSTITUTION 原則、🔒 保護內容規則、save_reference_mcp 優先規則、Hook D 本身 | —                      |

### Hook 架構（79 checks — 56 Code-Enforced / 23 Agent-Driven）

| 類型                  | 時機            | 數量 | 重點                                                                                                                                                                                     |
| --------------------- | --------------- | ---- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **A** post-write      | 每次寫入後      | 9    | 字數、引用密度、Anti-AI、Wikilink、語言一致性(A5)、段落重複(A6)、AI結構信號(A3b)、語體一致性(A3c)、文獻充足性(A7)                                                                        |
| **B** post-section    | section 完成後  | 16   | 概念一致、🔒保護、方法學、寫作順序、Brief 合規、統計對齊(B8)、時態(B9)、段落品質(B10)、Results客觀性(B11)、Intro結構(B12)、Discussion結構(B13)、倫理聲明(B14)、Hedging(B15)、效果量(B16) |
| **C** post-manuscript | 全稿完成後      | 13   | 全稿一致性、投稿清單、數量交叉引用、時間一致性、補充材料交叉引用(C9)、全文驗證(C10)、引用分布(C11)、引用決策審計(C12)、圖表品質(C13)                                                     |
| **D** meta-learning   | Phase 10        | 9    | SKILL/Hook 自我改進、Review Retro、EQUATOR Retro、D9 品質趨勢                                                                                                                            |
| **E** EQUATOR 合規    | Phase 7 每輪    | 5    | 報告指引偵測、checklist 驗證、合規報告                                                                                                                                                   |
| **F** data-artifacts  | post-manuscript | 4    | 溯源追蹤、manifest 一致、交叉引用、統計驗證                                                                                                                                              |
| **R** review-hooks    | Phase 7 submit  | 6    | R1 報告深度、R2 回應完整、R3 EQUATOR、R4 追蹤性、R5 Anti-AI、R6 引用預算（Phase 7 HARD GATE）                                                                                            |
| **P** pre-commit      | git commit 前   | 8    | 引用、Anti-AI、概念、字數、🔒、.memory、文獻、方法學                                                                                                                                     |
| **G** general         | git commit 前   | 8    | Memory、README、CHANGELOG、ROADMAP、架構、專案一致性                                                                                                                                     |

### Domain Constraint Engine（Triad-inspired）

受 Triad Engine 啟發的結構化 JSON 約束系統。將「自然語言 SKILL.md 指令」轉為「可演化的 JSON Domain Guide」。

**核心概念對應**：

| Triad Engine      | MedPaper 對應                                        |
| ----------------- | ---------------------------------------------------- |
| JSON Domain Guide | `DomainConstraintEngine` 約束模板                    |
| Multi-Agent 議事  | Hook 層級 A/B/C/E/F（已有）                          |
| Sand Spreader     | `validate_against_constraints()`                     |
| 約束演化          | `MetaLearningEngine.suggest_constraint_evolutions()` |

**演化流程**：

```
Hook A/B/C 在寫作中偵測到重複模式
    │
    ▼
Phase 10: MetaLearningEngine.analyze()
    │  suggest_constraint_evolutions() 萃取結構化約束建議
    │
    ▼
DomainConstraintEngine.evolve()
    │  新增 learned constraint 到 .constraints/learned-constraints.json
    │  記錄 evolution log 到 .constraints/constraint-evolution.json
    │
    ▼
下次 Pipeline: validate_against_constraints()
    自動應用 base + learned 約束
```

**約束類別**：`statistical` · `structural` · `vocabulary` · `evidential` · `temporal` · `reporting` · `boundary`

**安全邊界**：Learned constraint 僅能**提升** severity（WARNING→CRITICAL），不能弱化。Base constraint 不可移除。

---

## External MCP Servers

支援的宿主可依需要連接受管 MCP，也可獨立使用 mdpaper。

| Server            | 來源                                                                                                                                 | 用途                                                           | Tools 數量            |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------- | --------------------- |
| **mdpaper**       | 本專案；MCP Python SDK 2                                                                                                             | 專案管理、草稿、引用、審查、匯出；另含 3 prompts / 3 resources | 118 full / 12 compact |
| **pubmed-search** | `integrations/pubmed-search-mcp/` immutable submodule；MCP Python SDK 2                                                              | PubMed 文獻搜尋                                                | 41                    |
| **cgu**           | `integrations/cgu/` immutable submodule；MCP Python SDK 2；啟動入口 `cgu-server`                                                     | 框架感知發想（work order 交由呼叫端模型執行）                  | 11                    |
| **asset-aware**   | `integrations/asset-aware-mcp/` immutable submodule；Marketplace 使用 `mcp-integration-lock.json` 的 commit archive                  | 使用者素材與全文解析                                           | 30                    |
| **drawio**        | 開發模式使用 `integrations/next-ai-draw-io/mcp-server/`；Marketplace 使用 integration lock 的 commit archive；Python/Node 皆為 SDK 2 | CONSORT/PRISMA 圖表                                            | 23 Python / 5 Node    |
| **zotero-keeper** | 由 integration lock 固定 `v0.10.0-ext` commit archive 的 `mcp-server` 子目錄；禁止浮動 PyPI/MCP 1 fallback                           | Zotero 書目管理                                                | 50                    |

### MCP-to-MCP 通訊

文獻儲存採用**分層信任架構**，避免 Agent 幻覺污染書目資料：

```
Agent: "存這篇 PMID:24891204"
    │
    │  只傳 PMID + agent_notes
    ▼
mdpaper MCP: save_reference_mcp(pmid="24891204")
    │
    │  Direct HTTP API（不經過 Agent）
    ▼
pubmed-search MCP: /api/cached_article/24891204
    │
    │  回傳驗證過的 PubMed 資料
    ▼
Reference file:
  🔒 VERIFIED: title, authors, journal（PubMed 原始資料，不可修改）
  🤖 AGENT:    notes, relevance（AI 產生，清楚標記）
  ✏️ USER:     highlights（人類筆記，AI 不碰觸）
```

---

## VS Code Extension

[vscode-extension/](vscode-extension/) — TypeScript，提供十個 palette commands 與十個 chat commands：

**論文畫布的檔案交接**　`project_action(create_canvas)` 將原生 draw.io XML 寫入專案；VSIX 呼叫配對擴充套件的 custom editor，在聊天旁開圖。作者將工作檔存成 `.drawio.png` 後，`read_canvas` 可解讀壓縮頁面的節點與連線，`snapshot_canvas` 依完整 PNG 的 SHA-256 命名快照。既有圖表審閱、manifest、Phase 5 和 Word 匯出接手這張圖。CLI 與 Agent Plugin 共用同一組 compact actions。[工作檔與審圖契約](docs/wiki/diagram-canvas.md)

1. **MCP Server 註冊**：在 workspace 沒有自行管理 `.vscode/mcp.json` 時，自動註冊 mdpaper、pubmed-search、zotero-keeper、asset-aware、drawio，並在 bundled/workspace CGU 可用時註冊 cgu
2. **Chat Participant**：`@mdpaper` with 10 commands (`/search`, `/draft`, `/concept`, `/project`, `/format`, `/autopaper`, `/drawio`, `/analysis`, `/strategy`, `/help`)
3. **Commands**：`mdpaper.showStatus`、`mdpaper.autoPaper`、`mdpaper.setupWorkspace`、`mdpaper.openLlmWikiGuide`，以及五個 Foam graph views
4. **Workspace Bootstrap**：複製 14 個 bundled skills、13 個 bundled prompts、9 個 reviewer agents、`copilot-instructions.md`、期刊模板

---

## Foam Integration

Foam (VS Code extension) 提供論文引用的知識圖譜功能：

- 每篇文獻存為 Markdown note（含 YAML frontmatter）在 `projects/{slug}/references/{pmid}/`
- 草稿中用 `[[citation_key]]` wikilink 引用
- `Drafter.sync_references_from_wikilinks()` 掃描 wikilinks 產生 References section
- `foam_settings.py` 動態切換專案範圍（只顯示當前專案的引用圖譜）
- Hover preview 顯示論文摘要，autocomplete 補全論文標題

詳細的 upstream 對齊範圍、設定與待補能力見 [docs/reference/foam.md](docs/reference/foam.md)。

---

## Dashboard

[dashboard/](dashboard/) — Next.js + React + Tailwind，嵌入 VS Code Simple Browser：

- 專案切換 UI
- 寫作進度追蹤
- 內嵌 Draw.io 編輯器
- 與 MCP Server 共享同一個 `projects/` 目錄（直接讀檔案系統）

---

## Copilot Skills & Prompts

行為指引層（不是代碼，是 Copilot 的 SOP）：

| 類型              | 位置                              | 數量 | 作用                                                       |
| ----------------- | --------------------------------- | ---- | ---------------------------------------------------------- |
| **Skills**        | `.claude/skills/*/SKILL.md`       | 38   | Claude Code 與 workflow-specific 知識                      |
| **Shared Skills** | `.agents/skills/*/SKILL.md`       | 1    | Codex + OpenClaw 共用 repository skill                     |
| **Prompts**       | `.github/prompts/*.prompt.md`     | 15   | 高層編排（多 skill 組合的工作流程）                        |
| **Hooks**         | `.github/hooks/*.json`            | 1    | deterministic runtime guard for mode/protected-path policy |
| **Bylaws**        | `.github/bylaws/*.md`             | 4    | 規範（架構、git、memory、python 環境）                     |
| **Instructions**  | `.github/copilot-instructions.md` | 1    | 全域指引入口                                               |

補充：Skill/Prompt 文件中的 Hook A/B/C/D 屬於 workflow-level 指引與審計慣例；真正會在 VS Code agent 執行期 deterministic 攔截的，是 `.github/hooks/` 中的 official hook configuration。

補充：`.github/copilot-instructions.md` 是目前 VS Code extension 打包與 `Setup Workspace` 流程使用的 authoritative workspace instructions 檔；`AGENTS.md` 保留做 repo-level 相容與人類閱讀入口。

層級關係：

```
Capability (Prompt) = 編排多個 Skills 完成完整任務
Skill               = 知道如何使用多個 Tools
Tool                = 單一 MCP 操作
```

---

## Project Structure（每個研究專案）

```
projects/{slug}/
├── project.json          # 專案元資料（paper_type, sections, status）
├── concept.md            # 研究概念（NOVELTY STATEMENT, KEY SELLING POINTS）
├── .memory/              # AI 記憶
│   ├── activeContext.md  #   當前工作焦點
│   └── progress.md       #   研究進度
├── drafts/               # 論文草稿（Markdown）
├── references/           # 文獻（每個 PMID 一個子目錄）
│   └── {pmid}/
│       └── metadata.json
├── data/                 # 分析用 CSV
└── results/              # 匯出結果（.docx, figures）
```

---

## Key Workflows

### 1. 文獻搜尋 → 儲存

```
pubmed-search: unified_search(query)
    → Agent 選擇文獻
    → mdpaper: save_reference_mcp(pmid) → Direct API → 驗證資料存入 references/
```

### 2. 草稿撰寫

```
mdpaper: get_section_template(section)
    → Agent 撰寫內容
    → mdpaper: write_draft(filename, content)
    → 草稿中用 [[wikilink]] 引用文獻
    → mdpaper: sync_references() → 掃描 wikilinks → 產生 References section
```

### 3. Word 匯出

```
mdpaper: list_templates() → read_template()
    → mdpaper: start_document_session()
    → mdpaper: insert_section() × N
    → mdpaper: count_words(filename="manuscript.md")
    → mdpaper: save_document()
```

### 4. 概念驗證

```
mdpaper: validate_concept(concept.md)
    → Three Reviewers Model（Methodology, Evidence, Clinical Impact）
    → Novelty Score ≥ 75 → 允許開始撰寫草稿
```

---

## Citation Styles

| Style     | 範例                                                      |
| --------- | --------------------------------------------------------- |
| Vancouver | `[1] Kim SH, Lee JW. Title. Journal 2024; 1: 1-10.`       |
| APA       | `Kim, S.H., Lee, J.W. (2024). Title. *Journal*, 1, 1-10.` |
| Harvard   | `Kim, S.H. (2024) 'Title', *Journal*, vol. 1, pp. 1-10.`  |
| Nature    | `1. Kim SH, Lee JW. Title. Journal 1, 1-10 (2024).`       |
| AMA       | `1. Kim SH, Lee JW. Title. Journal 1, 1-10 (2024).`       |

---

## Dependencies

### Python (managed by uv)

| 套件                     | 用途                       |
| ------------------------ | -------------------------- |
| `mcp[cli]`               | Model Context Protocol SDK |
| `python-docx`            | Word 文件操作              |
| `pandas`                 | 資料分析                   |
| `scipy`                  | 統計檢定                   |
| `matplotlib` / `seaborn` | 繪圖                       |
| `pydantic`               | 資料驗證                   |
| `structlog`              | 結構化日誌                 |
| `tabulate`               | 表格格式化                 |
| `httpx`                  | MCP-to-MCP HTTP 通訊       |

### Dev Tools

| 工具         | 用途                       |
| ------------ | -------------------------- |
| `uv`         | 套件管理（唯一，禁止 pip） |
| `ruff`       | Lint + Format              |
| `mypy`       | Type checking              |
| `bandit`     | Security scanning          |
| `pytest`     | Testing                    |
| `pre-commit` | Git hooks                  |

---

## Workspace Layout

```
med-paper-assistant/
├── src/med_paper_assistant/    # MCP Server（DDD）
├── integrations/               # 外部 MCP Servers（git submodules）
│   ├── pubmed-search-mcp/      #   PubMed 搜尋
│   └── cgu/                    #   創意發想
├── vscode-extension/           # VS Code Extension
├── dashboard/                  # Next.js Dashboard
├── templates/                  # Word 模板（.docx）
├── projects/                   # 研究專案（每個 slug 一個目錄）
├── tests/                      # 測試
├── scripts/                    # 工具腳本
├── docs/                       # 設計文件
├── memory-bank/                # 全域 AI 記憶
├── .agents/skills/             # Codex + OpenClaw 共用 Skills
├── .claude/skills/             # Claude Code / Copilot Skills（38 個）
├── .github/prompts/            # Copilot Prompts（15 個）
├── .github/bylaws/             # 規範（4 個）
└── .pre-commit-config.yaml     # Git hooks
```

## Protocol outcomes and manuscript inference

The writing facade dispatches `plan_outcome`, `record_claim`, `link_claim` and `manuscript` through the same implementation on both MCP surfaces. A separate, versioned SQLite table holds declarations independently of observed claims. Existing claim databases are readable without migration. The domain function `reporting_status` reconciles a declaration with the evidence, reasoning and currently linked reporting paragraph. Section briefs, Phase 7 and DOCX/PDF use that result. The export check scopes paragraph bindings to the selected file. [Scientific writing workflow](docs/harness/academic-writing-workflow.md#what-a-scientific-manuscript-must-let-a-reader-reconstruct)
