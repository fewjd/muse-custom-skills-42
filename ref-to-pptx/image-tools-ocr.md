# Image OCR — Block Fields, Merge, and Text Layer Detail

Detail for [`image.md`](./vendor/ppt-master/scripts/docs/image.md)
§ `image_ocr.py`: the `analysis/ocr/<page-stem>.json` block fields,
`merge-base` compositing and residue check, and `text-layer` placement rules.
Install, commands, scan grouping, and the review contract live in the main
document.

## Block fields

| Block field | Meaning |
|---|---|
| `id` | Stable `tNN` id in reading order; becomes the SVG group id |
| `lines[]` | One entry per OCR line: `text`, `score`, `x`, `y`, `w`, `h` (canvas px). `text-layer` places exactly these line strings |
| `text` | The joined lines, for reading only; editing it changes nothing |
| `font_size` | 0.97 × median of line width ÷ advance units (CJK 1.0 em, capitals 0.68, other letters and digits 0.54, punctuation 0.36) over lines of at least four units, else line height ÷ 1.4 |
| `color` | Mean ink color of the first line (pixels farther than 60% of the maximum distance from the line box's border median) |
| `skip` | Absent by default; set `true` for text that belongs to an image (photo signage, product print, logo lettering) |

## `merge-base`

Composites a text-removed image (from `image_gen.py --reference-image` or a
host's native editor) into the source page: inside each unskipped OCR line
box, grown by `--pad` canvas px and feathered by 2 px, it takes the inpainted
pixels; everywhere else it keeps the source pixels, so photos, graphics, and
rules outside the text boxes stay byte-identical to the page image. Each
`--layer <png>` (repeatable; RGBA or a flat magenta/green key) adds that
layer's opaque area, grown by `--pad`, to the inpainted region, so objects
removed from the base for their own layer do not come back from the source.
When the page image is narrower than the canvas, nothing is merged: the
generated image is written whole at its own resolution, because upscaled
source pixels would be blurrier. Run it after review, because `skip` blocks
keep their source pixels. A rule or shape the inpainting extended into a text
box stays in the merged base; the removal prompt prevents that, not the merge.

With OCR installed, `merge-base` then re-reads the written base: every OCR
line (score at least 0.6, containing a letter, digit, or CJK character) whose
center falls inside a removal box is printed under `Residue:` and the command
exits `3`; the file is still written. Without OCR it prints that the check
was skipped and exits `0`.

## `text-layer`

Writes one SVG: a full-canvas `data-pptx-role="background"` image of the
text-free base, and one root group per unskipped block with one `<text>` whose
later lines are positioned `<tspan>` rows. Baselines are
`line top + line height / 2 + 0.36 × font size`; the largest block (and only
the first within 85% of it) takes `--title-font` and the group id `title`.
When the stack's first family is monospace (Consolas, Courier, Menlo,
`*Mono*`), `text-layer` recomputes each block's size with 0.55 em per non-CJK
glyph instead of using `font_size`. Each group's `data-pptx-bounds` spans the
estimated glyph extent plus a 4 px margin, widened rightward to the nearest
zone on its right or to 8 px inside the canvas; remaining overlaps are split
at the midpoint, top/bottom only for genuinely stacked zones and left/right
otherwise. The generated page runs through the Quick final checker like any
page; weight, emphasis runs, and alignment other than left-aligned are not
inferred and are added by hand when the source shows them.
