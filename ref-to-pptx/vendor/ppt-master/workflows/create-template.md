---
description: Create Template entry workflow and shared contract for the Create Brand, Create Style, Create Layout, and Create Deck sub-workflows.
---

# Create Template Workflow

> **Fixed entry**: template creation always enters **Create Template**, selects exactly one child ([`create-brand.md`](./create-template/create-brand.md), [`create-style.md`](./create-template/create-style.md), [`create-layout.md`](./create-template/create-layout.md), [`create-deck.md`](./create-template/create-deck.md)), and owns their shared contract. Layout/Deck invoke [Template_Designer](../references/template-designer.md). Tool behavior is in [`template-tools.md`](../scripts/docs/template-tools.md).

Create one reusable template workspace under the global library (default) or `projects/` from one or more reference channels or a direct brief, then dispatch to one child.

| Scope | `<template_workspace>` | `<design_spec_path>` | Registration |
|---|---|---|---|
| `library` (default) | `skills/ppt-master/templates/<kind_dir>/<template_id>/` | `templates/design_spec.md` | `register_template.py` against the kind index |
| `project` | `<target_project>/` (initialized by `project_manager.py init`) | `templates/design_spec.<kind>.<id>.md` (kind/id equal frontmatter `kind` / `<kind>_id`) | None; ordinary explicit workspace whose `templates/` may accumulate one Brand, Style, Layout, and Deck over separate runs — Layout owns the active roster when both coexist, Deck keeps identity/application context |

**Hard rule — one workspace routing contract**: scope changes the parent path, spec filename, and registration — never the spec schema or asset routes. Do not maintain a library-only flat package or project-only thin-bundle branch.

| Directory | Rule |
|---|---|
| `templates/` | Required in both scopes |
| `images/` | Optional; every bitmap; SVG href `../images/<name>` |
| `icons/imported/` | Optional; one canonical copy of each imported decoration vector |
| `exports/` | Conditional; review evidence, required for multi-Master templates, Git-ignored in the library, never consumed by application |

Never create an optional directory/placeholder for an empty path; leave pre-existing empty scaffolding untouched, omit from completion. Style contributes only its spec.

**Boundaries**: never fill content into a PPTX, add Master/Layout structure to an existing PPTX/SVG, or output the final deck. The authored workspace root returns to [`generate-pptx`](./generate-pptx.md) Step 3 as an exact candidate (project-scoped for its own project: consumed in place). Page images becoming final editable slides use [`image-to-pptx.md`](./profiles/image-to-pptx.md).

## Child Workflow Dispatch

| Child | Select when | Library output | Exclusive responsibility |
|---|---|---|---|
| Create Brand | Reuse identity only: colors, typography, logo, voice, icon style | `templates/brands/<brand_id>/` | Identity-only spec; no SVG roster |
| Create Style | Communication method + visual direction, no identity truth/prototypes | `templates/styles/<style_id>/` | Method, page-role vocabulary, evidence expression, visual defaults, image/icon direction, advisory review focus; no roster |
| Create Layout | Brand-neutral structural skeleton, no recurring application | `templates/layouts/<layout_id>/` | Canvas, page grammar, semantic text roles, Master/Layout/slot contract, SVG roster; no identity/application |
| Create Deck | Reuse a branded structural system or a recurring application | `templates/decks/<deck_id>/` | Descriptive application context, integrated identity/structure, SVG roster |

A complete source PPTX does not determine the kind — classify only stable reusable rules: one organisation's "layout and style" for a recurring deck is Deck; neutral skeleton alone Layout; method without identity/roster Style; identity alone Brand. Ask one discriminator only if genuinely ambiguous. Once selected, never reopen kind selection in the child's gate, execute two children for one workspace, or blend schemas. Model: [`templates/README.md`](../templates/README.md); application: [`apply-template-workspace`](./stages/apply-template-workspace.md).

## Process Overview

```
Reference Bundle Intake & Analysis → Fact-Based Brief Proposal → User Confirmation Gate → Preflight + Invoke Selected Child → Validate Child Output → [Prototype Review Round: Layout/Deck] → [Review PPTX: optional for one Master, required for multi-Master] → [Register Library Index] → Output
```

**No final template directory, template SVG, or Design Spec may be written until `[TEMPLATE_BRIEF_CONFIRMED]` is emitted in Step 3.** Reference-analysis intermediates (import workspaces under `/tmp/`) are not subject to this gate.

---

## Step 1: Reference Bundle Intake & Analysis

Read [`create-template-intake.md`](../../../create-template-intake.md) first (1A–1E per-type rules, basic-norm extraction).

Run every applicable branch; analysis only. Brand/Style follow child analysis rules, never page-topology merely because the reference is PPTX/PDF.

| Type | Supplied | Tool / read path | Strategies the evidence supports |
|---|---|---|---|
| **A** `.pptx` | A `.pptx` path | `pptx_template_import.py` → import workspace ([`template-tools.md`](../scripts/docs/template-tools.md)) | `standard` / `fidelity` / `mirror` |
| **B** SVG assets | `projects/<x>/svg_output/`, workspace root, or loose `.svg` folder | Throwaway generic IR bundle for authored modes; companion specs; existing template only via exact root `apply_template.py` | `standard` / `fidelity` |
| **C** Images / visuals | PNG/JPG/WebP, screenshots, moodboards, PDF pages | `ls` + `Read` each visual (multimodal) | `standard` only by itself |
| **D** Text / document / website / assets | Direct text, MD/TXT, DOCX/PDF/HTML/URL, manuals, logo/icon/font assets | Direct text as-is; documents/URLs via `source_to_md.py` to a temp workspace; inventory assets | `standard` only by itself |
| **E** Nothing | A request with no source and no substantive brief | Skip analysis; collect every Required value in Steps 2–3 | `standard` only |

**Bundle rules**: `standard` may combine every confirmed channel — never force one type. Derive the strategy from intent plus evidence; never ask the user to choose labels. Keep facts, decisions, and suggestions distinct; surface contradictions in Step 2. Supplemental inputs may explain a `mirror` source but cannot alter its graph/visuals.

| Strategy | Evidence needed | Authoring |
|---|---|---|
| `standard` | Any channel; C/D/E supplement, never native topology | Review all structure; compact source-aligned roster, one Slide prototype per retained Layout |
| `fidelity` | A/B page evidence | Review all structure; broader source-aligned roster, one Slide prototype per retained Layout |
| `mirror` | A only | Publish importer output via the [tool path](../scripts/docs/template-tools.md#mirror-publication); model decides reuse, asset adoption, spec judgment. Layout mirror requires brand/application-neutral evidence |

Future decks need not keep source page count/order.

---

## Step 2: Fact-Based Brief Proposal

Read [`create-template-brief.md`](../../../create-template-brief.md) first (labels, must-show fields, items to surface, frontmatter persistence).

Compose one concise proposal in the user's language, every material value labelled, one recommended plan — never a menu of modes/fidelity/checklists; map "restore it as-is" / "extract a reusable master and layouts" / "keep the style but redesign it" (any language) directly into the plan. Follow up only when a missing decision would materially change the artifact. Technical IDs only in a compact audit note.

---

## Step 3: User Confirmation Gate

**MANDATORY gate — blocks Steps 4+.** Echo the finalized brief in one message, then emit `[TEMPLATE_BRIEF_CONFIRMED]` on its own line. Silently inferring from files/text/IDE file/prior conversation is a route violation; even a complete source only informs the brief. If the user explicitly delegated confirmation, decide open items yourself, record each decision + reason in brief and completion summary, emit the marker — never fabricate a reply ([`confirm-surface.md`](../references/confirm-surface.md) §1). Every gate-table condition in [`create-template-brief.md`](../../../create-template-brief.md) must hold first.

---

## Step 4: Preflight Output + Invoke the Selected Child

> Precondition: `[TEMPLATE_BRIEF_CONFIRMED]`. Read the Step 4 sections of [`create-template-authoring-validation.md`](../../../create-template-authoring-validation.md) first (package per type, mirror detail, expected outputs, placeholder defaults).

**Workspace resolution**: resolve `<template_workspace>` from scope (`skills/ppt-master/templates/<kind_dir>/<template_id>` or `<target_project>`), `mkdir -p "$template_workspace/templates"`, optional roots only for a real asset. Normally `<authoring_workspace>` = `<template_workspace>`. If the project already has the other structural kind, author in an isolated project-shaped root through validation/preview, then install spec at `<installed_design_spec_path>` and assets atomically (Layout replaces the Deck roster; Deck beside Layout installs no structural payload); delete staging only after the final root passes.

**Preflight (atomic, parent-level, before any final write)**: any failure aborts before writing anything; never overwrite an unrelated name conflict.

| Check | Rule |
|---|---|
| Paths | Resolve `<design_spec_path>` and every destination |
| `library` | Confirm `templates/` is empty |
| `project` | Reject a bare `design_spec.md`, an existing spec of the selected kind, or an invalid qualified-name set (distinct kinds coexist; Layout owns structure when present; adding Layout beside Deck replaces the Deck structural payload only after isolated validation) |
| Assets | Resolve every bitmap and vector filename and confirm nothing overwrites an existing file in `images/` or `icons/imported/` |
| Review PPTX | Check its destination when requested or multi-Master |

**Create Brand / Create Style branch**: continue in the child's §3 with the confirmed brief and resolved paths, then return to that child's branch in Step 5 — no Template_Designer, no SVG, no structure.

**Create Layout / Create Deck branch**: switch to Template_Designer with `<template_workspace>` bound to `<authoring_workspace>`, `<design_spec_path>`, the Step 3 brief, and the Step 1 analysis bundle.

**Mandatory — authored construction bundle**: as soon as the strategy resolves to `standard` or `fidelity`, and before selecting any contour, read [`native-shape-authoring.md`](../references/native-shape-authoring.md) and [`preset-shape-vocabulary.md`](../references/preset-shape-vocabulary.md) completely; never load them for `mirror`.

| Mode | Final SVG authority | Structure behavior |
|---|---|---|
| `standard` / `fidelity` | Newly authored SVGs from the brief and complete source evidence | Author a compact or broader useful Master/Layout/slot system; never retain identities merely because they exist. Use the compact canonical `<g>` from `preset_shape_svg.py` when one registered preset expresses one object (paint from the brief and spec; add only the registered structural attributes after insertion; geometry or paint changes require a new render); Template_Designer decides any `shape_boolean_svg.py` use under [`native-shape-authoring.md`](../references/native-shape-authoring.md) §6 |
| `mirror` | Unchanged Type-A importer workspace | Run the [publication chain](../scripts/docs/template-tools.md#mirror-publication) into a workspace with no existing roster; the materializer writes the factual Design Spec skeleton and Template_Designer completes its TODOs before registration; the model completes Design Spec judgment and reports source limitations |

**Hard rule — multi-Master package boundary**: more than one Master is valid only when `mirror` preserves a source graph or an authored template intentionally defines distinct reusable design families — never one Master per Layout or equivalent duplicates. Every Master owns at least one emitted Layout and every Layout is selected by at least one prototype.

| Owner | Owns |
|---|---|
| SVG authors | The semantic roster, parentage, picker names, atoms, and slots |
| Exporter | OOXML cloning, Theme isolation (one Theme part per Master — two Masters never resolve to the same `ppt/theme/themeN.xml`), `p14:creationId` uniqueness, numeric registration, and relationship registration |

Never encode package repair in SVGs. Do not package `native_structure.json` or `source.pptx` as template inputs.

**Sprite sheets**: nested `<svg viewBox>` wrappers around `<image width="1" height="1">` are load-bearing crop geometry — preserve exact crop/placement, never flatten. Pixel aspect ≠ on-page aspect means sprite.

---

## Step 5: Validate Template Assets

**Create Brand / Create Style**: run the child's §4 checklist and `svg_quality_checker.py "<template_workspace>/templates" --template-mode --canonical-authoring` in both scopes (it detects the kind and validates the roster-free contract); in `library` add `register_template.py <id> --kind brand|style --dry-run`. Then skip the rest of this step and Step 6. Style Review Focus is advisory only and never activates visual review.

**Create Layout / Create Deck**: `<template_source>` is the active authoring root's `templates/`. `ls` it and the `images/` / `icons/` roots, then run read-only validation (Template_Designer writes canonical compact SVG directly; mirror normalizes in memory; authored-preset and native record frames stay unchanged):

```bash
python3 skills/ppt-master/scripts/svg_quality_checker.py "<template_source>" --template-mode --canonical-authoring --format <canvas_format>
```

Checker behavior: [`template-tools.md`](../scripts/docs/template-tools.md#svg_quality_checkerpy---template-mode); it validates the authoring contract, Step 6 verifies Theme/package IDs/registrations. Every Step 5 checklist row in [`create-template-authoring-validation.md`](../../../create-template-authoring-validation.md) must pass.

**Hard gate**: no review PPTX, registration, staged install, or handoff until it passes; after a staged install rerun the checker on final `<target_project>/templates/`. One-Master may skip Step 6 if no review requested; multi-Master must pass Step 6 before registration/completion.

### Step 5.1: Prototype Review Round

Layout/Deck only; Brand and Style skip it. Follow the Step 5.1 section of [`create-template-authoring-validation.md`](../../../create-template-authoring-validation.md) (roster presentation, feedback/return triggers, delegated self-review) before Step 7.

---

## Step 6: Template Review PPTX and Multi-Master Package Gate

**Trigger — Layout/Deck only**: a requested PowerPoint review file, or a validated roster declaring more than one unique Master key (required even without a request). Brand and Style always skip it.

```bash
python3 skills/ppt-master/scripts/template_preview_pptx.py "<authoring_workspace>"            # exports/<template_id>_template_preview.pptx
python3 skills/ppt-master/scripts/template_preview_pptx.py "<authoring_workspace>" --native-charts-and-tables -o "<authoring_workspace>/exports/<template_id>_template_preview_native.pptx"   # explicit native review; typed chart/table slots already compile natively in the default run
python3 skills/ppt-master/scripts/template_preview_pptx.py "<authoring_workspace>" --force    # intentional replacement after a fix
```

Copy a requested/required review artifact into the target project's `exports/` during a staged install. Every Step 6 validation row in [`create-template-authoring-validation.md`](../../../create-template-authoring-validation.md) is a hard gate for the artifact.

A multi-Master failure blocks registration and completion; an unrequested one-Master preview failure does not block a workspace that passed Step 5.

---

## Step 7: Register Template in Library Index (Library Scope Only)

| Scope | Action |
|---|---|
| `library` | After Step 5.1 (and Step 6 when requested or required), run `python3 skills/ppt-master/scripts/register_template.py <template_id> --kind brand\|style\|deck\|layout`; it derives the entry from the spec frontmatter (preferred) or prose plus the actual `templates/*.svg` roster and updates that kind's `*_index.json` — the complete discovery source for Default Stage-1 controls and chat listing (neither scans directories) |
| `project` | Skip the registrar, edit no index or README, and report `Not registered (project workspace)` |

An exact unregistered root (user-supplied or handed off) is an `explicit` candidate, preselected only as sole root; one matching a registered canonical root may display as `library`; bare names never resolve. Frontmatter examples: child workflows; `--rebuild-all` rebuilds a kind index after many spec edits.

---

## Step 8: Output Confirmation

Report with the exact template in [`create-template-authoring-validation.md`](../../../create-template-authoring-validation.md), including its Brand/Style N/A lines and handoff rule.

---

## Notes

1. Layout/Deck load [`shared-standards-core.md`](../references/shared-standards-core.md) + [`pptx-structure-interface.md`](../references/pptx-structure-interface.md), plus [`svg-effects.md`](../references/svg-effects.md) only if used; Brand/Style load none. Never restate these in a spec.
2. Deck SVGs use the spec's §II Color Scheme; Layout owns no identity colors; Style owns only overrideable defaults.
3. Theme/Master/Layout/Placeholder are compiled objects, not kinds: Layout topology/placement, Brand identity/assets, Style direction, Deck application context.
4. Placeholders use `{{}}` with the canonical names in [template-designer.md §4](../references/template-designer.md#4-placeholder-reference-canonical-convention-overridable-per-template), overridden per template through `placeholders:` frontmatter.
5. Library templates are discoverable only after Step 7; project workspaces stay out of the catalog as exact `explicit` roots. Stage 1 confirms communication plus free/template use together; only a non-free confirmed selection installs a workspace before Stage 2.

## Detail Files

- `~/workspace/custom-skills/ref-to-pptx/create-template-intake.md` — Step 1 per-type intake rules (1A–1E): `.pptx` import, complex-SVG picture normalization, read order, mirror gate, mandatory basic-norm extraction, SVG/image/text reference handling, provenance. Open with `muse.read` before analysing any reference bundle.
- `~/workspace/custom-skills/ref-to-pptx/create-template-brief.md` — Step 2 provenance labels, must-show fields, items to surface, spec-frontmatter persistence, and the Step 3 gate-condition table. Open with `muse.read` before composing the brief and again before emitting `[TEMPLATE_BRIEF_CONFIRMED]`.
- `~/workspace/custom-skills/ref-to-pptx/create-template-authoring-validation.md` — Step 4 package passed to Template_Designer, mirror-publication detail, expected outputs and placeholder defaults; Step 5 validation checklist and Step 5.1 prototype review; Step 6 review-PPTX validation table; Step 8 completion template and handoff. Open with `muse.read` before invoking Template_Designer, validating, generating a review PPTX, or reporting completion.
