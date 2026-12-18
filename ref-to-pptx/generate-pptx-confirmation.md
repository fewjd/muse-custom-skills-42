# Generate PPTX — Confirmation and Planning Detail (Steps 1–4)

Detail for [`generate-pptx.md`](vendor/ppt-master/workflows/generate-pptx.md):
Step 1 conversion, Step 2 import/workflow-log, Step 3 candidate preparation,
and Step 4 loads, fact channels, UI/chat confirmation, spec→lock sequence,
notes, production fields, and formula/narration rules.
Open with `muse.read` before Step 1, and keep it open through Step 4.

## Step 1 conversion detail

The dispatcher writes standard Markdown plus a conversion profile beside each
source. Use `-t <type>` only when detection is ambiguous and `-o` only when a
specific output location is required (an output directory for multiple or
directory inputs). PPTX sources also receive standard intake in
`<project>/analysis/` after Step 2. Backend details:
`${SKILL_DIR}/scripts/docs/conversion.md`; its § Image Orientation Review
applies when the user requests correction, converted text asks for rotated
viewing, or a downloaded asset is visibly sideways (never launch its legacy
HTML tool).

**Sufficiency test**: after reading direct and converted content, run
`${SKILL_DIR}/workflows/stages/topic-research.md` only for gaps where the
requested outcome would otherwise require inventing, omitting, or leaving
unsupported an externally verifiable claim. A closed corpus stays within the
supplied material; file presence or length is irrelevant. Research records
facts and adopted URLs in its pair; Step 2 fetches no adopted page, and Step 5
acquires only Strategist-selected assets after final confirmation.

**EMF/WMF from DOCX/PPTX**: embedded Office vectors land in `images/` with
`image_manifest.json` as first-class §VIII assets. Never convert them to PNG;
export embeds them at full vector fidelity, and a blank browser preview is
expected (`${SKILL_DIR}/scripts/docs/project.md`; export behavior in
`${SKILL_DIR}/scripts/docs/svg-pipeline.md`).

## Step 2 fine print

**Workflow log**: initialization creates `<project_path>/validation/workflow.log`;
later project-scoped Python tools record their command envelopes there
automatically (prefix `PPT_MASTER_PROJECT_PATH="<project_path>"` when a
helper's arguments do not identify the project). Append one concise note with
`python3 ${SKILL_DIR}/scripts/workflow_log.py <project_path> "<detail>"` only
for a material handoff, rework reason, approved exception, or manual recovery
with no owning command output. The log is cold audit evidence, never read
during generation.

**Import rules**: pass the source path together with the Markdown Step 1 wrote
beside it (a same-stem Markdown suppresses re-conversion and is imported with
its sidecar and assets; the source alone is archived and converted again),
both locations when `-o` wrote it elsewhere, and only the research pair when
Topic Research ran (its facts JSON is imported as a file; no URL is fetched).
Copy/move semantics, bitmap archiving, and the PPTX intake bundle it writes
under `analysis/` (`<stem>.identity.json`, `<stem>.slide_library.json`,
`source_profile.json`) are in `${SKILL_DIR}/scripts/docs/project.md`. Those
artifacts are source facts and recommendation candidates, not replica
constraints; Beautify stays single-deck.

## Step 3: Template Candidate Preparation

Resolve the surface under `${SKILL_DIR}/references/confirm-surface.md`.

| Branch | Preparation |
|---|---|
| UI | Embed `template_options` in `recommendations.stage1.json`: `schema_version: 1`, `phase: "template"`, UI `lang`, all supplied roots as absolute `explicit_workspace_roots` (empty array when none), and `default_mode` — `templates` for explicit intent or supplied roots, otherwise `free_design`. Do not launch yet; the server reads indexes. |
| Chat / delegated | Retain the same candidate boundary in context and create no UI artifact. |

Stage 1 initializes from `default_mode` but the user may switch. Template mode
requires at least one selection; exactly one supplied root may be preselected,
several remain unselected.

## Step 4 loads and production fields

Load the planning core in one batch, plus the structured facts already in
`<project_path>/analysis/`: `${SKILL_DIR}/references/strategist.md`,
`${SKILL_DIR}/references/plan-core.md`,
`${SKILL_DIR}/references/canvas-formats.md`. Triggers:
`references/strategist-template.md` before Stage 2 when Stage 1 is confirmed
and a Brand/Style/Layout/Deck workspace is installed;
`references/video-design.md` before the three Stage-2 solutions and page
roster when the confirmed `delivery_context` is recorded/self-running/video or
the input is a final/literal narration script.

After Stage 1 and the template handoff, load the fixed planning-capability
block in one batch before authoring any Stage-2 solution, image
recommendation, or roster:

```
Read ${SKILL_DIR}/references/strategist-image.md
Read ${SKILL_DIR}/references/modes/_index.md
Read ${SKILL_DIR}/references/visual-styles/_index.md
Read ${SKILL_DIR}/references/image-renderings/_index.md
Read ${SKILL_DIR}/templates/icons/README.md
Read ${SKILL_DIR}/templates/charts/chart-vocabulary.md
Read ${SKILL_DIR}/templates/tables/table-vocabulary.md
```

This is a capability map, not a usage checklist; direction construction
follows `${SKILL_DIR}/references/strategist.md` §d. Confirmed non-`none` image
sources continue into resource planning under `strategist-image.md` (the
image-layout files are Executor's); confirmed `none` writes no image rows but
keeps the rendering candidates.

**Production fields**: resolve Speaker Notes, Custom Animations, and Narration
Audio as latest explicit user instruction → final Stage-2 proactive value →
default `true` / `false` / `false`. Enabled Narration Audio raises a
non-explicitly-disabled Speaker Notes outcome and names that dependency.
Persist the effective outcomes with provenance as the three rows in
`design_spec.md §I`, keep the raw proactive fields as evidence only, and
project neither into `spec_lock.md`. A later explicit request updates only its
§I outcome and resumes the owning step without reopening Confirm UI. Disabling
notes while audio stays enabled asks one question (disable audio too, or keep
its required notes) before writing either row.
## Step 4 fact channels and user images

**Fact channels** (`${SKILL_DIR}/references/artifact-ownership.md` §1–2):
before Stage 1 read `analysis/source_profile.json`'s `decks[]` digests,
opening a deck's identity/slide-library files only when raw facts are needed.
Content — text, tables, chart values, SmartArt wording — comes from the
content-type files in `sources/` (`<stem>.md` and archived `.txt` / `.csv` /
`.json` / `.yaml`), never from the digest; `*.conversion_profile.json` and
`*_files/image_manifest.json` are sidecars. A source deck's identity is
reference, not constraint.

**User images**: if the user provided images, run
`python3 ${SKILL_DIR}/scripts/analyze_images.py <project_path>/images` before
the Design Spec and read `analysis/image_analysis.csv` before §VIII. The CSV
is a regenerated view of `images/`: rerun after any change, never treat it as
a store. Never bulk-open images: Strategist inspects one specifically
ambiguous asset under `${SKILL_DIR}/references/strategist-image.md` and records
the result in §VIII; Executor inspects one `Existing` / `Sourced` asset only
for crop, focal placement, or text contrast.

## Step 4 UI branch mechanics

`recommendations.stage1.json` (with `template_options`) and
`recommendations.stage2.json` are agent inputs; server-written
`template_selection.json` and `result.json` are user receipts, and
installer-written `template_install.json` proves installed content. Only the
active unconfirmed stage file may be overwritten, in place, never with a
revision suffix or another stage's payload. Author Stage 1 without opening
candidate specs or prototypes, launch, post the
`${SKILL_DIR}/references/confirm-surface.md` handoff summary, then wait:

```bash
python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --daemon
python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --wait-only --wait-stage stage1
```

**Hard rule — Stage 1 is intermediate**: exit `0` here means continue, not
finish — no final reply, no idling. Read `result.json` and
`template_selection.json` exactly once (a confirmed contract plus either
`free_design` with no roots or `templates` with ≥1 server-resolved root), then
in the same run:

1. For `templates`, run
   `${SKILL_DIR}/workflows/stages/apply-template-workspace.md` against every
   confirmed root (each installs as `templates/design_spec.<kind>.<id>.md`
   plus real `images/` and `icons/`); for `free_design` skip it. The server
   verifies selection and the installer receipt directly before Stage 2.
2. Only now inspect installed template state (apply
   `${SKILL_DIR}/references/strategist-template.md` when active), load the
   planning-capability block, author the three solutions, freeze and read
   their exact bases, derive the production defaults, and create
   `recommendations.stage2.json` (`stage: "stage2"`, `selection_sha256` copied
   from the server-written selection) without changing Stage 1. Wait:
   ```bash
   python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --wait-only
   ```
3. Read the complete `result.json` exactly once and retain it through Design
   Spec authoring; proceed only on `stage: final` + `status: confirmed`. On a
   non-zero wait this single read decides whether the persisted result
   succeeded before the chat fallback; a stage-skip result returns to the
   missing stage.
4. Always release the server:
   ```bash
   python3 ${SKILL_DIR}/scripts/confirm_ui/server.py <project_path> --shutdown
   ```

If the user selects chat after launch, apply `confirm-surface.md`'s in-run
switch and finish every remaining stage in chat without relaunching.

## Step 4 chat branch

Present the template mode and Stage-1 contract together and wait for one
explicit response (registered candidates shown only when the user chooses
`templates`; free design for an ordinary request, template mode for explicit
intent or any supplied root, one root preselectable). Create no UI receipts;
keep the confirmed selection and installed state in the cumulative chat
summary. After confirmation, install or fuse selected roots (or close free
design), retain that state as the Stage-2 gate, run final Stage 2 in chat, and
keep one visible cumulative summary as the final state.

## Final state → Design Spec → conditional review → lock

Consume every present final value once into the complete, audited
`design_spec.md` under `${SKILL_DIR}/references/strategist.md` §6.2, preserving
each field's semantic type (acceptance never turns a Reference or Permission
into a Literal) and every production, typography, image-source, and
`image_notes` obligation; never reopen `result.json`.

1. Read `${SKILL_DIR}/templates/design_spec_reference.md`; create the complete
   I–X `design_spec.md` once at the confirmed `design_spec_depth`, without
   placeholders or `scaffold-*`.
2. Audit it field by field against the retained confirmation — Gate 1.
3. With `refine_spec: true`, run
   `${SKILL_DIR}/workflows/stages/refine-spec.md`: review that file on the
   surface the run is using (its review page on the page branch, otherwise
   chat), accept arbitrary revisions, touch no lock, stop until explicit
   approval in chat. Otherwise skip.
4. Read `${SKILL_DIR}/templates/spec_lock_reference.md`; author `spec_lock.md`
   once from the approved Design Spec and context — identity and refinements,
   every recurring typography role, routing anchors, each placed image's
   source/layout suggestion/crop policy; no page-local garnish, no image
   palette; `strategist-template.md` §3 when active.
5. Compare lock anchors to the Design Spec and run
   `python3 ${SKILL_DIR}/scripts/project_manager.py validate <project_path>`.
   Schema validity never proves fidelity: a final-state → Design Spec mismatch,
   an approved Design Spec → lock mismatch, or an unapplied revision blocks.
   Repair from the retained confirmation (or the approved revision); resume
   and refine edit existing files, never scaffolds; only fresh recovery may
   reread persisted final evidence once. Unhonorable requirements follow
   `${SKILL_DIR}/workflows/governance/failure-recovery.md`.

## Confirmation notes

Append after the stage details, in the user's language, each one 💡 line:

| Note | When | Content |
|---|---|---|
| Split-mode note | Only when the confirmed mode is `split` or the run is heavy (long page count, bulky sources, substantial research retained in this chat — an isolated `topic-research` worker's fetches do not count) | Recommend or confirm stopping after Step 5 and entering the execution session with a resume request naming the project, in the user's language (e.g. `继续生成 projects/<project_name>`; `${SKILL_DIR}/workflows/stages/resume-execute.md`); no response or "continue" means `continuous`, and the default path prints no reminder |
| Spec-refinement note | Always | Offer review of the complete Design Spec before the lock (default OFF; only explicit opt-in or `refine_spec: true` runs `refine-spec`) |

## Formulas, hyperlinks, and prepared narration

**Formulas and hyperlinks** are §IX content, not confirmation fields or
resources: Strategist records the delimiter-free LaTeX body or the exact URI /
1-based slide target, and Executor chooses the realization (text, inline, or
block math; inline or whole-object link carrier) under
`${SKILL_DIR}/references/native-formula.md` /
`${SKILL_DIR}/references/native-hyperlinks.md`. No manifest or lock entry
exists for either.

**Prepared final narration**: when an explicit final/literal script will become
notes or audio, follow `${SKILL_DIR}/references/video-design.md` §1 and §3 —
segment it by scene in Stage 2, give each segment a supporting visible state
in §IX, record source and verbatim policy in §X, and after Gate 2 (before
Step 5 or the split handoff) write the exact segments once to
`notes/total.md`, split only in Step 7.1.

