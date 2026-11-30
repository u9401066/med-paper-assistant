# Edit a manuscript diagram with an agent in VS Code

Use the diagram canvas when an author needs to move boxes, change counts or reroute arrows before a figure goes into a manuscript. MedPaper saves the agent's initial draw.io model, opens it in VS Code and takes a snapshot of the version the author saves. Word receives the reviewed image. The canvas remains available for the next revision.

## Configure the workspace

Install MedPaper Assistant and [Draw.io Integration](https://marketplace.visualstudio.com/items?itemName=hediet.vscode-drawio) in the VS Code window containing the project. For Remote SSH, WSL and containers, enable the editor in the remote window. The editor uses its bundled offline draw.io implementation. No separate web service is required for this workflow.

The Agent Plugin offers the same compact MedPaper actions in other supported clients. Bind it to the same workspace using `workspace_state_action(action="bind", workspace_dir=...)` if necessary. The VSIX supplies the chat button and command palette entry. In one client, choose a single MedPaper provider to avoid duplicate tool registrations.

## Draw, edit and hand back the figure

1. In Copilot Chat, ask `@mdpaper /drawio` to draw the patient flow in the selected project using your verified counts. For the [editable example](../assets/enrollment-example.drawio.png), the synthetic counts are 40 screened, 8 excluded and 32 enrolled.
2. The agent calls `project_action` with `action="create_canvas"`, a project `slug`, a new `.drawio` filename, and native XML in `content`. Creation preserves an existing author's file. To inspect a prior version, use `read_canvas` with its actual filename.
3. Click **Open Diagram Canvas** in the response, or run **MedPaper: Open Diagram Canvas** in the palette. Choose the figure if several are present. Move a box, edit a label, reconnect an edge and save.
4. In the active editor run **Draw.io: Convert To...** and choose **.drawio.png**. The conversion changes the working filename. Reopen this editable PNG for future revisions. Saving it updates its pixels and its embedded diagram model together.
5. Tell the agent which file you saved. It calls `project_action(action="snapshot_canvas", slug=..., filename="study-flow.drawio.png")`. The result gives the exact filename and SHA-256 of the publication image in `results/figures/`.

## Review and export

Inspect the snapshot at reading size. Compare split counts with the research record, trace each arrow, and verify that labels fit. Call `analysis_action(action="review_asset", asset_type="figure", project=..., filename=..., observations=..., rationale=..., proposed_caption=...)` with that snapshot. Record the human conclusion if watermark screening requests one. Insert the reviewed filename with `analysis_action(action="insert_figure", project=..., filename=..., caption=..., draft_filename=..., after_section="Methods")`. The caption must match the receipt.

After Phase 7 manuscript review, export with `export_document(action="docx", project=..., draft_filename=...)`. Inspect the image and caption in Word. Editing the working canvas leaves every previously captured snapshot intact. If a figure changes after insertion, capture and review a new snapshot, then reconcile its figure number, caption and manuscript references.

## Other inputs and troubleshooting

| Situation                                     | Action                                                                                                                                                                                                                                      |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| The study team edits Mermaid text             | Install [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) and its supported browser on the MCP host. Call `project_action(action="render_flowchart", slug=..., filename="study-flow.mmd", content=...)` and review the returned PNG. |
| The PNG opens in a regular viewer             | Run **MedPaper: Open Diagram Canvas** and check that Draw.io Integration is enabled in the current window.                                                                                                                                  |
| A PNG has no embedded model                   | Use the editor's format conversion. Giving a plain screenshot a .drawio.png extension does not add the model.                                                                                                                               |
| A legacy SVG shows only a draw.io instruction | Export in the editor and capture the saved editable PNG. The Phase 5 and C7b checks reject the pinned fork's SVG placeholder.                                                                                                               |
| Export reports an outstanding review          | Complete the requested image or manuscript review. A successful render establishes that a file exists; the review records the decision to use it.                                                                                           |

[繁體中文操作指南](diagram-canvas.md)
