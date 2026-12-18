# Image Generation Backends — Provider Detail

Detail for [`image.md`](./vendor/ppt-master/scripts/docs/image.md) § `image_gen.py`:
provider `.env` examples, OpenAI model handling, and animated GIF output.
Configuration lookup order, explicit `IMAGE_BACKEND`, ratio handling, and the
manifest runner live in the main document.

## Provider `.env` examples

OpenAI:

```env
IMAGE_BACKEND=openai
OPENAI_API_KEY=sk-xxx
OPENAI_MODEL=gpt-image-2.5-sunburst
# Optional proxy
# OPENAI_BASE_URL=http://127.0.0.1:3000/v1
# OpenAI-compatible provider knobs:
# OPENAI_SIZE_PRESET=auto
# OPENAI_RESPONSE_FORMAT=auto
# GPT Image: auto / omit / low / medium / high; xhigh / max only for the 2.5 and 2.6 models
# OPENAI_QUALITY=auto
# Allowed values: png / jpeg / webp; gif only with --gif-frames
# OPENAI_OUTPUT_FORMAT=png
# jpeg/webp only, 0-100
# OPENAI_OUTPUT_COMPRESSION=80
# GPT Image: auto / opaque / transparent (png/webp/gif; gpt-image-2 is preview-only and may return 400)
# OPENAI_BACKGROUND=auto
# auto / low
# OPENAI_MODERATION=auto
```

The same values work as process environment, which wins over `.env`:

```bash
export IMAGE_BACKEND=openai
export OPENAI_API_KEY=sk-xxx
export OPENAI_MODEL=gpt-image-2.5-sunburst
export OPENAI_OUTPUT_FORMAT=png
```

Agnes AI through the OpenAI-compatible backend:

```env
IMAGE_BACKEND=openai
OPENAI_API_KEY=your-agnes-key
OPENAI_MODEL=agnes-image-2.1-flash
OPENAI_BASE_URL=https://apihub.agnes-ai.com/v1
OPENAI_SIZE_PRESET=gpt-image-2
OPENAI_RESPONSE_FORMAT=omit
OPENAI_QUALITY=omit
```

MiniMax:

```env
IMAGE_BACKEND=minimax
MINIMAX_API_KEY=your-api-key
# Optional: override base URL (defaults to https://api.minimaxi.com, domestic China endpoint)
# Use https://api.minimax.io for overseas access
# MINIMAX_BASE_URL=https://api.minimax.io
# MINIMAX_MODEL=image-01
```

## Volcengine Seedream gateways

Volcengine serves Seedream through two gateways whose keys are not interchangeable:

| Gateway | Key | `VOLCENGINE_BASE_URL` | Default model |
|---|---|---|---|
| Ark (default) | `ARK_API_KEY` | `https://ark.cn-beijing.volces.com/api/v3` | `doubao-seedream-5-0-pro-260628` |
| LAS | `LAS_API_KEY` | `https://operator.las.cn-beijing.volces.com/api/v1` | `doubao-seedream-4-5-251128` |

Without `VOLCENGINE_BASE_URL`, the backend uses LAS only when `LAS_API_KEY` is
the sole key set, and Ark otherwise; it sends the key that matches the chosen
gateway first, with `VOLCENGINE_API_KEY` as the shared fallback.
`VOLCENGINE_MODEL` accepts Seedream 5.0 pro, 5.0 flash
(`doubao-seedream-5-0-flash-260915`), and 4.5. Seedream 5.0 pro / flash allow
921,600–4,624,220 total pixels, so a `4K` request outputs the largest legal
size near 2K. Ark is retiring Seedream 4.5
([deprecation notice](https://docs.volcengine.com/docs/ark/model-deprecation-notice)).

## OpenAI backend notes

- `gpt-image-2.5-sunburst` is the default OpenAI model. `gpt-image-2.5-flare`
  shares its token rates; OpenAI positions Sunburst for editing precision and
  Flare for fast everyday generation
  ([models](https://developers.openai.com/api/docs/models/gpt-image-2.5-sunburst)).
- `gpt-image-2.6-sunburst` and `gpt-image-2.6-flare` take the same handling as
  the 2.5 models below (sizes, `xhigh`/`max`, transparency, no
  `OPENAI_INPUT_FIDELITY`) and the same token rates, but have no Batch
  endpoint. Measured on 2026-11-05 at `1536x864`: `quality=medium` (the `1K`
  default) returned 924 output tokens versus 280 for 2.5; `high` returned
  1078 for both
  ([models](https://developers.openai.com/api/docs/models/gpt-image-2.6-sunburst)).
- Requests are sent with plain `requests.post()` to improve compatibility with
  OpenAI-compatible proxies that block the OpenAI SDK's `httpx` transport.
- With `OPENAI_QUALITY` unset or `auto`, `image_size` also sets quality:
  `512px` low, `1K` medium, `2K` and `4K` high; set `OPENAI_QUALITY` to
  decouple them.
- For `gpt-image-2`, `image_size=512px` means a low-quality draft preset, not
  a literal 512px edge. The model requires both edges to be multiples of 16px,
  a long:short ratio no greater than 3:1, and total pixels between 655,360
  and 8,294,400. The 2.5 and 2.6 models share these rules and sizes; unlisted
  ratios are fitted to them, so `4:1` at 1K becomes `1776x592` (3:1).
- `OPENAI_BACKGROUND=transparent` is supported by the 2.5 and 2.6 Sunburst and
  Flare models, including their published snapshots. For `gpt-image-2` it is
  in preview: a key without preview access gets HTTP 400
  `Transparent background is not supported for this model.`, which fails the
  item without retries. Use PNG (the default), WebP, or GIF (`--gif-frames`
  on 2.6+), not JPEG.
- `OPENAI_QUALITY` accepts `auto|omit|low|medium|high|xhigh|max|standard|hd`;
  `xhigh` and `max` are accepted only for the 2.5 and 2.6 Sunburst and Flare
  models, including their published snapshots; older GPT Image models retain
  `auto/omit/low/medium/high`. See the
  [Images API parameters](https://developers.openai.com/api/reference/resources/images/methods/generate).
- For reference edits, `OPENAI_INPUT_FIDELITY` accepts `high/low` on
  `gpt-image-1` and `gpt-image-1.5`, but only `low` on `gpt-image-1-mini`.
  Leave it unset for `gpt-image-2` and the 2.5 and 2.6 models (including
  snapshots); the API rejects it on 2.6 with HTTP 400, and this backend keeps
  the omission requirement for 2.5 because its support is not explicitly
  documented in the
  [edit API parameters](https://developers.openai.com/api/reference/resources/images/methods/edit).
- OpenAI shut down `gpt-image-1` on 2026-10-23 and DALL·E 2/3 on 2026-05-12,
  and removes `gpt-image-1-mini`, `gpt-image-1.5` (including
  `gpt-image-1.5-2025-12-16`) and `chatgpt-image-latest` on 2026-12-01,
  naming the two 2.5 models as replacements. The backend keeps their size and
  option handling for OpenAI-compatible providers that still serve them; see
  [deprecations](https://developers.openai.com/api/docs/deprecations).
- If `OPENAI_OUTPUT_FORMAT=jpeg` or `webp`, a filename without an extension is
  saved as `.jpg` or `.webp` instead of `.png`; an extension on the filename
  (every manifest item) still decides the saved format.
- OpenAI-compatible providers that reject OpenAI-specific fields can use
  `OPENAI_RESPONSE_FORMAT=omit`, `OPENAI_QUALITY=omit`, and
  `OPENAI_SIZE_PRESET=<preset>`. Valid response formats are `auto`, `b64_json`,
  `url`, and `omit`; valid size presets are `auto`, `legacy`, `gpt-image`,
  `gpt-image-2`, and `dall-e-2`.

## Animated GIF output (OpenAI only)

`--gif-frames N` requests 2–16 frames from `gpt-image-2.6-*` (Sunburst /
Flare, including snapshots) or a later 2.x minor. `--gif-frame-ms MS` requires
`--gif-frames` and accepts a positive integer; omission leaves the API default
of 200 ms. Both flags are single-image only and reject `--manifest`,
`--render-md`, and `--list-backends`. Other backends reject GIF requests
locally. The default OpenAI model is 2.5, so select a supported model
explicitly or via `OPENAI_MODEL`.

```bash
python3 scripts/image_gen.py "A looping ripple" --backend openai \
  --model gpt-image-2.6-sunburst --gif-frames 9 --gif-frame-ms 200 --aspect_ratio 16:9
python3 scripts/image_gen.py "Animate the clouds" --backend openai \
  --model gpt-image-2.6-flare --reference-image scene.png --gif-frames 8
```

Generation sends `output_format=gif`, `frame_count`, and the optional
`frame_duration_ms` as JSON; reference edits send the same fields as multipart
form data to `/v1/images/edits`. `OPENAI_OUTPUT_FORMAT` must be unset or
`gif`, and `OPENAI_OUTPUT_COMPRESSION` must be unset. Transparent backgrounds
work with GIF via `OPENAI_BACKGROUND=transparent`.

`size` is per frame. The server's candidate sheets, measured on 2026-11-08,
are listed as columns × rows:

| Frames | Candidate grids |
|---|---|
| 2–8 | 2×4 or 4×2 (always 8 cells) |
| 9 | 3×3 |
| 10–12 | 3×4, 4×3, or 4×4 |
| 13–16 | 4×4 |

For each candidate `(c, r)`, the backend fits the requested ratio using
`fit_size`, then chooses the frame with the largest pixel area. Each edge is
a multiple of 16, width is at most `floor(3840/c)`, height is at most
`floor(3840/r)`, per-frame pixels are at most `8,294,400/(c*r)`, and the
long:short ratio is at most 3:1. **2–8 frames are always billed as an 8-cell
sheet**, so fewer than 8 frames do not cost less at the same frame size. GIF
sizing overrides `OPENAI_SIZE_PRESET`; `--image_size` retains its quality
mapping. The console reports frame size, count, and duration. The API bytes
are saved unchanged as `.gif`, replacing any static image suffix in
`--filename` to preserve animation.
