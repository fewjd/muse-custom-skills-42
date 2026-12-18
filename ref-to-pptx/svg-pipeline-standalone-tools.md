# Advanced standalone SVG tools

Detail for `vendor/ppt-master/scripts/docs/svg-pipeline.md`. Open for single-file diagnostics outside `finalize_svg.py`.

## `flatten_tspan.py`

Positioned `x`/`y`/nonzero `dy` rows keep the existing split/preserve/reflow
behavior. A row starter's `dx` is consumed by its resolved line position;
later inline scalar `dx` stays with its run through flattening.

Split rows retain text names, roles, classes and visibility. The first row
keeps the original text id; later rows use collision-free `-line-N` ids.
Inline anchors and id-bearing tspans survive splitting. These preservation
rules do not broaden the native Generate authoring gate.

Native export represents inline `dx` with a separate NBSP run before the
affected text. Its `a:rPr@spc`, in hundredths of a point, is
`round(75 * (dx_px - estimated_space_width_px))`. The space estimate uses the
current run's font and size. This keeps both positive and negative movement
local to the boundary, including the first run, without changing tracking
inside a label. Font substitution and estimated space metrics can introduce
a small width difference. Spacing runs stay separate; positioned bullet
markers remain literal text so bullet extraction cannot remove the offset.

A small nonzero `dy` still starts a positioned row; it is not an inline
superscript/subscript displacement. Use the supported `baseline-shift` form
for inline vertical shifts.

```bash
python3 scripts/svg_finalize/flatten_tspan.py projects/<project>/svg_output
python3 scripts/svg_finalize/flatten_tspan.py path/to/input.svg path/to/output.svg
```

## `align_embed_images.py`

```bash
python3 scripts/svg_finalize/align_embed_images.py path/to/slide.svg
python3 scripts/svg_finalize/align_embed_images.py --dry-run path/to/slide.svg
```

Use for rare single-file diagnostics when image `slice` / `meet` alignment and
Base64 embedding must be inspected outside `finalize_svg.py`. Embedded hrefs are
`data:<mime>;base64,...` with `image/png`, `image/jpeg`, `image/gif`,
`image/webp`, or `image/svg+xml`; recover an embedded payload with
`base64 -d image.b64 > image.png`. In normal project
runs, use `python3 scripts/finalize_svg.py <project_path>`; the old
`crop-images`, `fix-aspect`, and `embed-images` names remain accepted only as
`finalize_svg.py --only` aliases for the merged `align-images` step.

## `embed_icons.py`

```bash
python3 scripts/svg_finalize/embed_icons.py output.svg
python3 scripts/svg_finalize/embed_icons.py svg_output/*.svg
python3 scripts/svg_finalize/embed_icons.py --dry-run svg_output/*.svg
```

Replaces project-local `<use data-icon="library/name" .../>` placeholders with
SVG paths. The exact case-sensitive file must exist under the workspace
`icons/`; bare, aliased, template-source, and unsynced references fail. Use
this only for manual checks outside `finalize_svg.py`.

The replacement group retains the placeholder's id, class, style, opacity,
visibility, clipping/filter context, and `data-pptx-*` / `data-edit-*`
attributes. Hidden icon placeholders therefore remain hidden after embedding.
Internal icon IDs receive a deterministic prefix for each instance, avoiding
existing page IDs; local `url(#id)` and `href` references are rewritten together.
This isolation also applies to editor previews and native in-memory expansion.
An invalid icon XML error requires repairing that project-local icon before retrying.
