# Conversion Tools

> **Design boundary**: use native-Python converters for supported formats,
> invoke Pandoc only for explicit fallback formats, and let web conversion use
> `curl_cffi` when available for sites that reject Python's default TLS
> fingerprint.

These tools turn PDFs, documents, decks, and web pages into Markdown before
project creation. Default entry: `source_to_md.py`, unless a backend
diagnostic or forced route is needed. Edge cases: detail files at the end.

## Shared Output Contract

All `source_to_md` backends preserve their Markdown output and attempt a
sidecar profile after conversion. Direct calls treat the sidecar as
best-effort: an I/O failure warns without changing the Markdown result. The
unified `source_to_md.py` dispatcher writes a missing profile before success.

| Output | Convention |
|---|---|
| Markdown | `<stem>.md` beside the local source unless `-o` selects another path |
| Asset directory | `<stem>_files/` when the backend extracts images or media |
| Image manifest | `<stem>_files/image_manifest.json` when image metadata is available |
| Conversion profile | `<stem>.conversion_profile.json` beside the Markdown output when written |

For multi-file or directory inputs, the unified entry and direct PDF, document,
Excel, and PowerPoint backends allocate distinct Markdown paths within the run:
without `-o` each output stays in its source's directory, with `-o` outputs
share that directory, and collisions with inputs or planned outputs gain `_2`,
`_3`, etc., reported as `[INFO] Renamed output ...` on stderr. Assets and
profiles follow the chosen stem; separate runs keep the existing overwrite
behavior for unrelated outputs. The unified entry shares planned/completed
names with each web conversion too, so repeated page titles gain suffixes
before any Markdown or media is written, matching a direct web batch.

Before conversion, the unified entry and local batch helpers reject a Markdown
target that is the same file as any input (symbolic/hard links included);
choose a different `-o` or remove the alias. Batch renaming avoids symbolic
aliases; own-file Markdown/text passthrough stays allowed (no rewrite).

The profile is metadata only (converter, source path, structure counts, asset
directory, manifest path, image count) for inspection/debugging; downstream
workflows use Markdown plus the image manifest as the content/asset contract.

## `source_to_md.py`

Auto-detects each input file/URL and calls the existing backend (backend
behavior is the source of truth). Routing is centralized in
`source_to_md/_dispatcher.py`, reused by `project_manager.py import-sources`;
do not add a second type-to-backend table. Single, multi-file, and
non-recursive directory inputs are supported.

```bash
python3 scripts/source_to_md.py paper.pdf report.docx deck.pptx
python3 scripts/source_to_md.py ./sources -o ./markdown  # separate output directory
python3 scripts/source_to_md.py workbook.xlsx --json
python3 scripts/source_to_md.py https://example.com/article -o article.md
```

Options:

- `-t pdf|doc|excel|pptx|web|markdown|text` forces a route; unknown
  backend-specific flags pass through to each selected converter.
- Local text and project import share strict UTF-8 / GB18030 decoding with
  UTF-8/UTF-16 BOM detection. Undecodable bytes or binary control characters
  fail instead of producing replacement text; save as UTF-8 and retry.
- Office literal text is escaped before Markdown is composed, so literal
  markup creates no links or image dependencies; native hyperlinks, footnotes,
  and equations keep generated syntax. Exact rules: backend detail file.
- `--json` prints a compact result after success when the output path is known;
  multiple inputs print one JSON line each as they finish.
- `--images all|filtered|none`, `--no-images`, `--filter-images` map to the PDF
  image mode; `--no-images`/`none` also applies to web (remote links, no
  `<stem>_files/`) and is a no-op on Markdown/text.
- A URL serving a PDF/Office document (Content-Type, body magic, or suffix) is
  saved beside the Markdown and converted by that backend; a non-HTML
  `.md`/`.txt` URL is saved verbatim under a `Source:` header, named by URL stem.
- `-o` is one file for one input, or a directory for multiple/directory inputs.
  An existing directory or trailing `/` is always a directory (the file keeps
  `<stem>.md` inside); an extension-less single `-o` gains `.md`; a single-input
  file `-o` refuses an existing file except its own Markdown/text passthrough.

For project intake, use `project_manager.py import-sources` with all paths/URLs. Same-stem convertible sources receive distinct archive
names such as `budget_2.xlsm`, so their Markdown, profiles, assets, and PPTX
intake artifacts stay separate. Pre-existing Markdown and explicitly supplied
same-stem Markdown still suppress automatic conversion; PPTX intake remains
separate for each archived deck. See [`project.md`](project.md). For standalone
local conversion, the default is to keep generated Markdown and profiles beside
the original source.

## `source_to_md/pdf_to_md.py`

Recommended first choice for native PDFs (Word/PowerPoint/LaTeX exports),
privacy-sensitive local documents, and fast first-pass extraction. Prefer
MinerU or another OCR/layout tool for scanned/image PDFs, poor multi-column
parsing, or garbled encoding.

```bash
python3 scripts/source_to_md/pdf_to_md.py book.pdf appendix.pdf
python3 scripts/source_to_md/pdf_to_md.py ./pdfs -o ./markdown
python3 scripts/source_to_md/pdf_to_md.py book.pdf --images filtered  # default
python3 scripts/source_to_md/pdf_to_md.py book.pdf --images all  # or none
```

Soft-mask, table-extraction (including rotated pages), and header/footer
internals are in the backend detail file: masks become PNG alpha (opaque base
kept with a `[WARN]` if Pillow is missing or decoding fails), merged-cell gaps
stay empty, and only text wholly inside the top/bottom 15% band can be filtered
as header/footer.

Dependency: `pip install PyMuPDF` (AGPL-3.0, commercial license from Artifex).
It is the repository's only AGPL dependency, imported only by this converter,
so it can be omitted when no PDF sources are involved; review the AGPL terms
before redistributing PPT Master with its installed dependencies.

## `source_to_md/doc_to_md.py`

Hybrid: pure-Python for common formats, Pandoc fallback for the rest (edge
cases: backend detail file).

Native (no external binary): `.docx` via `mammoth` (text-only tables with
footnotes and chart data as pipe Markdown; OMML/Office Math (Word-native or
MathType "Convert to Office Math") as inline LaTeX including footnote/endnote
math; classic MathType OLE keeps only its preview image; simple fields
(`w:fldSimple`, e.g. caption numbers) keep displayed results; `w:vanish` hidden runs omitted
with a warning); `.html`/`.htm` via `markdownify` + `beautifulsoup4`; `.epub`
via `ebooklib` + `markdownify` (spine order, then supplemental items, not the
EPUB 3 navigation document, with a warning); `.ipynb` via `nbconvert` (output
images and attachments in `<output-stem>_files/`, relative references).

Pandoc fallback only: `.doc`, `.odt`, `.rtf`, `.tex`/`.latex`, `.rst`, `.org`,
`.typ`. Includes/resources resolve from the source directory, not the output
directory; diagnostics stay on stderr and in the profile (unified `--json`
adds `warnings`); embedded/referenced images go to `<output-stem>_files/` with
relative references, and missing resources keep Pandoc's diagnostic for
restore-and-reconvert. `.doc` needs a Pandoc `doc` reader or fails explicitly.
`.typ` evaluates under Pandoc, so template/package/custom-function imports
fail there and then (or without Pandoc) the source text is kept with `=`
headings mapped to Markdown and raw/markup/math/code verbatim, as a profile
warning.

```bash
python3 scripts/source_to_md/doc_to_md.py lecture.docx notes.html
python3 scripts/source_to_md/doc_to_md.py ./docs -o ./markdown
python3 scripts/source_to_md/doc_to_md.py paper.tex -o paper.md  # pandoc
```

Dependencies: `pip install mammoth markdownify ebooklib nbconvert
beautifulsoup4`; Pandoc only for fallback formats (macOS `brew install
pandoc`, Ubuntu `sudo apt install pandoc`, Windows
https://pandoc.org/installing.html). Without
assets, the `_files/` directory need not remain.

## `source_to_md/excel_to_md.py`

Supported: `.xlsx`, `.xlsm`; `.xls` unsupported (resave as `.xlsx`). CSV/TSV
are plain-text tables and need no converter.

```bash
python3 scripts/source_to_md/excel_to_md.py report.xlsx budget.xlsm
python3 scripts/source_to_md/excel_to_md.py ./workbooks -o ./markdown
python3 scripts/source_to_md/excel_to_md.py report.xlsm --max-rows 200 --max-cols 40 --include-hidden
```

Behavior: preserves workbook/sheet structure; visible sheets by default
(skipped hidden sheets named in a warning; `--include-hidden` adds them with a
`(hidden)` heading); trims empty outer rows/columns; propagates merged-cell
values, noting merged numeric regions (`> Merged cells: A2:A3 (shared value)`)
so shared amounts are not double-counted; percent formats show as percentages,
zero-padded identifiers keep leading zeros, other formats keep the stored
value at Excel's 15-digit precision; formulas export as cached values, never
recalculated. Dependency: `pip install openpyxl`.

## `source_to_md/ppt_to_md.py`

Open XML decks: `.pptx`, `.pptm`, `.ppsx`, `.ppsm`, `.potx`, `.potm` (legacy
`.ppt`: resave as `.pptx` or export to PDF; full rules: backend detail file).

```bash
python3 scripts/source_to_md/ppt_to_md.py sales_deck.pptx appendix.pptx
python3 scripts/source_to_md/ppt_to_md.py ./decks -o ./markdown
```

Behavior: slide text in reading order; author-hidden shapes/groups
(`cNvPr/@hidden`, descendants included) excluded with warnings from Markdown
and the Beautify inventory; Office Math (`a14:m`) as `$...$`/`$$...$$` LaTeX
(same converter as `.docx`); chart visible title in `> [Chart]`, picture
`descr` as alt text; `mc:Fallback` of uninterpretable `mc:AlternateContent`
(3D, ink, zoom) kept, ChartEx reported unsupported; tables as Markdown with
cell breaks as `<br>`; category charts as category × series and scatter/bubble
as X/Y[/size] tables, XY never flattened into categories — `[Chart data
warning: ...]` for missing caches/count mismatches, `[Chart data unavailable:
...]` only for no readable points or unsupported ChartEx; SmartArt nodes as
hierarchical Markdown (unreadable data: placeholder plus warning); pictures to
sibling `_files/`; run/cell/picture/shape links preserved including `#slide-N`;
speaker notes appended. Dependency: `pip install python-pptx`.

## `pptx_intake.py`

Complements `ppt_to_md.py`: Markdown stays the content source; intake
artifacts give Strategist/standalone workflows source facts.

```bash
python3 scripts/pptx_intake.py deck.pptx -o projects/demo/analysis
```

Outputs per deck, prefixed by file stem: `<stem>.identity.json` (canvas,
theme palette/fonts, observed colors/fonts); `<stem>.slide_library.json` (text
slots, geometry, native tables, chart titles/display caches — rich text and
linked-string caches included, which Beautify freezes and verifies in the
export — and SmartArt nodes/connections); and `source_profile.json`, the single
multi-deck index: a compact Strategist digest per deck (identity, tables,
charts, SmartArt, page types) under `decks[]`, with prefixed artifact pointers.

`project_manager.py import-sources` runs intake automatically for the six
PowerPoint extensions under `analysis/`; each deck's archived stem (collision
suffix included) names its artifacts and `decks[]` entry, re-running replaces
that entry, and the beautify profile stays single-deck. Standard generation
uses these fields as facts/candidates without inheriting coordinates or page
order; Beautify promotes selected fields to locked constraints after
confirmation and redraws SmartArt with ordinary editable shapes.

## `pptx_to_svg.py`

Reconstruct a PPTX package as editable SVG views by reading OOXML directly.

```bash
python3 scripts/pptx_to_svg.py deck.pptx --inheritance-mode both
python3 scripts/pptx_to_svg.py deck.pptx --inheritance-mode layered
python3 scripts/pptx_to_svg.py deck.pptx --inheritance-mode flat
python3 scripts/pptx_to_svg.py deck.pptx --strict
```

| Mode | Output |
|---|---|
| `both` (default) | Layered master/layout/slide SVGs under `svg/`, plus self-contained slides under `svg-flat/` |
| `layered` | Only the layered `svg/` view and inheritance metadata |
| `flat` | One self-contained slide SVG per page under `svg/` |

Every mode writes canonical `animations.json` (default transition `none`, so
transition-free slides stay so on re-export). Picture/hyperlink import rules:
reverse-import detail file.

### Import compatibility and recovery boundary

Import is tolerant by default (user-owned or third-party decks). Recovery is at
the narrowest safe boundary: omit only the unsupported property/feature, else
replace only the affected object with a visible diagnostic placeholder, or omit
a background without discarding its page. Corrupt ZIP/XML or missing required
package structure is fatal. `--strict` (parser development/contract checks)
stops at the first unsupported/malformed construct.

Every successful run writes `<output>/conversion-report.json` with stable
fields `schemaVersion`, `source`, `mode`, `summary`, `artifacts`,
`diagnostics` (`artifacts.animationConfig`/`animationMedia` name the sidecar
and transition sounds). Each diagnostic records `code`, `message`, `fallback`,
`part_path`, and when available `slide_index`, `shape_id`, `shape_name`,
`shape_kind`; the command prints a bounded warning summary, not a traceback.
In the detail file, "fails closed"/"error" means the native claim or strict
mode — tolerant import retains the fallback and records the degradation
without discarding unrelated shapes, pages, or the deck.

Source `p:transition`/`p:timing` is never implied by the static SVG: supported
transitions and finite animations are reconstructed in `animations.json`,
anything outside the closed contracts emits `transition-not-reconstructed` or
`animation-not-reconstructed` with the exact slide, Fill/Enhance remains the
source-preserving route for other timing, and `--strict` stops at the first
unreconstructed node.

### Page-transition and finite object-animation reverse import

Both are closed, PPT Master-owned semantic loops, not general normalizers: the
importer accepts exactly the current generated-transition/animation registries,
reconstructs canonical effects with exact durations, and diagnoses anything
outside (unknown effects, legacy `p:transition@spd`, repeat/reverse/rewind,
animation sounds, unmapped targets, and the four emphasis effects without a
readable behavior duration) instead of substituting a replacement. Full
contracts: reverse-import detail file.

### Native formula reverse import

Formulas are reconstructed only from the native compiler's closed OMML
vocabulary after import-only color normalization, as a
`<g data-pptx-replace-with="formula">` block marker or inline
`<tspan data-pptx-inline-formula="...">` markers that pass the same validators
used by SVG-to-PPTX export. Anything outside that boundary (carrier styling,
mixed alpha, unknown OMML, unresolved theme colors) keeps all formulas in the
text body as readable linear text with the source `txBody` retained as opaque
metadata, records `formula-not-reconstructed`, and stops `--strict`. This is
normalized semantic read-back, not recovery of the author's original LaTeX.
Full color/transparency/canonicalization rules: reverse-import detail file.

### Native table and chart import claims

Supported text-grid tables and conservative classic-chart caches carry a
`data-pptx-replace-with` claim plus `data-pptx-native-authority="json"` beside
their SVG preview, with the authoritative payload in a child
`<metadata type="application/json">`. Markers stay dormant unless a later
export uses `--native-charts-and-tables` (data-object-first; the default
fallback still exports as editable DrawingML shapes; `--native-objects` remains
a compatibility alias). Unsupported tables keep their rendered SVG table and
unsupported charts a baked or deterministic normalized fallback. The closed
table-run schema, chart families (including combo, OHLC stock, scatter/bubble,
radar, and the seven validated ChartEx models), axis contracts, fallback
hashing for free-designed markers, and legacy attribute spellings are specified
in the reverse-import detail file.

### Maintenance smoke checks

After changing `pptx_to_svg/` or its CLI, run the healthy-deck and
tolerant/strict color probes from the repository root (inputs generated under
`/tmp`; never a committed `test_*.py` suite). Scripts: smoke-check detail file.

## `source_to_md/web_to_md.py`

Convert web pages to Markdown, downloading images locally by default;
`--no-images` keeps remote links. Pages, images, and redirects must be public
HTTP(S) hosts with valid TLS; `--insecure` skips certificate checks,
`--allow-private-hosts` admits intranet/loopback.

```bash
python3 scripts/source_to_md/web_to_md.py https://example.com/article
python3 scripts/source_to_md/web_to_md.py -f urls.txt
python3 scripts/source_to_md/web_to_md.py https://example.com -o evidence.md --no-images
python3 scripts/source_to_md/web_to_md.py https://example.com --emit-result /tmp/result.json
```

With `curl_cffi` installed (in `requirements.txt`) it automatically
impersonates a modern Chrome TLS fingerprint — fetching e.g. WeChat Official
Accounts (`mp.weixin.qq.com`) that block Python's default fingerprint — with no
extra flags; otherwise it falls back to plain `requests`. `--emit-result`
gives wrapper scripts the actual saved path when the filename is title-derived.

## Image Orientation Review

Run when the user requests correction, converted text asks the reader to
rotate the device, or an asset is visibly sideways. EXIF/dimensions may trigger
review but cannot determine the semantic direction of sideways-stored pixels.
Generate a labeled contact sheet (first frame after EXIF normalization, sources
unmodified):

```bash
python3 ${SKILL_DIR}/scripts/rotate_images.py sheet <images_directory>
```

The default output is
`<images_directory>/../analysis/<directory>_orientation_contact_sheet.jpg`.
Inspect it multimodally, list only visually confirmed rotations in temporary
JSON (`rotation` = clockwise `90`/`180`/`270`):

```json
[
  {"path": "/absolute/path/to/sideways.jpg", "rotation": 270}
]
```

Apply the confirmed fixes and regenerate image facts:

```bash
python3 ${SKILL_DIR}/scripts/rotate_images.py fix /tmp/orientation_fixes.json
python3 ${SKILL_DIR}/scripts/analyze_images.py <images_directory>
```

GIF files are excluded: `sheet` does not list them, and `fix` rejects a batch
that references one so all GIF files remain unchanged.

Do not infer a rotation from prose, EXIF, or aspect ratio alone, and do not
launch the HTML `gen` command in source intake. `auto` remains an in-place EXIF
normalizer. `gen` is a compatibility UI that runs the same normalization before
writing HTML; neither belongs to source intake.

## Detail Files

- `~/workspace/custom-skills/ref-to-pptx/conversion-backend-details.md` —
  Office escaping, PDF mask/table/header-footer internals, DOCX/HTML/EPUB/
  notebook and Pandoc-fallback specifics, PPTX chart/SmartArt transcription.
  Open with `muse.read` when a `source_to_md` result looks wrong there.
- `~/workspace/custom-skills/ref-to-pptx/conversion-pptx-svg-reverse-import.md` —
  picture/hyperlink import, transition/animation reverse import, native
  formula and table/chart claims. Open with `muse.read` when changing or
  debugging `pptx_to_svg.py` reverse import.
- `~/workspace/custom-skills/ref-to-pptx/conversion-pptx-svg-smoke-checks.md` —
  healthy-deck and tolerant/strict color probes with expected output. Open
  with `muse.read` and run after changing `pptx_to_svg/` or its CLI.
