# Confirm UI — Strategist and Template Confirmation Page

> The interactive surface for [`generate-pptx`](../../workflows/generate-pptx.md)
> Step 4. Stage 1 shows the communication recommendation and the
> template/free-design choice on one page and confirms both with one
> submission. That submission writes the Strategist contract to `result.json`
> and the selection sidecar to `template_selection.json`. The agent then
> installs any selected workspace; the server verifies its
> `template_install.json` before exposing final Stage 2, which reads installed
> template state and confirms the coordinated deck solution plus production
> mechanics. The chat path mirrors these boundaries without fabricating UI
> receipts. Full schemas/field semantics: detail files at the end.

## Authority and Scope

[`generate-pptx.md`](../../workflows/generate-pptx.md) owns the Stage-1
combined confirmation/installation order, the Step 4 gate and pipeline order,
and confirmed-value precedence (with this document's `result.json` contract).
This document owns the template option/selection schema and page transport,
the Confirm UI schema, Stage 1 / final Stage 2 field membership, server
launch/wait/shutdown, port and lock behavior, and chat fallback equivalence.

**Hard rule**: detailed Confirm UI behavior lives here and its detail files;
Generate may summarize orchestration but must not duplicate the full schema,
catalog behavior, or launcher lifecycle. The surface decision, chat/delegated
listing, always-on Stage-1 chat handoff, in-run UI → chat switch, and the
authoring shapes of the recommendation/result files are owned by
[`confirm-surface.md`](../../references/confirm-surface.md) (Strategist reads
it); this document keeps server lifecycle, sidecar, catalogs, progression
guard, and the field semantics the server validates.

## `confirm_ui/server.py`

The following launch and wait commands belong to the **UI branch only**
(dependency: `pip install flask`):

```bash
python3 scripts/confirm_ui/server.py <project_path> --daemon         # launch combined Stage 1
python3 scripts/confirm_ui/server.py <project_path> --wait-only --wait-stage stage1  # communication + template selection
python3 scripts/confirm_ui/server.py <project_path> --wait-only       # current final Stage 2
python3 scripts/confirm_ui/server.py <project_path> --daemon --port 5051
python3 scripts/confirm_ui/server.py <project_path> --no-browser
python3 scripts/confirm_ui/server.py <project_path> --timeout 0   # disable idle auto-shutdown
python3 scripts/confirm_ui/server.py <project_path> --shutdown    # Step 4 cleanup (idempotent)
```

- Without `--port`, binds the first free port from `127.0.0.1:5050`; the
  launch log prints the actual URL. `--port N` is exact and fails when
  unavailable. Auto-open is suppressed by `--no-browser`.
- `--daemon` starts the Flask child with browser opening suppressed, accepts
  readiness only when `GET /api/health` identifies this service, project, and
  child, then opens the printed URL and returns. Every Default UI run launches
  into combined Stage 1 and keeps the same process live through final Stage 2.
- Confirm UI and live preview use different defaults (`5050` / `6060`) and
  separate project-local locks (`.confirm_ui.lock` /
  `live_preview/lock.json`); concurrent projects may use different ports.
  Per-project lock at `<project_path>/.confirm_ui.lock` — duplicate launches
  are refused; stale locks (dead pid) are overwritten.
- The wait budget defaults to **590 s** (`--wait-timeout`); on timeout the
  detached server remains live, and the caller re-checks both Stage-1 receipts
  before chat fallback. Idle auto-shutdown after 900 s by default.
- `--wait-only` blocks until the requested receipt (`stage1` for the combined
  submission, default for final Stage 2). An already-persisted receipt returns
  before recovery, so a fast submit is not lost; a dead recorded server
  restarts on the recorded/default port.
- Stage 2 checks the selected roots and the installer's receipt directly.
  There is no manual completion command or handoff sidecar;
  `--complete-template-selection` and `--reset-template-selection` were removed.
- `--shutdown` stops a confirm server left running for this project and exits
  — **idempotent** (a no-op when nothing is running). It tries a graceful
  `/api/shutdown` (which exits gracefully and releases the lock), falls back
  to killing the recorded pid, then clears the lock. Generate Step 4 runs this
  on every path so the selected port is released before live preview starts
  and a never-confirmed page does not outlive Step 4.
- A run starts with `recommendations.stage1.json` containing
  `template_options`; its canonical JSON SHA-256 participates in the option
  digest. Changed content starts a new round and invalidates old selections,
  results, installation receipts and Stage-2 recommendations; unchanged
  content resumes, and completed results stay closed until a new round. To
  repeat identical choices, change top-level `revision`; timestamps/reformatting
  do not start a round. Legacy standalone options/handoff files are ignored;
  old results without the content binding require Stage 1 again. A new round
  deletes nothing, but old files cannot authorize its Stage 2.
- Stage-1 `GET /api/recommendations` embeds the server-built catalog as
  top-level `template_options`; `/api/confirm` validates the rendered digest
  and current candidate keys, then writes `template_selection.json` beside the
  pure `result.json`. There is no separate template-options/confirm endpoint or
  template wait stage. The same APIs serve Stage 2 and strip legacy
  `template_reuse_scope`/`template_adherence`; `free_design` strips a stray
  `template_application`, `templates` exposes it editable in Stage 2.

## Stage-1 template selection (summary)

Template selection shares the Stage-1 page/submit but is a separate artifact
under `<project_path>/confirm_ui/`; selection keys never enter `result.json`.
Full schemas: detail file below.

- Input `template_options`: `schema_version` exactly `1`, `phase` exactly
  `template`, optional non-empty `lang`, required `default_mode`
  (`free_design` for ordinary requests; `templates` for explicit template
  intent or any supplied exact root — it initializes the UI, never locks the
  user), and required `explicit_workspace_roots` (even when empty): unique
  absolute paths to existing directories holding `templates/design_spec.md`,
  project-qualified `templates/design_spec.<kind>.<id>.md`, or legacy
  `design_spec.md`. Do not write library entries into this block; the server
  builds the library catalog only from the four
  `templates/{brands,styles,layouts,decks}/*_index.json` files, deriving each
  direct-child root and validating `templates/design_spec.md`; it never scans
  kind directories.
- Candidates carry server-owned `key`s (library: also `id`/`label`/`summary`;
  explicit: parsed `kind`/`label`; both canonical `workspace_root`). A supplied
  root equal to a registered root reuses the library candidate/key. The submit
  carries `{mode, selection_keys}`, resolved against the server catalog — the
  browser cannot submit arbitrary paths. Exactly one supplied root is
  preselected (editable convenience); several are candidates, none preselected.
- Page model: choose `Free design` or `Use templates` (initialized from
  `default_mode`, always switchable). Only templates mode expands controls:
  Brand/Style/Layout/Deck single-select dropdowns (each including `None`) and
  a Specified checkbox per exact root with path and kinds. Template mode
  cannot submit until at least one root is selected; free design clears all
  selections. At most one contribution per kind across the whole selection;
  each root is atomic and contributes every kind it exposes; Layout and Deck
  may coexist with Layout taking structural precedence; conflicts block
  submission; path order and provenance never grant priority.
- Output `template_selection.json`: `free_design` requires `selections: []`,
  `templates` at least one; library selections are exactly
  `source`/`kind`/`id`/`workspace_root`, explicit `source`/`kind`/
  `workspace_root`; roots unique canonical absolute. `root_snapshots` freezes
  source, kinds, spec identities, and SHA-256 of all files under `templates/`,
  `images/`, `icons/`; `options_sha256` binds the whole Stage-1 recommendation,
  four indexes, and candidates; `selection_sha256` binds mode, sorted
  selections, and snapshots to it. Receipt reads check bytes/drift; external
  changes and snapshot-less old selections require confirming again.
- The Stage-1 submission writes the receipt and Stage-1 `result.json`
  together; Generate reads both exactly once after the Stage-1 wait. Free
  design skips installation. Template mode runs `apply-template-workspace`
  against all selected roots and waits for complete project-local installation
  (each distinct root validated/mapped once, separate specs preserved), which
  the server checks directly. Strategist never reads the source roots; Stage 2
  resolves segment ownership and current-project fit from the installed set.
- Stage-2 readiness: the installer receipt (see
  [`apply_template.py`](template-tools.md#apply_templatepy)) roots, kinds,
  selection digest, installed spec set, active roster, and required hashes must
  match; missing/unrelated/modified installation blocks GET and POST. Extra
  project images/icons allowed; free design needs no receipt.
  `recommendations.stage2.json` carries `selection_sha256` copied from the
  selection; `result.json` is bound to `stage1_sha256` + `selection_sha256`.
  Timestamps never decide readiness. Stage-1 POST includes the rendered
  `options_sha256` (stale page reloads; browser does this automatically). Keep
  confirmed Stage 1 unchanged while authoring Stage 2.

## Fields and catalogs (summary)

Full semantics (previews, catalog read gate, color/typography/sizes, reading
mode, `template_application`, `content_divergence`, catalogs) are in the
field-semantics detail file. Load-bearing rules:

- Stage-1 prose (`audience`, `communication_intent`, `audience_outcome`,
  `core_message`, `delivery_context`, `artifact_afterlife`,
  `content_divergence`) starts from the recommendation, may be retained,
  revised, or cleared, and submits verbatim including `""` — blank means no
  explicit constraint, never a restored recommendation. Only a
  profile-declared `locked: true` field is read-only. `primary_language` is
  required canonical BCP-47 (legacy en/zh/ja/ko aliases normalized; `und` and
  Chinese without script/region rejected); `lang` is UI-only and never sets it.
- `design_directions` is exactly three complete top-down bundles (unique
  stable id; literal `custom` mode/visual style/generated-image rendering with
  localized behavior; icons; six-role palette; heading/body typography;
  complete image strategy even without AI). `selected` is the actual zero-based
  index chosen after all three are complete — array order carries no meaning —
  and applies its bundle coherently as the initial default; projected custom
  values are editable in place, non-blank when selected, and restorable from
  the immutable authored bundle. `result.json` stores edited components, never
  a direction id.
- `image_usage` is an array of source ids (`ai`/`web`/`provided`/
  `placeholder`/`none`, `none` exclusive; legacy single string accepted) plus
  prose in `image_notes`. `image_ai_path` (`auto`/`api`/`host-native`/`manual`)
  and `image_strategy` appear only when `image_usage` includes `ai`.
- Proactive booleans `proactive_speaker_notes` /
  `proactive_custom_animations` / `proactive_narration_audio` default
  `true`/`false`/`false`, are raw independent evidence the UI/server never
  couple or rewrite, and yield to the user's latest explicit instruction;
  narration on makes Strategist resolve Speaker Notes to enabled with
  provenance `Narration Audio dependency`.
- Catalogs: `/api/catalogs` serves `static/catalogs.json` with `canvas` synced
  live from `config.py CANVAS_FORMATS` (authoritative formats/dimensions;
  four-language labels in catalogs.json). `simple-icons` has no option.

## Round-trip data contract

Files live under `<project_path>/confirm_ui/`. Stage 2 requires matching
selection/installation (or free design); chat mirrors the order without
fabricating UI receipts.

The page runs a **two-stage Strategist wizard in one browser session**, each
stage with its own file and top-level `"stage"` selector. The active
unconfirmed stage may be overwritten repeatedly for a better recommendation
(refresh to load it); once confirmed, progression writes the next stage file,
never repurposing the previous. The server derives the active filename from
`result.json` + Stage-1 binding; verified installation gates Stage 2.

| Recommendation file | Declared stage | Page renders | Button | On submit |
|---|---|---|---|---|
| `recommendations.stage1.json` (embedded `template_options`) | `"stage1"` | communication contract (language, audience, intent, outcome, core message, delivery context, afterlife, `content_divergence`; prose may be blank); canvas; template mode/selectors | **Confirm contract & template choice** | writes Stage-1 `result.json` plus `template_selection.json` in one submission; page stays open and polls while the agent installs and the server verifies the selected roots |
| `recommendations.stage2.json` | `"stage2"` | complete deck solution + production (conditional `template_application`, reading mode, mode, page count, visual/color/icons/typography, image usage/rendering/AI path, proactive toggles, generation mode, refine toggle, spec depth) | **Confirm final plan** | writes `result.json` `{ stage: "final", status: "confirmed", <all fields> }`, then shuts the page down |

In the UI branch the AI authors Stage 1 without reading candidate indexes or
workspaces (template facts in context inform only canvas/page range,
[`generate-pptx.md`](../../workflows/generate-pptx.md) Step 4), then launches
the page; in chat/delegated confirmation it authors the same recommendation
before listing candidates. After Stage-1 confirmation it installs any
selection, completes the handoff/equivalent state, inspects only the
project-local template, and authors final Stage 2 once from the actual
contract. Editing the current stage never requests another recommendation;
earlier answers are preserved across transitions. `GET /api/session` reports
`phase: "strategist"` from launch, then `waiting_agent` after Stage-1 submit
until the bound handoff and fresh Stage-2 file exist. `GET
/api/recommendations` is `no-store`; confirmed Stage-1 choices fold back into
the Stage-2 payload so refresh preserves them. Unsubmitted Stage-2 edits are
browser-local; a completed final result is never reopened.

**Progression guard.** Stage 1 requires valid recommendations with embedded
template options; its submit binds the result and selection to that content.
Stage 2 requires the current confirmed result, the selected roots' verified
installation (or free design), and a recommendation with matching
`selection_sha256`. File timestamps do not authorize progression.
`/api/confirm` accepts only the submit stage matching the active filename and
its required predecessor; the declared `stage` must also match the filename. A
confirmed templates-mode workspace does not exempt final Stage 2: its
recommendations must include `template_application.value`.

**Stage-2 production contract**: the server rejects the recommendation unless
`recommend.generation_mode`, boolean `refine_spec.value`, and
`design_spec_depth.value` (`brief` or `complete`) are present;
`recommend.image_ai_path` is additionally required when `image_usage` includes
`ai`. Final submission must retain the direct values (`generation_mode`,
boolean `refine_spec`, `design_spec_depth`, conditional `image_ai_path`) or
confirmation is rejected. `brief` (short per-page block list, no full copy) is
rejected when `generation_mode` is `split` or `refine_spec` is `true` — those
require `complete` (full page briefs); the UI locks the field likewise. A
legacy `result.json` without the field reads as `complete`; a Stage-2
recommendation without it is invalid. Formula realization is Executor-owned,
not a Stage-2 choice; legacy `formula_policy` is tolerated but neither
rendered nor persisted in a new receipt. Full Stage-1/Stage-2/result JSON
examples are in the schemas detail file.

## Final `result.json` consumption

The final shape (schemas detail file) has no template-selection field; the
sidecar, handoff, and installed state own that decision. A final result is the
user-confirmed input contract for the Design Spec, not another recommendation.
After the final wait, Generate Step 4 reads it exactly once and retains it
while Strategist writes and audits `design_spec.md` against every present
field; lock authoring and downstream execution do not reopen `result.json` —
the Design Spec is the durable authority. Only after the audit passes does
Strategist author `spec_lock.md` from it plus execution context, selecting
stable anchors/routing rather than copying every field. Every value is consumed
at the semantic type owned by [`strategist.md`](../../references/strategist.md)
§1 and its field owner — never omitted, substituted, strengthened, or weakened.
An unhonorable requirement is reported/paused under failure recovery, never
deleted to keep the pipeline moving.

- Bespoke mode/style prose lives only in the required behavior sibling; image
  custom prose in `image_strategy.behavior`. Canvas/icons retain free-text
  edge cases, color/typography retain `name: "custom"`, image usage remains a
  source-id array plus `image_notes`. Optional `mode_references` /
  `visual_style_references` / `image_rendering_references` are projected only
  when the confirmed behavior actually uses named catalog sources (no fixed
  limit; novel behavior has none).
- `image_ai_path` selects the Step 5 path, and
  [`strategist-image.md`](../../references/strategist-image.md) §2 retains the
  selected rendering or custom behavior as the deck-level image identity
  anchor; individual prompts still adapt subject, composition, and atmosphere
  within it. The page is default; explicit/failure chat fallback keeps
  identical fields.
- A successful Stage-1 wait is explicitly intermediate and cannot end the
  task: in the same active run the agent writes Stage 2 bound to the selection
  after installation and enters the final wait. Stage-2 **Confirm final plan**
  saves the final `result.json` and shuts the server down (auto-close).

## Scope

- Confirmation surface only — Strategist authors every recommendation; the
  page never generates deck content.
- No SVG / layout preview here — that is the live preview server's job
  (`workflows/stages/live-preview.md`, Step 6).

## Detail Files

- [`confirm-ui-template-selection.md`](../../../../confirm-ui-template-selection.md)
  — sidecar input/catalog/selection model/receipt hashes and installation
  readiness. Open with `muse.read` when authoring/validating template options,
  selections, or installation state.
- [`confirm-ui-field-semantics.md`](../../../../confirm-ui-field-semantics.md)
  — complete field shapes, Stage-2 rules, and `static/catalogs.json` contract.
  Open with `muse.read` when authoring Stage 2 or checking exact semantics.
- [`confirm-ui-schemas.md`](../../../../confirm-ui-schemas.md)
  — full Stage-1/Stage-2/`result.json` JSON examples. Open with `muse.read`
  when writing or validating those files.
