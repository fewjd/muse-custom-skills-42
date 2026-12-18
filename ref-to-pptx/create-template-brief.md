# Create Template — Brief and Gate Detail (Steps 2–3)

Detail for `vendor/ppt-master/workflows/create-template.md` Steps 2–3. Read before composing the brief proposal; check the gate table before emitting `[TEMPLATE_BRIEF_CONFIRMED]`.

## Step 2 labels, fields, items, and frontmatter persistence

| Label | Meaning |
|---|---|
| `[fact]` | External authority or machine-observable metadata — a user-written brief file is not a fact |
| `[suggested]` | AI-inferred |
| `[decision]` | Explicit user-authored, in chat, pasted text, or a brief file |
| `[derived]` | Internal execution value recorded for provenance, never a user choice |

| Field | Must show |
|---|---|
| Output scope | Recommended `library` plus `project`; same schema and asset routing, different parent path, spec filename, and registration |
| Target project | `project` only: the exact initialized workspace path |
| Selected child | Echo the dispatched child; never reopen kind selection |
| Method and direction | Style only: portable method, evidence discipline, page-role vocabulary, information design, visual defaults, image/icon direction, review focus — no current audience/outcome, page order/count, canvas, or prototype plan |
| Category | Layout/Deck: one discovery category (Deck `brand` / `general` / `scenario` / `government` / `special`; Layout without `brand`); a Layout scenario category records geometric fit only |
| Application context | Deck only: recurring family, likely audiences/outcomes, delivery assumptions, representative roles — descriptive, not future-use policy |
| Theme direction | Layout/Deck: light/dark/mixed in plain language (Brand records identity colors instead) |
| Canvas | Layout/Deck: the recommended canvas with exact pixels and `viewBox`; no same-ratio alternatives unless asked or genuinely ambiguous |
| Creation plan | Layout/Deck: what is preserved, what is rebuilt, how broad the roster is, how native structure is handled; `replication_mode` is derived from this prose after confirmation |
| Native structure plan | Layout/Deck: compact `standard`, broader `fidelity`, or source-reachable `mirror`; every authored Layout needs a Slide prototype; reject duplicate Masters |
| Asset bundling | Brand/Layout/Deck: included assets plus excluded candidates with a one-line reason; Style records textual provenance only |

**Items to surface**:

| Item | Provenance / rule |
|---|---|
| Output scope and target project | `[decision]` |
| Template ID | `[decision]`, or a filesystem-safe ASCII slug `[suggested]`; the library index key |
| Display name | `[decision]` when supplied, otherwise `[suggested]`; for Type A often from `analysis/manifest.json.source.name` |
| Category | Per the field table |
| Applicable scenarios | Brand identity use cases; Style broad best-fit context without binding audience/outcome; Layout supported content shapes and delivery settings without communication ownership; Deck recurring situations |
| Deck application context and representative roles | Deck only |
| Identity / method / structural summary | Per kind |
| Style method, visual-system defaults, review focus | Defaults are overrideable seeds, never identity truth or Stage-2 locks; review focus applies only if the user enables visual review |
| Theme mode and canvas | A/B `[fact]`, C `[suggested]`, D `[fact]` / `[decision]` / `[suggested]`, E `[decision]` with default `ppt169` `1280x720` |
| Internal creation strategy | `[derived]` |
| Native structure facts (A / structured B) | `[fact]`: master/layout counts, parentage, assignments, placeholder identities, multi-master status |
| Structure ownership plan and per-page reference treatment | `[derived]` |
| Basic norms, reference source | As extracted |
| Theme color and fonts | Brand/Deck only; C fonts are never derivable |
| Design style | Required for Style as an overrideable seed |
| Assets list | Never for Style |
| Keywords | 3–5 tags; not for Brand |
| Type A Layout/Deck additions | The authoring documents the derived strategy requires, a one-line source Master/Layout summary, and whether source structure facts will be preserved or used only as evidence |

**Persist the portable brief into `<design_spec_path>`** in Step 4 as YAML frontmatter with the child ID key (`brand_id` / `style_id` / `layout_id` / `deck_id`) and only child-owned fields: Brand its identity schema; Style only `style_id`, `kind`, `summary`, `keywords`; Layout/Deck the confirmed portable fields (`kind`, `category`, `summary`, `keywords`, `primary_color` for deck, `page_types` for layout, `canvas_format`, `canvas_width`, `canvas_height`, `canvas_viewbox`, `source_viewbox`, `replication_mode`, `native_structure_mode`, …). Never persist a generic `template_id`, `output_scope`, or `target_project`. In library scope `register_template.py` reads this frontmatter in Step 7.

## Step 3 gate conditions

Before emitting the marker, all of these hold:

| Scope | Condition |
|---|---|
| All | Every Required item shown with provenance; one natural-language plan, no mode menu; internal IDs absent or confined to an audit note; the user replied with corrections or acceptance; scope confirmed (project with an explicit initialized path); every channel analyzed or explicitly excluded with conflicts surfaced; child-specific norms surfaced or marked N/A; library metadata complete enough to register, or project scope with no registration planned |
| Layout/Deck | The canvas is fixed; the strategy matches the evidence (`fidelity` needs A/B, `mirror` needs A, C/D/E permit only `standard`; Layout mirror evidence is brand/application-neutral); structure ownership explicit |
| Mirror | Every source Slide and reachable chain valid and context-complete, with omitted identities and missing facts reported |
| Style | Method, vocabulary, evidence rules, defaults, direction, and review focus confirmed with project-specific context; identity/structure N/A |
| Deck | Application context understood without turning it into policy |
| Layout | No application or identity leaked |
| Brand | All identity fields confirmed; canvas/replication/structure N/A |
