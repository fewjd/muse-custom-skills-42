# Generate PPTX — Image Acquisition and Executor Detail (Steps 5–6)

Detail for [`generate-pptx.md`](vendor/ppt-master/workflows/generate-pptx.md):
the per-row image-acquisition table and web-selection rules, the split-mode
handoff text, Executor loads/context-validity/confirmation/preview/cadence,
structure authoring, and early/final gate fine print. Open with `muse.read` before Step 5 when
it triggers, and before Step 6.

## Step 5 row table

Read `${SKILL_DIR}/references/image-base.md` always, plus only the references
the rows need; a mixed deck writes both `image_prompts.json` and
`image_sources.json`. The positional `image_gen.py "prompt"` form is for
out-of-pipeline fixups and the §4.4 reconstruction derivation only.

| Row | Additional reference | Run |
|---|---|---|
| Prepared derivative | `image-generator.md` §4.4 only for registered layers | after its canonical source is terminal: `python3 ${SKILL_DIR}/scripts/image_treat.py ...` for blur, desaturation/grayscale, duotone, brightness, contrast, or `--fit WxH` downscaling to the planned size, or the §4.4 preparation path |
| `ai` | `image-generator.md` | write `images/image_prompts.json`, render `image_prompts.md` with `image_gen.py --render-md images/image_prompts.json`, then follow §7 Path Selection — `image_gen.py --manifest` is Path A only, `host-native` is Path B and skips `--manifest`, `manual` writes prompts and stops; the recorded `design_spec.md §I` path wins over `IMAGE_BACKEND` |
| `web` | `image-searcher.md` | `python3 ${SKILL_DIR}/scripts/image_search.py ...`; with ≥2 rows write `images/image_queries.json` and run `--batch` once |
| `slice` | `image-generator.md` §4.3 | after the parent sheet is `Generated`: `python3 ${SKILL_DIR}/scripts/slice_images.py <project_path>/images/<sheet>.png --grid RxC --names ... --trim --alpha --bg KEY_HEX_FROM_PROMPT --strict-alpha` |
| `user` / `placeholder` | — | skip |

All references above live under `${SKILL_DIR}/references/`.

**Web selection**: when any vision-capable context exists, add
`--save-candidates` with explicit `query_variants` and run
`${SKILL_DIR}/workflows/stages/web-image-review.md`. Only a stage-selected
candidate is promoted with `--promote`; a row advances to
`next_candidate_page` before its query changes, and only an exhausted pool
returns it to `Pending` with new variants. Without vision, omit
`--save-candidates`: best-only mode downloads a strict metadata-verified
candidate (`selection_method: metadata-ranked`) or stops at `Needs-Manual`.
Only after normal search is exhausted may a vision-capable owner fetch one
`${SKILL_DIR}/workflows/stages/topic-research.md` `source_url` as a reviewed
source package. §VIII `Reference` stays the locked intent; the provider query
is authored separately.

**Workflow**: run the procedure in `${SKILL_DIR}/references/image-base.md` §2 —
separate derivative rows, group canonical rows by `Acquire Via`, finish each
path, slice each generated sheet with its grid, `--names`, and the exact key
HEX from its prompt, materialize derivatives only from terminal sources under
their declared treatment. Then verify every row is terminal (no `Pending`,
`Failed`, or `Needs-Selection`; an unresolved Default AI row waits at the
exhausted-automation gate in the main document) and run
`python3 ${SKILL_DIR}/scripts/analyze_images.py <project_path>/images` so the
CSV reflects every placeable image. Every Pending/Failed row reaches a
terminal state before Executor starts.

**Split handoff**: only `generation_mode: split` prints this and stops the
conversation (English template; translate to the user's chat language if
different, including the resume request):

```markdown

**Split handoff**: only `generation_mode: split` prints this and stops the
conversation (English template; translate to the user's chat language if
different, including the resume request):

```markdown
## ✅ Planning Session Complete
- [x] Spec: `design_spec.md`, `spec_lock.md`
- [x] Resources: `sources/`, `images/`, `templates/`
- [ ] **Next**: open a fresh chat window and send a resume request naming the project (e.g. `继续生成 projects/<project_name>`) to enter the execution session via the [`resume-execute`](vendor/ppt-master/workflows/stages/resume-execute.md) stage.
```

**Exhausted-automation gate (Step 5)**: `auto` tries Path A then Path B and
never silently enters Offline Manual. When both are exhausted, or a confirmed
`api` / `host-native` path stays unavailable after retry, ask whether to repair
and retry the same path, generate the listed files manually, or cancel the
affected AI images and repair the plan; only confirmed `manual` creates
`Needs-Manual` rows. Web failures follow
`${SKILL_DIR}/references/image-base.md` §3 without halting: try materially
different query/provider/license strategies, then mark `Needs-Manual`, report,
and continue.

## Step 6 loads, confirmation, preview, and cadence

```
Read ${SKILL_DIR}/references/executor-base.md              # REQUIRED core: execution rules, device menu, everyday effects, module triggers
Read ${SKILL_DIR}/references/shared-standards-core.md      # REQUIRED core: SVG contract + shared aesthetic/leading baseline
Read ${SKILL_DIR}/references/semantic-svg.md               # REQUIRED core: semantic metadata boundary
Read ${SKILL_DIR}/references/preset-shape-vocabulary.md    # REQUIRED core: complete 187-name preset vocabulary
Read ${SKILL_DIR}/references/modes/<resolved-id>.md        # one preset id, or each `mode_references` id
Read ${SKILL_DIR}/references/visual-styles/<resolved-id>.md # one preset id, or each `visual_style_references` id
# Triggered modules — evaluate executor-base.md's routing table over the §IX roster before P01
# and read every triggered module in this same batch.
```

Read the core as one batch with the exact detail files named by the retained
`spec_lock.md`, then every module the roster sweep triggers. Never reopen the
planning indexes, infer adjacent bases, glob a catalog, or blend unselected
identities (an unreferenced custom follows its behavior alone). Conditional
modules load on `${SKILL_DIR}/references/executor-base.md`'s routing table,
never by analogy; `video-design.md` is read before the first SVG when §I
records recorded/self-running/video delivery or §X a literal script. Read each
reference once per valid context.

**Design Parameter Confirmation (Mandatory)**: before the first SVG, output one
confirmation listing the compact communication objective, canvas dimensions,
body font size, color scheme (primary/secondary/accent HEX), font plan, the
per-role calibration table, and the live-preview URL from the launcher. The
calibration table comes from
`python3 ${SKILL_DIR}/scripts/text_measure.py calibrate <project_path> --outline`:
every lock role with family, size, CJK and Latin ≈ chars per 100 px, and the
longest planned §IX line per role in px — the checker's own estimator with
wrapping headroom, written to `validation/text_calibration.json`. If the
preview failed to launch, say so here rather than proceeding silently.

**Live Preview Auto-Startup (Mandatory)**: before the first SVG, start
`python3 ${SKILL_DIR}/scripts/svg_editor/server.py <project_path> --live --daemon`
and keep it running through Step 7. Default first free port from `6060`
(`--port N` binds strictly); read the URL from output or
`<project_path>/live_preview/lock.json` and report it — or the launch failure,
or that the user or run instructions forbade starting it — before the first
SVG. It is a side process: never wait for it or for user confirmation, and
keep it running until the user clicks **Exit preview** or asks in chat. Do not
read or apply submitted annotations during generation; that window opens after
Step 7 (`${SKILL_DIR}/workflows/stages/live-preview.md`, which also describes
staged direct edits).

**Cadence (Mandatory)**: P01–P05 → early gate (a planned roster of six or fewer
pages skips it) → remaining pages → final gate, in one context. Every checker
invocation follows one of two events: a gate point whose covered pages all
exist, or the end of one consolidated repair pass. A run with neither
predecessor is a pacing violation; validating an authoring pattern early is
not a reason, because the same issues surface at the gate and are fixed in the
same pass. Reload under the context-validity rules after context invalidation.

**Visual Construction Phase**: generate pages sequentially into
`<project_path>/svg_output/`. Each SVG carries the slide's complete visible
design (a JSON-first Chart/Table is the sole exception: inline JSON
authoritative, visible subtree an approximate preview). Native shapes follow
`${SKILL_DIR}/references/native-shape-authoring.md`, loaded at the first
contour beyond basic primitives while the preset vocabulary is read before
page one: independent atoms first, Merge Shapes only when contour semantics
require it, freeform last.

**Motion endpoints**: when custom motion is active — an explicit user motion
instruction, an enabled Custom Animations outcome in §I, or an existing
`animations.json` — author the visible endpoint states now under
`executor-base.md` §1; a §IX suggestion alone activates nothing.

**Logic Construction Phase (conditional)**: when the effective Speaker Notes
outcome in §I is enabled, load `${SKILL_DIR}/references/executor-notes.md`:
validate a frozen `notes/total.md` against every information-bearing final SVG
group (repair the page or the plan, never the script), or otherwise ground
each page's narration in its final SVG and write `notes/total.md`. When
disabled, load nothing and create no notes.

**Exact page roster**: `design_spec.md §IX` is the ordered queue — one final
slide per entry, same id and order; never add, drop, merge, split, or reorder
while drawing. A continuous run may first repair the affected §IX blocks and
`page_rhythm` rows and rerun `validate` while the count stays inside the
Stage-1 confirmed range; leaving that range reconfirms Stage 1. §IX is
preferred wording and semantic authority, adapted only under
`executor-base.md` §2.1's content-vs-expression contract, with sources read
only for verification.

## Step 6 context validity

Reuse the retained Design Spec and lock for every page while the context is
unchanged and uncompacted; do not reread or poll them. On local uncertainty
consult the retained lock, then only the owning Design Spec fragment — sources
supply facts only, and the Design Spec wins a conflict.

| Situation | Read |
|---|---|
| Fresh, resumed, restarted, compacted, or externally changed context | `design_spec.md`, then `spec_lock.md`, once, plus triggered references and the latest completed SVG when mid-deck (`${SKILL_DIR}/workflows/governance/failure-recovery.md`) |
| Bounded same-context repair that preserves roster/order/identity/communication | Only the affected fragment readback plus `project_manager.py validate` |
| **Five-page lock re-read** — after P05, P10, P15, … when another page follows | `spec_lock.md` in full once before the next page: a pure re-anchor of palette, typography, icon style, and `page_rhythm` under long context, with no checker run, no output, no pause, and no repair loop; an external change found here follows the recovery branch |
| §X records a literal script | The frozen `notes/total.md` once before P01; design each visible state around its segment |
| Missing `spec_lock.md` or `design_spec.md` | Stop and report the missing gate artifact; recover through `failure-recovery.md` §3; a missing field in an existing lock → its §2 |

**Image inventory**: trust the latest `analysis/image_analysis.csv` (rerun
`analyze_images.py` if `images/` changed; an empty folder means no inventory).
`page-context` is a diagnostic only
(`${SKILL_DIR}/references/artifact-ownership.md` §1).

## Step 6 structure authoring

| Structure | Page authoring |
|---|---|
| `mirror` / `layout` | Start from the complete `page_layouts` SVG and preserve inherited visuals, root identity, atoms, and slots. Strict keeps the contract; `layout` may reflow carrier text inside unchanged slot bounds; adaptive uses a Strategist-declared Layout. A required atom or slot change returns upstream; Executor never edits `spec_lock.md`. |
| `style`, free design, brand-only | Flat per `${SKILL_DIR}/references/executor-base.md` and `${SKILL_DIR}/references/semantic-svg.md`. |

## Early gate fine print

`--json` writes the report file (`validation/svg_quality_early_report.json`);
stdout stays the human-readable summary and is never parsed as JSON. The stage
checks every authored page so far under the partial-roster rules. Repair under
the consolidated-pass discipline in `${SKILL_DIR}/references/executor-base.md`
§3; a still-failing verification is the next batch. If terminal output is
truncated, extract only `categories.blocking.issues` (and
`categories.introduced.issues` when needed) from
`validation/svg_quality_early_report.json`. The gate validates the method, not
just the pages — emit one line before editing (in the conversation, not to a
file):

```
gate-signal: method=<rule resolved, or none> | page-local=<count> | not-exercised=<list>
```

| Signal | Reading |
|---|---|
| Two or more issues share a category and direction — on one page or across pages — or one issue sits in a writing form the deck repeats on every page (a paragraph construction, a header line, a card frame), which a long deck copies before the final gate | Method-level bias — resolve to the authoritative rule before P06 (for text extents: correct the per-role calibration table — rerun `python3 ${SKILL_DIR}/scripts/text_measure.py calibrate <project_path> --outline` or add the missing `--role` — then every later page estimates by that arithmetic and measures nothing); a correction fitted to the observed offset patches only this sample |
| One isolated issue tied to a single page's structure | Page-local — fix and continue |
| A recurring element (furniture, caption format, section numbering, accent discipline) drifts between its occurrences or is still unsettled | It will be copied to every later page — settle its semantics now |

`not-exercised` names what P01–P05 could not test (five pages usually exercise
multi-line text, columns, and captions; charts, tables, or other data objects
may still be pending); carry each resolved rule forward as arithmetic. Every
later page runs without checker calls; a listed item first exercised later is
held to the carried-forward rule and caught by the final gate.

## Final gate fine print

- Before the gate, every §IX `Native-ready` `<object-key>=yes` has its
  draw-time marker group and JSON child; `=no` and incidental microvisuals stay
  ordinary SVG (a legacy bare `yes|no` is readable only when the page has
  exactly one eligible object). JSON-first Chart/Table validates inline
  schema/bounds; SVG-first markers need a current `data-pptx-fallback-sha256`,
  stamped after synchronization — missing or stale baselines block
  canonical/native export, not fallback export.
- `--json` writes `validation/svg_quality_report.json`, the report the exporter
  fingerprints against `svg_output/`; stdout stays the human-readable summary
  and is never parsed as JSON. Without `--json` the export is refused.
- One run against `svg_output/` reports every page; repair under the
  consolidated-pass discipline in `executor-base.md` §3. If output is
  truncated, extract only `categories.blocking.issues` (and
  `categories.introduced.issues` when needed) from that run's
  `validation/svg_quality_report.json`, where `inherited` and `source-import`
  are provenance and `introduced` holds changed/new warnings.
- Structured-template warnings (empty/framing-only Layout, bare Master,
  duplicate layout keys) guide optional cleanup only; a condition that must be
  corrected before release is an `error`.
- **Hard rule — token-safe report handling**: on success use the exit status
  and terminal summary; never `cat` the complete JSON into context. Read it
  only for failure investigation, an explicit audit, or a field absent from
  stdout.

## Conditional gates after Step 6

**Chart pages?** Run `${SKILL_DIR}/workflows/stages/verify-charts.md` before
Step 7 to calibrate coordinates; skip without chart pages.

**Visual self-check (opt-in)?** Run
`${SKILL_DIR}/workflows/stages/visual-review.md` before Step 7 only when the
user explicitly asked for a per-page visual re-pass ("跑一下视觉自检 /
视觉回看", "visual review", "check pages visually"); never by default, on
inferred model capability, or on deck size.

**Motion execution (conditional)?** An existing `animations.json` always runs
`${SKILL_DIR}/workflows/stages/customize-animations.md` before export.
Without a sidecar, run it only for an explicit per-slide/per-object request
or an enabled Custom Animations outcome in §I (§IX suggestions inform it,
never trigger it); a deck-wide request loads
`${SKILL_DIR}/references/animations.md` and resolves Step 7.3 flags instead;
otherwise keep `fade` / `none` and load nothing. Executor owns effects,
options, order, timing, and simplification to `none`; never add motion for
coverage. Sound is never a Strategist resource: no id or path in
`design_spec.md` / `spec_lock.md`, and any cue is selected only after the
motion solution is final under `animations.md` §2.2.

