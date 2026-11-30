# 與 Agent 共編論文流程圖

MedPaper 1.3 在 VS Code 裡交接同一張研究流程圖。Agent 先畫出節點和連線，作者在 draw.io 編輯器調整。MedPaper 從作者儲存的版本擷取 PNG，把圖說、審查回條和稿件中的 Figure 對應到同一份圖檔。

## 選擇入口

| 使用情境                               | 準備                                                                                                                                  | 產物                                      |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| 作者要拖動節點、改數字、調整箭頭       | 安裝 MedPaper VSIX 與 [Draw.io Integration](https://marketplace.visualstudio.com/items?itemName=hediet.vscode-drawio)，開啟研究工作區 | 可編輯的 `.drawio.png` 與送審的版本化 PNG |
| Agent 在 CLI 或其他支援 MCP 的宿主工作 | 安裝 MedPaper Agent Plugin，綁定同一個研究工作區；作者以 VS Code 開啟該資料夾                                                         | 同一組檔案與審查工具                      |
| 作者偏好用文字改流程                   | 在 MCP 主機安裝 [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) 及其瀏覽器，確保 `mmdc` 在 PATH                              | 一對版本化的 `.mmd` 與 PNG                |

使用 Remote SSH、WSL 或 Dev Container 時，請在該視窗啟用畫布擴充套件。draw.io 的本地編輯器路徑可離線使用。Mermaid 透過 MCP 主機的瀏覽器渲染。這兩條路徑都能直接寫入專案的 `results/figures/`。

## 第一次從聊天交給作者

1. 在 VS Code 開啟含有 MedPaper 專案的資料夾。用 `project_action(action="current")` 確認專案名稱，或在建立畫布時指定 `slug`。
2. 在 Copilot Chat 輸入 `@mdpaper /drawio`。可接著說「在我的專案建立收案流程圖。篩選 40 人，排除 8 人，納入 32 人。讓我編輯後再插入 Methods。」此處為合成資料，實際研究請使用自己的可核對人數。
3. Agent 以 `project_action(action="create_canvas", slug=..., filename="study-flow.drawio", content=...)` 儲存原生 draw.io XML。名稱已存在時先讀現有圖或使用新的圖名。
4. 點聊天中的 **Open Diagram Canvas**，也可從命令面板執行 **MedPaper: Open Diagram Canvas**。只有一張圖時直接開啟，多張圖時按專案與檔名選擇。拖動節點、雙擊改標籤、調整箭頭，然後儲存。
5. 在圖上執行 draw.io 編輯器的 **Draw.io: Convert To...**，選 **.drawio.png**。此動作會轉換工作檔；往後請開啟這份可編輯 PNG 繼續修改。重新開啟時節點和連線仍可編輯。

![示例收案流程圖，40 人經篩選，8 人排除，32 人納入](../assets/enrollment-example.drawio.png)

上圖本身就是可編輯的 PNG。下載 [範例畫布](../assets/enrollment-example.drawio.png)，放入專案的 `results/figures/`，即可從命令面板打開。

## 從修訂圖到 Word

| 步驟                 | 呼叫與檢查                                                                                                                                                                                                                                                      |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 取得人實際儲存的版本 | `project_action(action="snapshot_canvas", slug=..., filename="study-flow.drawio.png")`。回傳送審檔名和 SHA-256；對同一組位元重試會得到同一檔名。                                                                                                                |
| 審閱畫面             | 開啟回傳的 PNG，核對每個分支的人數、箭頭方向、文字與裁切。以 `analysis_action(action="review_asset", project=..., asset_type="figure", filename=..., observations=..., rationale=..., proposed_caption=...)` 記錄。若要求人工檢查浮水印，記錄實際覆核人的結論。 |
| 插入段落             | 以同一個 PNG 檔名和已審圖說呼叫 `analysis_action(action="insert_figure", project=..., filename=..., caption=..., draft_filename=..., after_section="Methods")`。確認草稿中的圖片連結和 `results/manifest.json`。                                                |
| 匯出                 | 完成稿件 Phase 7 審閱後，以 `export_document(action="docx", project=..., draft_filename=...)` 匯出。開啟 Word 檢查圖號、圖說、大小與頁面位置。                                                                                                                  |

若作者在審圖後又修改畫布，重新儲存、擷取快照並審閱。原稿的連結仍指向已審舊圖。已插入的 Figure 需要連同原有圖號、圖說及內文引用一併檢查，避免誤加第二張 Figure。Agent 可用 `read_canvas` 讀取原生 XML 或可編輯 PNG 的內嵌模型，也可用 `list_diagrams` 查找可編輯檔。

## 常見狀況

- **看見文字編輯器或普通圖片預覽**。使用 MedPaper 的開畫布命令；安裝畫布套件後，再執行一次。從遠端視窗確認擴充套件已啟用。
- **快照回報缺少 draw.io XML**。從可編輯圖使用 **Convert To...**。重新命名一般 PNG 不會加入模型。
- **舊圖的審查回條與新圖不符**。將傳給 `review_asset`、`insert_figure` 的檔名跟新快照回傳值比對。原圖和不同版本都有各自的內容雜湊。
- **SVG 裡只有一行提示文字**。釘選的 Python draw.io MCP 2.0.0 匯出的是提示 SVG。改從畫布儲存可編輯 PNG；C7b 與 Phase 5 會拒絕這種提示圖。
- **其他宿主能呼叫 MCP，卻沒有開畫布按鈕**。按鈕由 VS Code 擴充套件提供。編輯相同專案的檔案即可交接；品質檢查由 MedPaper 伺服器執行。

[English author guide](diagram-canvas-en.md) · [審計與品質規則](quality-and-audit.md) · [MCP 整合](mcp-ecosystem.md)
