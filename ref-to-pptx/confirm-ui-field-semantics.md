# Confirm UI — Field Semantics and Catalogs

Detail for [`confirm_ui.md`](vendor/ppt-master/scripts/docs/confirm_ui.md):
the complete field shapes the server validates, the Stage-2 field rules, and
the finite catalog universe. These fields belong to the Strategist stages, not
to the template-selection receipt.

## Field shapes

- **Enumerable + custom** — canvas/base icons retain blank manual inputs;
  icons single-select (generic SVG style, Emoji, custom, or none;
  `simple-icons` unlisted — Strategist prepares brand marks from content). Mode
  and visual style first show three project `custom` values projected from the
  directions, then the fixed catalog as single-select alternatives. Selecting a
  projected card expands its behavior editor; edits change only the current
  value, and the adjusted active card offers explicit restore.
- **Visual examples for hard-to-name choices** — the full-screen confirmation
  page loads real SVG page samples from `static/style_previews/` for fixed
  `visual_style` catalog choices, and renders real sample SVGs from
  `templates/icons` for the base `icons` field. Project-specific `custom`
  direction cards show their authored summary instead of a nonexistent preset
  asset. Preview copy is fixed role text (big title / section title / body /
  points), not project content, so users compare visual treatment, not
  copywriting. Previews add no fields and do not replace Step 6 live preview.
- **Image usage multi-select** — image sources are selected as one or more
  catalog ids: `ai` = AI-generated, `web` = Web-sourced, `provided` =
  User-provided, `placeholder` = Placeholder, `none` = No images. `none` is
  exclusive. A confirmed non-`none` set is the allowed acquisition-source
  boundary, not a requirement to use every selected source; only explicit
  `image_notes` wording can require a source, asset, or page role.
  Recommendation and result values may be a legacy single string, but new files
  should use an array. Write source ids to `recommend.image_usage` (never bare
  `"custom"` or mixed-source prose) and the usage strategy to top-level
  `image_notes.value`.
- **Closed enumerable** — PPT reading mode (`delivery_purpose` compatibility
  key), generation mode / refine spec, plus AI source only when image usage
  includes `ai`. These have no Custom box; out-of-catalog values snap back to
  the recommended option.
- **Proactive execution booleans** — Final Stage 2 carries top-level
  `proactive_speaker_notes`, `proactive_custom_animations`, and
  `proactive_narration_audio` values as boolean `{ "value": ... }` objects,
  not catalog ids. Defaults are `true`, `false`, and `false`, respectively, for
  notes / custom animation / narration audio when omitted. They control what
  the Agent does proactively only when the user has not explicitly instructed
  otherwise; the latest explicit instruction always wins. They are raw
  evidence: UI/server neither couple nor rewrite them, every combination is
  valid, and all three survive independently as flat booleans in `result.json`. When
  narration audio is enabled, Strategist later resolves the effective Speaker
  Notes outcome to enabled and records `Narration Audio dependency` as its
  Design Spec provenance. Disabling proactive custom animation does not
  suppress the Strategist's advisory motion recommendations; it only prevents
  unrequested custom-animation execution.
- **Open prose** — `audience`, `communication_intent`, `audience_outcome`,
  `core_message`, `delivery_context`, `artifact_afterlife`,
  `content_divergence`, `page_count`. Intent may carry several purposes plus
  priority/sequence (common paths are help text only). `delivery_context`:
  one primary presenter/reader/hybrid/recorded context plus optional secondary;
  hybrid names its lead. `content_divergence` is the source-treatment axis.
  `page_count` may be a range; Strategist resolves the exact §IX roster
  (Executor gets no pagination latitude).
- **Coordinated generative directions** — `design_directions` carries exactly
  three complete candidates authored top-down from the project contract. Each
  has a unique stable id and bundles `custom` mode, `custom` visual style,
  color, typography, icon id, and `custom` generated-image rendering regardless
  of recommended image source. Its localized note is a compact, user-facing
  style summary within one or two short sentences; it does not expose catalog
  ids or reference mechanics. It may reuse localized display labels from
  `catalogs.visual_styles` when they describe the result concisely, but those
  labels are optional vocabulary rather than a selection constraint or required
  mapping; otherwise concise natural language, never the nearest forced label.
  Each candidate is authored top-down within the contract, never assembled
  bottom-up from catalog picks; three exist so one recommendation cannot lock
  the user in, fixed catalogs staying the manual lower layer. Projections are
  unrestricted by catalog relationship and may carry one preset unchanged. The
  three are plainly different whole-deck designs (any component may differ or
  coincide); names/notes/reference counts alone do not distinguish them, and
  identical projections are valid only when authoritative truth leaves nothing
  open, stated in the note. Do not force safe / shifted / bold archetypes.
  After completing all three
  bundles, Strategist writes the strongest overall fit's zero-based index to
  `selected` when no template is installed. With installed template state,
  every candidate obeys the same resolved context; `selected` identifies the
  viable candidate that most fully expresses it, while the other two vary only
  open dimensions — never by weakening template use or splitting segments
  across cards. Array position does not determine preference. That bundle
  becomes the initial default and applies its three custom projections
  coherently. The page can still render legacy top-level `color`, `typography`,
  and `image_strategy` candidates, but new staged recommendations use the
  coordinated bundle.

Direction-local custom projections apply to mode, visual style, and
generated-image rendering; all three are editable after selection and a
selected custom value cannot be blank. The original recommendation remains
immutable so the active whole-direction card can explicitly restore every
edited component without making an ordinary card click destructive. Color /
typography keep their existing manual Custom
cards. Image usage uses source ids plus `image_notes`; closed sets have no
Custom path.

**Stage-2 catalog read gate.** Before choosing component bases, Strategist
reads only `modes/_index.md`, `visual-styles/_index.md`, and
`image-renderings/_index.md`. It authors the three whole solution intents
first, freezes every basis id from those indexes, and only then reads the
deduplicated selected detail files before completing the custom behaviors.
`custom` has no required catalog relationship: one preset may supply a whole
projection unchanged, several may contribute distinct jobs, or none may be
used (examples, not a closed classification). Behavior stays non-empty; omit
any source whose contribution it cannot state; never add a decorative second
basis. Unselected siblings never enter context.

**Stage-1 current-value contract.** Each prose box starts with the
recommendation; the user may retain, revise, or clear it (no non-empty gate).
Submitted strings, including `""`, are preserved through the final
`result.json`; blank means no explicit constraint (downstream default), never a
restored recommendation. Only profile-declared `locked: true` is read-only.

`image_ai_path` is conditional: the page shows it and writes it to
`result.json` only when `image_usage` includes `ai`. Web-sourced /
User-provided / Placeholder / No images paths do not carry an AI backend
choice. Final Stage 2 shows and submits it as one of `auto` / `api` /
`host-native` / `manual` only while its current `image_usage` includes `ai`;
changing sources refreshes that production control on the same page.

## Catalogs — `static/catalogs.json` (the finite option universe)

The front-end loads `/api/catalogs` (served by the confirm server) and falls
back to the static `/static/catalogs.json` if that route is unavailable.
`/api/catalogs` returns the static file **with the `canvas` list synced live
from `config.py CANVAS_FORMATS`** — the set of formats and their `dim` come
from config (single source of truth), while four-language labels/use text
stay in catalogs.json (fallback label synthesized for new config ids). Keys:
`canvas`, `modes`, `visual_styles` (grouped),
`icons`, `image_usage`, `image_ai_path`, `generation_mode`,
`design_spec_depth`, `delivery_purpose`. `simple-icons` is content-driven and
has no option. Each catalog entry is `{ "id", "label", "label_zh",
"label_zh_tw", "label_en", "label_ja", ... }`; descriptions use `desc_zh` /
`desc_zh_tw` / `desc_en` / `desc_ja`, and `visual_styles` groups use `group_zh`
/ `group_zh_tw` / `group_en` / `group_ja`. The front-end falls back to legacy
`label` / `desc` / `group`, so old catalogs still load, but new user-facing
catalog text must cover all four languages (zh / zh-TW / en / ja). English
labels mirror canonical names (`pyramid`, `swiss-minimal`, `Path A`,
`continuous`); zh/zh-TW/ja labels are translated. Descriptions render inline
after the option title. `visual_styles` is `[{group, group_zh, group_zh_tw,
group_en, group_ja, items}]`. For `canvas`, maintain only the four-language
labels in catalogs.json; formats/dimensions are authoritative in config.

## Stage-2 field rules

- `design_directions.selected` MUST be the actual zero-based index (`0`/`1`/`2`)
  chosen after all three bundles are complete; the chosen card is marked
  Recommended and applies its mode/style/image custom candidates together.
  `recommend.*` is only a compatibility hint (may mirror `custom`), never a
  replacement. Legacy aliases accepted; new files write canonical ids. The server
  rejects any fixed mode/style/rendering inside a new direction and any explicit
  `design_directions.selected` outside integer `0` through `2`; omission
  remains readable as a legacy index-`0` fallback. Legacy grids remain readable
  only with three complete palettes and complete typography.
- `custom_candidates` is legacy recommendation-only; new files put the three
  variants in `design_directions`, each separately selectable/editable in
  place. A custom behavior may use zero, one, or many exact catalog bases (no
  cap; each named id a distinct executable job, unstated contributions omitted,
  no decorative second). The UI rejects a selected blank and submits only the
  edited value. Template-backed variants obey inherited identity, prototype
  capacity, and `template_application`.
- Seed `audience`/`communication_intent`/`audience_outcome`/`delivery_context`
  from evidence; users need not supply them and any Stage-1 prose may end blank.
  Contract + `primary_language` stay in `result.json`/`design_spec.md`;
  `spec_lock.md communication` gets `primary_language`, compact
  `audience`/`objective`/`core_message`, and reading mode. Never add a
  `primary_job` enum; common paths (inform/explain/persuade/decide/align/teach/
  report-account/mobilize/record-handoff) are help text, not catalog ids.
- Do not write `recommend.template_reuse_scope` or
  `recommend.template_adherence`. Strategist records those internal exporter
  values later in `spec_lock.md` after inspecting the actual template and
  current content.
- For a confirmed templates-mode handoff, write one editable prose paragraph
  as top-level `template_application.value`. It summarizes **how to use** the
  already selected project-local template after every installed template SVG
  has been inspected: actual prototype use and preservation/reorganization
  decisions, with the exact SVG basename for every prototype-specific rule.
  Explicit user instructions win; otherwise Strategist decides from
  content/workspace, falling back to reference-led use. Reference/augment-only/
  replacement-only are interpretations, never enum values or a menu. The field
  never chooses/changes/reinstalls a workspace; omit for free design. The UI
  returns the string through final Stage 2; Strategist persists it as
  `- **Template Application**: ...` in `design_spec.md §I` for Executor. Never
  replace it with internal reuse/adherence ids.

  Template-mode-only Stage-2 fragment:

  ```json
  {
    "template_application": {
      "value": "选用封面、章节页和数据页原型；跳过示例内容页。品牌标识和页脚保留，正文可按当前材料重组。"
    }
  }
  ```

- `image_notes` is the initial strategy note shown under the image source
  chips. Use it for page-role guidance and constraints: which source applies
  where, what to avoid, which user assets are authoritative, how realistic /
  abstract the imagery should be, and what can remain as placeholders. It is
  intent guidance, not a separate finite option.
- **Color candidates carry the user-facing core `palette`**: `background`,
  `secondary_bg`, `primary`, `accent`, `secondary_accent`, and `body_text`.
  The page renders every role as a labelled swatch with its HEX value visible,
  and offers per-role override inputs for precise single-role edits, plus a
  **Custom color card with a free-text box** — the user can describe the
  palette in words or paste HEX values instead of filling each role; this
  writes `color: { "name": "custom", "custom": "<text>" }` for the AI to
  interpret. Legacy `text` aliases `body_text` (write `body_text` in new files).
  Strategist derives secondary text/borders/state/neutral tiers in
  `design_spec.md` and projects machine values to `spec_lock.md`; those are not
  confirmation choices.
- **Candidate display text is written once, in the confirmed UI language**:
  use the plain keys (`name`, `note`, `mode_behavior`,
  `visual_style_behavior`, `visual`, `mood`, `behavior`). The server accepts
  the plain key or, as legacy fallbacks, any one of the `_zh` / `_zh_tw` /
  `_en` / `_ja` suffixed variants, and the page falls back across them, so
  authoring the same text in several languages only adds output.
- **Typography candidates**: concrete heading/body `primary`, plus `english`
  for non-English decks (omitted English-primary); `cjk`/`latin` are legacy
  aliases. `name` labels the pair, `css` only previews. Bundles differ overall;
  font pairs may repeat. Fixed pairs require `fixed: true`. Catalog `fonts`
  gives language-filtered dropdowns plus Other without limiting recommendations;
  edits mark Custom and refresh preview. Include topic samples.
  [`canvas-formats.md`](vendor/ppt-master/references/canvas-formats.md)
  § "Typography Scale Start" is the single owner of initial body anchors and
  sanity bands; the browser mirrors that rule, and submitted values remain px.
- **Per-role size override** (parallel to color's per-role HEX override):
  besides `body_size`, the page exposes editable inputs for `title` /
  `subtitle` / `annotation`. The browser applies one documented deterministic
  dependency chain: PPT uses `reading mode → body baseline`, non-PPT uses
  `canvas → body baseline`, then every canvas uses `body baseline → unpinned
  role sizes` (ramp: `body ×` §g ratios). Reading-mode/body changes update
  unpinned roles locally; editing body or a role pins it against later
  reading-mode changes. Font-only selection preserves sizes; applying another
  direction or the active card's restore resets baseline + derived unpinned
  sizes. Browser-only: no fetch, no backend re-authoring. Inputs are px with
  approximate pt (`1px = 0.75pt`); finals go to `result.json`
  `typography.sizes {title, subtitle, annotation}` in **px** (no pt/`sizes_pt`).
  They are Strategist anchors; the page plan may add recurring roles, execution
  owns bounded per-occurrence treatment. Candidate `sizes` stay accepted; fresh
  Stage 2 keeps candidate `body_size` as baseline, deriving only missing/
  unpinned roles from the ramp before first render.
- **`delivery_purpose` / Reading mode** (PPT only) decides where meaning is
  carried: `text` self-contained pages (sentences, prose, captions, tables,
  detail); `balanced` shared page/presenter; `presentation` one idea, concise
  claims, visual evidence, speech/notes carrying detail. It governs grammar,
  granularity, density/rhythm, note burden. Cards show **no px** (typography
  owns sizes/defaults); surfaced beside the visual system, separate from intent.
  `recommend.delivery_purpose` pre-selects; `result.json` keeps the key,
  `spec_lock.md` uses `consumption_mode`. Non-PPT omits it.
- **Combined style preview** — a **sticky** "overall impression" strip above
  the color section, pinned under the topbar while scrolling color/icon/
  typography. It applies selected palette + typography (heading `primary` on
  `background`, body `body_text`, `accent` bar, `secondary_bg` chip), repainting
  on color/HEX/font/`body_size` change. It does not replace candidate
  swatches/samples and is an abstract chip, **not** layout preview (Step 6). No
  schema field; derived from color + typography selections.
- **Generated-image direction** appears only for current `image_usage: ai`,
  but all three custom project candidates already exist in `design_directions`
  before that toggle. Turning AI on reveals those candidates immediately
  without a backend rerun, followed by the 20 fixed system styles. Selecting a
  project candidate expands its behavior editor; fixed presets submit their id,
  project candidates `rendering: "custom"` + edited non-empty `behavior`.
  Turning AI off omits `image_strategy` from the result without deleting
  candidates. Catalog-based behavior names exact ids for optional
  `image_rendering_references`; novel behavior has none. Left preview follows
  selection. No image palette (deck colors authoritative; legacy
  `image_strategy.palette` ignored). Illustrated icons/decorative lettering are
  downstream decisions, adding no field or key.
- **`design_directions` page behavior**: the `selected` card carries the
  persistent Recommended marker and is applied first; a custom card shows its
  style-summary note (or behavior fallback), not a preset preview. Clicking an
  inactive card applies every field it owns; projected customs then edit in
  place and lower controls may diverge. The active card shows adjusted state
  with explicit restore of its immutable bundle. `result.json` stores edited
  components, never a direction id.
- `recommend.generation_mode`, `refine_spec`, and `design_spec_depth` are
  Stage-2 production fields. `design_spec_depth.value` is exactly `brief` or
  `complete`: `brief` records each page as a short block list without full page
  copy, while `complete` records full page briefs. `split` generation or
  enabled refinement locks the field to `complete` in the UI, and the server
  rejects a recommendation or final `brief` value under either condition.
- `content_divergence`: free-text Stage-1 source treatment; blank = balanced
  default, facts sourced at every level. Consumed in §IX, recorded in
  `design_spec.md §I`, not `spec_lock.md`. Beautify sends it `locked: true`
  ("keep source wording and page structure verbatim"), read-only and restored
  on every submit. Edit Native PPTX does not surface it (own round-trip plan).
- `lang` is the soft UI-language default (`zh` / `zh-TW` / `en` / `ja`); the
  persisted user choice wins. It never sets `primary_language`.
