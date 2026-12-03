# 開發、測試與發布

MedPaper Assistant 的發布單位不只是 Python package。每次版本都要同時保證原始碼、跨 Agent bundles、VSIX、文件網站與可下載 artifacts 指向同一份契約。

## 從修改到發布

```mermaid
flowchart LR
    Change[Code / docs change] --> Local[Local quality gates]
    Local --> CI{CI matrix}
    CI -->|fail| Change
    CI -->|pass| Bundle[Regenerate bundles]
    Bundle --> Parity{Source–bundle parity}
    Parity -->|drift| Change
    Parity -->|match| Package[Build wheel + sdist + VSIX]
    Package --> Smoke[Install smoke tests]
    Smoke --> Release[Git tag + GitHub Release]
    Release --> Pages[Deploy GitHub Pages wiki]
```

`development` 模式才允許修改 `src/`、`tests/`、`.github/` 與其他受保護路徑。操作前先確認 `.copilot-mode.json`，Python 指令一律透過 `uv` 與專案虛擬環境執行。

本機維護基線為 Python 3.12 與 Node.js 24；Node 24 與 GitHub Actions runner 一致，也符合目前 VSIX build dependencies 的 engine 要求。一般 Marketplace 使用者不需要安裝 Node.js。

## 測試金字塔

```mermaid
flowchart TB
    Static[Static analysis<br/>Ruff · mypy · Bandit · vulture]
    Unit[Unit + boundary tests<br/>domain invariants]
    Integration[Integration tests<br/>persistence · adapters · registry]
    Smoke[Greedy MCP smoke<br/>all registered tools]
    Product[Product smoke<br/>wheel · sdist · VSIX · docs]
    Platform[Platform smoke<br/>Linux · macOS · Windows]

    Static --> Unit --> Integration --> Smoke --> Product --> Platform
```

| Gate                   | 驗證重點                              | 失敗代表什麼                |
| ---------------------- | ------------------------------------- | --------------------------- |
| Ruff / mypy / Bandit   | 風格、型別、安全基線                  | 原始碼品質或安全退化        |
| code-quality authority | 400/300/50 大小債務不可新增或成長     | 既有大型模組債務倒退        |
| vulture 80%+           | 高信心孤兒 function/class             | 新增未接線 API 或過期程式碼 |
| pytest                 | domain、application、adapter 行為     | 契約或邊界被破壞            |
| MCP greedy smoke       | registry 中每個 tool 可呼叫           | 對外 surface 不完整         |
| bundle parity          | `.claude`、`.agents`、`.codex` 等鏡像 | Agent 看到不同工作流程      |
| package install        | wheel、sdist、VSIX 可安裝             | 發布 artifact 不可用        |
| MkDocs strict build    | 導覽、連結、Markdown、Mermaid         | Wiki 內容或設定失效         |

常用本機檢查：

```bash
uv sync --frozen --all-groups
uv run ruff check .
uv run mypy src
uv run pytest -m "(smoke or edge) and not integration and not slow"
uv run pytest tests/ -q -m contract
uv run pytest tests/ -q -m mcp
uv run pytest tests/ -q -m smoke
uv run python scripts/check_tool_surface_authority.py
uv run python scripts/check_code_quality_authority.py
uv run vulture src --min-confidence 80
uv run python scripts/greedy_mcp_tool_smoke.py --surface compact
uv run python scripts/greedy_mcp_tool_smoke.py --surface full
uv run python scripts/build_docs_site.py --check
uv run mkdocs build --strict
```

實際 CI 指令以 `.github/workflows/` 為準；上列命令是最常用的對應入口。

重構拆檔時，只把超過門檻的 class/function 原封不動搬到新模組（同名、不變長），code-quality ratchet 仍會把它視為新債務。這時可以用 `--accept-moves`，把搬移後的定義與「已消失的同名例外」一對一配對：

- `uv run python scripts/check_code_quality_authority.py --accept-moves`：只預覽，不寫檔。
- `uv run python scripts/check_code_quality_authority.py --write --accept-moves`：確認後寫入 authority。

新拆出的檔案仍必須低於 400 行，不會配對 file 例外。

測試分層與反模式詳見 `tests/README.md`。測試必須呼叫 production code 或可執行 artifact 並驗證 observable outcome；只測測試內自建 dict、Python 標準函式庫 round-trip、只印 PASS/FAIL 或吞例外的案例不納入 suite。

## CI tiers

驗證分成五層：日常開發只跑受影響模組的 targeted tests，格式與契約在 pre-commit 檢查，產品路徑與失敗邊界在 pre-push 驗證；push／PR 的 CI 僅執行最關鍵把關。

| 層級       | 觸發                                       | 內容                                                                                                                                                              | 典型耗時   |
| ---------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| 開發迴圈   | 本機迭代                                   | 只跑變更模組對應的 targeted `pytest`／`vitest`；非跨層重構或發布不跑全量                                                                                          | 數秒       |
| commit     | `git commit`（pre-commit）                 | Prettier Markdown、ruff check/format、mypy、vulture、plugin／companion drift、code-quality ratchet、`check_consistency.py`、VSX bundle drift、npm lock            | ≈15 秒     |
| pre-push   | `git push`（pre-commit `pre-push`）        | Bandit、tool-surface authority、產品 smoke／edge pytest、MCP boot、greedy compact／full smoke、VSX lint／test／validate、Dashboard lint、docs structure check     | ≈3 分鐘    |
| CI（關鍵） | push／PR 到 `master`                       | `Detect Changed Areas` 僅跑關鍵 gate：`ruff check`、`bandit`、authority／plugin drift、`smoke\|edge` 測試、MCP boot、compact smoke、VSX compile／test、docs check | 依變更而定 |
| 平台／發布 | 每週一 cron、`workflow_dispatch`、`v*` tag | 三平台與安裝 smoke。tag 依 SHA 重用已成功的外部 archive 證據；完整 Python 回歸只在手動選取 `full_regression` 時執行                                               | 全量       |

安裝本機 hooks（只需一次）：

```bash
uv sync --frozen --all-groups
uv run pre-commit install                               # 依 default_install_hook_types 安裝 pre-commit + pre-push
uv run pre-commit run --all-files                       # commit tier
uv run pre-commit run --all-files --hook-stage pre-push # pre-push tier
```

`scripts/ci_changed_areas.py` 是 CI 的 area classifier，規則如下：

- **Fail-open**：排程／手動執行、缺少或全零 base SHA、GitHub API 錯誤、diff 達 compare API 300 檔上限、空 diff，或修改 `ci.yml`／classifier／`.pre-commit-config.yaml` 本身，一律選取全部區域。`changes` job 失敗時 output 為空，`!= 'false'` 仍為真，所以所有 job 照跑。
- **Required checks 不會卡住**：被 job-level `if:` 跳過的 job 回報 success；不可改用 workflow-level `paths:`，否則 required check 會永遠 pending。
- **Python**：只有 `memory-bank/`、`dashboard/`、`projects/`、`.vscode/` 的變更可跳過 Python lint／tests，因為其他文件與 manifest 都被 contract tests 讀取。
- **Markdown／Docs**：push／PR 僅在 `docs/`、`mkdocs.yml` 或 `scripts/build_docs_site.py` 變更時執行導覽與連結檢查；一般 `.md` 的 Prettier 格式化由本機 pre-commit 與每週排程把關。
- **Smoke OS**：僅在腳本、hooks（含 `.agents/hooks.json`）、lockfile、`infrastructure/`、`shared/` 等與作業系統相關的變更時跑三平台 smoke；一般 `src/`、`tests/` 變更由本機 pre-push、Ubuntu 關鍵 CI 與每週／發布全量矩陣覆蓋。

例如只更新 Memory Bank 的 commit，CI 只會跑 `Markdown Format`。本 repo 為 public，GitHub-hosted 標準 runner 不計費；分層的目的在於縮短回饋時間與降低 runner 排隊，而非節省帳單。新增 area 規則時，請同步更新 `tests/test_ci_changed_areas.py` 與 `tests/test_ci_workflows.py` 的 parity 契約。

VS Marketplace 發布同樣只走 CI：`release.yml` 以 OIDC trusted publishing 發布，`marketplace-recovery.yml` 以 `VSCE_PAT` 補發既有 GitHub Release 的 VSIX（見下方 [VS Marketplace fail-closed recovery](#vs-marketplace-fail-closed-recovery)）。

## Bundle 是發布產物

```mermaid
flowchart TD
    Authority[Canonical source<br/>skills · prompts · contracts] --> Build[Bundle generators]
    Build --> Claude[Claude Code bundle]
    Build --> Codex[Codex bundle]
    Build --> OpenClaw[OpenClaw bundle]
    Build --> Copilot[Copilot / VSIX bundle]
    Claude & Codex & OpenClaw & Copilot --> Verify[Parity + manifest validation]
    Verify -->|drift| Authority
    Verify -->|pass| Artifacts[Release artifacts]
```

Bundle 不應手動修補。權威來源先更新，再用 generator 重建鏡像；parity test 用來防止不同 Agent 得到不同 phase、tool 或 quality gate。

## GitHub Pages 發布

```mermaid
sequenceDiagram
    participant Dev as Contributor
    participant GH as GitHub
    participant Build as Pages build job
    participant Pages as GitHub Pages
    participant Reader as Wiki reader

    Dev->>GH: Push docs / mkdocs.yml / lockfile
    GH->>Build: Trigger pages.yml
    Build->>Build: uv sync --only-group docs
    Build->>Build: build_docs_site.py --check
    Build->>Build: mkdocs build --strict
    Build->>Pages: Upload + deploy site artifact
    Pages-->>Reader: Serve github.io/med-paper-assistant
```

Pull request 只執行建置驗證；`master` push 才進入 deploy job。`mkdocs.yml` 是導覽與外觀的唯一設定入口，`docs/` 是內容來源，`site/` 是暫時建置輸出且不應提交。

本機預覽：

```bash
uv sync --only-group docs
uv run mkdocs serve
```

開啟終端顯示的本機 URL，即可驗證搜尋、深色模式、Mermaid、SVG 與響應式排版。

## Release gate

```mermaid
stateDiagram-v2
    [*] --> VersionReady
    VersionReady --> DocsSynced
    DocsSynced --> TestsPassed
    TestsPassed --> BundlesMatched
    BundlesMatched --> ArtifactsBuilt
    ArtifactsBuilt --> InstallVerified
    InstallVerified --> Tagged
    Tagged --> ReleasePublished
    ReleasePublished --> PagesVerified
    PagesVerified --> [*]

    DocsSynced --> VersionReady: docs drift
    TestsPassed --> VersionReady: test failure
    BundlesMatched --> VersionReady: parity failure
    InstallVerified --> VersionReady: smoke failure
```

提交前依序同步 Memory Bank、README、CHANGELOG 與 ROADMAP。發布後仍要檢查 GitHub Release artifacts、Pages deployment 與公開 URL；workflow 綠燈不等於讀者端一定可用。

!!! success "Release evidence，不是永恆數字"

    每次 release 都要重新附上 test/smoke counts、compact 12 與 full 118 結果、命令、runner/runtime 版本、fixture 版本、artifact hashes 與完整 failure/skip 列表。歷史 release 的數量不能代替本次執行證據；任何 gate 降級都要有 decision record。

### VS Marketplace fail-closed recovery

`.github/workflows/marketplace-recovery.yml` 只用於補發「已存在且已驗證」的
GitHub Release VSIX，不會從可變動的 branch 重建套件。手動執行時必須提供不含
`v` 的穩定版號、GitHub Release 顯示的 64 字元 VSIX SHA-256，並明確勾選發布確認。

Recovery 依序檢查 annotated tag 與 root／VSIX version、GitHub Release 狀態與
asset digest、內嵌 `package.json`／`extension.vsixmanifest` identity、archive path
安全性，以及真正的隔離 VS Code 安裝 smoke。只有上述無 credential 階段全部通過，
`vs-marketplace` environment 的發布 job 才能讀取 `VSCE_PAT`；PAT 只傳入
`verify-pat` 與 `publish` step，不可出現在參數、輸出或一般 job environment。

`--skip-duplicate` 不代表忽略結果。發布後 workflow 會輪詢公開 Gallery，並要求
`u9401066.medpaper-assistant@<version>` 的
`Microsoft.VisualStudio.Services.VsixSha256` 與輸入 digest 完全相同；版本不存在、
hash 不同或只完成上傳但仍無法公開驗證時，job 都維持失敗。

!!! warning "PAT 只是限時 recovery bridge"

    Publisher owner 必須用同一個 Microsoft account 建立短效、`All accessible organizations`、僅 `Marketplace: Manage` 的 PAT，優先存成受 required reviewer 保護的 `vs-marketplace` environment secret。請用 `gh secret set VSCE_PAT --env vs-marketplace` 的互動式 stdin，不要把 token 放在 shell argument 或文件；完成補發後立即撤銷。Azure DevOps global PAT 將於 2026-12-01 退役，長期發布應改用 Microsoft Entra workload federation 與 `vsce publish --azure-credential`。Marketplace 原生 GitHub OIDC 只有在官方 backend 與 trusted-publisher policy 正式可用後才能啟用，不得在交換失敗時暗中 fallback 到 PAT。

## GitHub repository governance state

2026-08-17 已在確認 repository owner 與 default branch 後，透過 GitHub API 套用 description、topics 與 labels；既有 labels 保留，避免破壞現有 issue／PR。其餘高影響設定仍列為待決策，不由文件更新暗中變更。

| 項目                   | 建議狀態 | 可追蹤動作                                                                                                                                                                                                 |
| ---------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Repository description | 已套用   | `Write scientific manuscripts with one coding agent. Trace planned outcomes, evidence, competing explanations and revisions from protocol to reviewed DOCX/PDF with MCP.`                                  |
| Topics                 | 已套用   | 新增 `ai-agents`、`human-in-the-loop`、`research-automation`、`reproducible-research`、`research-software`；保留既有 topics，避免無審查的破壞性刪除                                                        |
| Labels                 | 已套用   | 新增 15 個 `type:*`、`area:*`、`status:*` 與 release/quality labels，包含 workflow 使用的 `evolution-health`、`skip-changelog`；既有 labels 保留                                                           |
| Default branch         | 已確認   | 維持 `master`；若未來遷移到 `main`，必須同一變更更新 CI、Pages、release、badges、`edit_uri` 與 branch protection，不能只改遠端名稱                                                                         |
| Ruleset                | 建議     | 要求 CI/Pages contract checks、review conversation resolution、禁止 force-push/deletion；視維護人數決定 required approvals                                                                                 |
| Security updates       | 建議     | 啟用 private vulnerability reporting、dependency graph 與 Dependabot security updates；提交 `.github/dependabot.yml` 前先定更新頻率與 submodule/Node/Python ownership                                      |
| Wiki duplication       | 建議     | 公開文件以 MkDocs Pages 為 canonical；停用內建 GitHub Wiki，或只產生清楚標示的 mirror，避免兩份手寫文件漂移                                                                                                |
| Releases               | 建議     | PyPI 維持 OIDC trusted publishing；VS Marketplace 發布後驗證公開版本與 VSIX hash。若 Marketplace 外部 policy 失敗，GitHub Release 必須顯示 job status、標成 degraded path，並指向附檔 VSIX，不得假裝已上架 |
| Community health       | 本變更   | 維護 `CITATION.cff`、`CODE_OF_CONDUCT.md`、`SECURITY.md`；後續加入 issue-form schema 與 support policy                                                                                                     |

遠端治理變更必須保留 before/after API output、rollback 方法與執行者；未取得明確授權時，文件 PR 不得偷偷改 description、topics、labels、ruleset 或 Pages 設定。本次同步依使用者明確要求執行，rollback 可用 `gh repo edit` 還原 description/topics，labels 則逐項更新或刪除。

本機需要全量 Python 回歸時執行 `uv run pre-commit run pytest --hook-stage manual --all-files`。GitHub 的 CI 手動入口可勾選 `full_regression`。一般 commit 先在本機合併驗證，完成數個邏輯提交後一次推送 `master`，再由發布腳本推標籤。
