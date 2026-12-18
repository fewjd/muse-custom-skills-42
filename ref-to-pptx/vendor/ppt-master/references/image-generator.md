> See [`image-base.md`](./image-base.md) for the common framework. For the web sourcing path, see [`image-searcher.md`](./image-searcher.md).

# Image_Generator Reference

**AI image generation path**: turn each active `Acquire Via: ai` row into one prose prompt, generate into `project/images/`, and derive `slice` elements from illustration/icon/lettering sheets.

**Trigger**: the Default resource list contains `Acquire Via: ai` or `slice`, or Quick has resolved a required AI/sliced image in active context.

## 1. Core Principle

Pick the `page_role` and `text_policy` that make the page work; the rest inside the bitmap is the AI's judgment — no mandated padding, type-locked text policy, or scenario whitelist.

- `page_role: local` — composed by SVG within the page (boxed, unboxed, chrome, or the dominant non-full-canvas visual); SVG owns geometry and carrier combination.
- `page_role: hero_page` — the page's main voice (cover, chapter divider, mood transition, single-number hero, closing quote); SVG above may be minimal or empty.
- `text_policy: none` — no text inside the image. `embedded` — stable text as artwork: decorative lettering, wordmarks, hand-lettered words, figure-internal labels.

**Hard rules**: one `deck_rendering` and the same core deck color anchors for every image; HEX codes and color names are rendering guidance, never visible text; long copy, data points, bullet lists, and quotes stay in SVG; in-image text only for words that will never need editing (one in-image word costs a regeneration, one SVG word a keystroke); one coherent prose paragraph, not tag soup.

## 2. Style and Composition Inputs

- **Rendering** — visual style family (vector / sketch-notes / 3d-isometric / corporate-photo / …), fixed once per deck.
- **Deck colors** — background / primary / accent / secondary-accent / text anchors from `spec_lock.md colors` (Default, after Stage 2) or active-context decisions (Quick, before acquisition).
- **Type** — optional per-image recall for a local structural infographic's skeleton (infographic / flowchart / framework / matrix / cycle / funnel / pyramid / comparison / timeline / map / scene); omit when no template fits, for single-subject/portrait, and for `hero_page`.

Color: background/secondary background dominate, primary carries main forms, accents stay scarce; context-justified lighting/material/tint transitions are fine, an unrelated image-only palette never is.

**Hard rule — on-demand loading**: read [`image-renderings/_index.md`](./image-renderings/_index.md) and [`image-type-templates/_index.md`](./image-type-templates/_index.md) once at role entry; then only the selected preset rendering file, the exact custom references, and the type files actually used. Never glob a subdirectory.

## 3. Workflow

1. Load the indices above.
2. Resolve deck rendering + colors (below); read the single resolved rendering file (80–120-word style paragraph plus two fewshots).
3. Per image, resolve type (below) and assemble one paragraph: rendering style, deck color behavior, type layout or composition prose, `Reference` intent as concrete visual nouns, container note, §5 hard rules.
4. Write the manifest (§6) and execute the selected path (§7) — Default's confirmed path, Quick's explicit path or `auto`, without asking.

**Rendering and color resolution**: Default reads `image_rendering` and role HEX from `spec_lock.md colors` (identity anchors, not a second user-facing choice); Quick resolves one set in context and writes it to `image_prompts.json`. For `custom`, read every `image_rendering_references` file — one basis under `image_rendering_behavior`, or synthesize several by their stated contributions; none → behavior alone; never infer adjacent references. If an existing lock lacks `image_rendering` ([`failure-recovery.md`](../workflows/governance/failure-recovery.md) §2), infer it from `design_spec.md d. Style` plus the intended image jobs against the complete catalog, keep the color rows as anchors, sanity-check against `icons.library`, choose the strongest fit without presenting a choice, and print "spec_lock.md has no `image_rendering`—inferring `<X>` from design_spec; image colors still use the locked deck roles."; stop for lock repair if the inference lands on `custom` or the value is empty/invalid. An absent lock outside Quick stops at Generate Step 5.

**Per-image resolution** (explicit rows bind; Quick resolves omissions): never copy `Image pattern` into the prompt — carry the `Reference` / §IX / context composition contract (subject/quiet zones, boundary/direction, overlap/seam, share) without inventing layout. `page_role` defaults `local` (`hero_page` Strategist-explicit in Default; Quick may resolve it); `text_policy` defaults from `Purpose`/`Reference`/intent. Type: sheet omits `type` (§4.3); local structural infographic takes one of 11 types only on a real match, else §4.1 E; local single-subject/portrait A/B; `hero_page` A–E. Read a type file only when selected.

## 4. Prompt Assembly Template

```
[Rendering style paragraph — 80–120 words from the chosen rendering file].
[Deck color behavior — core anchors and any context-justified tonal treatment, e.g. "secondary background #F8F9FA provides the breathing field, primary #1E3A5F carries main forms, accent #D4AF37 marks one emphasis; subtle lighter/darker material transitions stay in the same visual family"].
[Composition — from the chosen type file or §4.1 prose].
[Subject — the row's Reference intent as concrete visual nouns].
[Container note — "composed as a {W}x{H}px image for {page_role} use", plus the owned composition contract when one exists. Reserve an SVG-overlay region for `hero_page`, or for `local` only when §VIII / §IX explicitly plans native labels, hotspots, lenses, or overlays there; otherwise an opaque local image reserves no interior space, and a transparent slice is an isolated element].
[Hard rules — §5].
```

Budget 150–300 words (embedded longer, backgrounds shorter). **Forbidden — tag soup** (`"modern, flat design, gradient, vibrant, professional, clean, 4K"`): model-average output; write one coherent scene.

### 4.1 No-type composition primitives

A/B describe a hero or a local single-subject region; C/D are hero-page compositions; E authors any custom composition, including a structural infographic no type template matches. Worked fewshots for A–D are in the prompt-examples detail file (see Detail Files).

- **A — single dominant subject**: one focal subject placed with intent (centered, thirds, slight offset), scaled to command the container, supporting context subordinate, a deliberate open side only when the page needs it.
- **B — single human subject (portrait)**: one person, frontal or three-quarter, head and upper body, eyes near the upper-third line, neutral or softly blurred background, comfortable headroom; figure treatment follows the rendering (§5.2).
- **C — typographic hero**: one large text element rendered as art with dominant weight, supporting visual subordinate; `text_policy: embedded`, and copy that must stay exact or editable goes to SVG instead (switch to D).
- **D — atmospheric backdrop** (`hero_page` only): gradients, subtle patterns, or restrained color blocks with no dominant subject, activity arranged so the planned SVG overlay region stays calm; a `local` image reserves only a named focal/quiet area.
- **E — custom**: when none of A–D fits, write the composition directly — 2–5 sentences stating subject count and layout structure concretely enough to execute; a primitive name alone is not a description.

### 4.2 Prompt depth — expand for subject-domain accuracy

**Hard rule**: for scientific, academic, engineering, medical, legal, or otherwise regulated figures, expand without a ceiling — 500–1000+ words is normal, and §4's budget is a routine-illustration default, never a cap. **Forbidden — pre-emptive shortening.** Name the field's visual conventions explicitly (e.g. chemistry: IUPAC atom colors, bond conventions, lattice type, Å / ps units, A/B/C subplot circles, view angle; biology: compartment colors, scale bars, organelle and staining conventions; physics: axis symbols, signature curve shapes, units, peak labeling; engineering: schematic notation, dimension callouts, section cuts) — illustrative, not an enumeration. Read `sources/` when uncertain.

### 4.3 Illustration sheets — one generation, many composable elements

A sheet generates compatible transparent **illustration**, **illustrated-icon**, or **decorative lettering** elements sharing rendering, deck-color treatment, and finish; SVG composes after slicing, and lettering is stable Layer 1 artwork, never page copy. Batch compatible elements by default; split for style, geometry, detail, quality, or semantic precision (group icons normally, lettering by letterform character and treatment not font name; a single element may use a keyed `1x1` sheet). Full-canvas or opaque images take the §4.1 path; several opaque photos for a multi-cell layout may share one sheet, sliced by `--grid` with `--inset` and no key color, `--trim`, or `--alpha`.

**Hard rules**: a sheet is a generation source, not a slide asset — never referenced from SVG, out of `spec_lock.md images` in Default, generation-only in Quick; only sliced element rows are placed. When a slice excludes a supporting surface, its complete visible geometry must stand alone against the key field; engraved/etched/debossed/inlaid/bas-relief treatments are valid only when their carrier belongs in the slice.

The sheet prompt is one `page_role: local` item (spot `text_policy: none`, lettering `embedded`) stating an invisible R×C grid from the target shape, each element centered in ~65% of its cell with ≥10% key-only margin every side, on one flat pure chroma key (`#00FF00`/`#0000FF`/`#FF0000`) whose hue is absent from every element/effect — split sheets when elements together carry all three hues. Full contract in the sheets detail file (Detail Files); open it before generating or slicing a sheet.

### 4.4 Registered reconstruction groups and shared plates

Use when a subject must cross native titles, panels, frames, cards, or shapes while the original scene stays behind it. Minimum group: a clean base (full canvas, removable elements removed, hidden background reconstructed) plus one subject/foreground layer (full canvas, RGBA); add a midground or further layers only for overlap or independent editing. Several mutually non-overlapping objects may share one plate.

**Mandatory — preserve registration**: derive every full-canvas member independently from the same canonical source, keeping canvas dimensions, pose, scale, position, lighting, and style; never trim or crop a registered output; record the shared source and group in the owning rows. Overlapping or differently ordered objects take separate layers; a shared output is valid only when every final object still becomes an independent picture.

For Image to PPTX, follow its §3 per-region decision and inspect every member and the recomposition. Procedure, prompt core, key choice, and commands are in the sheets detail file (Detail Files); open it before building a group or plate.

## 5. Global Hard Rules

Append these to every assembled prompt.

### 5.1 HEX is rendering guidance, not text

Append: *Color values (HEX codes like #1E3A5F) and color names are rendering guidance only — do NOT display HEX codes, color names, or palette labels as visible text anywhere in the image.*

### 5.2 Human depiction follows the selected rendering

Match facial detail, anatomy, texture, and realism to the rendering and the row's Reference. **Hard rule — likeness authorization**: never request an identifiable real-person or celebrity likeness unless the Reference explicitly names a user-authorized subject; generic or fictional people are free.

### 5.3 Text policy — two-layer ownership

Layer 1 is image-owned, baked into the raster: figure-internal annotations (axis labels, A/B/C markers, units, scale bars, panel labels), schematic module names, node labels, signal-path ids, and stable artistic lettering that *is* the visual. Layer 2 is SVG-owned editable `<text>`: authoritative titles, navigation, footer, body bullets, conclusion callouts, readable copy and captions.

`text_policy` controls only Layer 1, judged per image with no global bias. Triggers for `embedded` — paper-figure panel comparisons, textbook math/signal figures, discipline-convention schematics (`Self-Attention`, `FFN`, node ids), data figures with stable axes, typographic heroes (§4.1 C) — start at `embedded`, then apply the editability filter. Defaulting a whole `ai` list to `none` because "SVG can always overlay" is the failure mode this breaks. Cues: `none` → *"NO text of any kind anywhere in the image — no letters, numbers, signs, watermarks, labels, or written symbols."*; `embedded` → describe the exact characters, how they are rendered, and the treatment inside the scene.

**Hard rule — decide by editability, not model capability**: Layer 1 text can never be edited, corrected, searched, restyled, or reflowed. Stable artwork text may be Layer 1; anything that must stay exact, searchable, editable, or may be reworded is Layer 2 whatever `text_policy` says. Bake title-like wording only when the approved plan treats those exact characters as stable artwork; when the headline must stay editable, use Primitive D and overlay it.

**Hard rule — never pre-judge by script or length**: never push text to SVG, shorten a headline, or downgrade `embedded` to `none` assuming a script or long string "won't render"; a multi-word phrase or two-line lockup qualifies exactly as one word does. Name the exact characters literally; do not re-read the generated image to verify them. Exception — non-Latin lettering (`embedded` with CJK, Arabic, Indic, Thai, or other non-Latin characters): one look at the generated file is allowed, answering only whether the characters match the approved string exactly; a mismatch regenerates that item and never reopens selection or taste; after three regenerations that still miss the same character, stop — keep that mark as native text, record the fallback in the notes, and never explain it on the page.

**Controlled, deck-aligned artistic authorship** (high expression on user request or a confirmed direction): give the exact string, role, placement/background relationship, deck identity, relative weight, and energy; identity is glyph-native, literal topic motifs compete with the glyph, and a lettering-plus-illustration lockup needs an explicit request or confirmed direction. Full treatment rules are in the prompt-examples detail file (Detail Files).

**Font for in-image text** is a free description, not an enum (blackletter for heritage, hand-brushed for a manifesto, retro chrome for Y2K, art-deco for luxury, ribbon script for a zine). Echo the SVG body family only when stable lettering should read as the same family; the family-by-family wording is in the prompt-examples detail file (see Detail Files).

### 5.4 No brand names or trademarks in the subject

No identifiable logos, trademarks, or product likenesses unless the Reference explicitly names a real brand asset the user owns.

## 6. Manifest Schema

Write `project/images/image_prompts.json` with `project`, `generated_at` (ISO-8601), `deck_rendering`, `color_scheme`, and `items[]` (worked example in the manifest detail file, see Detail Files). Required per item: `filename` (with extension, from the resource authority), `page_role`, `text_policy`, `aspect_ratio`, `prompt`, `status` (`Pending` initially; the CLI writes `Generated` / `Failed` / `Needs-Manual`). `deck_rendering` and `color_scheme` are the one rendering and core color anchors shared by every item — no separate image palette.

Field-by-field rules (`type`, `aspect_ratio`, `image_size`, `model`, `alt_text`, `slice_grid`/`slice_names`) are in the manifest detail file (Detail Files) — open it when writing the manifest.

Legacy manifest spellings and their current readings: [`image.md`](../scripts/docs/image.md).

## 7. Generation Execution

Prerequisite: §3 complete and `images/image_prompts.json` validates. The manifest never implies `image_gen.py --manifest` runs — that is Path A only. Planning never inspects configuration or probes a provider; capability is resolved only here. Every mode outputs a file at `project/images/<filename>`.

| Recorded path | Resolution |
|---|---|
| Default `api` (from `AI Image Acquisition Path` in `design_spec.md §I`; never reopen `result.json`) | **Path A** `image_gen.py --manifest` |
| Default `host-native` | **Path B** host-native tool, skipping A even when `IMAGE_BACKEND` is configured |
| Default `manual`, or Quick explicitly `manual` | **Offline Manual** — user generates from `items[].prompt` and places files |
| Default `auto` | Path A when `IMAGE_BACKEND` is configured (two consecutive failures fall to B), then Path B if the host has a native tool; never Offline Manual by itself |
| Default missing row | Return to Step 4 recovery |
| Quick explicit `api` / `host-native` | That path |
| Quick otherwise | `auto` A → B without asking |

**Hard rule — no reopened selection**: a confirmed path that fails after its retry (retried once) never switches provider — Default enters the recovery decision, Quick applies its no-AI replan. On `auto`, two consecutive Path A failures fall to Path B without halting. If an alternate platform watermarks outputs (e.g. Gemini web), `scripts/gemini_watermark_remover.py` exists.

**Guardrails**: never claim an image exists without a file at its path; `Needs-Manual` only on confirmed/explicit manual fulfillment. A file permits `Generated`; exhausted Default automation stays `Failed` until retry succeeds or the user chooses repair/manual/cancel; exhausted Quick rows leave only via the no-AI replan (native/SVG or prepared non-AI assets, no other source). Mechanics and recovery procedures are in the manifest detail file (Detail Files).

## 8. Common Issues & Variant Workflow

Blank `Reference` on an existing AI row: use the declared inference from its non-empty `Purpose` (stop and repair if `Purpose` is blank too). That table and the unsatisfactory-image fix table are in the prompt-examples detail file (Detail Files); adjust the one dimension responsible, never rewrite the whole prompt.

**Variant workflow**: set the item's `status` back to `Pending`, update its `prompt` in place, rerun the same resolved path (Path A reprocesses only that item; Path B regenerates it; Manual re-renders the sidecar). For several stylistic tries append items with distinct filenames (`cover_bg_v2.jpg`).

## 9. Forbidden

- Prompts for `web` rows — those go through [`image-searcher.md`](./image-searcher.md)
- Brand names or HEX codes inside the subject description
- Mixing renderings or an unrelated image-only palette within one deck — `hero_page` is no exception
- Tag-soup prompts; globbing `image-renderings/*.md` or any subdirectory
- Placing an image without updating `image_prompts.json` `status` and the resource authority
- Embedding body copy, data points, bullet lists, or long quotes in an image

## Detail Files

- `~/workspace/custom-skills/ref-to-pptx/image-generator-sheets-and-registered-layers.md` — §4.3 sheet contract and §4.4 registered groups/plates in full. Open with `muse.read` before generating/slicing a sheet or building a group/plate.
- `~/workspace/custom-skills/ref-to-pptx/image-generator-manifest-and-execution.md` — §6 manifest example and field rules, §7 Path A/B mechanics, Offline Manual, and exhausted-automation procedures. Open with `muse.read` when writing the manifest, executing, or recovering.
- `~/workspace/custom-skills/ref-to-pptx/image-generator-prompt-examples-and-fixes.md` — §4.1 fewshots, §5.3 font-echo and authorship detail, §8 inference/fix tables. Open with `muse.read` for a worked example, font echo, or image fix.
