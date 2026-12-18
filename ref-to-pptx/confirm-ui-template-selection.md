# Confirm UI — Template-Selection Sidecar Detail

Detail for [`confirm_ui.md`](vendor/ppt-master/scripts/docs/confirm_ui.md):
the Stage-1 template-selection input, browser catalog, page selection model,
`template_selection.json` receipt, and Stage-2 installation readiness.
Template selection shares the Stage-1 page and submit action but remains a
separate artifact from the Strategist contract. Its files live under
`<project_path>/confirm_ui/`; selection keys never enter `result.json`.

## Input — `recommendations.stage1.json.template_options`

```json
{
  "stage": "stage1",
  "primary_language": "en",
  "revision": 1,
  "template_options": {
    "schema_version": 1,
    "phase": "template",
    "lang": "en",
    "default_mode": "templates",
    "explicit_workspace_roots": ["/absolute/path/to/template-workspace"]
  }
}
```

- `schema_version` is exactly `1`; `phase` is exactly `template`.
- `lang` is optional, but when present it is a non-empty UI-language string.
- `default_mode` is required and is exactly `free_design` or `templates`.
  Ordinary requests use `free_design`; explicit template intent or any supplied
  exact root uses `templates`. It initializes the UI but never locks the user.
- `explicit_workspace_roots` is required even when empty. Every item is a
  unique absolute path resolving to an existing directory with a library
  `templates/design_spec.md`, one or more project-qualified
  `templates/design_spec.<kind>.<id>.md`, or compatible legacy
  `design_spec.md`.
- The array supplies exact-root candidates. The user may select multiple roots
  when their kind sets do not overlap; each root is selected atomically.
- Do not write library entries into this block. The server reads only
  `templates/brands/brands_index.json`,
  `templates/styles/styles_index.json`,
  `templates/layouts/layouts_index.json`, and
  `templates/decks/decks_index.json`, derives each direct-child workspace root,
  and validates that it exists with `templates/design_spec.md`. It never scans
  kind directories.

Stage-1 `GET /api/recommendations` embeds this browser catalog as top-level
`template_options`:

```json
{
  "schema_version": 1,
  "phase": "template",
  "lang": "zh",
  "default_mode": "free_design",
  "library": {
    "brand": [],
    "style": [],
    "layout": [],
    "deck": []
  },
  "explicit": [],
  "preselected_keys": [],
  "options_sha256": "<64 lowercase hex characters>"
}
```

A library candidate has `key`, `source: "library"`, `kind`, `id`, `label`,
`summary`, and canonical absolute `workspace_root`. An unregistered explicit
candidate has `key`, `source: "explicit"`, parsed `kind`, `label`, and
canonical absolute `workspace_root`. If a supplied root exactly equals a
registered canonical root, the server reuses the library candidate/key instead
of duplicating it as explicit. Candidate keys are server-owned. The Stage-1
submit payload carries the current
`{ "mode": "free_design"|"templates", "selection_keys": [...] }` beside the
Strategist fields; the server validates that selection and writes it to the
sidecar rather than copying keys into `result.json`.

When the input supplies exactly one root, `preselected_keys` contains its
resolved candidate key as a convenience default, including when exact equality
reclassifies it as library. When several roots are supplied, all remain
candidates but none is preselected; supplying paths does not select all of them.

**Page selection model**: Stage 1 first asks the user to choose `Free design`
or `Use templates`, initialized from `default_mode` but always switchable.
Only `Use templates`
expands the candidate controls: Brand, Style, Layout, and Deck each have one
registered single-select dropdown, and Specified has one checkbox per exact
root with its path and kinds visible. Every dropdown includes `None`; template
mode cannot submit until at least one root is selected. Free design clears all
selections. Registered kinds may be combined, and the complete selection
contains at most one contribution per kind. Layout and Deck may coexist; Layout
takes structural precedence. Each specified root contributes every kind it
exposes and may coexist with other explicit or registered roots of
non-overlapping kinds. Conflicts block submission; path order and source
provenance never grant priority.

## Output — `template_selection.json` (written with Stage 1)

```json
{
  "schema_version": 1,
  "phase": "template",
  "status": "confirmed",
  "mode": "templates",
  "selections": [
    {
      "source": "library",
      "kind": "style",
      "id": "example_style",
      "workspace_root": "/canonical/library/root/example_style"
    },
    {
      "source": "explicit",
      "kind": "deck",
      "workspace_root": "/canonical/unregistered/workspace/root"
    }
  ],
  "root_snapshots": [
    {
      "workspace_root": "/canonical/library/root/example_style",
      "source": "library",
      "kinds": ["style"],
      "specs": [{"kind": "style", "id": "example_style", "path": "templates/design_spec.md"}],
      "files": {"templates/design_spec.md": "<source SHA-256>"}
    },
    {
      "workspace_root": "/canonical/unregistered/workspace/root",
      "source": "explicit",
      "kinds": ["deck"],
      "specs": [{"kind": "deck", "id": "example_deck", "path": "templates/design_spec.deck.example_deck.md"}],
      "files": {"templates/design_spec.deck.example_deck.md": "<source SHA-256>", "templates/01_cover.svg": "<source SHA-256>"}
    }
  ],
  "options_sha256": "<64 lowercase hex characters>",
  "selection_sha256": "<64 lowercase hex characters>",
  "confirmed_at": "2026-08-04T12:00:00"
}
```

`mode: "free_design"` requires `selections: []`; `mode: "templates"` requires
at least one selection. Roots are unique canonical absolute paths. A library
selection contains exactly `source`, `kind`, `id`, and `workspace_root`; an
explicit selection contains exactly `source`, `kind`, and `workspace_root`.
Multiple explicit workspace roots may coexist. The unit of choice is the root:
the browser's specified-path control lists roots, and selecting one emits a
selection for every kind that root exposes. Across those emitted selections
and all library choices, each kind appears at most once. The browser cannot
submit arbitrary paths because the server resolves posted keys
against the catalog it just built. `root_snapshots` freezes each selected
root's source label, kinds, spec identities, and SHA-256 hashes for all files
under `templates/`, `images/`, and `icons/`. `options_sha256` binds the receipt
to the entire Stage-1 recommendation, four index files, and resolved
candidates. `selection_sha256` binds the mode, canonical sorted selections,
and snapshots to that option hash. Every receipt read checks source bytes and
rebuilds the catalog using the frozen selected-root kinds, while retaining
option/index and unselected-candidate drift checks. A changed in-place project
root is accepted only when a matching installer receipt proves the expected
installed specs, active roster, and required assets. External source changes
still require confirmation again. Old selections without snapshots must be
confirmed again; the server does not reconstruct historical authorization.

The Stage-1 submission writes this receipt and the Stage-1 `result.json`
together. Generate reads both exactly once after `--wait-only --wait-stage
stage1` returns. Free design skips installation. Template mode runs
`apply-template-workspace` against all selected roots and waits for complete
project-local installation, which the server checks directly. Installation
validates and maps each distinct root once while preserving its separate
specs; Stage 2 resolves segment ownership and current-project fit from the
installed set. Strategist never reads the source roots.

## Installation and Stage-2 readiness

Stage 2 reads the current selection and the machine receipt from
[`apply_template.py`](vendor/ppt-master/scripts/docs/template-tools.md#apply_templatepy).
The receipt's roots, kinds, selection digest, complete installed spec set,
active roster and required file hashes must match. Missing, unrelated or
modified installation blocks both GET recommendations and POST confirmation.
Additional project images/icons are allowed; free design requires no
installation receipt.

Write top-level `selection_sha256` in `recommendations.stage2.json`, copied
from the current `template_selection.json`. The server also binds `result.json`
to the complete Stage-1 input (`stage1_sha256`) and the user selection
(`selection_sha256`). No readiness decision depends on cross-file timestamps.
Stage-1 POST includes top-level `options_sha256` from the catalog the browser
rendered; a stale page must reload before confirming. The browser performs this
transport step automatically.

`--complete-template-selection` and `--reset-template-selection` were removed.
Keep the confirmed Stage-1 file unchanged while authoring Stage 2. A new
Stage-1 content revision starts another round without deleting any prior
files; old files cannot authorize Stage 2 for that new input.
