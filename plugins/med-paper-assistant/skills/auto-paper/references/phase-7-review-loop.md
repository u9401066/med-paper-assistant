# Phase 7: AUTONOMOUS REVIEW（結構化 Review Loop — MANDATORY）

> auto-paper 的 reference 檔（progressive disclosure）；入口與 hard gate 見 [../SKILL.md](../SKILL.md)。
> **Read this when**: running any Phase 7 review round, writing the Author Response, fixing Anti-AI findings, or deciding to roll back to Phase 5.
> 相關：[phase-7-equator-hook-e.md](phase-7-equator-hook-e.md)、[audit-trail-and-checkpoints.md](audit-trail-and-checkpoints.md)、[hooks-d-meta-learning.md](hooks-d-meta-learning.md)

---

### Phase 7: AUTONOMOUS REVIEW（結構化 Review Loop — MANDATORY）🆕

**目的**：模擬同行審查，產出結構化 Review Report + Author Response，確保每個 issue 都被回應。
**觸發**：**ALWAYS**（Phase 6.5 強制進入，不可跳過）。即使 Hook A-C 全過、quality 已達標，仍必須至少執行 2 rounds（code-enforced `min_rounds=2`）。
**上限**：`pipeline.review_max_rounds`（預設 3）。
**最低輪數**：`min_rounds=2`（**Code-Enforced**：`AutonomousAuditLoop._determine_verdict()` 在 round < min_rounds 時強制返回 CONTINUE，不允許提前結束）。
**Hard Gate**：每輪 MUST call `pipeline_action(action="start_review", min_rounds=2)` 開始 + `pipeline_action(action="submit_review", scores=...)` 結束。Phase 7 固定安全下限為 `min_rounds >= 2`、`quality_threshold >= 7.0`、`max_rounds <= 10`，序列化狀態或專案設定都不能降低。Loop 結束後 `pipeline_action(action="validate_phase", phase=7)` 必須 PASS：除了驗證 rounds、artifact、hash chain、R1-R6 與重算分數，只有 `quality_met` 可在自主模式解鎖 Phase 8。`max_rounds`／`stagnated`／`user_needed` 是升級條件；若人類明確接受低於門檻的結果，可信 host/UI 必須簽發 `mdpaper.review_completion_override.v3` Ed25519 receipt，綁定專案、當前稿件與 loop state。MCP/Agent 只能查詢或撤銷，不能鑄造核准。

#### 單一 agent 的內部審讀

一般 coding agent 可在同一工作階段完成每輪審讀。在報告記錄實際執行者與「單一 agent 內部審讀」。先從 Methods 和原始資料重建主要比較，再以首次讀稿者的角度從標題讀到結論。每個觀點都先留下具體問題和原文位置，再切回作者角色逐項回應。下一輪重讀改後的稿件，核對前一輪的修訂是否引入新的矛盾。

若宿主提供委派且作者授權，可分派方法、領域與編輯觀點，並在同一份報告列出實際參與者。各種執行方式均須通過既有兩輪審查、R1–R6 與 Phase 7 匯出條件。

主 Agent 固定本輪稿件與證據版本，記錄各面向實際執行者及可確認的模型。子任務只回傳定位、證據、問題與修正選項。缺席、逾時或版本不同時，由主 Agent 重新審讀或列為未解，不虛報獨立審閱。人類雙人篩選及爭議裁決不能用模型角色代替。

第一輪優先回查設計、統計與數值來源，第二輪重讀修訂稿，核對所有回應、領域解釋與過度推論。各輪仍需完成全部面向。預審通過後交付版本差異、證據位置、未決事項與可選處置。作者背書另行取得，不能由 Agent 代簽。

每輪審讀須涵蓋以下工作。

1. **搜尋文獻驗證**：使用 `unified_search` / `find_related_articles` 搜尋相關文獻，比對稿件引用是否充分、結論是否與現有證據一致
2. **閱讀全稿**：從各觀點檢查相同稿件，記下支持或挑戰解讀的原句與來源
3. **記錄結構化問題**：每個實際問題包含 section、paragraph、category、issue、suggestion
4. **文獻比對**：至少引用 2-3 篇搜尋到的文獻來支持或挑戰稿件觀點
5. **按證據評分**：列出 6 個品質維度的依據與尚待作者判斷的事項

**合併流程**：

- 將各觀點的發現合併為 `review-report-{round}.md`，註明審讀方式
- 重複 issue 去重，保留最嚴格的 severity
- Author Response 必須回應所有 Reviewer 的所有 issue

```
載入 journal-profile.yaml → 取得 reviewer_perspectives + quality_threshold

── Review Loop（最少 min_rounds 輪，最多 max_rounds 輪）──

FOR round = 1 TO N:

  ── Stage A: 逐觀點審讀 ──
  依次讀方法與統計、領域解釋、讀者與編輯三個面向；有額外審讀者時可分工。

  FOR each review perspective:
    1. 搜尋文獻：unified_search() 搜尋與稿件主題相關的最新文獻（至少 5 篇）
    2. 比對文獻：find_related_articles() / find_citing_articles() 驗證稿件引用
    3. 審查全稿，將實際發現寫成可定位、可回應的問題
    4. 以搜尋到的文獻為依據，標記稿件中的不足或錯誤
    5. 記錄 6 個維度的評分依據

    Reviewer 角色覆蓋：
    "methodology_expert":
      - 研究設計是否嚴謹？統計方法是否恰當？
      - 方法是否可再現？偏差控制是否充分？
      - 搜尋同類方法學文獻 → 比對是否有遺漏的 best practice

    "domain_specialist":
      - 文獻引用是否全面且最新？
      - 對領域 gap 的理解是否準確？臨床意義是否明確？
      - 搜尋最新系統性回顧 → 驗證稿件是否與當前共識一致

    "statistician":
      - 統計假設是否合理？結果呈現是否清晰？
      - 圖表是否有效傳達數據？
      - 搜尋統計方法指引 → 驗證分析方法的恰當性

    "editor":
      - 寫作品質（清晰度、邏輯流、語法）
      - 是否符合期刊風格？圖表品質與必要性

  MERGE all reviewer outputs → 統一 review-report-{round}.md

  產出 .audit/review-report-{round}.md：
  ┌─────────────────────────────────────────────────┐
  │ ---                                             │
  │ round: 1                                        │
  │ date: "YYYY-MM-DD"                              │
  │ reviewers:                                      │
  │   - role: "Methodology Expert"                  │
  │     issues_major: 2                             │
  │     issues_minor: 1                             │
  │   - role: "Domain Specialist"                   │
  │     issues_major: 1                             │
  │     issues_minor: 3                             │
  │ total:                                          │
  │   major: 3                                      │
  │   minor: 5                                      │
  │   optional: 2                                   │
  │ ---                                             │
  │                                                 │
  │ # Review Report — Round {round}                 │
  │                                                 │
  │ ## Reviewer 1: Methodology Expert               │
  │ ### MAJOR                                       │
  │ - id: R1-M1                                     │
  │   section: Methods                              │
  │   paragraph: methods-p3                         │
  │   category: methodology                         │
  │   issue: 缺少 sample size justification         │
  │   suggestion: 加入 power analysis               │
  │ ### MINOR                                       │
  │ - id: R1-m1                                     │
  │   section: Results                              │
  │   ...                                           │
  └─────────────────────────────────────────────────┘

  ── Stage B: Author Response（全 issue 須回應） ──
  產出 .audit/author-response-{round}.md：
  ┌─────────────────────────────────────────────────┐
  │ ---                                             │
  │ round: 1                                        │
  │ response_to: "review-report-1.md"               │
  │ actions:                                        │
  │   accepted: 6                                   │
  │   accepted_modified: 2                          │
  │   declined: 2                                   │
  │ ---                                             │
  │                                                 │
  │ # Author Response — Round {round}               │
  │                                                 │
  │ ### R1-M1: Sample size justification            │
  │ - **Action**: ACCEPT                            │
  │ - **Response**: Added power analysis...         │
  │ - **Change**: methods-p3 (+45 words)            │
  │ - **Verified**: Hook A re-run ✅               │
  │                                                 │
  │ ## Completeness Check                           │
  │ | Issue ID | Addressed | Action      |          │
  │ | R1-M1    | ✅       | ACCEPT      |          │
  │ | R2-o1    | ✅       | DECLINE     |          │
  │ ALL issues addressed: ✅                        │
  └─────────────────────────────────────────────────┘

  ── Completeness Check（每輪必過）──
  FOR issue IN review_report.all_issues:
    IF issue.id NOT IN author_response → FAIL（禁止忽略 issue）
  → 未回應的 issue 必須標記 DECLINE + 理由

  ── Stage C: 執行修正（MANDATORY — 稿件必須被修改） ──
  ⚠️ HARD ENFORCEMENT: `pipeline_action(action="submit_review", ...)` 會比對稿件 hash。
  若稿件未修改 → 提交會被 REJECT。

  FOR each ACCEPTED issue:
    1. 定位 paragraph ID（from manuscript-plan.yaml）
    2. draft_action(action="patch") 修正
    3. re-run Hook A on patched section
    4. 記錄到 author-response

  FOR each MINOR ACCEPTED issue:
    1. batch draft_action(action="patch") 修正
    2. 快速 Hook A 驗證

  OPTIONAL + DECLINED issues → LOG only（不自動修正）

  ── Stage C2: 敘事強化（MANDATORY — 即使無結構問題） ──
  人類 reviewer 即使不要求結構修改，也會提升敘事品質。
  AI reviewer 必須做到至少同等標準：
    1. 選擇至少 3 段落進行「敘事強化」（tighten prose, improve transitions,
       strengthen claims, eliminate redundancy, improve word economy）
    2. 每段 draft_action(action="patch") 修正，附帶改善理由
    3. 記錄到 author-response 的 "Narrative Enhancements" section

  IF 沒有結構性 issue（全部 DECLINE 或 OPTIONAL only）：
    → Stage C2 仍然 MANDATORY（最低改 3 段落）
    → 目標：人類讀者應能看到「review 前」vs「review 後」有明顯差異

  ── Stage C3: Anti-AI 自然度審查（MANDATORY — Code-Enforced Gate） ──
  AI 生成文字常被偵測器（Gemini 3.1 等）秒辨。Stage C3 強制 Agent 自我檢測並修正。
  更關鍵的是：有經驗的人類審稿人會注意到段落間的「語體斷裂」——前段 ESL 風格突然切換到
  流暢的 corporate-academic prose，即使通過自動偵測也會引起懷疑。

  Step 1: Code-Enforced Hook Gate（三層掃描）
    → run_quality_checks(action="writing_hooks", hooks="A3,A3B,A3C")
    → A3: 禁止詞掃描（~150 個 AI 特徵用語）
    → A3b: 結構信號偵測（句長均勻度、轉折詞密度、句首多樣性、三連列舉、段落均勻度）
    → A3c: 語體一致性偵測（段落級可讀性指標 z-score 異常偵測 + 詞彙精緻度落差）
    → 任何 CRITICAL → 必須 draft_action(action="patch") 修正後重跑，直到 PASS

  Step 2: Agent 自我審閱（Anti-AI Naturalness Check）
    Agent 以下列視角重新閱讀全文：
    a) 是否有「四平八穩」的語調？（每段都同一節奏 → 改）
    b) 是否過度使用被動語態或名詞化？（nominalization → 改為動詞）
    c) 是否有 AI 特有的「禮貌性冗餘」？（"It is important to note that" → 刪）
    d) 限定語是否準確指出結果仍容許哪些解釋？保留會改變推論的限定語。
    e) 不同解釋各自有多少支持？把區別它們所需的觀察寫清楚。
    f) **語體斷裂**：A3c 標記的 outlier 段落是否「太流暢」而脫離作者自然語體？
       → 對照作者保留的段落，修訂造成歧義或讀者負擔的句子。
    → 使用 draft_action(action="patch") 修改已定位的問題。

  Step 3: 重讀文字與證據（最終輪必做）
    同一 agent 即可依序完成兩次閱讀。在報告中引述原句並記錄修訂理由。
    第一次只讀正文，標記主詞不明、段落跳接或術語漂移的位置。
    第二次打開原始資料，比對改寫前後的數字、母數、否定語、因果動詞與主要限制。
    保留作者已確認的措辭。兩種合理解讀若會改變結論，請作者決定並記錄。

  Step 4: 修正後驗證
    → 重跑 run_quality_checks(action="writing_hooks", hooks="A3,A3B,A3C")
    → 必須全部 PASS 或僅 WARNING（無 CRITICAL）才能進入 Stage D
    → IF 仍有 CRITICAL → 回到 Step 2 再修，最多 3 輪

  ── Stage D: 品質重評 ──
  更新 quality-scorecard.md：
    | 維度 | Round N-1 分數 | Round N 分數 | 變化 |

  計算總分 → 比對 quality_threshold

  IF 總分 ≥ quality_threshold:
    → ✅ PASS: 結束 review loop
    → LOG: "Review completed at round {round}, score={score}"

  IF 總分 < quality_threshold AND round < N:
    → 繼續下一輪（重新審稿）
    → 分析哪些維度分數最低 → 下一輪重點關注

  IF round = N AND 總分 < quality_threshold:
    → ⚠️ PARTIAL: 呈現剩餘問題 + 分數趨勢
    → 詢問用戶：
      a) 接受當前品質：由可信 host/UI 收集具名 reviewer、rationale 與 accepted risks，簽發 state-bound `mdpaper.review_completion_override.v3` receipt；再呼叫 `pipeline_action(action="approve_review_completion", decision="status")` 驗證。不得由 MCP/Agent 簽發、改寫分數或宣稱 quality_met
      b) 繼續 N 輪（用戶延長 loop）
      c) 手動修改後重新 review
      d) 🔁 回退到 Phase 5 重寫特定 section → call `pipeline_action(action="rewrite_section", ...)`

  ── Stage D2: 回退決策（Agent 自主判斷 + 自主執行） ──
  IF Agent 判斷某些 section 的問題無法透過 draft_action(action="patch") 修正，需要整個 section 重寫：
    1. 識別需要重寫的 section（通常是 persistent critical issues 集中的 section）
    2. **Autopilot 模式**（預設）：
      → Agent 直接呼叫 `pipeline_action(action="rewrite_section", sections="Methods,Results", reason="...")`
       → 決策和理由記入 `.audit/pipeline-run-{ts}.md`
       → Pipeline 回退到 Phase 5 → 僅重寫指定 sections
    3. **手動模式**（`autopilot: false` 或 `autopilot_pause_at` 含 `"phase7_rewrite"`）：
       → 🗣️ 詢問用戶確認：「建議重寫 [section]，是否同意？」
      → 用戶確認後執行 `pipeline_action(action="rewrite_section", ...)`
    4. 重寫後走 Phase 5 → 6 → 7 完整流程
    5. ⚠️ regression_count > 2 → **安全閥：強制停下詢問用戶**（防止無限循環）

  ── Stage E: Evolution Tracing（每輪結束後） ──
  追加到 .audit/evolution-log.jsonl：
  {"event": "review_round", "round": N,
   "timestamp": "...",
   "scorecard": {6 維度分數},
   "scorecard_delta": {與 Round N-1 的差異},
   "review_issues": {"major": M, "minor": m, "accepted": A, "declined": D},
   "draft_snapshots": ["snapshot_path_1", ...],
   "patches_applied": [{"section": "...", "issue_id": "R1-M1", "words_changed": N}],
   "instruction_version": git_short_hash()}
```

#### Review 品質維度（quality-scorecard）

| 維度            | 評分標準 (0-10)                         | 權重 |
| --------------- | --------------------------------------- | ---- |
| 引用品質        | 引用充分、最新、高影響力、格式正確      | 10%  |
| 方法學再現性    | 研究設計、統計、可再現                  | 18%  |
| 文字品質        | 清晰度、邏輯流、無 AI 痕跡、語法        | 16%  |
| 概念一致性      | NOVELTY 體現、SELLING POINTS、全稿一致  | 16%  |
| 格式合規        | 字數、圖表、引用數、期刊要求            | 7%   |
| 圖表品質        | 圖表必要性、清晰度、caption、數據呈現   | 8%   |
| EQUATOR 合規    | checklist compliance + ESSENTIAL 項完整 | 13%  |
| 再現性/資料可用 | 資料分享聲明、程式碼公開、protocol 註冊 | 12%  |

總分 = Σ(維度分數 × 權重)

#### Review vs Hook 的分工

| 面向     | Hook A-C（Phase 5-6）                    | Autonomous Review（Phase 7）            |
| -------- | ---------------------------------------- | --------------------------------------- |
| 目的     | 技術合規                                 | 學術品質 + 報告指引合規                 |
| 觸發時機 | 寫作過程中 / 全稿完成後                  | Phase 6.5 強制進入（MANDATORY）         |
| 關注點   | 格式、引用、字數、一致性                 | 內容品質、邏輯、學術說服力 + EQUATOR    |
| 修正方式 | draft_action(action="patch")（局部修正） | 可能 rewrite 段落或重組論證             |
| 角色     | 自動化 linter                            | 模擬 Reviewer + EQUATOR compliance      |
| 停止條件 | 0 CRITICAL                               | quality_threshold 達標 + ESSENTIAL 完整 |
| 產出     | audit log                                | review-report + equator-compliance      |
| 粒度     | pass/fail                                | MAJOR/MINOR/OPTIONAL + checklist 逐條   |
