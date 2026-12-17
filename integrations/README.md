# Integrations 整合模組

[依賴、資料模型與驗收](../docs/design/dependencies-and-models.md)列出每個 repo 的責任、依賴型態及測試入口。版本以 [mcp-integration-lock.json](../mcp-integration-lock.json) 為準。不要從相鄰工作區推定發行版本。

## 本機與發行

- 開發用 Git submodule 包含 PubMed、CGU、Asset-Aware 與 Next AI Draw.io。從根目錄執行 `git submodule update --init --recursive`，以 [MCP 工作區設定](../.vscode/mcp.json) 核對入口。
- Zotero Keeper 來自鎖定的 GitHub 封存包。發行的五個受管 Python MCP 逐一在隔離環境驗證。需要時使用其對應的工具，避免重複註冊。Foam 是另列的唯讀 Node 工具。
- PubMed 搜尋後以 `save_reference_mcp` 取回已核對的資料。同步其技能使用 `python scripts/sync_companion_skills.py`，再比對 `--check`。
- Draw.io 使用鎖定的 Python MCP 與現有畫布路徑。未驗收的提供者不能自動替換。可編輯來源、實際渲染圖與審圖回條三者都要保留。詳見[圖形工作流程](../.claude/skills/auto-paper/references/phase-5-asset-generation.md)。
- RDE、Workbench、Draw With You 與 Academic Figures 都不在這份受管 Python MCP 清單中。

## 圖形任務範例

1. **CONSORT Flowchart** (RCT)

  ```text
   Create a CONSORT flowchart showing:
   - 500 patients assessed for eligibility
   - 120 excluded (80 not meeting criteria, 40 declined)
   - 380 randomized to intervention (190) and control (190)
   - 10 lost to follow-up in each group
   - 180 analyzed in each group
   ```

1. **PRISMA Flowchart** (Systematic Review)

  ```text
   Create a PRISMA flowchart:
   - 1500 records from database search
   - 200 duplicates removed
   - 1300 screened, 1100 excluded
   - 200 full-text assessed, 150 excluded
   - 50 included in qualitative synthesis
   - 30 included in meta-analysis
   ```

1. **Study Flow Diagram**

  ```text
   Create a study flow diagram from my concept.md showing the
   methodology: data collection → preprocessing → model training → validation
   ```
