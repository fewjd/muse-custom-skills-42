# SVG Compatibility Contract Reference

The closed grammar `svg_quality_checker.py` and `svg_to_pptx.py` enforce on
generated SVG. Canonical authoring form:
[`shared-standards-core.md`](../../references/shared-standards-core.md),
[`svg-effects.md`](../../references/svg-effects.md). This document keeps each
section's condensed boundary; the detail files at the end hold full tables,
accepted-but-warned spellings, rejection boundaries, and import-side behavior
under the same section numbers. Enforcement is shared: the checker imports the
exporter's validators (`svg_to_pptx/drawingml/utils.py`, `converter.py`,
`text_properties.py`). When an error names a construct below, open its detail
file first.

## §1 Inline properties and text grammar

Registered inline `style` properties only — paint/line, text,
alpha/definition-paint, §2.1 geometry, preview-only `shape-rendering`
(full list in detail file). `filter="url(#id)"`,
`clip-path="url(#id)"`, `marker-start`/`marker-end`,
`baseline-shift="super|sub"` on `<tspan>` are direct attributes, never inline.
`!important`, unknown CSS, blend modes, isolation, backdrop filters fail.
Text: non-empty `font-family`, finite positive unitless-px `font-size`,
`font-weight` `normal`/`bold`/hundred `100`–`900`, `font-style`
`normal`/`italic`, `text-anchor` `start`/`middle`/`end`; inheritable
declarations only on `<svg>`/`<g>`/`<text>`/`<tspan>` (`text-anchor` invalid
on `<tspan>`); unknown declarations fail. Tracking/underline/strike/outline/
gradient text/text filters: §6.7. `--canonical-authoring` warns on drift from
compact inherited form (`compact_svg_styles.py --inplace` applies it to
authored pages, never rosters). No arbitrary alpha compositing: single-image
text fill §6.3; knockout/multi-layer composites bake first.

## §1.1 Line-end markers

`marker-start`/`marker-end` on `<line>`/`<path>` only, exact `url(#id)` to a
`<marker>` in `<defs>`, `orient="auto"`/`"auto-start-reverse"`. One shape:
3-vertex closed (triangle), concave 4-vertex (stealth), open 3-vertex path
(arrow), convex 4-vertex (diamond), `<circle>`/`<ellipse>` (oval). Paths: one explicit `M`/`L` per vertex, closed
ends `Z`, no `H`/`V`/curves/implicit `L`. Filled forms match parent stroke;
arrow `fill="none"` + matching stroke. Other shapes block export. Type
`Native-normalized`, size `Approximate` (`sm`/`med`/`lg`); import/recovery in
[`conversion.md`](conversion.md#import-compatibility-and-recovery-boundary).

## §1.2 Image clipping

`clip-path` native only on `<image>` (incl. exact crop wrapper's inner image;
legacy outer-wrapper clip compatible). `<clipPath>` in `<defs>`, one exact
local id, exactly one direct shape — `<circle>`, `<ellipse>`, `<rect>`
(optional `rx`/`ry`), `<path>`, `<polygon>` — no `clip-rule`/`fill-rule`.
Circle/ellipse/rect must exactly cover the frame (plain rect no-op; rounded →
`roundRect`); path/polygon → custom geometry. Clip on shapes/groups/text/
nested SVG forbidden; winding-dependent contours rebuild or pre-render.

## §1.3 Static same-document `<use>`

Compile-time shorthand: finalization/export clone instances into primitives;
import never reconstructs `<use>`/`<symbol>`. `href="#id"` (legacy `xlink:href`
compatible, normalized by Live Preview; both must match) to `<symbol>`, `<g>`,
`<use>`, `<rect>`, `<circle>`, `<ellipse>`, `<line>`, `<path>`, `<polygon>`,
`<polyline>`, `<text>`, `<image>`; nested `<use>` recurses. Instance `x`/`y`
finite unitless (`px` compatible, omitted `0`); `<symbol>` needs finite
positive `viewBox`, positive finite unitless instance size, artwork inside the
`viewBox`. `meet` (default/aligned) and plain `preserveAspectRatio="none"`
only; `slice`/`refX`/`refY` forbidden. No layer/replacement/placeholder
metadata in instance/subtree. Chain ≤64, ≤10,000 expansions. Forbidden:
external/file/data URLs, missing targets, conflicting hrefs, unsupported
targets, cycles, duplicate IDs, quoted `url('#id')`.

Full §1–§1.3: `svg-contract-inline-use.md` (Detail Files).

## §1.4 Imported native PowerPoint shapes

`pptx_to_svg.py` metadata for `p:sp`/`p:cxnSp`/`p:grpSp` objects: lossless
import SVGs and unchanged Slide-local/slot objects during mirror
materialization; ordinary authored SVG never writes it. `data-pptx-object` (`shape`/`connector`/`group`/`picture`) never
inferred from path appearance; `data-pptx-frame` is the object's own `a:xfrm`,
never path/stroke/marker/shadow/glyph bounds; `data-pptx-prst` one of the
locked 187 `ST_ShapeType` values with complete `data-pptx-av-*`; hidden
`data-pptx-part="geometry"` carrier is sole export authority, preview/detail
paths never emit as duplicates, stale `data-pptx-preview-sha256` fails. Custom
geometry, connector endpoints (one zero frame axis allowed), relationship-free
`p:style`, unchanged `p:txBody` round-trip exactly while unchanged, else SVG
fallback; `data-pptx-effect-status="unsupported"` + reason stops checker/export
(diagnostic, not a preserved effect). Unknown presets/unsupported geometry
never downgrade to `rect`; `r:*` payloads never copy to a new slide; shear
stops export. Representations stay separate: lossless SVG is immutable
evidence, never template source; authoring IR = editable SVG +
`authoring_summary.json` + tool-only `authoring_manifest.json` (models never
read it; `data-pptx-source-ref` resolves through it, never reaches templates/
`svg_output/`); `standard`/`fidelity` use §1.5 presets; `mirror` publishes the
compact tree, recovering only supported non-visible semantics, payloads in
`templates/native_payloads.json.gz`, Chart/Table JSON in its SVG marker. Model-facing
coordinates ≤2 decimals; path/points, crop ratios, gradient offsets, opacity,
scale, canonical preset/lossless frames never compact. Imported `<g>` cannot
be Master/Layout (direct atoms; §1.5 preset group sole exception). Text-free
vectors extract to `icons/imported/`; source-proxy only unsupported text-free
schema-free unmarked ornament, import-time only. `Native-stable`: geometry,
frame, scoped identity, connector topology, unchanged horizontal text bodies
on ordinary fills; `Native-normalized`: `darken`/`lighten` preview paint,
group child coordinates, image-fill/vertical-text reconstruction.

Full §1.4: `svg-contract-imported-shapes.md` (Detail Files).

## §1.5 Authored native PowerPoint presets — machine contract

Selection: [`native-shape-authoring.md`](../../references/native-shape-authoring.md).
Machine contract of the `preset_shape_svg.py` fragment — never hand-write/edit;
regenerate whole when preset/frame/adjustments/paint/filter changes.
`data-pptx-authoring="preset"` once on the logical `<g>` with
`data-pptx-object` (`shape`/`connector`; connector-family ⇔ `connector`,
authored connectors `fill="none"` + visible stroke → unconnected `p:cxnSp`),
`data-pptx-prst`, `data-pptx-frame` (exact four-part ordinary decimals;
authoritative over path bounds), `data-pptx-av-*`. Base paint once on group
(visible stroke: explicit width); direct `<path>` children are registry layers
with only required overrides; labels outside; one optional direct
`filter="url(#id)"`, shape presets only (§6.4); no carrier/wrapper/
`data-pptx-part`/fingerprint. `create-template` adds only
`data-pptx-layer`/`editable`/`carrier`/`role`. A canonical template may keep
one fragment as one semantic atom (Slide-local, `object`-slot carrier,
Master/Layout atom), reused only unchanged; imported/mirror/third-party never
upgrade by contour inference. Paint v1: `none`/six-digit HEX, channel opacity,
width, cap, join, one shape filter. Checker/export rerender from preset +
frame + adjustments + paint, fail closed on drift/bad filter/zero-scale/shear;
export expands in memory. Older carrier/preview fragments: compatible
Slide-local, migration warning. Unchanged =
`Native-stable` one `p:sp`/`p:cxnSp`; text outside; `actionButton*` visual
only; never invent attachment/action/navigation/hyperlinks
([`native-hyperlinks.md`](../../references/native-hyperlinks.md)).

## §2.1 Literal geometry lengths and inline geometry

Direct geometry/`stroke-width`: finite unitless ordinary decimals in `viewBox`
space; `px` compatible with warning, no other unit. Covers
`x`/`y`/`width`/`height` (svg/rect/image/use, +`rx`/`ry` rect), `cx`/`cy`/`r`,
`cx`/`cy`/`rx`/`ry`, line endpoints, text/tspan `x`/`y` (+`dx`/`dy`),
`stroke-width`; sizes/radii/width non-negative. Other units, `%`, non-finite,
expressions, scientific notation, leading `+`, trailing dot invalid; missing
may default, explicit invalid never does. Same properties may sit in own
`style` (rect/circle/ellipse/image/svg/use), materialized as XML, inline
overriding XML; non-zero inline = finite `px` literal, zero may be unitless;
`%`/`auto`/`calc()`/`var()`/`!important`/`inherit` forbidden. Endpoints, text
positions, path data, points stay XML. `<style>`/`class`/selectors/external
styles forbidden; canvas authority is `viewBox`.

## §2.2 Group opacity

No isolated group alpha: `<g opacity>` multiplies into descendants
(`Approximate`; `--native-charts-and-tables` rejects transparent native
markers), non-blocking warning. New `svg_output/` puts alpha on descendants.

## §4 Canvas and packaging boundaries

`viewBox="0 0 W H"` positive integer pixels (equivalent spellings, positive
fractional imported dimensions compatible; `1px = 9,525 EMU`). Invalid/
non-finite, non-zero origin, non-positive, unsupported PowerPoint dimensions
error; root size never overrides `viewBox`; root transform forbidden. Outside
structured mode, first eligible full-canvas `<rect>` (direct/simple
single-child group, registered native fill, no transform/filter/clip/
rounding/visible stroke) exports as Slide `p:bg`; images stay pictures;
rebuilt round-trip slides keep source `p:bg`. Structured:
[`pptx-structure-interface.md`](../../references/pptx-structure-interface.md).
`flat`: Slide-local, one clean Master + Blank Layout, stock placeholders
removed, date/footer/slide-number hooks kept; ownership never inferred from
repeated geometry. Every visible direct root `<g>` except a preset atom
declares `data-pptx-bounds`; overlap >`1px` both axes fails (structured slots,
structural-role, off-canvas Morph staging exempt). Estimable text checked
against subcanvas and root `viewBox`: ≤`1px`/side ignored, module overflow
warns through `5%`, fails above, larger root overflow fails; bounds never
clip/reflow. Morph staging only wholly off-canvas. No top-level `<g>`: cap 8.

Full §1.5/§2.1/§2.2/§4: `svg-contract-presets-geometry-canvas.md`
(Detail Files).

# Part II — Effects and Geometry Grammar (`svg-effects.md` §6)

Implementation: [`utils.py`](../svg_to_pptx/drawingml/utils.py) (§§6.2–6.8),
[`paths.py`](../svg_to_pptx/drawingml/paths.py).

## §6.2 Color, alpha, and opacity

Compatible: named colors, `rgb()`/`rgba()`, `hsl()`/`hsla()`, `#RGB`/`#RGBA`/
`#RRGGBB`/`#RRGGBBAA`, legacy hex; canonical uppercase `#RRGGBB`. Empty/
malformed/unrecognized paint errors, never `noFill`/black.
Alpha as opaque color + channel: `fill-opacity`, `stroke-opacity`,
`stop-opacity`, `flood-opacity` (glow `Native-stable`, shadow `Approximate`),
`<image opacity>`, non-group `opacity` (`Native-normalized`); CSS-color alpha
`Native-normalized` + warning; group fade §2.2. Effective fill alpha = color
× group × element × fill-opacity. Values finite unitless `0`–`1` (clampable
accepted; stop/flood also finite `%`, warning); `transparent` = none. Import
tolerant by default (unsupported paint omitted, `conversion-report.json`);
`--strict` closed.

## §6.3 Gradients and text picture fill

Direct gradient in `<defs>`, unique `id`, exact `url(#id)`, ≥2 stops (explicit
color, non-decreasing offset `0`–`1`/`0%`–`100%`). `objectBoundingBox` only,
generated `0`–`1`, omitted linear axis `(0,0) → (1,0)`, import-normalized
linear only `-0.105`–`1.105`, radial focus inside circle `(0.5,0.5)` r`0.5`.
No external/quoted refs, `href` inheritance, `gradientTransform`,
`spreadMethod`, CSS gradients. Shape fill/stroke, line gradient stroke: linear
`Native-normalized`, radial `Approximate`; text fill only; `<image>` none.
Linear → angle (coincident endpoints invalid); radial keeps focus, drops outer
center/radius; gradient stroke re-import may keep first stop and needs
non-zero intrinsic size. Text picture fill: `fill="url(#id)"` on
`<text>`/non-positional `<tspan>` to `<pattern>` with exact
`data-pptx-text-image-fill="stretch"|"tile"`, one direct `<image>`; `stretch`
→ `a:blipFill/a:stretch` (`Native-normalized`), `tile` may normalize
scale/phase. No preset-pattern attributes, `patternTransform`, extra children,
image style/alpha/clip/filter/mask/transform, non-text use, unannotated
patterns. PPTX→SVG does not reconstruct run picture fills.

## §6.4 Shadows and glow

Native-effect metadata, not a pixel surface: `<defs><filter>` unique id,
direct `filter="url(#id)"`, never inline. Targets: `<rect>`, `<circle>`,
`<polygon>`, `<image>`, `<path>`, `<text>`, one preset `<g>`, exact outer
`<g>` sole child one clipped `<image>`. Primitive `feDropShadow`/
`feGaussianBlur`; generated glow = zero-offset `feDropShadow` with flood or
blur + flood + composite + merge graph, never bare blur. Explicit parameters
(`stdDeviation`; `dx`/`dy`/`flood-opacity`; `feFlood flood-opacity`; linear
`feFuncA slope`) — missing never defaults. Non-zero offset = one outer shadow,
zero/none = one glow (`Approximate`). Other primitives, multiple effects,
`<tspan>`/ordinary-`<g>`/unsupported targets forbidden. Bare blur compatible
input only (preview blurs, export glows).

## §6.5 Image carriers and crop transport

Aligned `slice` + readable raster → native `srcRect` (`Native-stable`);
aligned `meet` → fitted frame (`Native-normalized`); `none` stretches;
`<image opacity>` fades; shaped §1.2. `preserveAspectRatio` closed: omit
(default `xMidYMid meet`), `none` alone, or nine alignments + explicit
`meet`/`slice`; alignment without mode/whitespace variants compatible +
recommendation; empty/`defer`/wrong-case/`none`+mode/extra tokens errors.
Non-trivial clip disables `meet` fit. Filter on unclipped `<image>`; clipped:
clip on image, filter on exact outer `<g>` sole child; never both on one
image. Every `<image>`: positive size, one non-empty href, source decoding as
declared (PNG/JPEG/GIF/WebP/BMP/TIFF/SVG/EMF/WMF); bad sources error, never
zero-byte; template tokens unresolved only in template checking. Non-root
`<svg>` is crop transport only: registered wrapper (`overflow="hidden"`,
`preserveAspectRatio="none"`, four unit
`viewBox` numbers) around one empty `<image x="0" y="0" width="1" height="1"
preserveAspectRatio="none">`; shape crop adds `data-pptx-crop="1"`, clip on
inner image. Crops unclamped (`-2147483648`–`2147483647`, `l + r < 100000`,
`t + b < 100000`); negative/outside retained; `0 0 1 1` = plain `<image>`.

Full §6.2–§6.5: `svg-contract-paint-effects-images.md` (Detail Files).

## §6.6 Lines, dashes, caps, joins, markers

Solid stroke `Native-stable`. Presets: `4,4`/`6,3` → `dash`, `2,2` → `sysDot`,
`8,4` → `lgDash`, `8,4,2,4` → `lgDashDot`; custom = exactly two positive
finite unitless decimals scaled against width; 3+ reduce to first pair. Cap
`butt`/`round`/`square`, join
`miter`/`round`/`bevel` (`Native-stable`); `vector-effect`
`none`/`non-scaling-stroke` resolved into width. `stroke-dashoffset` only
§6.10. Gradient stroke §6.3; markers §1.1. Closed grammar: lowercase `none` or
≥2 finite unitless numbers; unknown units, one value, empty/repeated commas,
non-finite, negative/zero errors (zero gap only §6.10). Import unsupported
line = diagnostic; tolerant omits outline, `--strict` rejects.

## §6.7 Text property grammar

`font-weight` `normal`/`bold`/`100`–`900` (`medium`→`500`, `semibold`→`600`;
≤`500` regular, ≥`600` `b="1"`); `font-style` `normal`/`italic`;
`text-anchor` `start`/`middle`/`end` on `<svg>`/`<g>`/`<text>`, invalid on
`<tspan>`; `text-decoration` `none`/`underline`/`line-through`/both;
`baseline-shift` direct `super`/`sub` on `<tspan>` only (`30000`/`-25000`, no
resize, not with formula marker); `letter-spacing` finite unitless decimal px
(`px`/`pt`/`em` compatible; `a:rPr@spc` `-400000`–`400000`; negative tracking
keeps every run advance/frame positive); `font-size` finite unitless px (units
compatible, warning). Inheritance incl. root; inline > direct > ancestor;
every declaration validated even when overridden; identical adjacent runs
merge before sizing. Inheritable declarations on geometry/image/definition/
reuse error, as do `word-spacing`, `dominant-baseline`, font shorthand/
variant/stretch/feature, `line-height`, `writing-mode`, `text-transform`,
unregistered `font-*`/`text-*`. `xml:space` exact direct `default`/`preserve`;
line breaks never create paragraphs. Outline solid only; shadow/glow
`<text>` only (`Approximate`).

## §6.8 Closed transform grammar

Only lowercase `translate`/`scale`/`rotate`/`matrix`, exact finite unitless
counts (1/2, 1/2, 1/3, 6), whitespace/one-comma separators; units, unknown
functions, stray commas, unseparated operations fail. `rotate`:
geometry/image/text/group; `translate`: geometry/image/group (pure, also
text); scale/mirror/`matrix`: geometry/image or geometry/image-only group/use,
explicit pivot, matrix axes finite non-zero orthogonal, excluding rounded
rects/containing subtrees. `Native-normalized`; source order = z-order. Text:
translate-only or one rotate; text groups likewise. Skew/shear/zero axes
forbidden; cumulative matrices incl. ancestor splits stay finite, non-zero,
orthogonal. Chart/table markers translate/scale only; §6.10 inherits none.
Positive rotation clockwise; translation/centers/matrix `e`/`f` ≤2 decimals.

## §6.9 Freeform grammar and rounded rectangles

`M`/`L`/`H`/`V` → absolute `M`/`L`; `C` cubic; `S`/`Q`/`T` explicit cubic;
`A` cubic ≤90° (`Approximate`); `Z`/polygon/polyline closed/open freeform.
`path@d`/`points`: finite unitless ordinary decimals, only these commands;
export consumes the whole attribute. Scientific/leading `+`/trailing dot
compatible + warning; unknown commands, misplaced commas, non-finite,
incomplete groups, odd points invalid. Path starts `M`/`m`; arc radii ≥0,
flags `0`/`1`; polygon ≥3 pairs, polyline ≥2; non-zero bounds; no
`fill-rule="evenodd"` dependence. Rounded rect: one radius or
`0 < rx == ry <= min(width,height)/2` → `Native-stable` `roundRect`; difference
<`0.5px` → one radius (`Approximate`); ≥`0.5px` → cubic custom, no handle;
radius over half short side may clamp differently.

## §6.10 Thick-circle shorthand

`Approximate`, non-position-sensitive only: one circle/segment, `fill="none"`,
one `rotate` start, translate-only ancestors, two non-preset finite unitless
decimal `dash gap` + direct `stroke-dashoffset`, with `0 < stroke-width < 2r`,
`stroke-width/r >= 0.15`, `0 < dash < 2πr`, `gap >= 0`,
`dash + gap >= 2πr - 1`. Native uses first dash only, re-imports as freeform,
start 90° counterclockwise from preview — explicit arcs when precision
matters. Thin preset/two-number dash circles: `Native-normalized` ellipses.

Full §6.6–§6.10: `svg-contract-lines-text-transforms.md` (Detail Files).

## Detail Files

- `~/workspace/custom-skills/ref-to-pptx/svg-contract-inline-use.md` — §1–§1.3
  full tables. Open with `muse.read` for inline styles, markers, clips, `<use>`.
- `~/workspace/custom-skills/ref-to-pptx/svg-contract-imported-shapes.md` —
  §1.4 full rules. Open with `muse.read` for import/mirror/extraction or
  `data-pptx-*` native metadata.
- `~/workspace/custom-skills/ref-to-pptx/svg-contract-presets-geometry-canvas.md`
  — §1.5/§2.1/§2.2/§4. Open with `muse.read` for presets, geometry lengths,
  canvas/background/packaging/bounds.
- `~/workspace/custom-skills/ref-to-pptx/svg-contract-paint-effects-images.md`
  — §6.2–§6.5. Open with `muse.read` for paint/alpha, gradients, text fills,
  shadows/glow, image fit/clip/filter/crops.
- `~/workspace/custom-skills/ref-to-pptx/svg-contract-lines-text-transforms.md`
  — §6.6–§6.10. Open with `muse.read` for dashes, text, transforms, paths,
  rounded rects, thick circles.
