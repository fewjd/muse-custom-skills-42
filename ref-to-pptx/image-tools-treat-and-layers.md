# Image Treatment and Layers — Keying and Matte Detail

Detail for [`image.md`](./vendor/ppt-master/scripts/docs/image.md)
§ `slice_images.py`, § `image_treat.py`, and § `image_layers.py`: flat-key
alpha recovery, and the exact `check` / `diff-matte` / `mono-matte` contracts.
When to use each tool lives in the main document.

## Flat-key alpha in `slice_images.py --alpha --bg <key> --strict-alpha`

For flat-color keys, a pure red/green/blue key also recovers soft alpha and
removes spill from key-dominant blends — including a light element's edge next
to the key — taking the recovered key channel from the strongest other channel
so shadows stay grey, while an opaque foreground of the key's hue stays
untouched; thin dark strokes of that hue can still fringe, so choose the key
by hue absence.

Strict alpha diagnoses off-key haze from the four 10% key-only margins,
allowing soft shadows and glows on a clean key.

A key-hued ground that is not flat — a gradient, lighting, or texture painted
by the image model — is keyed by key-channel dominance against a local ground
estimate instead of one colour, with a notice to inspect the cut. The same
applies to a flat ground farther from every pure key than drift explains (the
measured `--bg` rerun, or the sheet's own ground without `--bg`), so shadows
cast on it clear. A measured ground within drift of a pure key keeps pure-key
recovery, while a flat ground that merely differs from the stated key is
still rejected with the measured colour to rerun with.

## `image_layers.py check`

Compares the layer's opaque pixels with the page at the same position, on a
640-px-wide copy, and at every shift of 5 and 10 px in x and y. It prints the
origin difference, the best shifted difference, and the best offset in page
pixels, then exits `0` (`Registered`) when the origin difference is at most
`--ratio` times the best shifted one, otherwise `3`.

Opacity comes from real alpha whenever any pixel has alpha below 20,
regardless of its share of the image; pixels with alpha above 200 enter the
opacity mask shared with `merge-base`. When no pixel has alpha below 20, flat
`#FF00FF` or `#00FF00` key detection remains active, including near-opaque
RGBA inputs such as an image whose alpha is uniformly 250.

When a layer completes parts hidden behind upper objects in the page, supply
`--occlusion-mask`: a grayscale image at the canonical page dimensions, with
nonzero pixels marking those actual occluders and zero pixels elsewhere. Only
originally visible layer pixels are compared, and shifted samples landing
behind an occluder are excluded too. When resizing, samples whose bicubic
kernel support touches an occluder are also excluded, so thin occluders and
their resampling fringes cannot enter the score. Registration uses the same
ratio and shifts; without a mask it compares all opaque pixels and does not
infer occlusion from color differences. A wrong-size mask, no visible opaque
pixels, or no shifted comparison pixels exits `1` with a repair hint. The
mask is comparison evidence only; the complete layer is unchanged, and the
page assembly must still place the occluders above it.

## `image_layers.py diff-matte`

Writes an RGBA layer from the page's own pixels: a pixel is kept when its RGB
distance to the resized base exceeds `--threshold`, outside the reviewed OCR
text boxes when `--ocr` is given; the mask is closed by 3 px and feathered by
0.8 px. It needs no generator and is registered by construction, but it is
limited to the page's resolution, and it loses parts whose color matches the
background behind them.

## `image_layers.py mono-matte`

Cuts one single-color graphic (a white logo or wordmark) from a raw flat-key
plate, before keying: inside `--box` (canvas px, scaled to the plate), each
low channel (below 128 in the key: G for `#FF00FF`, R and B for `#00FF00`) has
its own key value subtracted and negative differences clipped to zero. Alpha
is the minimum of those differences, normalized so the 99th percentile is
opaque, and every pixel takes `--fill`. Nonzero low-channel keys such as
`#FF40FF` and `#20FF20` therefore leave zero alpha on the key field. Key
color cannot bleed into the edges, and interior gaps the generator painted
with the key become transparent. It prints the placement box; a key that
lacks no channel exits `1`.
