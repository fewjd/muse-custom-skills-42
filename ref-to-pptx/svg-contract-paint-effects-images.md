# SVG contract detail — Color/alpha, gradients and text picture fill, shadows/glow, image carriers and crop transport (§6.2–§6.5)

Full tables, accepted-but-warned spellings, and rejection boundaries for these
sections of `vendor/ppt-master/scripts/docs/svg-contract.md`, which keeps the
condensed rules. Cross-referenced sections (§1.5, §6.4, …) live in the sibling
`svg-contract-*.md` files listed in that document's Detail Files. Section
numbers mirror `svg-effects.md` §6; implementation is
[`utils.py`](vendor/ppt-master/scripts/svg_to_pptx/drawingml/utils.py)
(§§6.2–6.8) and [`paths.py`](vendor/ppt-master/scripts/svg_to_pptx/drawingml/paths.py).

## §6.2 Color, alpha, and opacity

Compatible paint grammar includes recognized named colors, `rgb()` / `rgba()`,
`hsl()` / `hsla()`, and `#RGB` / `#RGBA` / `#RRGGBB` / `#RRGGBBAA`; the
converter also tolerates legacy bare 3/4/6/8-digit hexadecimal tokens. The
generated canonical form is uppercase six-digit `#RRGGBB`; the checker prints
an optional canonical rewrite as a recommendation warning that never blocks
export. Explicit empty, malformed, or unrecognized paint values are errors in
both checker and exporter preflight; neither converts unknown intent into
`noFill` or default black.

| Intent | Canonical authoring | Native result / fidelity |
|---|---|---|
| Solid fill or text paint | `fill="#RRGGBB"` | Solid DrawingML paint; `Native-stable` |
| Fill/text alpha | Opaque `fill` + `fill-opacity="0..1"` | Fill/run alpha; `Native-stable` |
| Stroke alpha | Opaque `stroke` + `stroke-opacity="0..1"` | Line/outline alpha; `Native-stable` |
| Gradient-stop alpha | Opaque `stop-color` + `stop-opacity="0..1"` | Per-stop alpha; `Native-stable` |
| Shadow/glow alpha | Opaque `flood-color` + `flood-opacity="0..1"` | Glow `Native-stable`; outer shadow visually calibrated `Approximate` |
| Picture fade | `<image opacity="0..1">` | Picture `<a:alphaModFix>`; `Native-stable` |
| One atomic whole-object fade | Non-group element `opacity="0..1"` | Alpha compiled into its supported paint/effect channels; `Native-normalized` |
| Pattern alpha | Opaque pattern child paint + child fill/stroke opacity | Conditional; `native-data-interface.md` |
| CSS color alpha | Alpha-bearing named/functional/HEX paint | `Native-normalized`; recommendation warning only |
| Group fade | `<g opacity>` compatibility | `Approximate`; fidelity warning; §2.2 |

```text
effective fill alpha
= color alpha × ancestor group opacity × element opacity × fill-opacity
```

`opacity`, `fill-opacity`, `stroke-opacity`, `stop-opacity`, and
`flood-opacity` are finite unitless numbers from `0` to `1`; the converter also
accepts finite numeric values that SVG/CSS clamps into that interval, and
`stop-opacity` / `flood-opacity` additionally accept finite percentages (the
checker reports those spellings as recommendation warnings). Malformed or
non-finite values are errors. `fill="transparent"` / `stroke="transparent"`
become no fill/line. PPTX import is a user-input boundary: tolerant mode
retains recognized color semantics, omits only unsupported paint properties,
and records the decision in `conversion-report.json`; `--strict` keeps the
closed parser checks.

## §6.3 Gradients and text picture fill

| Concern | Contract |
|---|---|
| Definition | Direct `<linearGradient>` / `<radialGradient>` child of `<defs>` with unique `id` |
| Reference | Exact local `url(#id)` |
| Stops | ≥2 direct `<stop>` children; explicit color; finite non-decreasing offset in `0..1` or `0%..100%` (ties form hard edges); optional alpha |
| Coordinates | `objectBoundingBox` only. Generated values `0..1`; omitted linear axis = `(0,0) → (1,0)`. Only import-normalized linear projections may reach `-0.105..1.105`; radial values stay in `0..1`, and the effective focus must lie inside the circle centered at `(0.5,0.5)` with radius `0.5` |
| Forbidden | External/quoted refs, `href` inheritance, `gradientTransform`, `spreadMethod`, CSS gradients |

| Target | Contract and fidelity |
|---|---|
| `<rect>`, `<circle>`, `<ellipse>`, `<path>`, `<polygon>` fill/stroke | Linear `Native-normalized`; radial `Approximate` |
| `<line>` / `<polyline>` | Gradient stroke only; linear `Native-normalized`, radial `Approximate` |
| `<text>` / non-positional `<tspan>` | Gradient fill only; no gradient text outline |
| `<image>` | No gradient paint; use §6.5 overlays |

Linear export preserves stops/alpha and reduces direction to an angle;
coincident endpoints are invalid. Radial export preserves the effective focus
(`fx/fy`, otherwise `cx/cy`) as a point-focused circle; its outer center and
radius normalize to `0.5`, so distinct outer `cx/cy` and `r` are dropped. A
focus outside that canonical circle is invalid because SVG renderers clamp it
to the circumference while DrawingML retains the rectangle coordinates; reverse
import centers such a focus and records a diagnostic. Gradient strokes stay
editable; reverse import may keep the first stop only. Stop alpha multiplies
element opacity. An `objectBoundingBox` gradient stroke requires non-zero
intrinsic width and height (a perfectly horizontal or vertical gradient ribbon
disappears); checker and exporter reject the degenerate form.

**Native text picture/texture fill**:

| Concern | Contract |
|---|---|
| Target | Direct `fill="url(#id)"` on `<text>` or a non-positional `<tspan>`; the text remains editable |
| Definition | Direct `<pattern>` child of `<defs>` with unique `id` and exact `data-pptx-text-image-fill="stretch"` or `"tile"` |
| Image | Exactly one direct SVG-namespace `<image>` child; project-local or data-URI source; explicit positive `width` / `height` |
| Native result | `stretch` → run-level `a:blipFill/a:stretch`; `tile` → run-level `a:blipFill/a:tile` |
| Alpha | Text `fill-opacity` multiplies the native picture-fill alpha |
| Forbidden | Preset-pattern attributes; `patternTransform`; additional pattern children; image style/alpha/clip/filter/mask/transform; use outside text; unannotated custom image patterns; multi-image/layer knockout composites |

`stretch` is `Native-normalized`; `tile` may normalize tile scale or phase and
needs visual review. Forward SVG→PPTX export is native; PPTX→SVG does not
reconstruct run-level picture fills yet. Preset patterns are a separate
interface in `native-data-interface.md`.

## §6.4 Shadows and glow

Filters are native-effect metadata, not a general pixel-filter surface.

| Concern | Contract |
|---|---|
| Definition/reference | Direct `<defs><filter id="...">` child with unique id; direct `filter="url(#id)"` attribute, never inline style |
| Public targets | `<rect>`, `<circle>`, `<polygon>`, `<image>`, `<path>`, `<text>`; one validated compact authored shape-preset `<g>`; an exact outer `<g filter>` whose sole visual child is one clipped `<image>` |
| Required primitive | `feDropShadow` or `feGaussianBlur` |
| Generated glow form | Zero-offset `feDropShadow` with flood paint, or the complete blur + flood + composite + merge graph; never bare blur |
| Required parameters | Explicit `stdDeviation` on either effect primitive; explicit `dx`, `dy`, and `flood-opacity` on `feDropShadow`; explicit `flood-opacity` on `feFlood`; explicit `slope` on linear `feFuncA` |
| Accepted helpers | `feOffset`, `feFlood`, `feComposite`, `feMerge`, `feMergeNode`, `feComponentTransfer`, linear `feFuncA` |
| Alpha transfer | Linear `feFuncA` maps multiplicative `slope` only; `intercept` is unsupported |
| Blur sampling | `feGaussianBlur edgeMode` is unsupported |
| Primitive coordinates | Omit `primitiveUnits` or use `userSpaceOnUse`; `objectBoundingBox` coordinates are unsupported |
| Numeric values | Finite unitless values; non-negative `stdDeviation`; finite `dx` / `dy`; `feFuncA slope` within `0..1`; mapped glow `rad = stdDeviation × 9525`, shadow `blurRad = stdDeviation × 2 × 9525`, and shadow `dist = hypot(dx,dy) × 9525` must round into DrawingML `0..27273042316900` |
| Classification | Meaningful non-zero offset → one outer shadow; zero/no offset → one glow |
| Fidelity | `Approximate`; one filter becomes one DrawingML effect |

Flood opacity, linear `feFuncA slope`, and element opacity multiply; the
converter-only historical path may also multiply flood-color alpha and
ancestor group opacity. Native export does not preserve filter-region,
`in/in2/result`, merge order, or composite topology. Other primitives,
multiple independent effects, and filters on `<tspan>` / ordinary `<g>` /
unsupported targets are forbidden. Special `<g filter>` targets are limited to
the helper-authored compact shape preset, the exact single clipped-image form,
the hash-locked `data-pptx-part="geometry-preview"` transport of an imported
preset, and the exact imported picture-crop carrier. Bare `feGaussianBlur`
remains compatible input but is never generated: preview blurs the object
while export emits glow. PPTX import maps one classifiable
shape/connector/picture outer shadow or glow to this contract; unsupported
effects and outer-shadow variants whose scale, skew, alignment, or rotation
semantics cannot be retained become import diagnostics. Checker and exporter
preflight enforce the same definition, reference, primitive, target, and
numeric-value contract; missing required geometry is never replaced by effect
defaults.

## §6.5 Image carriers and crop transport

| Need | Authoring contract | Fidelity |
|---|---|---|
| Cover/crop | Readable raster dimensions + aligned `slice` | Native `srcRect`; `Native-stable`; otherwise native crop cannot be guaranteed |
| Contain/fit | Aligned `meet` | Fitted picture frame; `Native-normalized` |
| Stretch | `preserveAspectRatio="none"` | Native stretched frame |
| Uniform fade | `<image opacity="...">` | Native picture alpha |
| Shaped picture | §1.2 image-only `clip-path` | Preset/custom picture geometry |

**Closed aspect-ratio grammar**: on `<image>`, omit `preserveAspectRatio` for
the default `xMidYMid meet`, use `none` alone for stretch, or use one of the
nine case-sensitive alignments (`xMinYMin`, `xMidYMin`, `xMaxYMin`,
`xMinYMid`, `xMidYMid`, `xMaxYMid`, `xMinYMax`, `xMidYMax`, `xMaxYMax`)
followed by explicit `meet` or `slice`. An alignment without a mode and values
needing whitespace normalization are compatible input with a recommendation.
Empty values, `defer`, unknown/wrong-case alignments or modes, `none` with a
mode, and extra tokens are errors.

**Fit/clip interaction**: a non-trivial clip disables `meet` frame-fit; match
the image box to the source ratio or use `slice`. Put one §6.4 filter directly
on an unclipped `<image>`; for a clipped picture keep `clip-path` on the
`<image>` and put the filter on an exact outer `<g>` whose sole visual child is
that image. Never combine `filter` and `clip-path` on the same `<image>`. The
carrier may keep object-local id, role, transform, and `data-pptx-carrier`; it
may own `data-pptx-layer="master|layout"` only when the carrier itself is the
direct fixed atom, and never `data-pptx-placeholder`, `data-pptx-binding`, or
chart/table replacement metadata.

**Decodable sources**: every `<image>` has explicit positive `width`/`height`
and exactly one non-empty `href` or compatible `xlink:href`. A data URI must use
a supported `image/*` MIME type, valid strict base64 when marked `base64`, a
non-empty payload, and bytes that decode as the declared format. An external
asset must resolve, use a supported extension, be non-empty, and decode as
that extension. Registered formats: PNG, JPEG, GIF, WebP, BMP, TIFF, SVG, EMF,
WMF. Explicit template substitution tokens may remain unresolved only during
template checking. Missing, ambiguous, corrupt, mislabeled, or unsupported
sources are errors and are never packaged as zero-byte media.

**Nested SVG is picture-crop transport, not a general viewport**: every
non-root `<svg>` is the exact wrapper accepted by the shared crop parser:

| Part | Required form |
|---|---|
| Outer | Registered `x`, `y`, positive `width`/`height`; four ordinary-decimal unit coordinates in `viewBox`; `preserveAspectRatio="none"`; `overflow="hidden"` |
| Child | Exactly one direct empty `<image>` with one non-empty `href`/`xlink:href`, `x="0" y="0" width="1" height="1" preserveAspectRatio="none"` |
| Context | Only root SVG / ordinary visual `<g>` ancestors; outer may add `id`, supported `transform`, registered layer/carrier metadata, and `data-pptx-frame`, `data-pptx-object`, `data-pptx-shape-id`, `data-pptx-shape-name`, `data-pptx-shape-scope`; an exact imported picture carrier may hold its one §6.4 filter outside this viewport |
| Shape crop | Exact outer `data-pptx-crop="1"`; authored wrappers put the registered, locally resolving image-only clip on the inner image, using `userSpaceOnUse` geometry matching the visible `viewBox`; legacy imported outer clips remain compatible |

The inner image may add only registered `opacity` and that clip. Quantize the
`viewBox` without clamping: every signed crop fits
`-2147483648..2147483647`, with `l + r < 100000` and `t + b < 100000`. Retain
negative/outside-source crops exactly; write redundant `0 0 1 1` as a plain
`<image>`. Extra, indirect, or character content; unknown attributes;
malformed or unrepresentable crops; and general nested viewports fail.
