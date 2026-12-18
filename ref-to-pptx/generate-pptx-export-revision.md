# Generate PPTX — Export Flags and Revision Rounds (Step 7)

Detail for [`generate-pptx.md`](vendor/ppt-master/workflows/generate-pptx.md):
the Step 7.3 export-flag table, the image-readiness reconciliation detail,
postflight fine print, and the full revision-round procedure for a delivered
project. Open with `muse.read` before Step 7.3, and before any revision of a
delivered deck.

## Image readiness reconciliation

When the `Needs-Manual` files arrive, rerun `analyze_images.py`, replace each placeholder, reconcile
every `no-crop` container to the measured native ratio, and rerun the final
checker — which then closes each terminal §VIII row through `spec_lock.md
images`, the exact file, and a real `<image href>`, and validates Sourced
provenance, visible credits, and per-placement pixel scale under `meet` /
`slice` / `none`.

## Step 7.3 export flags

Base command: `python3 ${SKILL_DIR}/scripts/svg_to_pptx.py <project_path>`,
plus `--no-notes` when the effective Speaker Notes outcome is disabled.

| Decision | Flag |
|---|---|
| Explicit editable Chart/Table delivery decision, or a structured `chart` / `table` placeholder slot | Append `--native-charts-and-tables` (markers, templates, semantic tables, and imported charts never activate it; formulas are always native) |
| Final checker reports oversized images | Append `--image-sizing display` |
| Preserved or produced `animations.json` | Keep the base command; the exporter reads the sidecar |
| Deck-wide motion setting | Append the resolved `${SKILL_DIR}/references/animations.md` flags |
| Explicit Custom Animations disable | Keep the sidecar and append `-a none` |
| Explicit all-motion disable | `--no-animations` |
| Final Stage-2 `false` | Neither flag |
| Conversion trace | Do not add `--conversion-trace` to every base export; an explicit `--conversion-trace <path>` writes to that destination instead of the default |

Sound: the optional post-motion pass is `animations.md` §2.2. For a narrated
MP4, `${SKILL_DIR}/workflows/stages/generate-audio.md` owns the delivery
choice.

**Success criterion**: the command exits 0 and produces
`exports/<project_name>_<timestamp>.pptx`,
`validation/<project_name>_<timestamp>.report.json` with `passed` or
`passed-with-warnings`, and `validation/<project_name>_<timestamp>.trace.json`
when `--conversion-trace` was enabled. The exporter itself requires the current
matching `final` quality report and exits nonzero on a missing, unreadable,
unsupported, non-final, blocking, stale, or unverifiable one. Read the compact
`[POSTFLIGHT]` receipt (`status`, `quality_gate`, slide count, warning counts,
paths), disclose material warnings, and never `cat` the full report on
success. Retain the report path for a later `deck_motion` handoff; postflight
proves the package, not a later MP4 audio track.

## Revision Round (delivered project)

A delivered project that comes back with a change stays in this route; planning
does not restart. Act at the owning layer. A wording change, an added
condition, or a re-titled page edits the SVG, then its §IX block,
`notes/total.md`, and every page that repeats the line (a chapter page's route,
the contents page). A page inserted, dropped, or moved renumbers the roster
first — files, footers, contents-page numbers, §IX blocks, `page_rhythm` /
`page_visualizations` rows, `animations.json` keys, `notes/total.md` headings,
same-deck hyperlink targets — then authors or removes the page; whatever the
moved page carried moves with it: a Morph `from` names the new preceding page
and a "next chapter" preview group follows its boundary. A deck-wide colour or
family runs `${SKILL_DIR}/scripts/docs/update_spec.md`; derived tints, pages
designed around the old value, and spec prose naming it are edited by hand; a
generated image that painted the old accent does not follow, and regenerating
it redraws the composition, so report it instead of regenerating unprompted; a
hand-edited Chart/Table fallback is re-stamped before the gate. A renumbered
roster first clears the per-page files under `notes/` and `svg_final/`, which
7.1 and 7.2 only write. Rerun the final quality gate (it compares §IX with
`svg_output/`), `animation_config.py validate`, 7.1 when notes changed, 7.2,
and 7.3; calibration, the early gate, and `verify-charts` return only when a
type role, the first pages, or a chart's geometry changed. Earlier exports
stay; the new ones carry their own timestamp.
