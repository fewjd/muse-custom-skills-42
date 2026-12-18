# Image Generator — Prompt Examples, Font Echo, and Fixes

Detail for [`image-generator.md`](./vendor/ppt-master/references/image-generator.md) §4.1, §5.3, and §8. Open when a worked no-type prompt would help, choosing lettering (font echo, controlled authorship), inferring a blank `Reference`, or fixing an unsatisfactory image.

## Fewshot per composition primitive (§4.1)
Deck-context placeholders are intact in these examples.

> **A — 3d-isometric product reveal, `none`, 600×600**: 3D isometric illustration in true 30°/30°/30° projection. One dominant product-form subject — a stylized device or sleek tech object — commands the center of the canvas, rendered in primary electric blue `#0EA5E9` on its lit faces with a 15% darker tonal shift on shadowed faces and a subtle 8%-opacity outer glow. Small supporting context: three thin connecting lines in accent vivid cyan `#06B6D4` arcing from the subject toward the edges, and a soft 8% drop shadow grounding it. Background is deep secondary navy `#0A0E27`, including the shadowed plane. The subject is the singular focal element with deliberate breathing room. Composed as a 600×600 hero block. NO text, letters, numbers, or labels anywhere. Color values are rendering guidance only.

> **B — corporate-photo executive headshot, `none`, 600×800**: Editorial corporate portrait of one professional executive, centered slightly left, chest-up at eye level, looking confidently toward the camera with a relaxed natural expression. Contemporary business attire in a neutral palette. Soft natural light from the upper left, gentle shadow on the right side of the face. Background a softly out-of-focus office — secondary light gray `#F8F9FA` wall with a hint of primary deep navy `#1E3A5F` in a blurred architectural element. Restrained professional grading, shallow depth of field, eyes near the upper-third line with comfortable headroom. Composed as a 600×800 bio portrait. NO text, name tags, or captions. Color values are rendering guidance only.

> **C — ink-notes big-number stat, `embedded`, 800×500**: Professional hand-drawn visual-note style on pure white. The central content is the hand-lettered number "100x" in bold confident ink strokes, centered with the slight wobble of hand-lettering; a thin hand-drawn underline beneath; one small doodle — a star or upward arrow — beside it for rhythm. Accent coral `#E8655A` appears only as a tiny emphasis dot under 4% of the canvas. Background pure white `#FFFFFF`. Composed as an 800×500 typographic hero with enough room for the letterforms. No other text or labels — just "100x" and the doodle.

> **D — vector-illustration cover background, `none`, 1280×720**: Clean flat vector backdrop with no central subject — bold geometric shapes along the canvas edges leaving the planned central title field calm. Primary deep navy `#1E3A5F` forms a confident diagonal block across the lower left; secondary light gray `#F8F9FA` provides the breathing field; accent gold `#D4AF37` appears only as one thin geometric line near the lower right, under 5% of the canvas. Crisp 2px outlines, no gradients, a single 8% soft drop shadow under the navy block. The intended SVG title region stays calm. Composed as a 1280×720 full-bleed background. NO text, letters, numbers, signs, watermarks, or written symbols anywhere. Color values are rendering guidance only — do not display HEX codes or color names as text.

Primitive E example: *Triptych — three equal vertical bands, each holding one symbolic object centered on a shared low horizon; bands separated by 2px hairline rules; reads as one composed page.*

Primitive uses: A — product reveal, concept introduction, chapter-opener, brand statement, local object region. B — founder, speaker, testimonial, executive, local bio. D — cover and divider backgrounds, breathing pages, any page where SVG carries the words.

## Echoing the deck type family in in-image text (§5.3)
Echo the SVG body only when stable lettering should read as the same family as the deck's typography:

| Deck family | Echo |
|---|---|
| Serif families | "elegant serif lettering, refined letterforms" |
| Sans (YaHei / PingFang / Arial) | "clean geometric sans-serif, modern letterforms" |
| Display (SimHei / Impact / Arial Black) | "bold display lettering, heavy expressive strokes" |
| Monospace | "monospace technical lettering, fixed-width" |
| Sketch/ink renderings or no family | "hand-lettered organic strokes, natural variation" |

Ignore that echo for decorative or background lettering, posters, mood words, cover wordmarks wanting their own identity, hand-drawn renderings, or any rendering that already implies a period letterform.

## Controlled, deck-aligned artistic authorship (§5.3)
High expression on user request or a confirmed direction: give the model the exact string, communication role, placement/background relationship, deck identity, relative weight, and desired energy; the rendering, semantic colors, mood, and page hierarchy define the envelope. Identity is carried glyph-natively — silhouette, stroke construction, internal material/texture, contour-bound depth and light, composition. Literal topic illustrations or detached decoration compete with the glyph; a lettering-plus-illustration lockup needs an explicit request or confirmed direction. Within the treatment let the model combine or omit gesture, material, dimensionality, texture, lighting, and hierarchy — possibility space, not a recipe. Never flatten the art to ease extraction (§4.3's gates protect delivery); when fit is uncertain use the lower density; keep a multi-line lockup as one element when its hierarchy is part of the art.

## Blank `Reference` inference (§8)
Declared inference from a non-empty `Purpose` on an existing AI row; stop and repair when `Purpose` is blank too:

| Purpose | Inference |
|---|---|
| Cover | `hero_page` + Primitive A or D |
| Chapter divider | `hero_page` + D or A, chapter title in SVG |
| Methodology / framework | `type: framework`, `local` |
| Process | `type: flowchart`, `local` |
| Before/after | `type: comparison`, `local` |
| Team or lifestyle group | `type: scene`, `local`, `corporate-photo` or `warm-scene` |
| Headshot | `local` + Primitive B, `corporate-photo` |
| Big number or hero quote | `hero_page` + Primitive C, `embedded` |
| Mood transition | `hero_page` + D, or `type: scene` when narrative |

## Unsatisfactory images (§8)
Adjust the one dimension responsible, never rewrite the whole prompt:

| Symptom | Cause | Adjustment |
|---|---|---|
| Generic, model-average | Tag-soup prompt | One coherent paragraph per §4 |
| Wrong style family | Rendering paragraph diluted | Reaffirm the rendering paragraph at the top |
| Colors off-deck | Role anchors or proportions diluted | Restate which roles own field, forms, and accents; remove unrelated hues |
| Lettering unrelated, overdecorated, or too dominant | Expression exceeded the deck identity or planned weight | Keep the string and family; lower effect density, ornament, contrast, or lighting energy |
| Lettering surrounded by mountains, buildings, animals, icons, ribbons | The model turned topic context into an unrequested lockup | Remove every external motif; express identity through glyph structure, material, texture, depth, light |
| HEX or color name visible as text | Missing §5.1 sentence | Append it verbatim |
| Garbled letters in a text-free image | `none` cue too weak | Enumerate: no letters, numbers, words, signs, labels, captions, watermarks |
| SVG overlay clashes with a busy region | No calm-region cue | Add "leave the {center / left third / lower band} calm for text overlay" only when text really overlays |
| Subject vague | Abstract Reference | Concrete nouns (verbs + objects) |
| Human depiction off-style | §5.2 cues diluted | Restate the rendering's facial detail, anatomy, texture, realism |
