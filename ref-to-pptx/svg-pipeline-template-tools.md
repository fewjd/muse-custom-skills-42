# SVG compaction, asset extraction, and template materialization detail

Detail for `vendor/ppt-master/scripts/docs/svg-pipeline.md`. Open when running the compaction/extraction/stamping tools, mirror materialization, or picture extraction; the main document keeps each tool's purpose and command.

## `compact_svg_coordinates.py`

Compact safe model-facing page-space coordinates without rewriting unrelated
SVG formatting:

```bash
python3 scripts/compact_svg_coordinates.py <svg-file-or-directory>
python3 scripts/compact_svg_coordinates.py <template-directory> \
  --inplace --keep-native-frames
```

The default run is a dry-run JSON report. `--inplace` atomically replaces only
changed legacy SVG files. `--keep-native-frames` compacts `data-pptx-bounds`,
translation values, rotation centers, and matrix `e/f`, while preserving canonical
authored-preset or inline native frames. `svg_authoring_view.py` separately
compacts imported model-facing frames because the compact authoring tree owns
visible coordinates; lossless backing only validates identity and recovers
supported non-visible semantics.

The compactor never rounds path/points geometry, normalized crop or nested
`viewBox` ratios, gradient offsets, opacity, scale arguments, rotation angles,
or matrix `a/b/c/d` coefficients. Type A mirror materialization invokes the
same tree-level implementation before its first write. The CLI is a migration
and diagnostic tool; standard authoring is checked read-only.

## `compact_svg_styles.py`

Diagnose or migrate older authoring SVG to shared root/group defaults plus
local overrides:

```bash
python3 scripts/compact_svg_styles.py <svg-file-or-directory>
python3 scripts/compact_svg_styles.py <svg-file-or-directory> --inplace
```

The default run reports proposed changes without writing. `--inplace` prepares
the complete input set first and then atomically replaces changed files. When
every rendered `<text>` has a resolvable typeface, the most common page
`font-family` becomes one root declaration. Descendants retain only true
exceptions. The same pass removes any supported inheritable presentation
attribute or inline declaration that exactly repeats its effective parent
value; it never invents a paint, size, weight, or other non-font default.

PPTX import projections and mirror materialization call the same tree-level
implementation before publishing their authoring SVG. Standard workflows do
not rewrite completed SVG: they pass `--canonical-authoring` to
`svg_quality_checker.py`, which reports any remaining deterministic change as an
advisory warning (run `compact_svg_styles.py <svg_output> --inplace` for
style findings or `compact_svg_coordinates.py <svg_output> --inplace
--keep-native-frames` for page-space metadata on authored project pages, re-run `stamp_native_fallbacks.py --write` on pages
that carry Chart/Table fallbacks because the rewrite changes their
fingerprinted subtree, then rerun the final gate to normalize, or keep the
explicit form). Structured template rosters keep their explicit form: per-slide
compaction would make shared Master/Layout atoms diverge and shift native
fallback hashes, so the normalizer is not applied to them; mirror
materialization compacts its own tree before publication. SVG-to-PPTX accepts
valid explicit declarations either way; canonical compact
authoring is a generated-source contract, not a compatibility restriction on
external SVG input.

## `extract_svg_assets.py`

Factor large vector subtrees out of lightweight authoring IR documents and
replace them with compact `<use data-icon>` references:

```bash
python3 scripts/extract_svg_assets.py <layered_svg_dir> \
  --icons-dir <icons_dir> --icon-namespace imported \
  --inplace --id-prefix layered
python3 scripts/extract_svg_assets.py <flat_svg_dir> \
  --icons-dir <icons_dir> --icon-namespace imported \
  --reuse-inventory <layered_inventory.json> \
  --inplace --id-prefix flat
```

`pptx_template_import.py` and `pptx_to_svg.py --roundtrip` invoke the same
extractor automatically inside their staging transactions. They use the
imported namespace and record thresholds in the adjacent vector inventory so
template materialization and round-trip export can regenerate the same
baseline before comparing edits. The CLI form is for external SVG and legacy
migration input, not a standard post-generation rewrite.

The first pass records a source fingerprint before namespacing each extracted
asset's internal ids. The second pass reuses a fingerprint-matched asset and
writes no duplicate SVG file. Unmatched flat-only subtrees still extract
normally. Use `--clean-stale` on both import-workspace passes to remove stale
generated files for their respective prefixes. In create-template workspaces,
`imported` is the fixed decoration-only namespace: assets live once under
`icons/imported/`, and the working SVGs reference them as
`data-icon="imported/<name>"`. Each asset root and placeholder declares
`data-pptx-asset-role="decoration"`; the v2 inventory repeats that role. The
extractor and both consumers fail closed if a semantic marker or semantic
descendant crosses this boundary. Inventory entries may retain source refs from
eligible decoration subtrees, allowing expansion to reconnect the
authoring-manifest mapping. A rerun on an
already rewritten namespaced projection inventories those references and does
not progressively extract their remaining parent or sibling geometry. An
in-place pass over an authoring bundle refreshes `authoring_summary.json`
automatically.

## `stamp_native_fallbacks.py`

After an SVG-first Chart/Table fallback and its inline JSON projection are
updated together, validate and bind the visible subtree explicitly:

```bash
python3 scripts/stamp_native_fallbacks.py <svg-or-directory> --write
```

Omit `--write` for a read-only preview. The command prevalidates every direct
Chart/Table marker, skips JSON-first markers, and atomically adds/updates only
`data-pptx-fallback-sha256` without reformatting the document. The fingerprint
detects later visible edits; it is not a semantic-equivalence proof.

## `mirror_template_materialize.py`

Validate and publish one Type A PPTX import workspace as a deterministic
structured mirror directly from the importer's layered IR; no per-page edit or
summary refresh is needed:

```bash
python3 scripts/mirror_template_materialize.py \
  <import_workspace> <template_workspace> [--kind deck|layout]
```

The command treats `<import_workspace>/authoring-svg/` as the sole visible
editable source. It reads the tool-only layered authoring manifest internally
and validates source SVG/PPTX hashes, known refs, the source Slide roster and reachable Master/Layout
graph, inheritance visibility facts, source-ref closure, and extracted-vector inventory before it
writes anything. It accepts an absent/empty destination or a project
`templates/` containing unique qualified Brand/Style specs plus, for a
Layout-over-Deck transition, one qualified Deck spec with no staged roster. A
bare spec, active structural roster, SVG, Layout spec, or other template payload blocks direct
materialization; Create Template uses its isolated transition workspace when a
new Layout or Deck must be composed with the other structural kind. It stages the whole
result before atomic publication, so a failed preflight cannot leave a partial
template.

Materialization preserves source Slide order and only the Layout/Master chains
reachable from those Slides. Each source Slide becomes one standalone prototype
with Master + Layout + Slide context resolved. Explicit layer markers preserve
ownership; source Master/Layout identities unused by every Slide produce no SVG.
The v2 report lists source counts plus retained and omitted structure keys.
For PPTX-backed mirror input, `templates/source_themes.json` stores the exact
Theme bytes keyed by retained Master. Structured export validates that sidecar
against the Master roster and installs one Theme per Master; it is not an SVG
prototype or page-authoring input.
It mechanically expands fixed Master/Layout group wrappers into direct atoms,
publishes the current compact visible authoring tree for both changed and
unchanged refs, recovers only supported non-visible semantics such as explicit
text hard breaks, and removes every IR-only source ref. It never replaces an
ordinary visible subtree with lossless source XML. Imported axis-flipped groups retain their
geometry reflection while descendant SVG text receives a matching
counter-reflection, preserving PowerPoint's upright glyph appearance in browser
previews. Supported opaque `p:txBody`,
relationship-free `p:style`, and `a:custGeom` payloads are deduplicated into
`templates/native_payloads.json.gz`. Repeated native restoration attributes
are stored there as short `data-pptx-native-ref` records; page and
imported-vector SVGs retain only those record ids and content-hash payload
references. The native record referenced by an imported text placeholder
carrier owns its authoritative source frame, so the Slide-local frame can
differ from reusable Layout bounds without restoring long exact coordinates
inline. Structural Master/Layout, placeholder, layer, and editable-object
fields remain inline. Source `p:sldLayout@showMasterSp` and
`p:sld@showMasterSp` facts become canonical root
`data-pptx-show-master-shapes` and
`data-pptx-show-inherited-shapes` booleans.

Checker, template-structure validation, and export hydrate both store layers in
memory; legacy inline payload and v1 payload-only stores remain readable.

The published `ppt-master.template-execution-manifest.v1` roster points to one
compact `ppt-master.template-text-slots.v2-min` sidecar per prototype. Each text
slot contains only `selector`, `role`, `current_text`, `text_segments`, and
`tspan_count`; a top-level tool hash covers its selectors and immutable
text/tspan topology and attributes. These records are deterministic tool
diagnostics, not page-authoring inputs. Page-context emits only the complete
prototype's path and SHA for that reference, so the model reads the SVG once
per execution context and reuses it until the SHA changes. The model chooses
semantics and edits only permitted visible text values; a direct JSON-first
Chart/Table may regenerate its derived preview children while keeping marker,
metadata, bounds, and structure. Checker and
structured export validate output attributes, text/tspan topology, and
referenced-resource hashes against
the prototype.

The output routes reusable decoration vectors once to `icons/imported/`, image media to
`images/`, audio and video to their semantic directories, and opaque referenced
files to `native-payloads/imported/`. The JSON report
reports payload occurrence, native-record, unique-byte, and compressed-store
counts and is written to stdout only. It also writes a factual Design Spec
skeleton by default (kind `deck`; choose `--kind layout` for a neutral Layout
publication). The skeleton records canvas, source slide count, Master/Layout keys,
picker names, slots, and a Source Preservation Map. Identity and design prose
remain TODOs; finish them before registration. Resolved workspaces under
`skills/ppt-master/templates/<kind_dir>/` use `templates/design_spec.md`;
all other workspaces use `templates/design_spec.<kind>.TODO.md`, even when their
`templates/` is empty. The `spec_skeleton` receipt records that path.
See [template-tools.md](vendor/ppt-master/scripts/docs/template-tools.md#mirror-publication). This validator/publisher is for Type A mirror,
not `standard` / `fidelity`, loose Type B SVGs, ordinary generation, finalize,
or export.

## `extract_svg_pictures.py`

Normalize one deliberately selected complex SVG object into one PowerPoint
picture. The command accepts exact `<g id>` values only, writes each group as a
tight standalone SVG asset, embeds its local image/CSS dependencies, and
replaces the source group at the same parent index with one `<image>`. Native
export therefore emits one `p:pic` backed by SVG media.

```bash
python3 scripts/extract_svg_pictures.py \
  "<workspace>/authoring-svg/<layered_svg_file>.svg" \
  --select "<group_id>" \
  --resource-root "<workspace>" \
  --images-dir "<workspace>/picture-assets" \
  --inplace
```

Imported PowerPoint groups normally provide `data-pptx-frame`, which is used
as the picture bounds. For a large standalone SVG without frame metadata, the
tool measures the selected group with Playwright; use repeated
`--bounds ID=x,y,width,height` values when browser measurement is unavailable
or when effect overflow needs an explicit frame. `--padding` expands the
chosen bounds. The generated `*_picture_asset_inventory.json` records the
bounds source, asset hash, copied definition ids, and embedded local resources.
Nested selections are accepted only through metadata-only `<g>` ancestors.
When an ancestor carries a transform, style, clip, opacity, or other visual
attribute, select that outer group instead; this prevents applying the ancestor
effect once inside the SVG asset and again to the replacement `<image>`.
Scripts, `foreignObject`, SVG animation, remote resources, and external SVG
fragment references fail closed; local image/CSS resources must stay inside
the declared `--resource-root` and are embedded into the asset.
An in-place rewrite inside an authoring bundle refreshes
`authoring_summary.json` automatically.

This operation belongs only to an explicit `create-template` normalization
decision in `standard` or `fidelity` mode. It does not choose groups, detect
repetition, infer a Master/Layout, or run during ordinary import, free
generation, mirror materialization, finalize, or export. Placeholder, native
single-shape, table/chart, icon-placeholder, and authored-preset groups are
rejected because they already own a different semantic route.

Do not confuse this tool with `extract_svg_assets.py`:

- `extract_svg_assets.py` is a model-readability optimization. It replaces
  heuristic vector runs with `<use data-icon>`, then re-inlines them before
  export so the PPTX still contains native shapes.
- `extract_svg_pictures.py` is an explicit representation change. It replaces
  only named groups with `<image>`, so each result intentionally remains one
  editable PowerPoint picture rather than individually editable paths.

