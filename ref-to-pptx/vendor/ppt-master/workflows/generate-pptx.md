---
description: Default Generate PPTX authority for source intake, planning, SVG authoring, quality gates, and native PPTX export.
---

# Generate PPTX Route

> Load only after [`routing.md`](./routing.md) selects Default or its Beautify profile; this file owns Step 1–7, gates, roles, and mandatory commands. Explicit Quick loads [`quick-generate.md`](./profiles/quick-generate.md); Beautify enters here only when not explicit Quick. Detail: three files at the end.

**Hard rule — runtime paths**: expand every linked or abbreviated package path from the entry-time `SKILL_DIR` anchor inside each tool call; never change CWD or inherit a prior shell working directory.

**Default Core Pipeline**: `Initial Materials → [Fact Research] → Create Project → Template Candidate Preparation → Stage-1 Communication + Template Confirmation → [Template Installation] → Stage-2 Solution → [Image Acquisition] → Executor Live Preview → Quality Check → Post-processing → Export`

Page authoring stays with the main agent ([`executor-base.md`](../references/executor-base.md) §3); checker cadence is Step 6's. Gate checklists are internal: success gets at most one compact status line, failure only the blocking items and required recovery.

**SVG boundary**: `svg_output/` is the complete page-design source; templates/spec/lock never supply content at export ([`shared-standards-core.md`](../references/shared-standards-core.md) §4.0). Export compiles only the route's explicit contract (`flat` Slide-local; `structured` Master/Layout/Slide), never infers it; `svg_final/` is a preview export never reads; notes/animations/narration/Edit Native stay outside.

**Cross-cutting authorities**: this file — Step 1–7 order, gates, roles, mandatory commands; [`artifact-ownership.md`](../references/artifact-ownership.md) — fact channels and artifact boundaries; [`failure-recovery.md`](./governance/failure-recovery.md) — stop/continue and resume; [`confirm-surface.md`](../references/confirm-surface.md) — surface, in-run switch, payload shapes (server lifecycle in [`confirm_ui.md`](../scripts/docs/confirm_ui.md)); [`apply-template-workspace.md`](./stages/apply-template-workspace.md) — template-root validation/installation, skipped for free design.

## Workflow

### Step 1: Source Content Processing

🚧 **GATE**: the user has provided a topic / desired outcome and any available initial material. Open the confirmation detail file now; it stays open through Step 4.

| User provides | Action |
|---|---|
| PDF / DOCX / Office document / XLSX / XLSM / PPTX / EPUB / HTML / LaTeX / RST / web URL | `python3 ${SKILL_DIR}/scripts/source_to_md.py <file_or_URL_or_dir> [<file_or_URL_or_dir> ...]` |
| CSV / TSV | Read directly; a wide public dataset (World Bank, OECD, Eurostat), converted workbook included, is first sliced to the needed rows/columns with a short Python snippet, never read whole; that read-only snippet over the archived source may fill chart/table values, adding no figure the source lacks |
| Markdown | Read directly |
| Topic only | Run [`topic-research`](stages/topic-research.md) first and use its research pair as source; Step 2 imports the pair without expanding the facts JSON's URLs |

Research only for gaps that would otherwise force inventing/omitting/unsupported claims; closed corpus stays supplied; Step 5 acquires only Strategist-selected assets. EMF/WMF are first-class §VIII assets, never PNG. Detail file.

**✅ Checkpoint** — source content and any research pair are ready; proceed to Step 2.

---

### Step 2: Project Initialization

🚧 **GATE**: Step 1 complete; source content is ready (Markdown, direct text, or requirements described in conversation).

```bash
python3 ${SKILL_DIR}/scripts/project_manager.py init <project_name>
python3 ${SKILL_DIR}/scripts/project_manager.py import-sources <project_path> <source_files_or_dirs...>   # skip when content is only in conversation; another project's files are copied unless --move
```

**Hard rule — truthful canvas token**: append `--format <registered_format>` only when an explicit user/source fact already establishes an exact registered canvas ([`canvas-formats.md`](../references/canvas-formats.md)). Otherwise Stage 1 confirms the canvas, starting from the project-initialization canvas unless the user/source context changes it, and `spec_lock.md` records its viewBox.

Import the source with the Markdown Step 1 wrote beside it (same-stem suppresses re-conversion; source alone is archived and converted again), both locations when `-o` wrote elsewhere, and only the research pair when Topic Research ran. Workflow-log, copy/move, and PPTX-intake detail is in the detail file; those artifacts are source facts and candidates, not replica constraints; Beautify stays single-deck.

**✅ Checkpoint** — project created, `sources/` complete, converted materials ready. `import-sources` exits 0 when any input converts: read the printed `skipped` reasons and treat those inputs as absent. Proceed to Step 3.

---

### Step 3: Template Candidate Preparation

Internal, every Default run — no page, question, receipt, selection, or installation; read only exact-root frontmatter for kind/canvas. Quick skips it.

Candidates: registered roots from the four indexes plus every exact root supplied ([`routing.md`](./routing.md) §7); surface per [`confirm-surface.md`](../references/confirm-surface.md). Raw PPTX is source, not a candidate (raw PPTX + new content: [`edit-native-pptx`](./edit-native-pptx.md); reusable workspace: [`create-template`](./create-template.md)). Stage 1 starts from `default_mode` (`templates` for explicit intent/supplied roots, else `free_design`), user may switch; template mode needs ≥1 selection; one supplied root may be preselected, several stay unselected. UI/chat branches: detail file.

**✅ Checkpoint** — candidates ready, nothing selected/installed; Step 4, no user-visible stop.

---

### Step 4: Strategist Phase (MANDATORY in the default pipeline)

🚧 **GATE**: Steps 1–3 complete; Stage 1 not started.

**Hard rule — a template never rewrites the goal**: audience, intent, outcome, core message, delivery context, and afterlife come from the user, source facts, conversation, and initialization state; a candidate's existence, summary, or prototypes never bend them. Template facts already in context (a Create Template handoff root, an exact root's kind/canvas) may inform recommended canvas and page range; a canvas differing from initialization is a visible Stage-1 decision, never a silent Stage-2 override. Prototype planning starts only after Stage 1 confirms contract and template/free-design choice and any selection is installed.

Load the planning core (`strategist.md`, `plan-core.md`, `canvas-formats.md`) in one batch plus `analysis/` facts; after Stage 1 and the template handoff, load the planning-capability block in one batch before any Stage-2 solution, image recommendation, or roster. Exact lists, triggers, fact channels (content from `sources/`, never digests), and user-image analysis are in the detail file.

⛔ **BLOCKING — two-stage confirmation**: always-on unless explicitly delegated. Stage 1 confirms the contract and exactly one mode (`free_design`, or `templates` with the four kind selectors plus supplied roots, ≥1 selection). Final Stage 2 confirms the complete solution and production mechanics only after the Stage-1 choice is installed or free design closed; `refine_spec: true` adds an approval gate after Design Spec Gate 1. Author each stage once; submitted values, blanks and unusual overrides included, are authoritative.

**Only the user confirms**: the agent authors, operates the server, reads state, applies templates — never confirms for the user, automates submission, synthesizes a payload, or writes user result state; silence confirms nothing. Under explicit delegation it decides Stage 1, installs, derives Stage 2, and presents one summary without fabricated UI receipts.

**UI branch** — author Stage 1 without opening candidate specs or prototypes, launch, post the [`confirm-surface.md`](../references/confirm-surface.md) handoff summary, then wait. File roles, overwrite rules, and the exact read-once sequence are in the detail file.

```bash
python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --daemon
python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --wait-only --wait-stage stage1
# Stage 1 exit 0 = continue, not finish: install confirmed roots (or close free design),
# load the capability block, author the three solutions, create recommendations.stage2.json
python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --wait-only
python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --shutdown   # always release
```

Proceed only on `stage: final` + `status: confirmed`, retaining `result.json` through Design Spec authoring. Chat selected after launch: in-run switch, finish in chat, no relaunch. **Chat branch** — mode and Stage-1 contract together, one explicit response, no UI receipts, one cumulative summary through Stage 2 (detail file).

⛔ **GATE — final state → Design Spec → conditional review → lock**: consume every final value once into the audited `design_spec.md` ([`strategist.md`](../references/strategist.md) §6.2), preserving semantic types and every production/typography/image obligation; never reopen `result.json`. Five-step sequence (spec I–X once, Gate 1 audit, optional `refine-spec`, lock once, validate) in the detail file. Schema validity never proves fidelity — any final→spec or spec→lock mismatch or unapplied revision blocks; repair from the retained confirmation ([`failure-recovery.md`](governance/failure-recovery.md) if unhonorable).

Append the confirmation notes (split-mode when applicable, spec-refinement always) in the user's language, each one 💡 line (detail file). Production fields resolve latest explicit user instruction → Stage-2 proactive value → default `true`/`false`/`false` (notes/animations/narration), persisted in `design_spec.md §I`, never in the lock. Formulas/hyperlinks are §IX content, no manifest or lock entry; a literal narration script is segmented in Stage 2, written once to `notes/total.md` after Gate 2, split only in 7.1.

**Output**: `design_spec.md`, `spec_lock.md`, and `notes/total.md` only on the narration branch.

**✅ Internal checkpoint** — confirmation consumed once; production/math/`Relationships`/§VIII resolved; Gate 1 passed; lock derived; split resolved; every `Audience move` present. Do not print; auto-proceed.

---

### Step 5: Image Acquisition Phase (Conditional)

🚧 **GATE**: Step 4 complete; `design_spec.md` and `spec_lock.md` exist (otherwise stop under [`failure-recovery.md`](governance/failure-recovery.md) §3).

**Trigger**: §VIII has an `ai`/`web`/`slice` row or a pending `Derived from …; treatment=...` derivative. Prepared-user-only and `placeholder` rows don't trigger; unused permitted sources create no row. If §VIII omits what `image_notes` requires, return to Step 4 Gate 1 and repair from the retained final state.

When triggered, open the images/executor detail file for the per-row table (`image-base.md` always), web-selection rules, and acquisition workflow. Every Pending/Failed row reaches a terminal state before Executor, and `analyze_images.py` is rerun so the CSV reflects every placeable image.

🚧 **Exhausted-automation GATE**: `auto` tries Path A then B, never silently Offline Manual; when exhausted, ask repair/retry, manual generation, or cancel-and-repair — only confirmed `manual` creates `Needs-Manual` rows. Web failures follow [`image-base.md`](../references/image-base.md) §3 without halting (detail file).

**✅ Internal checkpoint** — sidecars, slice outputs, terminal statuses, refreshed CSV. Do not print. Auto-proceed to Step 6; only `generation_mode: split` prints the handoff in the detail file (translated to the user's chat language) and stops this conversation.

---

### Step 6: Executor Phase

🚧 **GATE**: Step 4 (and Step 5 if triggered) complete. Open the images/executor detail file for the load list, context-validity table, confirmation/preview/cadence rules, structure authoring, and gate fine print.

Read the Executor core (`executor-base.md`, `shared-standards-core.md`, `semantic-svg.md`, `preset-shape-vocabulary.md`, resolved mode/visual-style) in one batch with the exact files named by `spec_lock.md`, then every module the §IX sweep triggers. Never reopen planning indexes, infer adjacent bases, glob, or blend unselected identities; read each reference once per valid context and reuse the retained spec/lock while unchanged (reread rules: detail file).

**Hard rule — exact page roster**: §IX is the ordered queue, one slide per entry, same id/order, never added/dropped/merged/split/reordered while drawing; repairs inside the Stage-1 range and roster-range reconfirmation are in the detail file. Trust the latest `image_analysis.csv` (rerun `analyze_images.py` if `images/` changed).

Before the first SVG, both mandatory: Design Parameter Confirmation (objective, canvas, body size, HEX scheme, font plan, calibration table, preview URL) and live-preview launch, kept through Step 7, never waited on; annotations are not applied during generation. Cadence: P01–P05 → early gate (≤6 pages skip) → remaining → final gate, one context; checker calls follow only a gate point or one consolidated repair pass. Pages go sequentially into `svg_output/`, each the complete visible design; `mirror`/`layout` preserve the `page_layouts` contract, Executor never edits the lock, and active custom-motion endpoints are authored now (§IX suggestion alone activates nothing; detail file).

**Early gate (Mandatory)** — after the fifth SVG, before page 6; a planned roster of six or fewer pages skips this gate and goes straight to the final gate:

```bash
python3 ${SKILL_DIR}/scripts/svg_quality_checker.py <project_path> \
  --canonical-authoring --stage early --json
```

Repair in one consolidated pass ([`executor-base.md`](../references/executor-base.md) §3), emitting the one-line `gate-signal:` reading first (detail file). The gate validates the method: recurring bias is resolved to the authoritative rule before P06; later pages run without checker calls.

**Quality Check Gate (Mandatory)** — only after every planned SVG exists, before annotations and speaker notes:

```bash
python3 ${SKILL_DIR}/scripts/svg_quality_checker.py <project_path> \
  --canonical-authoring --stage final --json
```

`--json` writes `validation/svg_quality_report.json`, the report the exporter fingerprints against `svg_output/`; without it the export is refused, and stdout is never parsed as JSON. Native-ready markers, fallback-hash baselines, truncated-output extraction, and structured-template warnings are in the detail file. **Hard rule — token-safe report handling**: on success use the exit status and terminal summary; never `cat` the complete JSON into context.

**Mandatory — carrier-receipt review** ([`executor-base.md`](../references/executor-base.md) §3 Checkpoints) against retained §IX jobs, resource roles, geometry; a repair reruns the final checker once. Enabled speaker notes are grounded in final SVGs into `notes/total.md` ([`executor-notes.md`](../references/executor-notes.md); frozen script validated, never repaired); disabled: load and create nothing.

**✅ Internal checkpoint** — preview in time, early gate after P05 (≤6 skip), exact §IX coverage, one-frame prose, 0 checker errors, notes only when enabled. Do not print. Then conditional gates — [`verify-charts`](stages/verify-charts.md) (chart pages), [`visual-review`](stages/visual-review.md) (explicit request only), [`customize-animations`](stages/customize-animations.md) (existing sidecar or explicit/enabled motion; detail file) — and Step 7.

---

### Step 7: Post-processing & Export

🚧 **GATE**: Step 6 complete — every final page in `svg_output/`, all conditional gates passed, final report 0 errors, and `notes/total.md` covering every page when Speaker Notes is enabled.

🚧 **Image readiness GATE**: with any `Needs-Manual` row, every expected file/slice must exist under `images/` before Step 7; if absent, pause, list exact filenames, never finalize/export or ship the dashed placeholder. Reconciliation: export/revision detail file.

**Hard rule — strict serial commands**: one at a time, each its own invocation; next sub-step only after success criterion holds. On failure repair the owning source and resume from the failed sub-step ([`failure-recovery.md`](./governance/failure-recovery.md)); never restart planning unless its source changed.

#### Step 7.1 — Split Speaker Notes (only when enabled)

```bash
python3 ${SKILL_DIR}/scripts/total_md_split.py <project_path>
```

**Success criterion**: per-slide Markdown files under `notes/` cover every published slide. When disabled, skip to 7.2.

#### Step 7.2 — Build the Self-Contained SVG Preview

```bash
python3 ${SKILL_DIR}/scripts/finalize_svg.py <project_path>
```

**Success criterion**: `svg_final/` holds one self-contained preview per slide. Its absence never blocks 7.3.

#### Step 7.3 — Export the Native PPTX

```bash
python3 ${SKILL_DIR}/scripts/svg_to_pptx.py <project_path>            # Speaker Notes enabled
python3 ${SKILL_DIR}/scripts/svg_to_pptx.py <project_path> --no-notes  # Speaker Notes disabled
```

Append flags only on their decisions (`--native-charts-and-tables`, `--image-sizing display`, motion flags, `-a none`, `--no-animations`, `--conversion-trace`) per the detail-file table; `animations.json` needs no flag; Stage-2 `false` adds neither motion flag.

**Success criterion**: exit 0, `exports/<project_name>_<timestamp>.pptx`, and `validation/<project_name>_<timestamp>.report.json` `passed`/`passed-with-warnings` (trace file when enabled). The exporter requires the current matching `final` report, else exits nonzero. Read the `[POSTFLIGHT]` receipt, disclose material warnings, never `cat` the full report, retain the report path for `deck_motion`.

### Revision Round (delivered project)

Delivered-project changes stay in this route; planning does not restart — act at the owning layer, then rerun final gate, 7.1 if notes changed, 7.2, 7.3. Full procedure: export/revision detail file, opened before revising.

## ✅ Generate PPTX Complete

- [x] Image readiness gate passed
- [x] Checker calls only at gate points (early after P05 if ≥7 pages, final after full roster) or one consolidated repair pass
- [x] Carrier receipt compared with the retained page decisions; contradictions repaired without treating counts as quotas
- [x] Notes split when enabled; disabled exports used `--no-notes`
- [x] `svg_final/` preview built
- [x] Native PPTX published and postflight report written
- [ ] **Next**: report the exported PPTX path; when the effective Narration Audio outcome in `design_spec.md §I` is enabled, run [`generate-audio`](stages/generate-audio.md); otherwise run a supporting post-export stage only on its explicit trigger

## Detail Files

- `~/workspace/custom-skills/ref-to-pptx/generate-pptx-confirmation.md` — Steps 1–4: conversion/sufficiency/EMF, import and candidate preparation, fact channels, planning loads, UI/chat confirmation, spec→lock sequence, notes, production fields, formula/narration. Open with `muse.read` before Step 1, keep through Step 4.
- `~/workspace/custom-skills/ref-to-pptx/generate-pptx-images-executor.md` — Steps 5–6: image rows/web selection/split handoff; Executor loads, context validity, confirmation/preview/cadence, structure, gate fine print, conditional gates. Open with `muse.read` before Step 5 (when triggered) and Step 6.
- `~/workspace/custom-skills/ref-to-pptx/generate-pptx-export-revision.md` — Step 7 image-readiness reconciliation, the 7.3 export-flag table and postflight fine print, and the full revision-round procedure. Open with `muse.read` before Step 7.3 and before revising a delivered deck.
