# Write and revise a whole manuscript with one coding agent

Start with the material available to the author. Pick the intended reader, the question that reader needs answered, and the type of paper. A table, a set of eligible studies, or a partially written manuscript are all valid starting points. Use the same agent in three successive passes. Each pass reads the previous pass's saved work.

## 1. Decide what the materials support

Call `draft_action(action="manuscript")`. It reads the project, the selected paper type, any manuscript plan, the saved draft sections and previously recorded claims. For each material answer, record its strongest defensible wording, evidence, limits and any editorial decision to carry into later revisions. Respect protected concept fields and human notes.

For a synthetic table at `results/attendance.csv` containing the row `later,40,50,30`, a call can take the following shape. In a real paper include the comparison row and protocol passages needed to justify the entire answer.

```json
{
  "action": "record_claim",
  "content": "{\"claim_id\":\"attendance\",\"question\":\"How many later appointments were attended within 30 days?\",\"answer\":\"40 of 50 appointments (80%).\",\"relation\":\"supported\",\"limitation\":\"This count alone cannot identify the effect of reminders.\",\"sections\":[\"Results\",\"Discussion\",\"Abstract\"],\"sources\":[{\"path\":\"results/attendance.csv\",\"excerpt\":\"later,40,50,30\",\"role\":\"user_primary_material\"}],\"editorial_note\":\"Keep the author's descriptive wording.\"}"
}
```

Choose `supported`, `partial`, `contradicted`, or `unresolved` against the question or expectation stated on the card. An unresolved answer can have an empty source list. State what information is missing. Use `claim_evidence` for a source study, `method_authority` for a methodological source, or `user_primary_material` for a study's own inputs. A local UTF-8 excerpt can come from `data/`, `results/`, `assets/`, `uploads/` or `references/`. For PDFs, use the text extraction from the recorded source revision and retain its page/table locator. Check the original source before declaring the relation.

## Account for the outcomes the protocol promised

Before reading the results, reopen the dated protocol or approved analysis plan. Register each primary and secondary question independently with `draft_action(action="plan_outcome")`. Include the actual design, the section that will report the answer and an exact protocol passage. The tool verifies its bytes and locator. The author evaluates when the protocol was written. Label a question generated during analysis `exploratory`. A qualitative theme or a review's planned synthesis can use its own reporting heading.

Send this object serialized as the existing `content` string. In this teaching example the protocol lives in the project's `results/` directory.

```json
{
  "claim_id": "count",
  "kind": "primary",
  "question": "Did the proportion of completed tasks differ between periods?",
  "design": "Compare completed tasks among ten attempts in each period.",
  "section": "Findings",
  "protocol": {
    "path": "results/protocol.txt",
    "excerpt": "Primary outcome: completed tasks among ten attempts in each period.",
    "role": "user_primary_material"
  }
}
```

Use the returned version for `plan_version` on `record_claim`. For an observed answer, attach the actual result and a `reasoning` object with four fields. Here, `observation` is “8/10 in each period.” The `warrant` is that the definitions and denominators permit a descriptive comparison. The `alternative` is a shift in task difficulty. For `discriminating_evidence`, record the task-level measurements needed to assess it. Equal counts alone leave equivalence and causation unresolved. For a result that cannot be computed, set `relation="unresolved"`, state the missing material and its consequence, then link the disclosure in the named section. An unreported outcome and an openly unavailable one have different review outcomes.

Register the secondary question even when its measurements are missing. Use `manuscript` to read both declarations and their status. A current `link_claim` in the declared section is required for each. A protocol revision needs `expected_version` and `amendment_reason`. Reassess the answer with the new `plan_version`, then reread and link the revised prose. Review checks project-wide coverage. DOCX and PDF additionally check the file selected for export. Existing projects can start recording declarations at any point.

## 2. Compose the paper for a reader

Use the returned next task, then call `draft_action(action="brief", section=...)`. Give each paragraph one job. Write its question in the margin first, choose the evidence that answers it, and decide what the reader needs next. Write the actual prose with `write` or `patch`. Existing drafts can enter this workflow mid-revision.

- In an original study, state the objective in the Introduction, define the comparison in Methods, report the denominator and direction in Results, and discuss the alternative explanation that matters most. Draft the title and abstract from the finished body.
- In a review, group studies by the question they answer. Compare populations, endpoints and observation windows before claiming agreement or disagreement. Keep the limitations that explain the strength of the synthesis.
- In other output profiles, use the journal's or institution's actual section names. The section inventory accepts headings from the manuscript plan and each claim's targets.

After saving a passage, reread it against the evidence. Link a unique excerpt within one paragraph. The tool fingerprints the surrounding paragraph, so a qualifier changed outside the excerpt still triggers review. Use a named `slot` when the same claim appears twice in one section.

```json
{
  "action": "link_claim",
  "content": "{\"claim_id\":\"attendance\",\"version\":1,\"slot\":\"primary_result\"}",
  "filename": "manuscript.md",
  "section": "Results",
  "target_text": "40 of 50 appointments"
}
```

## 3. Reread, revise, and deliver

Use `draft_action(action="manuscript", filename="manuscript.md", section="Discussion")` to see the openings and endings of the actual paragraphs. Give each a one-line summary. Cut a repeated inference, supply a missing bridge, or split a paragraph carrying two arguments. Preserve the author's language where it already serves the reader.

Use `topic="attendance"` on the same action to inspect one claim and its source and draft locations. A source correction from 40 to 38 requires checking the new proportion (76%), then submitting the updated card with `expected_version` from the current report. Review each affected passage, make a local patch where needed, and link the reread paragraph to the new version. Repeated identical submissions reuse the current version. Keep unresolved questions explicit.

When the author narrows a claim's section list, inspect its earlier passages as well. To keep a revised paragraph, link it to the current version again. If you removed its claim from the draft, call `link_claim` with the same filename, section and slot, and include `"retire_reason":"Removed the redundant inference from the abstract."` in the content alongside the current claim ID and version. The store retains the previous binding and the reason. An unchanged paragraph must be reviewed in place.

Finish with the saved manuscript in reader order. Ask whether a reader unfamiliar with the work can state its question, principal finding, uncertainty and scope. Check title, abstract, tables, references and review responses against the body. Continue through the project's review and export gates. A matching span establishes where the words came from. The scientific interpretation and final author approval remain separate decisions.
