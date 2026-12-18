# SVG contract detail — Authored presets, literal geometry, group opacity, canvas and packaging (§1.5, §2.1, §2.2, §4)

Full tables, accepted-but-warned spellings, and rejection boundaries for these
sections of `vendor/ppt-master/scripts/docs/svg-contract.md`, which keeps the
condensed rules. Cross-referenced sections (§1.5, §6.4, …) live in the sibling
`svg-contract-*.md` files listed in that document's Detail Files.

## §1.5 Authored native PowerPoint presets — machine contract

Selection behavior lives in
[`native-shape-authoring.md`](vendor/ppt-master/references/native-shape-authoring.md);
this section owns the machine contract of the compact canonical fragment that
`preset_shape_svg.py` prints.

| Metadata / structure | Required behavior |
|---|---|
| `data-pptx-authoring="preset"` | Appears once on the logical `<g>`; distinguishes strict project authoring from legacy/imported metadata. |
| `data-pptx-object` | `shape` or `connector`; connector-family presets must use `connector`, and `connector` must use a connector-family preset. Authored connectors require `fill="none"` plus a visible stroke and export as unconnected `p:cxnSp`. |
| `data-pptx-prst`, `data-pptx-frame`, `data-pptx-av-*` | Generated together from the locked registry and written once on the logical group. The frame is the helper's exact four-part, space-separated ordinary-decimal spelling and remains authoritative even when visible path bounds differ; commas, scientific notation, leading `+`, and redundant decimal spellings are rejected. |
| Local `fill` / `stroke` plus supported paint attributes | Base paint is written once on the group; a visible stroke also carries an explicit width. Canonical page/template authoring keeps channel paint local. Compatible ancestor paint/opacity may compose under the general SVG rules and receives a recommendation warning. |
| Optional direct `filter="url(#id)"` | Shape presets only: the helper writes one exact local reference to a direct `svg-effects.md` §6.4 filter definition. It compiles once on the complete native shape; connector presets, inline style, ordinary group filters, and child-path filters remain unsupported. |
| Ordered direct `<path>` children | Browser-visible registry layers only. Each child writes just its required path-level fill/stroke override; labels and decorations stay outside the atomic group. |
| No carrier / wrapper / fingerprint | `data-pptx-part`, hidden geometry carriers, preview wrappers, and `data-pptx-preview-sha256` belong to expanded import/compatibility transport, not canonical project authoring. |

Template ownership metadata is orthogonal to preset geometry. After inserting
the complete helper output, `create-template` may add only the registered
`data-pptx-layer`, `data-pptx-editable`, `data-pptx-carrier`, or
`data-pptx-role` attribute needed by the surrounding structured contract. It
must not change preset/frame/adjustment/paint metadata, the filter reference,
or any direct path.

**Reusable-template boundary**: a project-owned canonical template may retain
one complete helper-generated atomic fragment when the stock preset is an exact
semantic match and both its paint and optional effect stay inside the authoring
boundary. The fragment is an executable exemplar and one semantic atom, not a
freely editable template primitive. It may be Slide-local, the one carrier of
an `object` slot, or a direct Master/Layout fixed atom. An adaptation may reuse
it unchanged only when preset, frame, adjustments, paint, and the optional
filter reference are unchanged; otherwise regenerate the whole fragment with
the helper. Imported, mirror, and third-party templates are never upgraded by
contour inference.

**Authoring paint/effect boundary**: v1 accepts `none` or six-digit solid HEX
fill and stroke, optional fill/stroke opacity, stroke width, line cap, line
join, and one shape-only local filter id under `svg-effects.md` §6.4. Use
ordinary SVG for gradients, patterns, or other treatments outside this narrow
contract. Registry-derived multi-path darken/lighten colors and other
contextual derivatives need no separate lock row unless they become a
recurring named role. Mirror preserves source paint under §1.4 instead.

**Validation**: quality check and export both rerender authored fragments from
`preset + frame + adjustments + group paint` and compare every visible path and
path-level paint override directly. They separately validate the optional
effect reference through `svg-effects.md` §6.4. Registry-path edits, geometry
metadata that leaves those paths stale, unknown adjustments, invalid or
unresolved filter references, out-of-range frames/transforms, zero-scale
transforms, and shear/skew fail closed. Export expands the validated compact
group only in memory and reuses the lossless native-shape conversion path.
Older authored carrier/preview fragments remain compatible as ordinary
Slide-local input and receive a non-blocking migration warning; they do not
gain the new compact group's structured-atom exception. `pptx_to_svg` expanded
output remains the lossless round-trip form and is not warned as authored
input.

**Fidelity boundary**: an unchanged authored fragment is `Native-stable` as
one `p:sp` or `p:cxnSp`. Text remains outside the atomic fragment and may
export as a grouped editable text box. Authoring v1 creates only unconnected
`p:cxnSp`; it does not accept hand-written endpoint/site metadata. An
`actionButton*` preset maps visual geometry only. Preset appearance never
invents connector attachment, action behavior, navigation targets, or
hyperlinks; link behavior is authored under
[`native-hyperlinks.md`](vendor/ppt-master/references/native-hyperlinks.md).

---

## §2.1 Literal geometry lengths and inline geometry

**Direct geometry length grammar**: generated SVG writes the following XML
geometry values and `stroke-width` as finite unitless ordinary decimals in the
page `viewBox` coordinate space. The explicit `px` suffix is read-compatible
and receives a recommendation warning. No other unit is registered for this
surface.

| Element / surface | Direct length attributes |
|---|---|
| `<svg>`, `<rect>`, `<image>`, `<use>` | `x`, `y`, `width`, `height`; `<rect>` also `rx`, `ry` |
| `<circle>` | `cx`, `cy`, `r` |
| `<ellipse>` | `cx`, `cy`, `rx`, `ry` |
| `<line>` | `x1`, `y1`, `x2`, `y2` |
| `<text>` / positional `<tspan>` | `x`, `y`; `<tspan>` also `dx`, `dy` |
| Any supported painted element | `stroke-width` |

`width`, `height`, `r`, `rx`, `ry`, and `stroke-width` must be non-negative;
the stricter positive `<use>` symbol-viewport rule remains in §1.3. `pt`,
`pc` / `pica`, `in`, `cm`, `mm`, `q`, `em`, `rem`, percentages, unknown units,
non-finite values, expressions, scientific notation, leading plus signs, and
trailing decimal points are invalid here even when generic SVG/CSS defines
them. A missing attribute may use its documented SVG/project default; an
explicitly supplied invalid value never falls back to that default.

**Inline geometry in `style`**: the following properties may appear in the
same element's `style="..."`. The pipeline materializes them as XML geometry
attributes before SVG post-processing and native PPTX conversion; an inline
declaration overrides an existing same-name XML attribute.

| Element | Recognized properties |
|---|---|
| `<rect>` | `x`, `y`, `width`, `height`, `rx`, `ry` |
| `<circle>` | `cx`, `cy`, `r` |
| `<ellipse>` | `cx`, `cy`, `rx`, `ry` |
| `<image>` | `x`, `y`, `width`, `height` |
| `<svg>` | `x`, `y`, `width`, `height` |
| `<use>` | `x`, `y`, `width`, `height` |

Every non-zero inline geometry value is one finite `px` literal, such as
`120px` or `-8.5px`; exact zero may be unitless. `width`, `height`, `rx`,
`ry`, and `r` must be non-negative. Percentages, `auto`, `calc()`, `var()`,
`!important`, `inherit`, and every other unit are forbidden. Line endpoints,
text positions, path data, and polygon/polyline points remain XML attributes.

`<style>`, `class`, selector rules, external stylesheets, and imported styles
remain forbidden. This contract is only for literal declarations in an
element's own `style` attribute; PPT Master does not compute CSS cascade or
custom properties. Root canvas authority remains the `viewBox`, regardless of
root `<svg>` compatibility width/height values. The shared coordinate and
geometry implementation is
[`utils.py`](vendor/ppt-master/scripts/svg_to_pptx/drawingml/utils.py).

---

## §2.2 Group opacity

DrawingML has no isolated group-alpha model. The converter accepts
`<g opacity="...">` and inline group `opacity` by multiplying group alpha into
descendants. That path is `Approximate`; nested group/child alpha multiplies,
and `--native-charts-and-tables` rejects transparent native table/chart
markers. The quality checker reports a non-blocking fidelity warning so
existing or intentionally authored input can continue without modification.
New `svg_output/` puts alpha on the affected descendant paint, text run,
picture, or supported effect instead.

---

## §4 Canvas and packaging boundaries

**Canvas authority**: `viewBox="0 0 W H"` with positive integer pixels.
Numerically equivalent spellings and positive fractional imported dimensions
remain compatible; export quantizes once at `1 SVG px = 9,525 EMU`.
Invalid/non-finite values, non-zero origin, non-positive size, or unsupported
PowerPoint dimensions are errors. Optional root `width`/`height` do not
override `viewBox`. Root `<svg>` transform is forbidden; nested crop and
`<symbol viewBox>` keep their own contracts.

**Native PowerPoint background promotion**: outside structured mode, the first
eligible visual layer may be a direct full-canvas `<rect>` or one inside a
simple single-child group. Its fill must have a registered native mapping
(solid, linear/radial gradient, or preset pattern), and it must have no
transform, filter, clip, rounding, or visible stroke. Export writes the fill as
Slide `p:bg`; image elements remain pictures. A rebuilt round-trip slide keeps
its source `p:bg`, so a new full-canvas `<rect>` there stays a shape at its SVG
paint position. Structured routes use the
narrower explicit solid-background ownership contract in
[`pptx-structure-interface.md`](vendor/ppt-master/references/pptx-structure-interface.md).

**Flat packaging**: `pptx_structure.mode: flat` keeps represented objects
Slide-local; export emits one clean Master plus Blank Layout, removes stock
content placeholders/Layout inventory, and retains the standard
date/footer/slide-number hooks. Without a Layout/Deck owner, Quick uses the
same ownership with converter-default theme scaffolding. Reusable Layouts are
mapped through `page_layouts` / `page_pptx_layouts` in Default and inferred
from the complete structured SVG roster in Quick; ownership is never inferred
from repeated Slide-local geometry.

**Root-group bounds checks**: every visible direct root `<g>` except a compact
helper-authored preset atom declares root-coordinate
`data-pptx-bounds="x y width height"`. The checker fails ordinary root-group
overlap exceeding `1px` on both axes (structured slots, structural-role groups,
and off-canvas Morph staging groups are exempt; structured Slide-local groups
are not). It compares each subcanvas with the root `viewBox`, and estimable
descendant text — including both multiline `<tspan>` forms — with the
subcanvas using the shared per-run width estimate, inline-formula height
envelope, and DrawingML wrapping headroom; it separately compares estimable
visible text with the root `viewBox` before that headroom. Per side, overflow
through `1px` is ignored; module-boundary overflow warns through `5%` and
fails above `5%`, while any larger root-`viewBox` text overflow fails. Bounds
do not clip or reflow; unestimable visible text receives an advisory warning.
Only a wholly off-canvas direct-root Morph endpoint may set
`data-pptx-morph-staging="true"`; its own module bounds still apply, retained
Morph uses an explicit pair, and the marker never excuses partial page
overflow. Primitive fallback (a root with no top-level `<g>` at all) is capped
at 8 visible primitives.
