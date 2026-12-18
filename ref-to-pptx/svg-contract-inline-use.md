# SVG contract detail — Inline properties, markers, image clipping, and static `<use>` (§1–§1.3)

Full tables, accepted-but-warned spellings, and rejection boundaries for these
sections of `vendor/ppt-master/scripts/docs/svg-contract.md`, which keeps the
condensed rules. Cross-referenced sections (§1.5, §6.4, …) live in the sibling
`svg-contract-*.md` files listed in that document's Detail Files.

## §1 Inline properties and text grammar

**Registered inline `style` properties** (names only; values follow the
element contract):

| Property family | Allowed inline `style` properties |
|---|---|
| Paint and line | `fill`, `stroke`, `stroke-width`, `stroke-dasharray`, `stroke-linecap`, `stroke-linejoin`, `fill-opacity`, `stroke-opacity`, `vector-effect` |
| Text | `font-family`, `font-size`, `font-weight`, `font-style`, `text-anchor`, `letter-spacing`, `text-decoration` |
| Alpha and definition paint | `opacity`, `stop-color`, `stop-opacity`, `flood-color`, `flood-opacity` |
| Literal geometry | The element-specific properties in §2.1 |
| Preview-only | `shape-rendering`; it does not change native geometry |

Conditional properties with a required XML form stay out of inline style:
`filter="url(#id)"`, `clip-path="url(#id)"`, `marker-start` / `marker-end`,
and `baseline-shift="super|sub"` on `<tspan>` are direct attributes.
`!important`, unknown CSS properties, blend modes, isolation, and backdrop
filters fail quality check.

**Text value grammar**: ordinary generated text uses a non-empty
`font-family`, a finite positive unitless-px `font-size`, `font-weight` of
`normal` / `bold` / an integer hundred from `100` through `900`, `font-style`
of `normal` / `italic`, and `text-anchor` of `start` / `middle` / `end`.
Inheritable text declarations belong only on `<svg>`, `<g>`, `<text>`, or
`<tspan>`; `text-anchor` is invalid on `<tspan>`. Unknown or unmapped
declarations fail checker preflight and native export. Tracking,
underline/strike, text outline/alpha, gradient text, and text filter effects
follow `svg-effects.md` §6.7.

**Compact inherited authoring**: `--canonical-authoring` reports drift from
the compact form (common typography on `<svg>`, shared paint on the nearest
meaningful `<g>`, explicit child overrides) as an advisory warning;
`compact_svg_styles.py --inplace` applies the same normalization on request to
authored project pages, never to structured template rosters.

DrawingML has no arbitrary per-pixel alpha-compositing path. A registered
single-image text picture/texture fill follows `svg-effects.md` §6.3;
arbitrary text-knockout composites, multi-layer image text, and arbitrary
alpha composites remain bake-required before SVG export.

---

## §1.1 Line-end markers

`marker-start` and `marker-end` are supported on `<line>` and `<path>` only
when the referenced marker fits this native-arrow contract:

| Concern | Required form |
|---|---|
| Reference | Exact local `url(#id)` to a `<marker>` in `<defs>` |
| Orientation | `orient="auto"` or `orient="auto-start-reverse"`; the latter reverses `marker-start` while behaving like `auto` at `marker-end` |
| Shape | One direct shape representing a DrawingML `triangle`, `stealth`, `arrow`, `diamond`, or `oval` line end: a 3-vertex `<polygon>` / closed path (triangle), a simple concave 4-vertex `<polygon>` / closed path (stealth), an open 3-vertex path (arrow), a simple convex 4-vertex `<polygon>` / closed path (diamond), or one `<circle>` / `<ellipse>` (oval) |
| Path grammar | One explicit `M`/`L` command per vertex. Triangle, stealth, and diamond paths end in `Z`; arrow paths remain open after the third vertex. No `H`, `V`, curves, or implicit multi-point `L` inside a marker path |
| Color parity | Triangle, stealth, diamond, and oval use a fill matching the parent line stroke. The open arrow uses `fill="none"` and a stroke matching the parent line stroke. DrawingML line ends inherit the line color |

The converter maps these five shapes to their corresponding DrawingML line-end
types. Prefer `<polygon>` for the closed triangle, stealth, and diamond forms;
the open arrow form requires `<path>`. Four-vertex shapes must be simple and
non-degenerate: convex geometry maps to diamond and concave geometry maps to
stealth. Other marker shapes have no native mapping and block export instead
of being silently dropped. Marker type is `Native-normalized`; size is
`Approximate` (`sm` / `med` / `lg`).

PPTX import compatibility, tolerant recovery, strict-mode rejection, and
diagnostic behavior are indexed in
[`conversion.md`](vendor/ppt-master/scripts/docs/conversion.md#import-compatibility-and-recovery-boundary).

---

## §1.2 Image clipping

`clip-path` maps natively only on SVG `<image>` (including an exact crop
wrapper's inner image). Legacy imported crops may retain an outer-wrapper clip
as compatible input.

| Concern | Required form |
|---|---|
| SVG-namespace `<clipPath>` defined inside `<defs>` | Converter looks up one exact local id; missing, duplicate, foreign-namespace, or malformed references fail |
| Contains exactly one direct SVG-namespace supported shape child | Multiple shapes are not composited |
| Shape is one of: `<circle>`, `<ellipse>`, `<rect>` (optional rx/ry), `<path>`, `<polygon>` | These map to DrawingML geometry (preset or custom) |
| No `clip-rule` or `fill-rule`, whether direct or in inline `style` | DrawingML picture geometry has no equivalent winding-rule control |
| Used only on `<image>` or a compatible legacy imported crop wrapper | Shapes, groups, text, and generalized nested SVG targets are forbidden |

| SVG clip shape | DrawingML output |
|---|---|
| `<circle>` / `<ellipse>` | Full-frame `<a:prstGeom prst="ellipse"/>`; the child must exactly cover the image frame. A `userSpaceOnUse` circle requires a square physical frame; a normalized `objectBoundingBox` circle may fill any frame |
| `<rect>` / `<rect rx="..."/>` | A plain full-frame rect is a compatible no-op; rounded form maps to full-frame `<a:prstGeom prst="roundRect"/>` with one physical radius adjustment. The rect must exactly cover the image frame and cannot express non-uniform physical corner radii |
| `<path>` / `<polygon>` | `<a:custGeom>` with coordinates mapped into the image frame |

A contour that depends on even-odd or another explicit winding rule is outside
this mapping and must be rebuilt as one unambiguous visible contour or
pre-rendered.

---

## §1.3 Static same-document `<use>`

Static local reuse is compile-time authoring shorthand. `finalize_svg.py` and
native export replace each qualifying instance with cloned primitive content;
PPTX-to-SVG import emits the resulting primitives and does **not** reconstruct
the original `<use>` / `<symbol>` structure.

| Concern | Required form |
|---|---|
| Reference syntax | SVG 2 form `href="#id"`. Legacy `xlink:href="#id"` remains read-compatible and Live Preview normalizes it to `href`; if both attributes exist, their values MUST match |
| Referenced target | One of `<symbol>`, `<g>`, `<use>`, `<rect>`, `<circle>`, `<ellipse>`, `<line>`, `<path>`, `<polygon>`, `<polyline>`, `<text>`, or `<image>`. Nested local `<use>` is recursively expanded |
| Instance position | Generated `<use x>` / `<use y>` use finite unitless values; an explicit `px` suffix is read-compatible. Omitted values default to `0` |
| Symbol viewport | A referenced `<symbol>` MUST have a finite four-number `viewBox` with positive width/height. Its `<use>` MUST have positive finite unitless `width` and `height`; an explicit `px` suffix is read-compatible |
| Aspect ratio | Default/aligned `meet` values and plain `preserveAspectRatio="none"` are supported. `slice`, `refX`, and `refY` are forbidden |
| Viewport boundary | Symbol artwork MUST stay inside its `viewBox`; expansion does not reproduce symbol overflow clipping |
| Internal references | Author exact `href="#id"` and `url(#id)` fragments. The expander also reads legacy `xlink:href="#id"` and rewrites all instance-local cloned IDs |
| Structural metadata | Neither the `<use>` instance nor its referenced subtree may carry `data-pptx-layer*`, chart/table replacement metadata (`data-pptx-replace-with`, `data-pptx-replacement-*`, `data-pptx-import-source`, or `data-pptx-fallback-*`), or `data-pptx-placeholder*`. Author those objects directly instead |
| Safety limits | A reachable reference chain may contain at most 64 instances, and one SVG may expand at most 10,000 local `<use>` instances |

**Forbidden — unsafe local references**: external/file/data URLs, missing
targets, conflicting `href` / `xlink:href`, unsupported target elements,
circular reference chains; duplicate IDs on the referenced target, the `<use>`
instance, or anywhere in the reused subtree; quoted/whitespace CSS fragment
variants such as `url('#id')`.
