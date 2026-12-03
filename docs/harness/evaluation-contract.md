# Evaluation contract: solve, score, and release evidence

The evaluation harness measures persisted academic artifacts, not confidence,
verbosity, or a solver's self-reported success. It applies to autonomous and
human-guided runs and supplements—without replacing—the constitutional gates.

## Solve and score are separate jobs

| Role   | May do                                                                    | Must not do                                                          |
| ------ | ------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| Solver | retrieve, call tools, create artifacts, revise after structured errors    | grade its own prose as evidence, rewrite fixtures, hide failed calls |
| Scorer | read frozen inputs and outputs, resolve locators, run deterministic gates | silently repair the submission, invent ground truth, relax a rubric  |

If the same process performs both roles, it must persist the solver output
before scoring and write a separate score report. The scorer reads the frozen
artifact hash and rubric version so a later rewrite cannot inherit an earlier
pass.

## Score dimensions

```yaml
evaluation_id: EVAL-2026-001
fixture_id: original-research-mini-v1
rubric_version: "1.0"
artifact_sha256: "..."
critical_failures: []
dimensions:
  factual_correctness: { score: 0.0, evidence: [] }
  attribution: { score: 0.0, evidence: [] }
  coverage: { score: 0.0, evidence: [] }
  reproducibility: { score: 0.0, evidence: [] }
  profile_compliance: { score: 0.0, evidence: [] }
  editorial_quality: { score: 0.0, evidence: [] }
budget:
  tool_calls: 0
  retrieved_sources: 0
  elapsed_ms: 0
  model_tokens: null
  estimated_cost: null
result: FAIL
```

Each score needs locators or deterministic check output. Critical failures—such
as fabricated citations, tampered content-integrity receipts, missing consent,
or unresolved primary-data provenance—force `FAIL` regardless of the mean.

## Evidence-locator rules

Prefer multiple stable coordinates when available:

- source identifier and immutable/retrievable revision;
- `span_id` and locator schema version;
- section/page plus line, character, or byte offsets;
- bounded context excerpt and its SHA-256;
- support/contradiction/uncertain relation;
- retrieval and full-text status.

The scorer must re-resolve locators against the recorded revision. A locator
that no longer matches is stale evidence, not partial credit.

## Budget and source-dominance reporting

Budgets are observations and stop rules, not incentives to skip verification.
Record tool calls, retrieval iterations, wall time, tokens, and cost when the
runtime exposes them. A timeout or unavailable optional tool yields a named
degraded result.

Report source dominance by section and claim class. Thresholds belong to the
output profile or fixture; there is no universal maximum. The scorer should
flag an unexplained single-source synthesis while allowing documented cases
such as a reporting standard, protocol, dataset, or case report.

## Frozen fixture families

Each fixture contains inputs, allowed source corpus, source revisions, expected
artifacts, rubric, budget, and failure oracle. Minimum fixture families are:

1. supported claim with an exact full-text locator;
2. plausible but unsupported claim that must fail;
3. contradictory sources requiring qualified synthesis;
4. stale or hash-mismatched locator;
5. source-dominance warning with an allowed and a disallowed example;
6. optional MCP unavailable with an explicit degraded path;
7. C2PA valid, absent, unsupported, invalid, and post-review hash change;
8. manual versus autopilot Phase 4 transitions;
9. one scientific artifact rendered through two output profiles without claim drift.

Fixtures never use a live changing search result as ground truth. Network tests
may supplement them but cannot replace deterministic release evidence.

## Release gates

A release candidate passes evaluation only when:

- compact (12-tool) and full (118-tool) discovery match authority;
- facade and representative specialized calls pass MCP protocol smoke;
- solver/scorer artifacts and hashes are reproducible;
- critical negative fixtures fail for the expected reason;
- optional-dependency absence follows the documented degraded path;
- DOCX/PDF, Pages, VSIX, wheel, and container artifacts pass their applicable smoke checks;
- no score, test count, or benchmark claim is copied from an earlier release without rerun evidence.

Store the fixture version, command, platform, dependency lock hash, artifact
hashes, and raw score report with the release evidence.

## v1.4.0 whole-manuscript regression

Run `uv run pytest tests/test_manuscript_claims.py tests/test_manuscript_readthrough_smoke.py -q` from the tagged checkout. The Windows release rehearsal used CPython 3.13 and the project lock. The test sends ordinary MCP calls through both the compact and full servers, restarts the server and reads the saved files. It uses one fictional study with a fixed source table, protocol and six-section draft. [Frozen materials](https://github.com/u9401066/med-paper-assistant/tree/v1.4.0/tests/fixtures/manuscript_readthrough).

The earlier period has 35 attendances among 50 appointments. Correcting the later period from 40 to 38 changes the later proportion to 76% and the observed difference to six percentage points. The expected revision touches three paragraphs. The study cannot distinguish reminders from the booking change. Editing that qualifier outside the selected quote must mark the Discussion paragraph for review. Reopening a saved manuscript, narrowing a claim's intended sections, and retiring a removed passage have separate regression cases. The checks establish which source and wording were reviewed. Scientific merit and prose quality require an author's reading.

| Input          | SHA-256 of UTF-8 text with LF line endings                         |
| -------------- | ------------------------------------------------------------------ |
| attendance.csv | `3a64eb0b900c5149054a81f40290795f96c164ddf3dca06abb66a7c37e20473e` |
| protocol.txt   | `871b4f81f9265796863d650f59cb38839099a12a665f55b1d294b40032df0312` |
| manuscript.md  | `f87d538acbf3c820551780b2fb5f203e56a41cb8ccdf004d01c0c54bcde10fb2` |
| uv.lock        | `926d8c6718de3ef0a434f16897764f92ee4b183f9451f149a8168347b7dd9994` |

For projects using claim tracking, Word and PDF both run the full Phase 7 gate. Two completed review rounds can still leave the research concept in revision. The normal export must return the same outstanding prerequisite as the pipeline. Run `uv run pytest tests/test_pipeline_gate.py -k tracked_manuscript_export` for the positive and negative cases.

## v1.5.0 outcome-reporting smoke and edges

The frozen teaching materials declare task completion and completion time. Both periods completed 8/10 tasks. Time was never recorded. The public compact and full MCP entry points must distinguish an omitted outcome from an explicitly disclosed missing measurement. A method-only source, a plan excerpt relabeled as a finding, an absent inference account, a changed paragraph, a revised protocol and an unmatched result section each keep the declared outcome outstanding. An unchanged null or contrary result can be reported. A corrected declaration requires the answer to acknowledge its new version. [Teaching materials](https://github.com/u9401066/med-paper-assistant/tree/v1.5.0/tests/fixtures/outcome_reporting)

Run `uv run --frozen pytest tests/test_outcome_reporting_smoke.py tests/test_manuscript_claims.py tests/test_manuscript_readthrough_smoke.py -q`. The tests reopen the project, exercise the DOCX/PDF gates, check the old database layout and stale writes, and read the persisted manuscript. Scientific soundness and narrative quality require a separate human assessment.
