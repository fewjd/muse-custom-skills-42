# PPTX-to-SVG reverse-import boundaries

Closed reverse-import contracts for `pptx_to_svg.py`. Modes, the
tolerant/strict boundary, and the report contract are in
`vendor/ppt-master/scripts/docs/conversion.md`; open this file when changing
or debugging reverse import.

## Picture and hyperlink import

For Office pictures that carry both a raster compatibility preview on
`a:blip` and an editable SVG relationship in `asvg:svgBlip`, import resolves
the SVG relationship first. The raster relationship is used only when the SVG
relationship or media part cannot be read. The template manifest uses the same
relationship preference for asset identity; its existing missing-media gate
remains strict rather than silently treating the raster preview as the
template's canonical asset.

Supported `a:hlinkClick` on shape/picture `p:cNvPr` and text `a:rPr` becomes
the shared SVG `<a href>` form for absolute external URIs and source-roster
`#slide-N` jumps. A source shape that also has linked inner runs uses the
importer-only `data-pptx-shape-hyperlink` transport to avoid nested SVG anchors.
Unsupported click actions produce a diagnostic; strict import stops.

## Page-transition reverse import

The importer accepts exactly the current generated-transition registry and
validates the source carrier with the same read-back contract used after
SVG-to-PPTX export. It reconstructs the canonical effect and all effective
options, exact `p14:dur`, optional `advTm`, and an internal WAV transition
sound. Sound bytes are extracted under the selected media directory with a
content-addressed filename and referenced from the sidecar.

This is a PPT Master-owned semantic loop, not a general transition normalizer.
Unknown effects, legacy `p:transition@spd`, visual effects without exact
`p14:dur`, `advClick="0"`, malformed carriers, and unsupported or broken sound
relationships produce `transition-not-reconstructed` in tolerant mode;
`--strict` stops. The converter never substitutes `fade` for those cases.

## Finite object-animation reverse import

The importer accepts only rows that pass the current generated-animation
behavior-tree validator and map both their target and optional click trigger to
one unique top-level slide SVG group. It reconstructs the canonical registry
effect, non-default effective options, Animation Pane order, Start trigger,
exact native duration, and relative delay. Repeated targets use `effects[]`;
shape-triggered rows restore `trigger_shape`.

This exact-duration subset covers 199 of the 203 registered effects. The four
native rows without a readable behavior duration—`emphasis_change_font`,
`emphasis_change_font_style`, `emphasis_transparency`, and
`emphasis_bold_reveal`—remain diagnosed because their authored scheduling span
cannot be separated honestly from the following delay. Repeat/reverse/rewind,
acceleration/bounce/restart, after-effects, animation sounds, paragraph or
Chart/SmartArt builds, media commands, unknown behavior trees, and targets that
do not map to a top-level SVG group likewise produce
`animation-not-reconstructed`; `--strict` stops. The importer never invents a
replacement timing tree.

## Native formula reverse import

The importer reconstructs formulas from the native compiler's closed OMML
vocabulary after the import-only color normalization below. One formula-only
`a14:m > m:oMathPara` text shape becomes a bounded
`<g data-pptx-replace-with="formula">` with canonical
LaTeX JSON and a visible linear SVG preview when its carrier is an ungrouped,
unstyled, unrotated rectangular formula shape. Carrier styling, effects,
hyperlinks, or placeholder ownership force diagnosed fallback rather than
silent loss.
Supported `a14:m > m:oMath` zones inside an ordinary paragraph become leaf
`<tspan data-pptx-inline-formula="...">preview</tspan>` markers while retaining
their surrounding text runs. The generated markers pass the same native-object
and inline-formula validators used by SVG-to-PPTX export.

**Color normalization** applies only to `a:solidFill` directly inside
`m:r/a:rPr` or `m:ctrlPr/a:rPr`. Each fill must contain exactly one correctly
namespaced `a:srgbClr` or `a:schemeClr`. The shared color resolver uses the
caller's effective palette and color map, never a fixed `theme1.xml`, and
strictly validates color attributes and the supported `alpha`, `alphaMod`,
and `alphaOff` modifiers even during tolerant import. The importer validates
resource limits before normalization and changes a copy of the OMML only.
Resolved RGB replaces the color node before the unchanged compiler validator
runs. The resolved marker color is the formula's base: block JSON `color` or
inline run `fill`. Serialization omits run and control colors already supplied
by that base or an enclosing local color scope. Only changes to the effective
color become LaTeX `\textcolor` scopes; nested scopes can explicitly restore
the base color when needed. Theme tokens become current RGB values and lose
their original theme-token linkage. Re-export applies the exporter's existing anchor mapping
to marker defaults; local LaTeX color scopes remain explicit RGB overrides.

**Transparency** must remain representable by the destination marker and its
existing exporter. Inline formulas retain one uniform effective alpha across
their runs and controls through the marker's `fill` / `fill-opacity` style;
surrounding runs retain their own opacity. This includes the uniform alpha
emitted by PPT Master's inline exporter with local color overrides. Alpha
must fit DrawingML's 1/100000 precision. Mixed alpha, including an opaque run
or control among translucent ones, is not reconstructed. Block markers keep
RGB in JSON `color`; their existing exporter emits opaque RGB only, so a
translucent block formula also takes the diagnosed opaque-`txBody` path.
Alpha is never discarded to make a formula pass validation.

Canonical read-back uses explicit braces for script bases and argument bodies,
`\left` / `\right` for delimiter nodes, Unicode glyphs for symbols, `\mathrm`
for upright math runs, and `\mathop` for function nodes. Insignificant source
whitespace is not recovered. Recompilation may split or join adjacent runs
with identical effective styling without changing their text or appearance.

This is normalized semantic read-back, not recovery of the author's original
LaTeX spelling and not a general Office Math converter. Multiple color
children, incorrect namespaces, unresolved theme colors, unsupported modifiers,
and unknown OMML remain outside the reversible subset. Every normalized root must
pass the compiler's namespace, element, attribute, structure, size, and depth
gates, and the reconstructed LaTeX must compile again under the same profile.
If any formula in one text body falls outside that boundary, tolerant import
keeps all formulas in that body as readable linear text and retains the
relationship-free source `txBody` as opaque metadata instead of partially
claiming native reconstruction. It records `formula-not-reconstructed`;
`--strict` stops on the same condition.

## Native table and chart import claims

Supported text-grid tables and conservative classic-chart caches carry a
`data-pptx-replace-with` claim plus
`data-pptx-native-authority="json"` beside their SVG preview, with the
authoritative replacement payload in a child
`<metadata type="application/json">`. The parent claim
selects the table or chart schema. Table import requires
exact physical row/grid topology and accepts canonical rectangular merges,
safe solid/no-fill per-side borders, plain multi-paragraph cells, and a closed
run-rich paragraph schema.
Each run requires `text` and may use only `bold`, `italic`, `underline`,
`strike`, `color`, `font_size`, one `font_family`, `lang`, and `alt_lang`.
Presentation-only source run XML without a non-empty `effectLst` / `effectDag`
normalizes. A table-cell run effect disables native replacement and adds a
blocking effect diagnostic. Relationship-bearing text, extensions,
noncanonical/overlapping merges, nonblank merge slaves, unsafe border XML,
non-solid fills, structural line breaks/fields/tabs/bullets, and broken text
topology remain fallback-only.
Markers remain dormant unless a later export uses `--native-charts-and-tables`. That opt-in is
data-object-first: the default fallback still exports as editable DrawingML
shapes, while the opt-in supplies a data source and PowerPoint's
chart/table-specific object model.
The native-object route may normalize styling or omit marker-local details not represented by the
payload, and export reports that risk without disabling an otherwise supported
active marker. Unsupported tables keep their
rendered SVG table; unsupported charts keep a baked preview when one exists.
For the currently supported parsed classic families (column/bar/line/area,
pie/doughnut, scatter, and bubble), a chart without a baked preview receives a
deterministic readable fallback marked
`data-pptx-fallback-kind="normalized"`. Unknown style XML disables the native
replacement claim or falls back to a diagnostic object in tolerant mode;
common solid/no-fill/line/marker forms and scheme colors are normalized for the
SVG fallback and core payload colors, while native opt-in may still normalize
unmodeled alpha, line, marker, or no-fill details. Line-chart null values keep
their gaps: an isolated value has no connecting segment, while its configured
marker and data label remain visible and its numeric value stays in the payload.
Common General, decimal,
grouped, percent, and simple currency-prefix data-label formats render
deterministically; an unknown Excel format program keeps the active payload but
does not claim a normalized fallback. Active types outside the current renderer
continue to use an explicit placeholder marked
`data-pptx-fallback-kind="placeholder"`. Validation and export report that
reconstruction-only fallback as a warning. Default export keeps the
placeholder; when the same group has a valid active chart replacement payload,
`--native-charts-and-tables` may still reconstruct the PowerPoint-native chart.
Invalid or contradictory fallback declarations remain errors. Fallback-only
replacement capability uses `data-pptx-replacement-status` and remains a
warning when the SVG fallback itself is complete. Imported table/chart groups
under this contract carry `data-pptx-import-source="pptx"`, whether active or
fallback-only; generated authoring omits this provenance attribute.

JSON-first imported markers do not use preview freshness to veto native export;
their preview may be normalized or approximate. Free-designed Chart/Table
markers omit the authority attribute and are SVG-first. After their visible
fallback and JSON are synchronized, `stamp_native_fallbacks.py --write` records
`data-pptx-fallback-sha256` over the canonical fallback plus reachable
document-level SVG definitions. A later visible/reference/transform edit makes
that baseline stale. Default export keeps the edited fallback; canonical check
and `--native-charts-and-tables` fail before replacement. A missing/invalid
SVG-first baseline also fails native replacement. The hash detects later edits;
it does not prove that independently authored JSON matches the SVG.

Legacy `data-pptx-native*`, `data-pptx-visual-status`, and
`data-pptx-route-status` spellings remain read-compatible. New importer output
and generated SVG use the replacement/fallback names above. The old
`--native-objects` option remains a compatibility alias for
`--native-charts-and-tables`.

For table style `{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}`, the importer resolves
the normalized `wholeTbl`, `firstRow`, `band1H`/`band2H`, theme color/font, and
direct-format override subset. Other built-in/custom style families remain
outside this guarantee.

The chart importer also accepts the verified column/line/area combo subset,
canonical four-series OHLC stock charts with shared numeric date caches, area
charts with numeric date axes, and verified scatter/bubble charts with a closed
pair of `axes.x` / `axes.y` value axes. Combo primary/secondary plots may retain
independent category caches and workbook ranges. Both the category/value and XY
contracts read back the supported kind/position/visibility, label-position,
number-format, min/max/major-unit, reverse, and major-gridline fields; the native
writer emits every field in those closed contracts. Scatter style is derived
from uniform effective series line/marker/smooth state. The normalized XY
fallback consumes only the two major-gridline flags, not the remaining
axis fields. The importer also accepts radar, safe `of_pie` `serLines`, the
closed axis/title/legend normalization cases, and bar/column `gapWidth` /
`overlap`. `gapWidth` must be one integer in `0..500` and `overlap` one integer
in `-100..100`; both normalize in native output, while malformed, duplicate, or
out-of-range values disable the native replacement claim in tolerant mode and
stop strict import. These additions do not expand the normalized
renderer.
Safe stock series style may pass the structural gate, while stock series,
`hiLowLines`, and up-down bar local styling can still normalize under the
data-object-first contract.
ChartEx import accepts exactly the validated treemap, sunburst, histogram,
pareto, box-whisker, waterfall, and funnel data models. Their supported
hierarchy/category/value/series/subtotal topology round-trips to native output.
Numeric caches must be non-empty and finite, with canonical non-negative counts
and indexes and exact contiguous point topology. Source style, axes, labels,
and binning details may normalize. This is not full `AxisSpec`, arbitrary
ChartEx import or presentation fidelity, arbitrary stock variants, other
date-axis chart families, or unlisted axis semantics. ChartEx native output
still consumes valid payload colors in its color-style part.

Exporter-canonical charts recover canonical solid series/slice colors and exact
one- or two-paragraph title styling; two paragraphs retain their `title` /
`subtitle` roles. This is not a general source-chart style round-trip guarantee.

Concrete slide SVGs resolve `<a:fld type="slidenum">` using the presentation's
`firstSlideNum` display numbering. Standalone master/layout SVGs keep the
literal field fallback because one shared part can serve multiple slides.
