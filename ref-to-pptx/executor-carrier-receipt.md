# Executor Carrier-Receipt Review

Detail for [`executor-base.md`](./vendor/ppt-master/references/executor-base.md) §3 Checkpoints. Open with `muse.read` after the final checker passes, before declaring pages complete, and run the review below against the retained page jobs, resource roles, and geometry signatures.

**Mandatory — final carrier-receipt review**: after the final checker passes, compare its `[CARRIERS]` summary (per-page detail under `files[].info.carrier_receipt`) with the retained page jobs, resource roles, and geometry signatures. Counts are not quotas. Repair only where a fact contradicts an active decision, then rerun the final checker once:

| Contradiction | Repair |
|---|---|
| An adopted preset absent from its page | Draw it |
| A directional / step / flowchart relationship drawn as a hand path or polygon where `executor-base.md` §3.0 names a preset | Replace it with the preset |
| A primary image reduced to a minor frame | Restore its planned share |
| Unrelated page jobs collapsing into one neutral construction | Vary the construction by job |

**Absence needs a reason.** Each of these receipt facts needs one written line — what carries that job instead, and why that serves the reader better: a deck-wide `Presets: (none)`; `inline emphasis 0`, `gradients 0`, or `filters 0` on the `Effects:` line; fewer pages carrying a preset or connector than pages whose relationship line (Default: §IX `Relationships`; Quick: the transient relationship statement) names `order` / `link` / `parent` / `membership`; a `Presets:` line naming no carrier-and-field contour; `icons: 0` while §VI (Quick: the prepared pool) registered an icon pool. Answer per family the presets serve, not for arrows alone:

| Family | Members |
|---|---|
| Carrier and field | snipped or one-sided rounded rectangles, plaque, bevel, polygons, pie / arc / donut, frames, corners, folded corner, trapezoid, parallelogram, and the [`native-shape-authoring.md`](./vendor/ppt-master/references/native-shape-authoring.md) §7 modelled forms |
| Direction and sequence | arrows, chevrons, flow nodes |
| Grouping and ownership | brackets, braces, frames, plaques |
| Emphasis and annotation | callouts, badges, banners, stars |

The style, speed, restraint, "text was enough", or "it is editable anyway" are not reasons. Choosing not to use a device is valid; only an unstated reason is not. A family or page without a reason is repaired where the page job calls for it, and the checker reruns.
