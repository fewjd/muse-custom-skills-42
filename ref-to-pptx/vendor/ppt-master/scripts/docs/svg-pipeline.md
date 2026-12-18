# SVG Pipeline Tools

> **Maintenance boundary**: post-processing modules serve both the on-disk
> `svg_final/` preview and in-memory native PPTX conversion. Check both
> consumers before changing or removing a step.

Post-processing, SVG validation, speaker notes, recorded narration, and
PPTX export. Specialist detail lives under [Detail Files](#detail-files).

The normal release contract has one PPTX path: `svg_output/` → the project
SVG-to-DrawingML converter → native PPTX. An explicit dangerous compatibility
path may apply its supported in-memory normalizations to the default
`svg_output/` or to a project-relative directory selected with `-s`, then enter
the same strict DrawingML converter. The mandatory `finalize_svg.py` step
separately creates self-contained `svg_final/` visual previews, which may be
opened directly or inserted into PowerPoint as SVG pictures. There is no
SVG-image PPTX output, and PowerPoint's manual Convert-to-Shape operation is
unsupported. On every SVG-authoring route each file in `svg_output/` is the
complete visible page-design source; finalize/export never overlay visible
content missing from the SVG.

## Recommended Pipeline

Run these steps one at a time, waiting for each to exit successfully. When the
effective Speaker Notes outcome in `design_spec.md §I` is enabled:

```bash
python3 scripts/total_md_split.py <project_path>
python3 scripts/finalize_svg.py <project_path>
python3 scripts/svg_to_pptx.py <project_path>
```

When Speaker Notes is disabled, skip `total_md_split.py` and end with
`python3 scripts/svg_to_pptx.py <project_path> --no-notes`, so stale files
under `notes/` are not embedded. Canonical gates and success criteria are
owned by [`generate-pptx.md`](../../workflows/generate-pptx.md) Step 7.

## `finalize_svg.py`

Preferred SVG cleanup entry point. It aggregates `embed_icons.py`, static
same-document `<use>` expansion, `align_embed_images.py` (`crop-images` /
`fix-aspect` / `embed-images` aliases route here), and `flatten_tspan.py`.
EMF/WMF images referenced by a page are preserved as external references, never
embedded or rasterized. `svg_final/` is an optional Step 7.2 preview artifact;
the native exporter reads `svg_output/` and never requires it. Quick-generate
deliberately skips finalize.

## `svg_to_pptx.py`

Convert project SVGs into native editable PPTX. EMF/WMF images from
`svg_output/` embed as native `image/x-emf` / `image/x-wmf` media at full
vector fidelity. Dependency: `pip install python-pptx`.

```bash
python3 scripts/svg_to_pptx.py <project_path>
python3 scripts/svg_to_pptx.py <project_path> --image-sizing display --image-scale 2 --image-quality 85
python3 scripts/svg_to_pptx.py <project_path> --no-image-optimize  # force original image bytes
python3 scripts/svg_to_pptx.py <project_path> --native-charts-and-tables
python3 scripts/svg_to_pptx.py <project_path> --pptx-structure structured  # deck/layout template override
python3 scripts/svg_to_pptx.py <project_path> --pptx-structure flat  # free-design/brand-only override
python3 scripts/svg_to_pptx.py <template_import_output> -s svg-flat  # visual round-trip diagnostic only
python3 scripts/svg_to_pptx.py <pptx_import_output> --roundtrip
python3 scripts/svg_to_pptx.py <project_path> --enable-dangerous-nonconforming-svg-export  # defaults to svg_output/
python3 scripts/svg_to_pptx.py <project_path> -s final  # post-processed-source comparison diagnostic, never a release
python3 scripts/svg_to_pptx.py <project_path> --no-notes
python3 scripts/svg_to_pptx.py <project_path> -t none
python3 scripts/svg_to_pptx.py <project_path> --auto-advance 3
python3 scripts/svg_to_pptx.py <project_path> --animation mixed --animation-duration 0.8
python3 scripts/svg_to_pptx.py <project_path> --reflow-text  # opt-in PowerPoint reflow
python3 scripts/svg_to_pptx.py <project_path> --no-merge  # one text frame per visual line
python3 scripts/svg_to_pptx.py <project_path> --recorded-narration audio
python3 scripts/svg_to_pptx.py <project_path> --recorded-narration audio --animation-config animations.json
python3 scripts/svg_to_pptx.py <project_path> --recorded-narration audio --no-animations
```

Core behaviour:

- Image export defaults to `--image-sizing cap`: source bytes are preserved
  when no resize or EXIF geometry normalization is required; only images
  needing one of those are re-encoded.
- Without `--pptx-structure`, the mode comes from `pptx_structure.mode` in
  `spec_lock.md`. A legacy lock predating that field warns once and uses
  `flat`; a missing `spec_lock.md`, an explicit legacy/unknown mode, or
  `structured` without a current structured contract blocks export.
- Quick-generate ([profile](../../workflows/profiles/quick-generate.md)) skips
  Strategist, Confirm UI, `design_spec.md`, and `spec_lock.md`, but not the
  resources its pages need. After the full SVG roster exists:
  `svg_quality_checker.py <project_path> --quick-generate --canonical-authoring --stage final --json`,
  then `svg_to_pptx.py <project_path> --quick-generate`. It infers one canvas
  and one all-page structure mode; a mixed/partial roster fails closed, and a
  missing, blocking, non-final, or stale Quick final report is refused.
- Default output (either Generate profile, no `-o`):
  `exports/<project_name>_<timestamp>.pptx`,
  `validation/<project_name>_<timestamp>.report.json`, and
  `backup/<timestamp>/svg_output/`. `exports/` holds only final PPTX
  deliverables. Explicit `-o` skips `backup/`; a custom `-s` also skips it,
  since that directory stays caller-owned.
- Formal default and `--quick-generate` release export fingerprint the exact
  SVG sources and refuse a missing, unreadable, unsupported, non-final,
  blocking, stale, or unverifiable final quality report before creating a
  PPTX; no report exits nonzero with `quality_gate=not-provided`. An explicit
  non-`output` `--source` and dangerous compatibility export stay outside
  this gate; the latter writes a conversion trace, marks postflight
  `passed-with-warnings`, and never claims the authoring gate passed.
- Native mode is strict: an unsupported visual element fails export with the
  SVG file, element tag, and position instead of being silently dropped.
  Dangerous compatibility export first applies the `svg_compatibility.py`
  registry, then the complete strict preflight still runs.
- A successful run prints a compact receipt —
  `[POSTFLIGHT] status=<...> quality_gate=<...> slides=<N> warning_categories=<N>`
  plus `[PPTX]` / `[REPORT]` paths — instead of requiring a report read. Do
  not load either complete validation JSON into model context routinely;
  `--quiet` suppresses successful-run output.
- Default Generate embeds speaker notes unless `--no-notes`; Quick defaults
  them off and enables them with `--with-notes`. Recorded narration is
  opt-in, generated per slide into `audio/` by `notes_to_audio.py`, and
  rejects `on-click` animation. Transitions use `-t/--transition`,
  per-element animation `-a/--animation` (default `none`; `auto` is opt-in),
  start mode `--animation-trigger` (default `after-previous`).

Full behaviour (naming, language, bounds, reports, `carrier_receipt`):
`~/workspace/custom-skills/ref-to-pptx/svg-pipeline-export.md`; narration/
animation: `svg-pipeline-narration-animation.md` alongside it.

### Structured export mechanics

Checker/exporter mechanics behind
[`pptx-structure-interface.md`](../../references/pptx-structure-interface.md)
§2 — Master text styles, Layout level-one defaults, placeholder identity, text
carriers, visibility attributes, static-structure consistency, and the
final-package read-back gate — are in
`~/workspace/custom-skills/ref-to-pptx/svg-pipeline-structured-formula.md`.

### Native formula compiler

Native formulas use the two markers owned by
[`native-formula.md`](../../references/native-formula.md): a standalone
`<g data-pptx-replace-with="formula">` block exports `m:oMathPara`, and a leaf
`<tspan data-pptx-inline-formula="...">` exports inline `m:oMath`. Replacement
is always active, independent of `--native-charts-and-tables`, and writes
editable PowerPoint 2010+ Office Math with a native-shape/text fallback for
clients without a14 math. Planned LaTeX can be compile-checked before any SVG
is written (command in the export detail file). The compiler profile,
normalization, fail-closed rules, and compatibility boundary are in
`~/workspace/custom-skills/ref-to-pptx/svg-pipeline-structured-formula.md`.

## `svg_quality_checker.py`

Validate SVG technical compliance: `viewBox`, banned elements, paint
compatibility, line-break structure, explicit Master/Layout/slot structure,
and duplicate empty Layout contracts. Warnings are advisory and never affect
the zero exit status; only errors block the quality gate.

```bash
python3 scripts/svg_quality_checker.py projects/project/svg_output/01_cover.svg
python3 scripts/svg_quality_checker.py projects/project --stage early
python3 scripts/svg_quality_checker.py projects/project --stage final --json
python3 scripts/svg_quality_checker.py projects/project --canonical-authoring --stage final --json
python3 scripts/svg_quality_checker.py projects/project --format ppt169
python3 scripts/svg_quality_checker.py --all projects
python3 scripts/svg_quality_checker.py path/to/template/templates --template-mode
```

`--stage early` is the mid-roster gate (partial roster permitted);
`--stage first-page` checks only the first authored SVG; `--stage final`
checks the complete project. With `--json`, final writes
`validation/svg_quality_report.json`; early/first-page write their own report
files so they cannot overwrite the release gate. Reports fingerprint every
checked SVG and separate `blocking`, `introduced`, `inherited`, and
`source-import` diagnostics. On success use the exit status and terminal
summary, not the complete JSON. Before round-trip export run
`svg_quality_checker.py <workspace> --roundtrip --json` as the text-capacity
gate. Report internals and template-mode preset validation:
`~/workspace/custom-skills/ref-to-pptx/svg-pipeline-text-and-quality.md`.

## `visual_review.py`

Pure render-and-validate tool for the
[`visual-review`](../../workflows/stages/visual-review.md) stage; it never
edits SVGs and reads no rubric rule.

```bash
python3 scripts/visual_review.py <project_path> [--pages <token> ...] [--server-url http://127.0.0.1:<P>]
```

Requires `playwright` plus chromium and a running live-preview server for the
same project (port discovered from `<project>/live_preview/lock.json` without
`--server-url`; `/api/health` is validated and another project's server is
rejected). The root `viewBox` is the canvas source of truth; each page record
carries `view_box`, `width`/`height`, and raster `png_width`/`png_height`, and
`"all_background": true` means a blank render. Renders serialize on
`<project>/.preview/.render.lock`. Exit codes: `0` all pages rendered; `2`
server unreachable or wrong project; `3` playwright/chromium missing or
unlaunchable; `4` page-level render failure (partial output on disk).

## `total_md_split.py`

Split `total.md` into per-slide note files:
`python3 scripts/total_md_split.py <project_path> [-o <output_directory>] [-q]`.
Each section begins with `# `, the heading text matches the SVG filename, and
sections are separated by `---`.

## Measuring, wrapping, and calibrating text before authoring

`text_measure.py` (`measure` / `wrap` / `box` / `calibrate`) shares the
checker's single-line DrawingML width estimator and the bundled font metrics;
export never reads installed fonts. The baseline model, measured families,
calibration rates, and commands are in
`~/workspace/custom-skills/ref-to-pptx/svg-pipeline-text-and-quality.md`.

## `svg_authoring_view.py`

Create a lightweight editable authoring IR bundle from one PPTX-imported SVG
or a directory of them:

```bash
python3 scripts/svg_authoring_view.py <svg-file-or-directory> -o <output-dir> --projection-kind layered
python3 scripts/svg_authoring_view.py <authoring-dir> --refresh-summary
```

Non-destructive; refuses existing output files unless `--force`; never writes
back to the source SVG. The output holds editable SVGs, a model-readable
`authoring_summary.json`, and a tool-only `authoring_manifest.json` (models
read the summary and SVGs, not the manifest). The layered bundle is the
editable source for template creation and the complete imported SVG stays
immutable backing; a complete-page `authoring-svg-flat/` bundle is the user's
editable source for an imported-deck round-trip, exported with
`svg_to_pptx.py <workspace> --roundtrip`. Unchanged slides/resources pass
through byte-for-byte; leave a source proxy unchanged to restore the original
native object, and never edit an inherited Master/Layout source ref.

### Round-trip deck page plans

Optional model-authored `page_plan.json` at a `--roundtrip` workspace root;
without it export is the identity roster. With it, `pages` is the complete
output order and may select, reorder, repeat, or omit source slides; each
entry names a distinct SVG directly inside `authoring-svg-flat/`. Schema,
object adoption (`--adopt-object`), cloning/link/notes/narration rules, the
export receipt, source-overwrite protection, and the round-trip quality gate
are in `~/workspace/custom-skills/ref-to-pptx/svg-pipeline-authoring-roundtrip.md`,
with the full projection and restoration contract.

## Shape Boolean maintenance smoke

Run from the repository root after changing `shape_boolean_svg.py`, preset
geometry, path conversion, or custom-geometry import/export; gitignored
`projects/_smoke_*` workspace only, never a test file. Full script:
`~/workspace/custom-skills/ref-to-pptx/svg-pipeline-shape-boolean-smoke.md`.

## Compaction, extraction, and template tools

Full contracts for all six tools below are in
`~/workspace/custom-skills/ref-to-pptx/svg-pipeline-template-tools.md`.

- `compact_svg_coordinates.py <svg-file-or-directory> [--inplace] [--keep-native-frames]`
  — compact safe model-facing page-space coordinates; default is a dry-run
  JSON report. Never rounds path geometry, crop/viewBox ratios, gradient
  offsets, opacity, scale, rotation angles, or matrix `a/b/c/d`.
- `compact_svg_styles.py <svg-file-or-directory> [--inplace]` — migrate older
  authoring SVG to shared root/group defaults plus local overrides; default
  reports without writing. Standard workflows check read-only via
  `--canonical-authoring` instead of rewriting completed SVG.
- `extract_svg_assets.py` — factor large vector subtrees into
  `icons/imported/` behind `<use data-icon>` references (a readability
  optimization; re-inlined before export). Import tools invoke it
  automatically; the CLI is for external/legacy input.
- `stamp_native_fallbacks.py <svg-or-directory> [--write]` — validate and
  bind an SVG-first Chart/Table fallback to its inline JSON via
  `data-pptx-fallback-sha256`; omit `--write` for a read-only preview.

### `mirror_template_materialize.py`

Validate and publish one Type A PPTX import workspace as a deterministic
structured mirror from the importer's layered IR:
`python3 scripts/mirror_template_materialize.py <import_workspace> <template_workspace> [--kind deck|layout]`.
It validates before writing and stages the whole result before atomic
publication, so a failed preflight leaves no partial template. For Type A
mirror only — not `standard`/`fidelity`, loose Type B, generation, finalize,
or export. See also [`template-tools.md`](template-tools.md#mirror-publication).

- `extract_svg_pictures.py` — normalize one deliberately selected complex
  `<g id>` into one PowerPoint picture (an explicit representation change,
  unlike `extract_svg_assets.py`). Only for an explicit `create-template`
  normalization decision in `standard` or `fidelity` mode.

## `svg_position_calculator.py`

Analyze and review supported chart coordinates after SVG generation, once
`svg_quality_checker.py` passes. Supported: `bar`, `pie`/`donut`, `radar`,
`line`/`area`/`scatter`, and `grid` (area uses `calc line` for the upper
boundary, then closes to `y_max`). Numeric parameters and data must be
finite; NaN/Infinity exit non-zero naming the offender. The tool never
rewrites SVG files: compare its output with the SVG, fix the SVG, rerun the
checker, and repeat.

```bash
python3 scripts/svg_position_calculator.py calc bar --data "A:185,B:142" --area "130,155,1200,480" --bar-width 120
python3 scripts/svg_position_calculator.py calc line --data "0:50,10:80,20:120" --area "120,120,1200,600" --y-range "0,150"
python3 scripts/svg_position_calculator.py calc pie --data "A:35,B:25,C:20" --center "420,400" --radius 200
python3 scripts/svg_position_calculator.py analyze <svg_file>
```

### Verification recipes

Recipes for stacked/grouped bar, stacked area, dumbbell, Pareto, dual-axis,
bullet, butterfly, box plot, Gantt, waterfall, bubble/matrix, bar/pie-of-pie,
stock, formula-verify, and manual-verify charts — each producing one receipt
line, with unreducible pages marked `manual-verify` and a reason, never
dropped — are in
`~/workspace/custom-skills/ref-to-pptx/svg-pipeline-chart-verification.md`.

## Advanced Standalone Tools

Single-file diagnostics outside `finalize_svg.py`: `flatten_tspan.py`,
`align_embed_images.py`, and `embed_icons.py`. Detail:
`~/workspace/custom-skills/ref-to-pptx/svg-pipeline-standalone-tools.md`.

## SVG Compatibility Contract

The always-on authoring contract lives in
[`shared-standards-core.md`](../../references/shared-standards-core.md), with
advanced effects, native data objects, and structured metadata in its
conditionally loaded modules; the complete closed grammar is in
[`svg-contract.md`](svg-contract.md) (see its §6.6 for custom
`stroke-dasharray` approximation and stroke-width normalization).
`svg_quality_checker.py` validates source SVG before finalization;
`finalize_svg.py` and native export apply the required preprocessing, and
native conversion fails on unsupported visual elements rather than dropping
them.

## Detail Files

All under `~/workspace/custom-skills/ref-to-pptx/`; open with `muse.read` for
the task named in each entry.

- `svg-pipeline-authoring-roundtrip.md` — `svg_authoring_view.py` projection,
  decoration/source-proxy rules, round-trip workspace layout, `txBody`/connector/
  chart restoration, and `page_plan.json`. Open when editing an imported-deck
  authoring bundle or round-trip workspace.
- `svg-pipeline-shape-boolean-smoke.md` — full Shape Boolean maintenance
  smoke script and checks. Open after changing boolean/preset/path geometry.
- `svg-pipeline-template-tools.md` — coordinate/style compaction, asset and
  picture extraction, fallback stamping, mirror materialization. Open when
  running any of those six tools.
- `svg-pipeline-export.md` — full `svg_to_pptx.py` behaviour: naming,
  language, formula markers, bounds, flat/structured output, quality gate,
  reports. Open for export questions beyond the core commands above.
- `svg-pipeline-narration-animation.md` — recorded narration, transitions,
  per-element animation, sound, and `animations.json`. Open when exporting
  narration or motion.
- `svg-pipeline-structured-formula.md` — structured export mechanics and the
  native formula compiler profile. Open for Master/Layout mechanics or LaTeX
  coverage/normalization questions.
- `svg-pipeline-text-and-quality.md` — text-baseline model, `text_measure.py`
  calibration, and checker report internals. Open when sizing text before
  authoring or reading checker internals.
- `svg-pipeline-chart-verification.md` — `svg_position_calculator.py`
  commands and every chart verification recipe. Open when verifying chart
  geometry.
- `svg-pipeline-standalone-tools.md` — `flatten_tspan.py`,
  `align_embed_images.py`, and `embed_icons.py`. Open for single-file
  diagnostics outside `finalize_svg.py`.
