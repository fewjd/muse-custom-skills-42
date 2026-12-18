# Text measurement and quality checker detail

Detail for `vendor/ppt-master/scripts/docs/svg-pipeline.md`. Open for the text-baseline model, `text_measure.py` calibration, or checker report internals. `visual_review.py` and `total_md_split.py` are documented completely in the main document.

## Measuring, wrapping, and calibrating text before authoring

Ordinary generated text frames preserve the SVG's first-line baseline using
`svg_to_pptx/drawingml/text_baseline.py` and the bundled `font_metrics.json`.
The metric table records numeric OpenType fields and source-font versions;
export never reads installed fonts. The selected style uses `typo` metrics
when `USE_TYPO_METRICS` is set, otherwise `win` metrics. Missing italic styles
keep the matching bold face when present, then fall back to regular metrics;
missing faces use an ascent ratio of 0.8. Font aliases resolve through the
same mapping as emitted text runs.

The first visual line combines the largest size-adjusted ascent and descent
of its active Latin/CJK faces. Default spacing uses a 1.2-times-font-size
line height; explicit `spcPts` spacing has a separate first-baseline model,
including its transition at the natural line height. The renderer rounds
explicit spacing and the final offset to whole points; the authored `spcPts`
value stays intact. Preserved line breaks carry the preceding run's font
properties so presentation defaults do not change line metrics. This behavior
was measured in PowerPoint for Mac 16.113.2; other renderers and font versions
can differ. SVG glyph bounds and checker measurements are not PPT frame offsets.

Ordinary horizontal PPTX text imports use the same baseline model with font
roles resolved from the source DrawingML, including theme fonts, and carry
`data-pptx-text-baseline="metrics-v1"` on the SVG text element.
Fixed line advances remain absolute; percentage spacing scales the natural
line height, with 100% equivalent to the default spacing. Baseline coordinates
retain enough precision to avoid accumulating inset drift on repeated edits.
The marker survives line splitting and semantic-shape projection. When marked text is
rebuilt inside an exact `data-pptx-frame`, export subtracts the shared baseline
offset from the SVG y coordinate before reconstructing the top inset. Unmarked
exact-frame text retains the earlier `0.85 * font-size` convention, so existing
round-trip workspaces do not require migration. Unchanged source text bodies
still restore their original XML. Native math, baseline-shifted runs, and
vertical text retain their separate positioning models.

`text_measure.py` imports the same single-line DrawingML width estimator used by
the SVG quality checker.
Use Arial, Times New Roman, Georgia, Verdana, Calibri, Cambria, Trebuchet MS, or
Garamond for bundled per-glyph advance measurements from
`svg_to_pptx/drawingml/font_advances.json` in regular, bold, italic, and
bold-italic styles; Tahoma and Segoe UI carry regular and bold only (Segoe UI is
measured from Selawik, Microsoft's OFL metric-compatible replacement). Expect a
missing style or another family to keep the class-average estimate, with the
existing fixed advances for monospaced faces.

- `measure` prints one `width<TAB>text` line per input, or a JSON array with
  `--json`.
- `wrap` prints greedy word- or CJK-cluster-wrapped SVG text content; a CJK
  line breaks after clause punctuation (`，。；：`) when that keeps at least
  three quarters of the greedy line, otherwise at the greedy limit. `--y`
  includes the outer `<text>` element, and `--json` prints line metrics.
- `box` prints a `data-pptx-bounds` attribute plus numeric `top` and `bottom`, or
  a JSON bounds object with `--json`.
- `calibrate` measures fixed CJK and Latin samples for every typography role
  from `spec_lock.md` or repeatable `--role NAME:FAMILY:SIZE[:bold]` overrides, writes
  `validation/text_calibration.json`, and prints a compact table or JSON.
  Incremental `--role` calls retain other saved roles with their weights, rates,
  and script samples; unmeasured script cells display `-`. The
  estimator is additive across scripts, so a line mixing CJK with Latin words
  or digits is estimated as (CJK chars ÷ CJK rate + other chars ÷ Latin rate)
  × 100; spaces and ASCII punctuation count as Latin, fullwidth punctuation as
  CJK, digits use the DIGITS rate.
  The rates are sample averages taken with the checker's own estimator
  (headroom included), while the checker measures each real line glyph by
  glyph: capital-heavy words, digits, and wide letters run wider than the Latin
  rate, so the table also prints CAPS and DIGITS rates, and a zone should stay
  about 5% below its bounds width. The rates ignore `letter-spacing`, so a
  tracked role or a display-size line is sized per string with `measure
  --letter-spacing`. `--outline` adds the longest §IX planned
  line per role — the planned wording only; a line rewritten while authoring
  is re-estimated with the rates. Quick projects have no Design Spec, so
  the column stays empty there and the table says so. The checker's overflow
  diagnostic prints that line's average px per character, which is not a
  reusable rate. A lock role without its own
  `<role>_family` resolves to `title_family` when the role name contains
  `title` or `numeral`, otherwise to `body_family`. Add `--outline` to include
  the longest planned line per mapped role from Design Spec §IX; a Content
  value joined by spaced `·`, `•`, `|`, `/` separators or by semicolons counts
  each block as its own line.

```bash
python3 scripts/text_measure.py measure "Editable DrawingML text" --size 22
python3 scripts/text_measure.py measure --size 22 -- "34.5%" "-1.3%"   # values that start with "-" go after --; a paragraph over 255 characters goes through --stdin
python3 scripts/text_measure.py wrap "Editable DrawingML text stays measurable" --size 22 --max-width 240 --x 96 --dy 30 --y 140
python3 scripts/text_measure.py box "First line" "Second line" --x 96 --y 140 --size 22 --lines 2 --dy 30
python3 scripts/text_measure.py calibrate projects/example --outline
```

## `svg_quality_checker.py`

Commands beyond those in the main document:

```bash
python3 scripts/svg_quality_checker.py projects/project/svg_output
python3 scripts/svg_quality_checker.py projects/project
python3 scripts/svg_quality_checker.py projects/project --export
```

Paint compatibility: unsupported values error; supported non-default spellings
such as `rgba()` receive non-blocking recommendations for `#RRGGBB` plus
explicit alpha. With `--json`, the early and first-page stages write
`validation/svg_quality_early_report.json` and
`validation/svg_quality_first_page_report.json` (or use `--json-output`) so
they cannot overwrite the release gate.

Template mode accepts the same compact canonical preset groups as generated
pages: one atomic `<g data-pptx-authoring="preset">` with direct visible paths.
It validates those paths dynamically against the locked registry and does not
require an import-style carrier, preview wrapper, fingerprint, or a separate
source-payload opt-in marker. Exact syntax remains owned by the linked
standards rather than this pipeline overview.
