# Image Tools

> **Design boundary**: keep provider credentials explicit, keep in-pipeline
> acquisition manifest-driven, and treat external image references as authoring
> inputs while delivery writes self-contained SVG previews and native PPTX
> media.

Image tools cover prompt-based AI generation, web image search, image
inspection, and Gemini watermark removal. Native formula authoring belongs to
the SVG pipeline, not the image pipeline.

## Legacy standalone `latex_render.py`

This retained standalone utility renders a user-authored
`images/formula_manifest.json` to PNG. Neither Default nor Quick Generate
calls it, and new projects do not create formula manifests or formula images.
The supported generated-deck path authors a native formula marker in SVG and
lets `svg_to_pptx.py` compile its LaTeX payload to editable PowerPoint OMML.

```bash
python3 scripts/latex_render.py <project_path>
python3 scripts/latex_render.py <project_path> --dry-run
```

Use it only for an explicitly requested external raster workflow. It is not a
compatibility fallback for Keynote, WPS, LibreOffice, or another client.

## `image_gen.py`

The unified generation entry point and **Path A** API/proxy executor. Default Generate checks
`design_spec.md §I / AI Image Acquisition Path` before manifest mode: only
`api` / `auto` permits Path A; a missing or unknown value fails closed and
returns to Step 4 recovery. Quick Generate has no Design Spec: use the
explicit active-context path when supplied, otherwise `auto` selects the
A → B chain defined in
[`image-generator.md`](../../references/image-generator.md) §7 without asking;
exhausted automation triggers Quick's no-AI replan rather than Offline Manual.
In either profile, `host-native` uses the host image tool directly and an
explicit `manual` choice uses the read-only Markdown sidecar.

```bash
python3 scripts/image_gen.py "A modern futuristic workspace"
python3 scripts/image_gen.py "Abstract tech background" --aspect_ratio 16:9 --image_size 4K
python3 scripts/image_gen.py "Concept car" -o projects/demo/images
python3 scripts/image_gen.py --list-backends
python3 scripts/image_gen.py "A cat" --backend openai   # also minimax, qwen, zhipu, volcengine, tencent
```

Backends are Core / Extended / Experimental tiers (`--list-backends` is the
current list): Core for routine PPT work, Extended only for a specific model
style, Experimental opt-in.

`--aspect_ratio` and manifest `aspect_ratio` accept any positive `W:H`,
decimals included (`1.85:1`); only a malformed value fails before any request.
A ratio never fails a request: each backend outputs the nearest size its
model allows and prints `Ratio: requested … -> output …` when the output
differs by more than 1%; the manifest keeps the requested ratio and downstream
placement crops to it. Free width/height backends (OpenAI GPT Image 2/2.5,
MiniMax, Qwen, Volcengine, Zhipu, Tencent) keep their listed size for a listed
ratio and fit any other ratio/tier to the model's official limits (`fit_size`
in `backend_common.py`) at the tier's 1:1 pixel budget, clamping beyond the
maximum ratio. Fixed-ratio backends (Gemini, OpenRouter, fal, BFL, Ideogram,
Replicate, Stability, ModelScope, SiliconFlow) send their nearest listed
ratio. The default Gemini model, `gemini-nano-banana-2.1`, takes
`1:1 1:4 1:8 2:3 3:2 3:4 4:1 4:3 4:5 5:4 8:1 9:16 16:9 21:9` (including
extreme ratios, no `3:1`) at `1K/2K/4K`, but not `512px`.
`gemini-3.1-flash-image` retains the same ratios and also supports `512px`;
`gemini-2.5-flash-image` takes only
`1:1 2:3 3:2 3:4 4:3 4:5 5:4 9:16 16:9 21:9` at `1K`.

### Configuration

Configuration: process environment first, then the first `.env` in current
working directory, skill directory (e.g. `~/.agents/skills/ppt-master/.env`),
clone repo root, `~/.ppt-master/.env`. `image_search.py` shares this lookup,
so skill installs can keep provider keys in `~/.ppt-master/.env`.

`IMAGE_BACKEND` must always explicitly select the active backend, even with
multiple providers in one `.env`. Use provider-specific
`{PROVIDER}_API_KEY` / `_BASE_URL` / `_MODEL` only (e.g. `GEMINI_API_KEY`);
`IMAGE_API_KEY`, `IMAGE_MODEL`, and
`IMAGE_BASE_URL` are intentionally unsupported. Full per-backend list:
`.env.example` (clone) or `${SKILL_DIR}/.env.example` (skill install).
Per-provider `.env` examples (OpenAI and its compatible-provider knobs, Agnes
AI, MiniMax, Volcengine's non-interchangeable Ark/LAS gateways), OpenAI model
handling, and animated GIF output are in
[`image-tools-generation-backends.md`](../../../../image-tools-generation-backends.md).

### Manifest runner and legacy manifest spellings

Each item is written once in its filename's format, whatever the backend
returns (`.jpg` as JPEG quality 90, `.png` as PNG). The runner validates the
file behind every `Generated` row before skipping it, iterates retryable rows
with bounded adaptive concurrency, and writes each status atomically; missing
or corrupt files return to `Failed`, persistent rate limits end the run as
retryable `Failed`. Options: `--concurrency` (default `IMAGE_CONCURRENCY` or
3; halves on rate limit, min 1 — manifest backends return a rate limit at
once, so halving and the Retry-After pause act on the first 429; other
transient errors keep backend retries), `--image_size`, `--output`/`-o`,
`--backend`/`-b`, `--model`/`-m`, `--list-backends`. Interrupting is safe
(completed items stay `Generated`); the sidecar re-renders on completion, or
run `--render-md` after an interruption. Single-image
`image_gen.py "prompt" --filename …` remains for ad-hoc re-rolls.

**Compatibility**: legacy `type` values read as `background` → `hero_page` +
no type, `hero` → `hero_page` + Primitive A, `portrait` → `local` +
Primitive B, `typography` → `hero_page` + `embedded` + Primitive C; a missing
`page_role` is `local`, a missing `text_policy` is `none` (one aggregate
warning per manifest); an existing manifest lacking `deck_rendering` or an
item lacking `type` replays its assembled `prompt` verbatim without
reconstruction; a legacy `deck_style_anchor` or `deck_palette` never
overrides `deck_rendering` / `color_scheme`; legacy `page_role: full_page`
reads as `hero_page`.

## `slice_images.py`

Slice a contact sheet with `--grid RxC`, optionally naming the outputs with
`--names` or `--prefix` and choosing their directory with `--output`. All
outputs are checked before any slice is written. An output that resolves to
the source sheet or shares its file identity (including a hard link) is
rejected; choose different names, a prefix, or an output directory. Output
symlinks, including dangling links, are also rejected to preserve both the
link and its referent: remove the output symlink or choose a regular output
path before rerunning. Existing ordinary slices are overwritten, so rerunning
the same names refreshes the files used by the image manifest. Before
slicing, 16-bit grayscale is reduced to 8-bit by retaining each sample's high
byte (`0..65535` → `0..255`) before RGB/RGBA conversion, using the encoded bit
depth, never observed brightness; a PNG grayscale transparent sample is
matched at full depth before reducing the color values. A sheet that already
carries transparency (any pixel with alpha below 20, as an RGBA host or
`OPENAI_BACKGROUND=transparent` output) is cut on its own alpha: `--trim` and `--alpha` use it, `--bg` is
ignored, and `--strict-alpha` checks only for content reaching a cell edge.
Flat-key alpha recovery (`--alpha --bg <key> --strict-alpha`) is detailed in
[`image-tools-treat-and-layers.md`](../../../../image-tools-treat-and-layers.md).

## `image_treat.py`

Create a non-destructive PNG derivative from one bitmap under
`<project_path>/images/`, only when a slide needs a baked bitmap effect;
crop, mask, rotation, mirror, opacity, shadow, scrim, outline, and overlap
remain native SVG/PPT treatments. No semantic background removal: use
`slice_images.py --alpha --bg <key> --strict-alpha` for flat-color keys (see
treat-and-layers detail), a prepared RGBA asset or host editor for a
standalone cutout, and
[`image-generator.md`](../../references/image-generator.md) §4.4 only for
registered subject/base layers.

```bash
python3 scripts/image_treat.py projects/demo hero.jpg \
  --output hero_soft.png --brightness 0.9 --contrast 1.1 --blur 12
python3 scripts/image_treat.py projects/demo hero.jpg \
  --output hero_duotone.png --duotone "#14213D" "#FCA311"
python3 scripts/image_treat.py projects/demo title_art.png \
  --output title_art_fit.png --fit 920x228
```

Operations: brightness, contrast, desaturation/grayscale, duotone, Gaussian
blur, and `--fit WxH` (downscale inside a pixel box, aspect/alpha preserved,
never upscales), composing brightness → contrast → tone → blur → fit. For a
cropped (cover) placement pass the uncropped cover size: 1776x592 into a
920x228 slot takes `--fit 920x307` (`920x228` would leave 684x228 and force
an upscale). Desaturation/grayscale/duotone are mutually exclusive; at least
one option must produce a real change; animated sources are rejected, an MPO
contributes its primary frame; 16-bit grayscale uses the
[`slice_images.py`](#slice_imagespy) depth normalization, `--fit`-only included.

Input and output are bare filenames directly under `images/`; output is a new
`.png`, or a new `.jpg` only when the source is opaque (keeps a `--fit`
photograph's weight in check; transparency is refused for `.jpg`). It keeps
EXIF-corrected display dimensions, leaves alpha unchanged, and never
overwrites source or existing derivative. If `images/image_sources.json`
contains the source, the new record inherits its legal provenance and records
`derived_from` plus ordered `treatments`. Run `analyze_images.py` after all
derivatives so the inventory matches what SVG authoring will consume.

## `image_ocr.py`

OCR helper for the [Image to PPTX](../../workflows/profiles/image-to-pptx.md)
profile. `rapidocr` and `onnxruntime` are optional (about 170 MB with their
OpenCV dependency) and are not installed by `requirements.txt`; `scan` prints
the install command and exits `2` when they are missing.

```bash
pip install rapidocr onnxruntime
python3 scripts/image_ocr.py scan <project_path> images/source-pages/01.png [...] --canvas 1280x720
python3 scripts/image_ocr.py merge-base <project_path> --page 01 --inpainted images/01_inpainted.png \
  --out images/01_base.png [--pad 6]
python3 scripts/image_ocr.py text-layer <project_path> --page 01 --base images/01_base.png \
  --out svg_output/01_cover.svg --font "Microsoft YaHei, Arial" [--title-font "SimSun, Cambria"] \
  [--lang zh-CN] [--page-role cover]
```

`scan` writes `analysis/ocr/<page-stem>.json` per page image and prints one
line per block (`?` marks a block whose lowest line confidence is below 0.9).
Coordinates are canvas pixels (`--canvas` must be the deck canvas; scale =
canvas width / page pixel width). Lines merge into one block when they share
a left edge (within 0.6 line heights), height (within 25%), ink color (RGB
distance below 64), and vertical gap ≤0.9 line heights; differing ink keeps
labels, notes, and body copy separate.

**Review contract**: `scan` rewrites the JSON, so run it before review and
never after. Correct a misread by editing that line's `lines[].text` (OCR
drops spaces around `+`, `·`, and Latin words and confuses `I` / `l`); mark
image-owned text `skip: true`; keep the line count so line positions stay
registered.

Block fields, `merge-base` compositing and its residue check (exit `3`), and
`text-layer` placement rules are in
[`image-tools-ocr.md`](../../../../image-tools-ocr.md).

## `image_layers.py`

Layer helpers for the [Image to PPTX](../../workflows/profiles/image-to-pptx.md)
profile; Pillow and numpy only.

```bash
python3 scripts/image_layers.py check <project_path> --page-image images/source-pages/01.png \
  --layer images/01_plate.png [--occlusion-mask images/01_occlusion.png] [--ratio 0.8]
python3 scripts/image_layers.py diff-matte <project_path> --page-image images/source-pages/01.png \
  --base images/01_base.png --out images/01_subject.png [--ocr analysis/ocr/01.json] [--threshold 60]
python3 scripts/image_layers.py mono-matte <project_path> --plate images/01_plate_key.png --key "#FF00FF" \
  --box 44.7 25.1 72.1 70.2 --out images/01_logo.png [--fill "#FFFFFF"] [--canvas-width 1280]
```

`check` verifies a layer is registered to the page (exit `0` `Registered`,
`3` misregistered, `1` unusable mask/input); `diff-matte` writes an RGBA layer
from the page's own pixels against the base, registered by construction but
limited to page resolution; `mono-matte` cuts one single-color graphic from a
raw flat-key plate before keying. Exact thresholds, opacity/key detection,
occlusion-mask rules, and matte math are in
[`image-tools-treat-and-layers.md`](../../../../image-tools-treat-and-layers.md).

## `analyze_images.py`

Run before the design spec or SVG authoring for objective image facts.

```bash
python3 scripts/analyze_images.py <project_path>/images
```

It resolves no canvas and recommends no slide layout. Its atomic CSV records
EXIF-corrected native dimensions and `AspectRatio`, objective ratio category,
optional `SourceDisplayRatio`, format, actual transparent-pixel presence,
usage count, and bitmap/vector capability. `Uses` counts source occurrences
the import manifest recorded — not SVG references, and it does not find unused
assets. An empty folder rewrites a header-only report; unreadable supported
files still refresh it and exit non-zero.

Use this as the default factual inventory; it does no semantic understanding
or composition. Planning is context-first (source context, captions/alt
text/titles, filenames, user notes, existing records). Only an
already-selected provided/web asset whose focal-safe crop, overlay contrast,
or quiet region remains materially ambiguous may be inspected for that
placement; this never reopens selection or provenance, never bulk-opens the
image folder, and never restores routine readback of AI-generated images.

## `image_search.py`

Zero-config openly-licensed web search, sister to `image_gen.py`, for rows
with `Acquire Via: web`; shares the `.env` lookup above.

```bash
python3 scripts/image_search.py "offshore wind farm" \
  --filename cover_bg.jpg --slide 01_cover \
  --orientation landscape -o projects/demo/images
```

For multiple web rows, `--batch images/image_queries.json` searches
concurrently (`--concurrency N` / `IMAGE_SEARCH_CONCURRENCY` to tune) instead
of one call per row — the web sister of `image_gen.py --manifest`; schema and
status semantics in [`image-searcher.md`](../../references/image-searcher.md) §5.

Providers (Pexels / Pixabay are tried first when keyed; Openverse and
Wikimedia are zero-config fallbacks):

| Provider | Config | Strength |
|---|---|---|
| `pexels` | recommended: `PEXELS_API_KEY` | modern stock photography, people, workplace, lifestyle |
| `pixabay` | recommended: `PIXABAY_API_KEY` | broad type coverage including photos and illustrations |
| `openverse` | zero-config | fallback aggregator: Wikimedia + Flickr + museums + rawpixel |
| `wikimedia` | zero-config | educational, scientific, geographic, historical |

Default chain (`--provider` unset): configured Pexels, configured Pixabay,
Openverse, Wikimedia. Missing keyed credentials are silently skipped; keyed
providers broaden coverage but are optional.

Query guidance: keep the Design Spec §VIII `Reference` as the full visual/crop
intent and write a separate concise provider query — the shortest phrase that
preserves identity, retaining exact multi-word names and necessary
disambiguators beyond four words. Add repeatable `--query-variant` values
(batch: `query_variants`) for materially different official translations,
spellings, aliases, or Chinese names; results are aggregated and deduplicated
before ranking. E.g. generic `boardroom meeting`; a China-specific landmark
takes its precise official name plus necessary geography; avoid negative
wording such as `not tourist snapshot`.

License filter: by default all providers allow
`cc0,pdm,pexels,pixabay,cc by,cc by-sa` (CC0, Public Domain, Pexels/Pixabay
licenses, CC BY, CC BY-SA); the chosen image may be `no-attribution` or
`attribution-required`, and Executor adds an inline credit only when needed.
`--strict-no-attribution` restricts to `cc0,pdm,pexels,pixabay`, for
full-bleed heroes or templates that cannot host a credit. Auto-rejected:
CC BY-NC, CC BY-ND, CC BY-NC-SA, CC BY-NC-ND, all rights reserved, unknown.

Suitability and manual replacement (a web top hit is metadata-relevant, not
guaranteed visually right; full candidate-paging and output detail in
[`image-tools-search.md`](../../../../image-tools-search.md)):

- Default: best match only, plus a downscaled review copy at
  `images/.review/<stem>.jpg`; the placed asset stays full-resolution.
- Exact subjects (landmarks, people, companies, products): use
  `--require-terms` / batch `required_terms` so wrong metadata is rejected
  before ranking, e.g. `--require-terms Chongqing --require-terms
  "Jiefangbei|Liberation Monument"`. Keep proper-name/geography anchors; do
  not broaden to generic terms like `canyon` or `ancient town` for coverage.
- When the agent can inspect images, use `--save-candidates` (first ranked
  page, 8 previews by default, `review_sheet.jpg`, target and provenance
  untouched), compare against the Reference/Crop Policy, then
  `--promote candidate_03.jpg --filename <name>.jpg` for the one that passes
  (same `--batch` manifest in batch mode, `Needs-Selection` → `Sourced`). If
  none passes and `has_more_candidates`, page on with `--candidate-page 2`
  unchanged; only after the pool is exhausted change the identity wording.
- Without multimodal inspection, omit `--save-candidates`: best-only rejects
  visual-verification-required near matches, accepts only a strict metadata
  candidate (`selection_method: metadata-ranked`), and uses `Needs-Manual`
  rather than claiming visual confirmation it cannot prove.
- `--from-url <url> --filename <name>.jpg` downloads a user-chosen URL and
  replaces the target (`license_tier: manual`); works without a multimodal
  model. Pin a provider with `--provider wikimedia`.

The full parameter table, batch runner and ranking rules,
`image_sources.json` format, and failure handling are in
[`image-tools-search.md`](../../../../image-tools-search.md). The full
role-level reference (intent → query translation, on-slide attribution
contract, review/escalation flow §5) is in
[`references/image-searcher.md`](../../references/image-searcher.md).

## `gemini_watermark_remover.py`

Remove Gemini watermark assets after manual download.

```bash
python3 scripts/gemini_watermark_remover.py <image_path>
python3 scripts/gemini_watermark_remover.py <image_path> -o output_path.png
python3 scripts/gemini_watermark_remover.py <image_path> -q
```

Requires `scripts/assets/bg_48.png` and `scripts/assets/bg_96.png`; best used
after downloading “full size” Gemini images. Dependencies:
`pip install Pillow numpy`.

## Detail Files

- [`image-tools-generation-backends.md`](../../../../image-tools-generation-backends.md)
  — provider `.env` examples, OpenAI model/option handling, GIF output. Open
  with `muse.read` when configuring a backend or requesting GIF frames.
- [`image-tools-treat-and-layers.md`](../../../../image-tools-treat-and-layers.md)
  — flat-key alpha recovery; exact `image_layers.py` matte contracts. Open
  with `muse.read` when keying a sheet or cutting/verifying a layer.
- [`image-tools-ocr.md`](../../../../image-tools-ocr.md) — OCR block fields,
  `merge-base` residue exit, `text-layer` placement. Open with `muse.read`
  when editing OCR JSON or debugging the text layer.
- [`image-tools-search.md`](../../../../image-tools-search.md) — search
  parameters, batch/ranking, provenance format, failure handling. Open with
  `muse.read` when setting flags or interpreting a search status.
