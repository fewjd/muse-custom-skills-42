# SVG contract detail — Lines/dashes, text property grammar, transforms, freeform grammar, thick-circle shorthand (§6.6–§6.10)

Full tables, accepted-but-warned spellings, and rejection boundaries for these
sections of `vendor/ppt-master/scripts/docs/svg-contract.md`, which keeps the
condensed rules. Cross-referenced sections (§1.5, §6.4, …) live in the sibling
`svg-contract-*.md` files listed in that document's Detail Files.

## §6.6 Lines, dashes, caps, joins, markers

| Surface | Contract / native result |
|---|---|
| Solid stroke/width/alpha | `Native-stable` editable line |
| `4,4`; `6,3`; `2,2`; `8,4`; `8,4,2,4` (comma or space separators) | `dash`; `dash`; `sysDot`; `lgDash`; `lgDashDot` (`Native-normalized`) |
| Canonical custom dash | Exactly two positive finite unitless ordinary decimals (`dash gap`); export scales/quantizes against stroke width; `Native-normalized` |
| Compatible custom dash | Three or more positive finite unitless values reduce to the first pair with a checker recommendation; compatible numeric spellings also warn |
| `stroke-linecap` | `butt`, `round`, `square`; `Native-stable` |
| `stroke-linejoin` | `miter`, `round`, `bevel`; `Native-stable` |
| `vector-effect` | Exactly `none` or `non-scaling-stroke`; export resolves the choice into native line width (`Native-normalized`) |
| `stroke-dashoffset` | No general line mapping; allowed only as a direct finite unitless ordinary-decimal attribute on a §6.10 thick-circle shorthand (`px` suffix warns) |
| Gradient stroke | §6.3; re-import may flatten to first stop |
| `marker-start` / `marker-end` | §1.1 native line end; type `Native-normalized`, size `Approximate` (`sm/med/lg`) |

The dash grammar is closed: exact lowercase `none`, or at least two finite
unitless numbers separated by whitespace or one comma. A leading plus sign,
exponent, trailing decimal point, surrounding whitespace, or longer custom list
is compatible input with a non-blocking normalization recommendation. Unknown
units, one-value arrays, empty or repeated comma fields, non-finite values,
and negative or zero entries are errors (the only zero exception is a gap on
the §6.10 thick-circle element). Cap, join, and `vector-effect` accept only the
exact lowercase tokens above; surrounding whitespace warns, every other token
is an error. PPTX import treats unsupported line properties as source
diagnostics: tolerant mode retains the object and omits only the unsupported
outline; `--strict` retains the closed rejection behavior.

## §6.7 Text property grammar

| Property | Canonical authoring | Compatible input | DrawingML mapping / rejection boundary |
|---|---|---|---|
| `font-weight` | `normal`, `bold`, or an exact integer hundred from `100` through `900` | `medium` → `500`; `semibold` → `600` | `normal` and `100..500` map to regular; `bold` and `600..900` map to `b="1"`; numeric weights are `Native-normalized` |
| `font-style` | `normal` or `italic` | None | `italic` maps to `i="1"`; oblique, angle, relative, and CSS-wide values are invalid |
| `text-anchor` | `start`, `middle`, or `end` on `<svg>`, `<g>`, or `<text>` | None | Maps to left/center/right paragraph alignment plus normalized frame position; invalid on `<tspan>` |
| `text-decoration` | `none`, `underline`, `line-through`, or `underline line-through` | `line-through underline` → canonical order | Maps to the single underline and strike run properties; unknown, repeated, or substring-like tokens are invalid |
| `baseline-shift` | Exact direct `super` or `sub` on `<tspan>` | None | Maps to editable `a:rPr@baseline` at `30000` or `-25000`; does not resize the run; invalid as inline style or on any other element; cannot combine with an inline formula marker |
| `letter-spacing` | Finite unitless ordinary decimal SVG px | The same decimal with `px`, `pt`, or `em`; normalized to unitless px | Maps to `a:rPr@spc`; the final value must fit DrawingML `-400000..400000`, and negative tracking must leave every generated run with a positive estimated advance and its text frame with a positive extent; keywords, percentages, exponents, leading plus signs, trailing decimal points, non-finite values, and other units are invalid |
| `font-size` | Finite unitless SVG px | `px`, `pt`, `pc`/`pica`, `in`, `cm`, `mm`, `q`, `em`, `rem` (recommendation warning) | Converted to SVG px, then editable DrawingML point size; unsupported units/percentages error |

Registered inheritable text properties follow SVG inheritance, including
declarations on the root `<svg>`: inline `style` overrides the same element's
direct attribute, which overrides its ancestor. `baseline-shift` is the narrow
exception: declare it directly on the owning `<tspan>`. Every declaration is
validated even when a later declaration overrides it.

**Negative tracking**: after run assembly, each output run must retain a
positive estimated advance using the quantized `sz` and `spc` values that will
be written; a wider sibling run or paragraph line cannot hide a run whose
aggregate advance would reverse or collapse. The generated text frame must
retain a positive horizontal and vertical extent. The checker rejects directly
measurable single-line violations, and the converter revalidates every run and
frame before writing OOXML without clamping or hiding a non-positive value.
Adjacent authored runs with identical final run properties form one output run
before sizing; splitting text across equivalent `<tspan>` nodes is not a
tracking escape hatch. Width estimates count the registered project text
clusters (combining marks, variation selectors, emoji modifiers and ZWJ
sequences, paired regional indicators, same-script virama conjuncts receive no
internal spacing). An unchanged imported native text body reuses the geometry
carrier's frame and attaches the preserved `txBody` payload.

**Element-specific text surface**:

- Inheritable text declarations belong only on `<svg>`, `<g>`, `<text>`, or `<tspan>`; placing them on geometry, image, definition, or reuse elements is an error.
- `<text>` accepts `x`, `y`, registered paint/alpha/run properties, the text properties above, `font-family`, `font-size`, direct `filter`, direct `transform`, `xml:space`, `id`, and project `data-*` metadata.
- `<tspan>` accepts `x`, `y`, `dx`, `dy`, registered paint/alpha/run properties, `font-family`, `font-size`, `font-weight`, `font-style`, `letter-spacing`, `text-decoration`, direct `baseline-shift`, `xml:space`, `id`, and project `data-*` metadata. It does not accept `text-anchor`, `filter`, or `transform`.
- `word-spacing`, `dominant-baseline`, `alignment-baseline`, font shorthand/variant/stretch/feature/variation/synthesis controls, `font-kerning`/`kerning`, `font-size-adjust`, `line-height`, text alignment, indent/shadow/rendering controls, white-space/word-break/hyphenation controls, `writing-mode`, `vertical-align`, `direction`, `unicode-bidi`, `text-transform`, and any other unregistered `font-*` / `text-*` property are errors as direct attributes or inline style.

**Project text whitespace**: `xml:space` is valid only as an exact direct
attribute on `<text>` or `<tspan>`, accepts only `default` and `preserve`,
inherits through the text tree, and may be reset on a child `<tspan>`. The
project maps it to the visible Chromium/SVG2 behavior used by Live Preview:
XML line endings and tabs become U+0020; in `default` mode contiguous spaces
collapse across inline run boundaries and leading/trailing default-mode spaces
in the resulting chunk are removed; in `preserve` mode every U+0020 remains
significant. Only XML whitespace is normalized — NBSP, ideographic space, and
other Unicode spacing characters remain literal. Source line breaks do not
create PowerPoint paragraphs.

Bullet detection allows optional leading whitespace, requires non-empty
content, and leaves non-leading decorative glyphs as ordinary text; `·`/`•`
become `•`, the other registered leaders (`● ▪ ■ ◆ ◇ ◦ ‣`) stay unchanged, and
the marker run supplies color/alpha. Imported double underline/strike
normalizes to single. Text outline is solid only; shadow/glow applies to
`<text>` only and is `Approximate`.

## §6.8 Closed transform grammar

| Surface | Contract / fidelity |
|---|---|
| `rotate(angle[, cx, cy])` | Geometry/image/text/ordinary group; `Native-normalized` |
| `translate(x y)` | Geometry/image/group; pure translation also safe on text; `Native-normalized` |
| Positive scale / negative mirror | Geometry/image or a group/use whose expanded visual subtree is geometry/image only; explicit pivot; `Native-normalized` |
| `matrix(a b c d e f)` | Geometry/image or the same geometry/image-only group/use; transformed axes finite, non-zero, orthogonal; excludes rounded rectangles and subtrees containing them; `Native-normalized` |
| Source order | Back-to-front PPT z-order; `Native-stable` |
| `<g opacity>` | Compatible approximate mapping; §2.2 |
| Local `<use>` | §1.3 compile-time reuse; `Native-normalized` |

Use only lowercase `translate`, `scale`, `rotate`, and `matrix` with exact
finite unitless argument counts: `translate` 1/2, `scale` 1/2, `rotate` 1/3,
`matrix` 6. Separate arguments and operations with whitespace or one comma.
Leading/trailing/repeated commas, adjacent operations without a separator,
units, unknown functions, and incomplete input fail quality check and export.
A supported leading `+`, exponent, or trailing decimal point is compatible
input with a normalization warning. Model-facing translation values, rotation
centers, and matrix `e/f` use at most two decimals (§1.4); angles, scale
arguments, and matrix `a/b/c/d` retain the precision the transform requires.

A text transform is either a translate-only list or one rotate operation; a
group containing text follows the same limit. `skewX`, `skewY`, zero or
non-orthogonal axes, and shear matrices are forbidden. Native chart/table
markers allow translate/scale only. The §6.10 thick-circle shortcut does not
inherit general transform support. Positive rotation is clockwise and pivoted
rotation normalizes the native frame. Every cumulative matrix, including
transforms split across ancestors, must remain finite, non-zero, and
orthogonal; importer/live-editor matrices do not expand the hand-authored
contract. During mirror materialization, imported PowerPoint groups with an
axis flip keep their geometry reflection while each descendant SVG text node
receives the matching counter-reflection; the tool-side native record retains
the source group flip.

## §6.9 Freeform grammar and rounded rectangles

| Input | Native normalization | Fidelity |
|---|---|---|
| `M/L/H/V`, absolute or relative | Absolute `M/L` | `Native-normalized` |
| `C` | Cubic Bézier | `Native-normalized` |
| `S/Q/T` | Explicit cubic controls | `Native-normalized` |
| `A` | Cubic segments of at most 90° | `Approximate` |
| `Z`; polygon/polyline | Closed/open freeform | `Native-normalized` |

Generated `path@d` and `polygon` / `polyline@points` use finite unitless
ordinary decimals and only the commands above; each command accepts its
uppercase absolute and lowercase relative form. Native export consumes the
complete attribute and never extracts recognizable fragments while ignoring
other characters. Finite scientific notation, a leading plus sign, and a
trailing decimal point are read-compatible with recommendation warnings.
Unknown commands or characters, misplaced/repeated commas, non-finite numbers,
missing attributes, incomplete command groups, and odd point counts are
invalid. A path starts with `M` / `m`; `A` radii are non-negative and both arc
flags are exactly `0` or `1` (separator-free flag sequences parse as
individual tokens). A polygon has at least three coordinate pairs and a
polyline at least two. Command identity, relative coordinates, shorthand, arc
parameters, and original handles are not retained; geometry needs non-zero
bounds. Do not depend on `fill-rule="evenodd"`.

| Rounded rect input | Result |
|---|---|
| One positive radius, or `0 < rx == ry <= min(width,height)/2` | `Native-stable` adjustable `roundRect` without distorting transforms; the same short-side limit applies to one-radius input |
| `0 < abs(rx-ry) < 0.5px` after scaling | One normalized native radius; `Approximate` |
| `abs(rx-ry) >= 0.5px`, either positive | Cubic custom geometry; no radius handle; `Approximate` |
| Equal radius above half the short side | Native short-side clamp may differ from SVG; `Approximate` |

## §6.10 Thick-circle shorthand

`Approximate`, non-position-sensitive use only:

- One circle per segment; `fill="none"`; the circle may use one `rotate` for its start angle, and ancestor transforms must be translate-only.
- Exactly two non-preset finite unitless ordinary-decimal values (`dash gap`); `stroke-dashoffset` is a direct finite unitless ordinary-decimal attribute.
- `0 < stroke-width < 2r`, `stroke-width/r >= 0.15`, `0 < dash < 2πr`, `gap >= 0`, and `dash + gap >= 2πr - 1` SVG unit (the one-unit tolerance exists only for integer-rounded circumference values).
- Native construction uses only the first dash and re-imports as a freeform. Its native start is 90° counterclockwise from the SVG preview; use explicit arcs whenever start angle, cap, or radial precision matters.

Explicit arc sectors are editable `Approximate` freeforms; calculated endpoints
survive subject to EMU rounding, and `A` curves remain cubic approximations.
Thin circles using a §6.6 preset/two-number dash stay `Native-normalized`
ellipse lines.
