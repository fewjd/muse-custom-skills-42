# SVG contract detail — Imported native PowerPoint shapes (§1.4)

Full tables, accepted-but-warned spellings, and rejection boundaries for these
sections of `vendor/ppt-master/scripts/docs/svg-contract.md`, which keeps the
condensed rules. Cross-referenced sections (§1.5, §6.4, …) live in the sibling
`svg-contract-*.md` files listed in that document's Detail Files.

## §1.4 Imported native PowerPoint shapes

`pptx_to_svg.py` emits rendering-neutral metadata when a visible SVG object
originates from `p:sp`, `p:cxnSp`, or `p:grpSp`. This contract is for lossless
import SVGs and unchanged imported objects that remain Slide-local or inside a
slot during mirror materialization. Ordinary authored SVG does not need these
attributes, and no separate source-payload opt-in marker exists.

| Metadata | Placement | Required behavior |
|---|---|---|
| `data-pptx-object` | Logical `<g>` and native carrier | `shape`, `connector`, `group`, or `picture`; never infer the object kind from path appearance. |
| `data-pptx-shape-id` + `data-pptx-shape-scope` | Logical `<g>` and carrier | Preserve the source part-scoped identity. Export remaps duplicate Master/Layout/Slide ids into page-unique ids before rebinding connector references. |
| `data-pptx-frame="x y width height"` | Logical `<g>` and carrier | Own native `a:xfrm` position and size. Lossless import SVGs and tool-side native records use sufficient precision for exact EMU recovery; the model-facing authoring IR may use the compact page-coordinate spelling defined below. Path bounds, stroke, markers, shadows, and text glyph bounds never replace this frame. |
| `data-pptx-prst` | Preset carrier and logical `<g>` | One of the locked 187 DrawingML `ST_ShapeType` values. |
| `data-pptx-av-*` | Preset carrier and logical `<g>` | Preserve the complete validated DrawingML adjustment formula, including non-`val` formulas. |
| `data-pptx-part="geometry"` | One hidden carrier path | The single native export authority for frame, base fill/line/effect, preset/custom geometry, and object identity. |
| `data-pptx-part="geometry-preview"` / `geometry-detail` | Visible preview group/paths | Render the preset's independent path fill/stroke layers. A hash-locked preview group may mirror the carrier's one filter so a multi-path preset renders one aggregate imported effect; these elements are never emitted as duplicate PowerPoint shapes. |
| `data-pptx-preview-sha256` | Logical preset `<g>` and carrier | Detect edits to visible preset paths or paint. A stale preview fails quality check/export instead of silently reusing old native metadata. |
| `data-pptx-geometry-kind="custom"` + `data-pptx-custgeom` or `data-pptx-custgeom-ref` | Custom-geometry carrier | Preserve the validated original `a:custGeom` subtree. If the visible path hash is unchanged, export writes formulas, handles, connection sites, text rectangle, and path list exactly; edited paths compile from current SVG geometry. |
| `data-pptx-start/end-shape-id/site` | Connector logical `<g>` and carrier | Restore `a:stCxn` / `a:endCxn` after scoped shape-id allocation. A connector may retain one zero frame axis; it must not be expanded from visible stroke or marker bounds. |
| `data-pptx-shape-style` or `data-pptx-shape-style-ref` | Native carrier | Preserve a relationship-free `p:style` independently of text, including shapes with no visible text. |
| `data-pptx-effect-status="unsupported"` + `data-pptx-effect-reason` | Imported `p:sp` / `p:cxnSp` logical object and native carrier; imported `p:pic` carrier and logical object; imported `p:grpSp` logical group; imported table `p:graphicFrame` logical group | Record why an encountered source object or text-run `effectLst` / `effectDag` cannot enter the registered target-specific effect mapping without changing semantics. Checker and export stop with the recorded reason; these attributes are diagnostics, not a preserved effect payload or authoring syntax. |
| `metadata[data-pptx-part="txbody"]` with inline Base64 or `data-pptx-ref` | Logical shape `<g>` | Preserve unchanged `p:txBody`, including an empty text body. Content, whitespace, positioning, visible typography, or incompatible child-topology edits invalidate the payload. A source payload with run-level effects then blocks checker/export instead of losing those effects; an effect-free payload uses the normal SVG text fallback. |

**Compact native metadata transport**: Type A mirror materialization moves
`p:txBody`, relationship-free `p:style`, and `a:custGeom` payloads into the
content-addressed `templates/native_payloads.json.gz` store. It also
deduplicates repeated native restoration fields — object identity, frame,
preset/custom-geometry guards, preview/text hashes, connector endpoints,
payload references, and adjustment formulas — into short
`data-pptx-native-ref` records in the same store. Checker, template-structure
validation, and export validate and hydrate both layers in memory. Keep
Master/Layout, placeholder, layer, editable-object, diagnostic, and editable
chart/table metadata inline; authoritative Chart/Table JSON stays inside its
SVG marker, never in the payload store. Legacy inline Base64 and v1
payload-only stores remain readable.

One effect reason remains its existing plain token. If one imported object has
multiple independent unsupported reasons, both marker copies store the same
deduplicated, lexicographically sorted compact JSON string array in
`data-pptx-effect-reason`; adding a later reason must not overwrite an earlier
one. This array is diagnostic metadata, not an authoring surface.

**Import/authoring representation split**:

| Representation | Contract |
|---|---|
| Lossless import SVG | Immutable native payload and preview evidence in the temporary analysis workspace; never editable template source. |
| Authoring IR bundle | Editable SVG plus model-readable `authoring_summary.json` and tool-only `authoring_manifest.json`. Keep visible intent and document-local `data-pptx-source-ref`, but omit opaque/duplicate carriers. Before hashing, compact safe imported frame/transform coordinates to two decimals. Summary indexes current files; manifest owns source paths/hashes and stays outside model context. |
| `standard` / `fidelity` output | Use §1.5 compact presets; never transplant opaque payload or source topology. |
| `mirror` output | Template_Designer reviews/authors the compact parsed IR; materialization validates refs/graph and publishes that tree without restoring visible lossless subtrees. Recover only supported non-visible semantics; expand fixed Master/Layout wrappers without changing ownership or intended presentation. |

**Model-facing page-coordinate precision** (the canonical checker reports
over-precision as an advisory warning):

| Surface | Precision contract |
|---|---|
| Imported `data-pptx-frame` in authoring IR | At most two decimals; the compact frame owns visible geometry. |
| `data-pptx-bounds` in generated and final template SVG | At most two decimals. |
| `translate(...)`, `rotate(... cx cy)`, and `matrix(... e f)` | Translation/center values use at most two decimals; keep angle and matrix `a b c d` unchanged. |
| Protected values | Never compact path/points geometry, crop/nested-`viewBox` ratios, gradient offsets, opacity, scale, canonical preset frames, or lossless/tool-side frames. |

**Authoring source refs**: `data-pptx-source-ref` is create-template IR-only
and unique per document. Tools resolve it through that document's
`authoring_manifest.json`; models never read the manifest. Extract/re-inline
preserves the ref and vector inventory mapping. Final templates and
`svg_output/` contain no source refs.

**Decoration extraction**: move text-free imported vectors to
`icons/imported/` and leave an inventoried `<use data-icon="imported/...">`.
The editor expands it; unchanged assets restore source objects and edited ones
become page-local vector units.

**Imported source proxy fallback**: only unsupported, text-free, schema-free,
unmarked ornament may use an atomic
`<image data-pptx-source-proxy="native-restore">` preview under
`images/source-object-previews/`. Meaning-bearing content stays readable inline
or reports a conversion gap. Unchanged proxies restore; removing a Slide-local
proxy deletes it, while inherited proxies remain. Proxy edits fail export.
Extraction/proxies are import-time only, never free-authored `svg_output/`.

**Structural-layer boundary**: An unchanged imported logical object may keep
currently supported metadata while it remains Slide-local or inside a slot. An
imported logical `<g>` cannot be assigned to Master/Layout because those layers
require direct semantic atoms. Mechanically expand a fixed-layer source group
into direct atoms, rebuilding a preset when supported and otherwise retaining
the visible SVG fallback. A newly authored compact preset `<g>` from §1.5 is
the sole group exception: validation proves that it compiles to exactly one
native shape/connector. Do not use this normalization to change ownership or
appearance.

**Selective payload**: Keep the lossless import SVG as immutable evidence; do
not copy every metadata block into a template. Mirror publishes the compact
authored subtree and recovers only converter-supported non-visible metadata,
never ordinary visible source XML. Unsupported/edited objects use the SVG
fallback. `data-pptx-replace-with` remains reserved for optional native
Chart/Table replacement.

**Registry and rendering rules**:

- The hash-locked shared registry must equal the independent 187-value shape
  catalog. Missing, duplicate, unknown, or corrupt definitions fail closed.
- Preset preview paths come from the shared DrawingML formula evaluator; do not
  add per-shape Python geometry handlers.
- Preset size is controlled only by `data-pptx-frame` / `a:xfrm`. Adjustment
  formulas control the contour inside that frame and are not rescaled when the
  frame changes.
- A group transform may move, scale, rotate, or flip the complete logical
  shape without invalidating its preview fingerprint. Editing a generated
  `geometry-detail` path directly is unsupported unless the carrier metadata
  and preview fingerprint are regenerated together.
- Unknown or malformed SVG transform operations fail closed. DrawingML cannot
  represent arbitrary shear, so a non-orthogonal transform must stop native
  export instead of being silently approximated as rotation and scale.
- Opaque XML payloads containing any `r:*` relationship attribute are never
  copied into a new slide part. Relationship-bearing text content and
  shape-level `a:blipFill` use the existing rebuilt visual fallback and are
  not covered by atomic `p:sp + p:txBody` rehydration.
- Unknown future presets and explicit `unsupported` geometry status never
  downgrade silently to `rect`; native export stops with the recorded reason.

**Fidelity boundary**: native preset/custom geometry, logical frame, scoped
identity, connector topology, and relationship-free unchanged horizontal
text-body semantics on ordinary shape fills are `Native-stable`. The SVG
preview paint for gradient/pattern `darken`/`lighten` layers is
`Native-normalized`; original group child coordinates, shape-level image-fill
reconstruction, and vertical-text reconstruction are also normalized rather
than byte-identical OOXML.
