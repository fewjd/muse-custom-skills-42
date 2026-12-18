# Image Generator — Manifest Example and Execution Mechanics

Detail for [`image-generator.md`](./vendor/ppt-master/references/image-generator.md) §6–§7. Open when writing `image_prompts.json`, running Path A or Path B, handing off Offline Manual work, or recovering from exhausted automation. The path-selection table stays in the main document.

## Manifest example (§6)

Write `project/images/image_prompts.json`:

```json
{
  "project": "{project_name}",
  "generated_at": "{ISO-8601 date}",
  "deck_rendering": "vector-illustration",
  "color_scheme": {
    "background": "#FFFFFF", "secondary_bg": "#F8F9FA",
    "primary": "#1E3A5F", "accent": "#D4AF37",
    "secondary_accent": "#4A7BB5", "body_text": "#1D2430"
  },
  "items": [
    {
      "filename": "cover_bg.jpg",
      "purpose": "Cover background (Slide 01)",
      "page_role": "hero_page",
      "text_policy": "none",
      "aspect_ratio": "16:9",
      "image_size": "2K",
      "prompt": "{fully assembled paragraph per §4 — Primitive D for an atmospheric cover}",
      "alt_text": "Modern tech abstract background with deep blue gradient and digital waves",
      "status": "Pending"
    },
    {
      "filename": "framework_p05.jpg",
      "purpose": "Methodology framework (Slide 05)",
      "type": "framework",
      "page_role": "local",
      "text_policy": "none",
      "aspect_ratio": "4:3",
      "image_size": "1K",
      "prompt": "{fully assembled paragraph per §4}",
      "status": "Pending"
    }
  ]
}
```


## Manifest field rules (§6)

Required per item: `filename` (with extension, from the resource authority), `page_role` (`local` default or `hero_page`), `text_policy` (`none` or `embedded`, judged per image under §5.3), `aspect_ratio`, `prompt` (the assembled paragraph), and `status` (`Pending` initially; the CLI writes `Generated` / `Failed` / `Needs-Manual`). `deck_rendering` and `color_scheme` are the one rendering and core color anchors shared by every item — no separate image palette.

- `items[].type` (optional): one of the 11 internal-composition types for a local structural infographic when a template genuinely fits; omitted for §4.1 E prose, `hero_page`, sheets, and single-subject/portrait.
- `items[].aspect_ratio`: any positive `W:H` (e.g. `16:9`, `4:1`, `1.85:1`) derived from the placement, never narrowed to a backend. The backend outputs the nearest size its model allows and the manifest keeps this value; Executor fits the actual image through the crop policy, and a sheet is sliced from its actual size.
- `items[].image_size` (optional): `512px` / `1K` / `2K` / `4K` — a pixel tier (long edge about 1024 / 2048 / 4096 px), not an exact size: the smallest tier whose long edge covers 1.5–2× the planned display long edge, so a full-bleed 1280 px hero takes `2K`; the backend sets the exact pixels.
- `items[].model` (optional): per-item backend model override. `items[].alt_text` (optional): short caption.
- `items[].slice_grid` / `items[].slice_names` (for a placeable-element sheet): exact `RxC` and the comma-separated basenames (`rows*cols` unique outputs) for `slice_images.py`; slice basenames are unique across the manifest, so re-cutting part of a sheet rewrites the parent's `slice_names` (and grid) rather than adding a second item with the same names.

## Path A — `image_gen.py --manifest` (§7)

```bash
python3 scripts/image_gen.py --manifest project/images/image_prompts.json --output project/images
```

Validates the file behind every `Generated` row before skipping it, iterates retryable rows with bounded concurrency, and writes each status atomically. Interrupting is safe (completed items stay `Generated`), and `--render-md` refreshes the Markdown sidecar after an interruption. Backend selection, `.env` lookup order, provider keys, and the OpenAI-compatible knobs: [`image.md`](./vendor/ppt-master/scripts/docs/image.md). The single-image form `image_gen.py "prompt" --filename …` remains for ad-hoc re-rolls. Backends return their own native resolutions: backfill the actual pixels into `Dimensions`; never upscale. Extra source pixels are not a reason for a prepared derivative — export sizes delivered media (`svg_to_pptx.py --image-sizing`).

## Path B — host-native image tool (§7)

Automatic when `IMAGE_BACKEND` is unset or Path A failed and the host (Codex, Antigravity, Claude Code, similar) offers an image tool; the user may also name it explicitly. Prompts come from `items[].prompt`. Never run `image_gen.py --manifest` here, but still run `python3 scripts/image_gen.py --render-md project/images/image_prompts.json` for the sidecar. Batch a few rows at a time (~3–4) when the host runs tools in parallel, serially otherwise. Outputs land at the resource-list filename. Hosts with fixed native resolutions generate at the closest size and backfill the actual pixels into `Dimensions`; never upscale to fake a size (display-side upscaling up to ~1.3× is a non-blocking warning). Mark each item `Generated` as its file lands.

## Offline Manual Mode (§7)

Entered only after Default confirmed `manual` (Stage 2 or the recovery decision) or an explicit Quick instruction — never asked again inside acquisition. Verify the manifest, set `status: "Needs-Manual"` on every affected item ([`image-base.md`](./vendor/ppt-master/references/image-base.md) §3), and print one consolidated handoff: filenames, the `images/image_prompts.md` paste-ready blocks (or `items[].prompt`), the exact target `project/images/<filename>`, and the continuation.

| Runtime | Continuation |
|---|---|
| Default | Draws dashed placeholders and blocks every Step 7 export command until files are validated and placeholders replaced |
| Quick | Blocks direct export until every required row is validated and reconciled to `Generated`, and only while the original context survives (otherwise a clean run) |

### Default exhausted-automation decision

When required rows stay unresolved after the confirmed path or `auto`'s A → B, keep them `Failed`, pause once with one consolidated list (filenames, prompts, attempted paths, concrete errors), and ask for exactly one outcome. Never create `Needs-Manual` before manual fulfillment is confirmed.

| Outcome | Action |
|---|---|
| **Repair and retry** | The same confirmed path; `auto` keeps A → B; a repeat failure returns here with the new error |
| **Generate manually** | Record `AI Image Acquisition Path: manual` in `design_spec.md §I`, mark rows `Needs-Manual`, hand off, author up to the Step 7 readiness gate |
| **Cancel the affected AI images** | Return to Step 4 as a post-confirmation override, remove the `ai` and dependent `slice` rows, revise their §IX jobs and lock rows to native text/SVG or confirmed non-AI sources, set the path `not applicable` when no AI rows remain; never add a new source or drop required content |

### Quick exhausted-automation no-AI replan

Do not ask and do not enter Offline Manual. Retain the filename, attempted path, concrete error, and replacement carrier for the completion report. Remove the `ai` row, its dependent `slice` rows, and the manifest item; re-render `image_prompts.md` when other items remain, otherwise delete both manifest files. Carry the communication job with native text/SVG or prepared non-AI assets; add no other source. Retaining AI imagery means repairing capability and a new Quick run.

