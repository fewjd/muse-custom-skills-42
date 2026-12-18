# Executor Flat and Shared Core

Always-loaded Executor authority for flat SVG page authoring, shared by Default and Quick. Executor receives the blueprint (§2), owns every canvas decision — carrier mix, geometry, composition, hierarchy, treatment — and draws from the Page Expression Core. `Default only` items bind to the Design Spec / `spec_lock.md`; Quick applies the same craft to transient anchors from [`quick-generate.md`](../workflows/profiles/quick-generate.md) §2, whose pacing, single final checker, and export replace the Default gates and §6.

**Conditional branch routing**: evaluate every trigger once over the whole roster before P01 (Default: §IX; Quick: the frozen transient roster) and read triggered modules then, in one batch, so reading stays out of the page loop. A page reaching a capability the sweep did not foresee reads its module at that moment, before that page's first SVG line.

| Trigger | Load |
|---|---|
| `pptx_structure.mode: structured` | [`executor-structured.md`](./executor-structured.md) |
| Selected Chart/Table `family/key`, or legacy `page_charts` row resolving to a live Chart/Table SVG | [`executor-visualization.md`](./executor-visualization.md), then the resolver-returned branch |
| Any value-driven geometry (chart reference, mini chart, sparkline, inset, small multiple) | [`executor-chart.md`](./executor-chart.md) |
| Any semantic cell grid, including a table-family reference | [`executor-table.md`](./executor-table.md) |
| Preset pattern fill, or independent Chart/Table object resolved `<object-key>=yes` | [`native-data-interface.md`](./native-data-interface.md) before emitting pattern/metadata |
| Per-page topology decision is `yes` for the first time | [`executor-structure.md`](./executor-structure.md) + [`topology-assembly.md`](./topology-assembly.md) |
| Contour beyond rectangle, rounded rectangle, circle, ellipse, line (inflected carrier or relationship symbol), or a Boolean/freeform decision | [`native-shape-authoring.md`](./native-shape-authoring.md), read completely |
| Visual job beyond the everyday block (faux glass, constructed styles — hand-drawn, ink, riso, pixel, halftone, paper-cut, facets, gradient ribbon — gradient stroke, text picture/texture fill, gauge/sunburst/arc geometry, freeform curves, transforms beyond rotate, unsupported effect needing a native-safe alternative) | [`svg-effects.md`](./svg-effects.md) |
| Any image | [`executor-image.md`](./executor-image.md) + [`image-layout-spec.md`](./image-layout-spec.md) + [`image-layout-patterns.md`](./image-layout-patterns.md) + [`svg-image-embedding.md`](./svg-image-embedding.md) |
| Structural notation (fraction, radical, n-ary operator, matrix, delimiter pair; flat arithmetic, percentages, `O(n log n)` stay text) | [`native-formula.md`](./native-formula.md) |
| Any external or same-deck click hyperlink | [`native-hyperlinks.md`](./native-hyperlinks.md) |
| Placed image `Status: Sourced` or with an `image_sources.json` record | [`executor-web-image.md`](./executor-web-image.md), after `executor-image.md` |
| Speaker Notes enabled, after all SVG pages pass | [`executor-notes.md`](./executor-notes.md) |

Evaluate branches from each object's actual information model, not only a Chart/Table reference. A catalog family selects construction guidance, never native readiness. Page-local qualitative geometry never implies `pptx_structure.mode: structured`.

**Mode/visual-style files**: from the confirmed values (Default: lock; Quick: active context). A catalog preset reads that file; `custom` with `*_references` reads only those (one basis under its behavior, or several by stated contributions); without references, behavior prose alone. Never reopen planning indexes. [`shared-standards-core.md`](./shared-standards-core.md) supplies the technical boundary and fallback quality/leading defaults.

**Hard rule — Shape-first page authority**: every visible object of the exported slide exists in, or is explicitly referenced by, the final page SVG. Templates and `spec_lock.md` guide construction and never supply content at export. Optional native Chart/Table metadata belongs to an independently selected object and never replaces the visible fallback ([`native-data-interface.md`](./native-data-interface.md)). A native formula marker keeps a matching SVG preview that export alone replaces ([`native-formula.md`](./native-formula.md)).

**Hard rule — flat PowerPoint structure**: free-design, brand-only, Style-only, and `template_reuse_scope: style` projects use `pptx_structure.mode: flat`: no root Master/Layout identity, `data-pptx-layer`, or `data-pptx-placeholder`; every object Slide-local; the root declares exactly one `data-pptx-page-role` (`cover`/`toc`/`section`/`content`/`ending`). Add `data-pptx-role` only to page-frame objects whose package, page-number, or animation behavior no specialized marker expresses, with a stable unique `id` ([`semantic-svg.md`](./semantic-svg.md)). A Style under flat structure supplies direction, rhythm, and expression defaults without prototypes; its identity-adjacent defaults yield to the final Brand/Deck identity and the lock, and beside Layout/Deck it changes only method.

**Hard rule — supported PPTX route**: `svg_output/` through the project converter is the only generated-PPTX path. `svg_final/` is an optional preview; PowerPoint's manual Convert-to-Shape is not an authoring target ([`shared-standards-core.md`](./shared-standards-core.md) §4.2). Speaker notes, animations, transitions, narration, and native-PPTX workflows keep their own artifacts.

## Page Expression Core

Before composing pages, open the [Executor Expression Reference](../../../executor-expression-reference.md) with `muse.read` — everyday device menu, layout structures/canvas dimensions, page recipes, image families, visual-job router, everyday effects defaults and SVG defs. Starting points, not constraints or quotas; full manuals load on routing triggers.

- **Typographic feature elements**: beyond structural `typography` roles, a page may carry a lead-in sentence, inline emphasis run, pull quote, kicker, hero number, or takeaway line, each its own element with its own size/treatment. A recurring one becomes a named role.
- **Inline emphasis is one editable frame**: a `<text>` paragraph may nest non-positional `<tspan>` runs with their own `fill`, `font-weight`, or `font-size`; export emits one DrawingML run per styled segment in the same frame. Positioned line-break `<tspan>` children may contain inline runs.
- **Native contour families**: beyond rectangle, rounded rectangle, circle, ellipse, and line, the complete Office vocabulary (carrier/field contours, arrows, chevrons, flowchart symbols, callouts, brackets, stars, banners, connectors, equation shapes) is drawable and editable, via `preset_shape_svg.py` (Merge Shapes: `shape_boolean_svg.py`). Full list: [`preset-shape-vocabulary.md`](./preset-shape-vocabulary.md); §3.0 owns selection/encoding.
- **Everyday defaults in brief**: 60-30-10 color proportion, body contrast ≥ 4.5:1, accent on the key number/word only, depth from rhythm not shadows everywhere (2–3 floating objects at most, one light source), directional scrims never a flat overlay or black plate, inline emphasis only on load-bearing figures/nouns. Exact values are in the Expression Reference.

## 1. Effect Capability Discovery

Beyond the everyday block, [`svg-effects.md`](./svg-effects.md) §6.1 recalls candidates and §6.13 offers page recipes. Active cross-page continuous action also loads [`animations.md`](./animations.md) §3.1 before authoring both endpoints.

**Hard rule — discovery does not expand compatibility**: follow `svg-effects.md` syntax and fallbacks. Source/backdrop blur, blend mode, `<mask>`/per-pixel masking, dense texture, and skew stay baked or alternative-only.

**Default — author motion endpoints while writing pages** (override only with no continuous action): effects/transitions/Morph keys are post-processing; the two visible endpoint states are not. Author a one-action sequence now as consecutive pages, each endpoint in a compatible direct-root group; `animations.json` binds them later.

| Motion endpoints | Rule |
|---|---|
| Activation | Effects/transitions need an explicit motion instruction, an enabled Custom Animations outcome, or an existing `animations.json`; a §IX Motion suggestion activates none, yet its Morph candidates are authored as compatible direct-root groups with recorded partner ids |
| Missing state | A deck exported without both states cannot gain the motion by a flag |
| Extra page | Adding a page is a §IX roster change and returns to Strategist |
| Endpoint id | Fix the first endpoint's direct-root `<g id>` when that page is drawn and record the intended partner id with `workflow_log.py` (never in `notes/total.md`, read verbatim by TTS); the next page reuses it. A rename after both pages exist reruns the gate |

## 2. Blueprint Intake

Default reads `design_spec.md` + `spec_lock.md`; Quick holds the same decisions as transient §2 anchors. The plan owns content, `Relationships`, roster, rhythm, resources, identity; Executor owns how it looks. Default pipeline mechanics (context validity/rereads, roster invariance, five-page lock re-read, missing-artifact recovery, pre-P01 confirmation, gate cadence) are [`generate-pptx.md`](../workflows/generate-pptx.md) Step 6.

### 2.1 Execution context and binding

> Quick has no Design Spec or lock: apply the binding, Reference, content-vs-expression, and anchor rules, and the §2.2 chain, to its transient §2 anchors.

Before P01, open the [Executor Blueprint Intake and Per-Page Decision Chain](../../../executor-blueprint-chain.md) with `muse.read` and keep it in context through authoring. It is the authority for §2.1–§2.2. In brief:

- **Binding vs realization**: content, `Relationships`, roster, `page_rhythm`, resources, routing keys, core fonts, palette/spacing/icon anchors, crop boundaries, and `(binding)` fields bind; carrier mix, geometry, composition, icon choice, sparse garnish are Executor-owned. Missing material stops/returns upstream — never search, generate, download, sync, invent, substitute. Planning sketches adjust freely.
- **Content vs expression**: §IX wording adapts within the page (paraphrase, condense, regroup, switch form) but stays information-equivalent — never add a claim, move content across pages, or drop information to fit; sources are read only for `Fact IDs`/verification. One paragraph is one `<text>` frame with positioned `<tspan>` breaks.
- **Anchors**: icon pool, color derivation, spacing identity, font resolution, typography at anchor ±2 px, sparse display exception (≤2/deck; third returns upstream), outside-band recovery, decorative lettering as image + native title, listed images only, math per `native-formula.md`. Return upstream before a derived/accent identity becomes recurring/structural; never expand the lock to silence the checker.

### 2.2 Per-page decision chain

Run the nine steps in the Blueprint Chain detail file, in order, in active context, before each page's first coordinate: (1) communication trace, (2) reading-mode check, (3) topology decision (Mandatory), (4) layout rhythm, (5) carrier mix (Mandatory, before coordinates), (6) module line (Mandatory), (7) composition (style geometry, motif, and image composition as one decision), (8) geometry move (Mandatory), (9) coordinates and bounds. Each step is decided once; no artifact, no extra pass, no rereading while context is valid.

## 3. Execution Guidelines

Before P01, open the [Executor Execution Contract](../../../executor-execution-contract.md) with `muse.read` and keep it in context through authoring. It is the authority for §3 craft and checkpoints. In brief:

- Ordinary carriers stay ordinary, one treatment for peers; semantic geometry beats preset stacks; template frames restyled, preview effects never override styling. Fact IDs unchanged with source footnotes; scenario data visibly labeled; unstated frameworks labeled the deck's reading.
- **Technical contract**: each Slide-local body unit is a descriptive page-unique top-level `<g id>` with `data-pptx-bounds` (preset atoms: `data-pptx-frame`, no bounds; root background/scrim/decoration: `id` + `data-pptx-role`, no wrapper). Bounds = generous module zone (child-geometry union + margin; text baseline −0.85× to +0.35× size), recomputed after changes. Width estimated from the calibrated chars-per-100-px table (~5% margin); never trim wording to fit — expand/reflow/switch texture first. Template framework inherited only for `mirror|layout`.
- **Main-agent ownership**: the current main agent hand-writes every page SVG — never a sub-agent or slide-writing generator (except Image to PPTX text layers). Helpers print fragments only after role, operands, paint, and z-order are chosen.
- **Checkpoints**: sequential visual construction (chart markers; atomic native markers/metadata stamped before each gate, rerun after visible edits; presets by intent, one `render-batch`); route quality gates with consolidated repair (unfiltered checker, one fix pass, verify once, never defer past `finalize_svg.py`); notes afterwards only when enabled.
- **Mandatory — final carrier-receipt review**: after the final checker passes, open the [Executor Carrier-Receipt Review](../../../executor-carrier-receipt.md) with `muse.read` and run it against retained page jobs, resource roles, and geometry signatures; counts are not quotas; repair only contradictions, give every listed absence a written reason, rerun the final checker once.

### 3.0 Native Shape Selection

**Hard rule — contour before encoding**: choose the page-fit contour from the full native vocabulary ([`preset-shape-vocabulary.md`](./preset-shape-vocabulary.md)) before its authoring form; beyond rectangle/rounded rectangle/circle/ellipse/line, choose with [`native-shape-authoring.md`](./native-shape-authoring.md) in context. Those basics are preset contours even in short syntax; easier syntax never selects a contour. Every other contour comes from `preset_shape_svg.py`, never plain paths or fake rectangles. No Design Spec selection, scorer, or inventory gates this choice.

**Materialization tiers** ([`native-shape-authoring.md`](./native-shape-authoring.md) §1): exporter-mapped ordinary primitive → the primitive; any other preset contour → helper fragment; straight relationship → `<line>`; stock bend/curve → `bentConnector*`/`curvedConnector*` preset (both export unconnected); page-level system → independent siblings; contour that must merge/cut/fragment → `shape_boolean_svg.py`; geometry none of those express → ordinary path/polygon. A directional solid object is a `shape` preset such as `rightArrow` or `chevron`; `actionButton*` presets are geometry only.

**Hard rule — freeform is the last tier**: before hand-authoring a stock-looking `<path>`/`<polygon>`, complete contour selection, simplest exact materialization, independent composition, and the Boolean gate. Avoiding a helper or drawing faster is not an exception. Data-defined geometry and a genuinely locked organic/hand-drawn contour qualify by semantics. This applies only while drawing a new object; export never scans or upgrades ordinary SVG.

**Hard rule — helper-written metadata and scope**: `data-pptx-authoring`, `data-pptx-prst`, `data-pptx-frame`, adjustment metadata, and registry paths are written only by the preset helper (hand-written values fail the checker). Rerun it when geometry or paint changes; never edit a direct path. Both helpers print only stdout fragment(s): read and insert each through the normal page edit, never redirect, loop, or batch output into `svg_output/`.

**SVG file naming**: `<index>_<page_name>.svg` with one roster-wide zero-padded width (`01_cover.svg` … `12_end.svg`, or `001_cover.svg` … `120_end.svg`), matching deck language and page title.

## 4. Icon Usage

Draw only from the prepared project-local pool ([icon README](../templates/icons/README.md)): any SVG under `<project_path>/icons/<lib>/`. Resolve only complete case-sensitive `library/name` references (`tabler-outline/award`, never `Award`), no global/template fallback.

```xml
<use data-icon="chunk-filled/home" x="100" y="200" width="48" height="48" fill="#005587"/>
<use data-icon="simple-icons/github" x="100" y="200" width="48" height="48" fill="#181717"/>
<use data-icon="tabler-outline/home" x="100" y="200" width="48" height="48" fill="#005587" stroke-width="2"/>
```

**Hard rule — color and stroke**: always `fill="#HEX"` on `<use data-icon>`, never `stroke` or `fill="none"`, even for stroke libraries. `stroke-width` (`tabler-outline` only) is `1.5`, `2`, or `3`. A declared `spec_lock.md icons.stroke_width` applies deck-wide, and new authoring declares it. A legacy stroke-library lock without it uses `2` with one warning.

**Missing project-local icon** (`test -f "<project_path>/icons/<lib>/<name>.svg"`) → return to Strategist's preparation / `icon_sync.py` gate. Executor never searches the global library, picks an alternative, or copies a candidate. Icons may be combined freely across namespaces and styles, but Executor may not acquire a new one or treat a globally resolvable file as prepared.

## 5. Font Usage

Typography (Default: `spec_lock.md`; Quick: transient §2 anchor) resolves `<role>_family` → `title_family`/`body_family` → legacy `font_family`; sparse accents follow §2.1. Under [`native-formula.md`](./native-formula.md), blocks use marker style and inline math inherits size and solid fill, exporting in Cambria Math with the project text language.

**Default — locked-stack realization** (may vary treatment): express the Design Spec Character Reference through scale, weight, spacing, color, and composition while keeping the locked family. Put the common stack on root `<svg>`, omit matching descendants, override at the nearest clear `<g>`, `<text>`, or `<tspan>`.

**Hard rule — target faces**: every `font-family` stack names faces installed or approved on the delivery target ([`shared-standards-core.md`](./shared-standards-core.md) §4.1); export takes the first named Latin face and the first named CJK face. **Missing `typography.font_family`** → stop and return to Generate Step 4 / [`strategist.md`](./strategist.md) §6.2; never infer a stack from `design_spec.md`.

## 6. Completion and Export (Default only)

After every page passes the final quality check, load [`executor-notes.md`](./executor-notes.md) only when the effective Speaker Notes outcome in `design_spec.md §I` is enabled, then proceed to the route's conditional motion handling and [`generate-pptx.md`](../workflows/generate-pptx.md) Step 7, which owns post-processing and export.

## Detail Files

- [`executor-blueprint-chain.md`](../../../executor-blueprint-chain.md) — §2.1 binding/content-vs-expression/anchors and the §2.2 nine-step per-page decision chain. Open with `muse.read` before P01 and keep in context through authoring.
- [`executor-execution-contract.md`](../../../executor-execution-contract.md) — §3 composition craft, fact provenance, grouping/bounds/width technical contract, main-agent ownership, phased checkpoints and gate repair discipline. Open with `muse.read` before P01 and keep in context through authoring.
- [`executor-expression-reference.md`](../../../executor-expression-reference.md) — everyday device menu, layout structures/canvas dimensions, page recipes, image composition families, visual-job router, everyday effects defaults and SVG defs block. Open with `muse.read` before composing pages, and when a page's visual job is unclear.
- [`executor-carrier-receipt.md`](../../../executor-carrier-receipt.md) — final carrier-receipt contradiction repairs, absence-reason list, and preset-family table. Open with `muse.read` after the final checker passes, before declaring pages complete.
