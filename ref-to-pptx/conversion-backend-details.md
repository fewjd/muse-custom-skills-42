# Conversion backend details

Edge-case internals for the `source_to_md` backends. Commands, formats,
dependencies, and the output contract are in
`vendor/ppt-master/scripts/docs/conversion.md`; open this file when a result
looks wrong in one of the cases below.

## Office literal-text escaping

Office literal text is escaped before Markdown structures are composed:
XLSX strings and DOCX/PPTX table text retain literal markup, HTML tags, and
entities without creating links or image dependencies. DOCX body text shares
the same selective backslash escaping: `<` before an ASCII letter, `/`, `!`,
or `?`, and `&` starting a named or numeric entity are protected; other `&`,
`<`, and `>` remain readable as written. No HTML entities are introduced.
Native hyperlinks, footnotes, and equations retain their generated syntax.

## PDF internals (`pdf_to_md.py`)

Embedded image soft masks are combined into PNG alpha, resizing grayscale
masks to the base image dimensions when necessary. If Pillow is unavailable
or the image/mask cannot be decoded, `[WARN]` explains how to retry and the
opaque base image is retained; the rest of the document still converts.

Detected table cells use the page text's character order and spaces, preserving
decimal punctuation and real line breaks without depending on PyMuPDF's table
text regrouping. Ruled, partially ruled, and caption/continuation text tables
share this extraction; merged-cell gaps stay empty rather than repeating values.
On 90°/270° pages, table detection and character assignment use a temporary
native page in display coordinates; final table bounds map back to the original
text coordinates. The source page geometry stays intact. The 0°/180° path is unchanged.

Header/footer filtering classifies text in the page's rotated display coordinates.
Only text wholly inside the top or bottom 15% band is eligible; repeated noise
stays specific to its band, and boundary-crossing text remains intact.
The original display frame is retained for this filtering even if the table
detector changes the page's crop origin.

## Document internals (`doc_to_md.py`)

EPUB images resolve relative to each chapter before basename fallbacks, so
equal filenames in different chapter directories keep their own images.
Non-rendered script/style/template content is omitted with a warning;
interactive `hidden` / `display:none` text is kept.

Local HTML images resolve against the first `<base href>` (or the source file
URL). HTML and EPUB image lookup uses the decoded URI path; relocated references
retain query strings and fragments. HTML/EPUB link targets encode parentheses
for CommonMark, and DOCX cleanup preserves parenthesis escapes in links and
literal numbered paragraphs such as `5)` and `9)`. Notebook attachment names
with shared prefixes are replaced in a single pass, longest name first.

Pandoc fallback specifics:

- Nested media paths remain distinct in the image manifest.
- `.odt` uses a temporary copy to expose table header rows, flatten text-box
  paragraphs while retaining inline links, and resolve conditional text from
  its stored `text:is-hidden` state. Diagnostics report these normalizations
  and excluded author-hidden fields; text-box geometry remains in the source.
- `.rtf` normalizes flat field instruction/result containers in a temporary
  copy so Pandoc retains their displayed text and links. Author-hidden text is
  omitted with a warning. Both preparations leave source files unchanged.

## PowerPoint transcription (`ppt_to_md.py`)

- Table cell-internal line breaks become `<br>` so they cannot break the
  pipe-table row structure.
- Multilevel chart categories retain parent-to-leaf paths; date-axis categories
  retain their serial values with the date system and cached/axis format noted
  explicitly. Embedded DOCX charts use this same transcription.
