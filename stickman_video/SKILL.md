# Stickman Video (/stickman)

> 本地说明（2026-12-16 用户批准安装，上游 bungrahman/muse-video-skills，MIT，纯文本 playbook，无脚本无依赖）：
> - 输出语言改中文，面向用户 son；上游印尼语/英文内容只作方法参考，角色名、吉祥物 Jangkar、素材路径（projects/…、assets/…）全部换成本地自己的，没有的素材先做定妆图给用户看。
> - **禁用 n8n webhook 发送**：上游 "Kirim / Jangan kirim" 交付后发送环节一律不执行，成品直接发聊天/下载链接；不要索要或填写 webhook URL。
> - free-only：不跑付费生成/付费 TTS（如 ElevenLabs）；配音用已获批的深沉中文男声或本地免费路子，生成走自带额度。
> - Remotion 本机未装（用户 2026-12-15 说先不装）：/motion、/stickman 里写 Remotion 的管线改用 HyperFrames / Python 逐帧 / Canvas+ffmpeg 等本地已有工具实现同等效果，真需要 Remotion 时先说明体积再等用户同意。
> - 五道 Gate 按用户习惯轻量化：故事/分镜先给、静帧或小样先确认、再渲整段；用户说"停/等等"立即停，不机械走满五关。
> - 画面遵守用户铁律：实物画大画清、装饰可认形状不撒点、人物一致先定妆、嘴小弧线、歌词/字幕对齐、交付 yuv420p 大文件给下载链接。


## GATE SYSTEM — semua skill pakai Gate (the creator's order, 2026-12-09: "semua skill harus ada Gate nya")

SUPERSEDES any earlier "no gates / lighter flow / no five SOP gates" statement in this skill. This pipeline now runs the five named gates below, adapted to its own workflow (not copied blindly from /motion). Rules for every gate:
- Run the gates IN ORDER and never skip, auto-approve, or bypass one. Present the gate package, then WAIT for the user.
- The user answers with one of three statuses only: APPROVE, REVISE, or REGENERATE.
- Work belonging to a later gate never starts before the current gate is APPROVED. A REVISE/REGENERATE re-presents that same gate, not the next one.
- The existing ASSET GATE, Isaac Check, SEND CHECK and HIDUP overlay live INSIDE these gates (noted per gate below); they are never a reason to skip a gate.

- **Gate 1 — Checklist Gate:** the coded intake checklist, presented alone.
- **Gate 2 — Rig & Asset Gate:** the per-video ASSET-CHECKLIST.md is complete; rig/cast drawing functions, expression sets, backgrounds and props are built and verified on read-back stills; character identities locked to the rig.
- **Gate 3 — Scene Table & Storyboard Gate:** the scene table with per-shot camera preset (angle · lens equivalent · light, Isaac Check) and a HIDUP line per shot — presented WITH storyboard images: one verified still per shot/scene, assembled as a storyboard sheet next to the table. No render before approval.
- **Gate 4 — Preview/Production Gate:** the 20-second preview (mandatory for >60 s and long-form) is presented and approved, plus the full production spec, before the full render starts.
- **Gate 5 — Final QC Gate:** the three separate QC checks proven on the final file, posting package delivered, then the n8n Kirim/Jangan kirim ask.

Adapted by Muse for the creator (2026-12-07) from ONE style of the open-source
`kaomei/stickman-video-director` repo (MIT): **B1 · Minimal Line Art**, Code Engine
route only. Everything below is rewritten for the creator's stack, language and rules —
it is NOT a copy of the upstream skill (which has 18 styles and 70 reference
files). Source: https://github.com/kaomei/stickman-video-director

**B2 · Kartu di Dunia (added 2026-12-13 at the creator's order):** a second visual mode
inside this same skill, adapted from Muse's frame-by-frame analysis of two
Ricks Clips Shorts ("Why Perfect Railroads Don't Work" and "The Pink Prison
Cell Experiment"; notes in the analysis notes kept with the project). B2 keeps
OUR locked cast, rig, gates and Code Engine route, and borrows only the
*principles*: flat filled card characters in a coloured layered world,
never-still camera dosing by space, 1–3-word bold captions, prop-as-evidence,
and the "laughed at → proven right" story formula. It must NEVER copy that
channel's characters, poses, sets or scripts — identity stays Habibi/Adit
with their locked markers.

## Command and scope

- Start this workflow when the user sends `/stickman` followed by a video
  title/topic, or says "bikin video stickman" plus a title.
- Two visual modes, chosen at Gate 1 (item 8): **B1 Kertas** (default, Minimal
  Line Art on paper) and **B2 Kartu di Dunia** (filled card characters in a
  coloured layered world, Ricks-Clips-principle adaptation). Everything else —
  gates, cast, voices, QC — is shared. When the creator says "/stickman gaya Ricks",
  "/stickman B2" or "kartu di dunia", preselect 8B in the checklist.
- This is a 2D hand-drawn stickman explainer/story pipeline. It is NOT `/motion`
  (Remotion motion-graphics with Maskot Jangkar presenter and its 5 SOP gates),
  NOT `/roblox` / `/onthel` (3D), and NOT `/gantipresenter`.
- Code Engine only: all artwork is drawn in code (SVG / Canvas layered assets),
  animated programmatically, rendered locally. NEVER the Model Engine route —
  no Google Flow, no video-generation credits, no reroll gambling.
- Flow is light like `/roblox`: two-step coded intake, scene table, a 20-second
  preview gate for longer videos, build, QC, deliver — now formalised as this skill's own five-gate system (see GATE SYSTEM below, added 2026-12-09 at the creator's order); it does not copy /motion's SOP gates.
- Originality (hard rule): every drawing is original code. Do NOT copy the
  upstream "Ryan V4" character, its script, poses or props; do NOT imitate a
  named channel's exact look; never redistribute Apple fonts (Chalkboard etc.) —
  use OFL/licensed fonts only (default hand font: Caveat, OFL).

## Art direction — B1 Minimal Line Art, adapted (locked)

- **Paper:** near-white warm paper `#FDFDFC`, extremely faint broad square grid
  (64px spacing at 1280 design width, `rgba(76,90,105,.036)`, ~0.8px lines).
  Not pure white, not beige parchment, no visible grain/texture by default.
- **Figures:** expressive stick figures with fine, slightly irregular black pen
  outlines. Slender proportions — modest round head, long single-line torso and
  limbs, small oval hands/feet, upright figure ≈ 4–4.5 heads tall. NO chibi /
  oversized heads, NO mitten hands, NO filled triangular "shirt" torsos.
- **Signature lead:** on first production, give the lead ONE signature marker
  (e.g. a small orange scarf or two curved hair tufts of our own drawing), draw
  a character sheet, save the rig, and lock it in
  `projects/stickman/CAST.md`. Same lead, same marker, every episode —
  expressions and poses change, identity never does.
- **Colour:** ink black + navy, with limited marker accents — warm yellow, red,
  green. Colour marks meaning (the important prop, the wrong answer, the
  payoff), never decoration piles.
- **Props & evidence:** hand-drawn coloured props, diagrams and curved arrows,
  detailed enough to be recognised — never crude placeholder symbols. Real
  screenshots may appear briefly as evidence in restrained rounded frames with
  fine outlines, subordinate to the hand-drawn world. If a specific brand is
  discussed, use the real official asset or plain typography (the `/motion`
  accuracy rule applies here too).
- **Text in scene:** large, short hand-lettered scene text is the visual focal
  point, with selective bold / colour / underline. Captions are separate and
  quieter (see Caption rules).

## Art direction B2 — Kartu di Dunia (adapted 2026-12-13, locked principles)

B2 replaces ONLY the surface: paper and ink-line figures become filled cards
in a coloured world. Cast identity, expressions, acting rules and prop
contact below still apply in full.

- **Card characters:** same locked rig proportions and identity markers
  (Habibi's backwards green cap, Adit's rosy cheeks, Pak Kades' peci +
  moustache), but the torso is a flat colour fill with a thicker dark outline
  (about 2× the B1 pen weight at design width), head stays near-white, limbs
  stay noodle lines. Clothing detail is flat shapes only (shirt colour,
  pocket, buttons as dots) — no gradients on the character, no blush/eye
  highlights beyond Adit's locked cheeks. Face = expression swap per beat,
  exactly as B1. Character scale may be deliberately inconsistent between
  shots (huge head in reaction close-up, tiny figure in a scale wide) — that
  inconsistency is a gag, but identity markers never change.
- **Layered coloured world (drawn, not 3D):** every location is built from
  at least three drawn layers — background (sky/wall gradient + distant
  shapes), midground set (floor plane with perspective, furniture/props with
  flat-shaded sides), foreground silhouettes low in frame. One dominant
  colour pair per video (e.g. warm orange world vs blue sky) plus ONE loud
  accent colour that IS the topic (the pink cell, the glowing rail). Light
  is drawn: a named sun/lamp direction, cast shadows under figures and
  props, a warm/cool tint wash on whatever stands in the light pool, and
  window-light shafts indoors. Faces pick up the room tint in coloured
  interiors. No paper, no grid, no ink outline on the world itself.
- **Data-viz by colour ramp:** a changing quantity (heat, pressure, anger,
  time) is shown as a colour ramp ON the prop itself (cool → hot), never as
  a chart, unless the narration is literally about a chart.
- **Prop as evidence:** the science is shown with a physical prop that
  changes state on camera (calendar page flips, coin stops fitting, liquid
  level rises, stopwatch enters frame). A B2 scene table must name the
  evidence prop per explanation beat; explaining with scene text alone fails.
- **Effects are drawn 2D:** anger steam, floor cracks, giant wall shadow,
  face colour gag (face fills with the emotion colour), speed lines. Drawn
  effects sit ON the world; never fake a 3D simulation.
- **Text in scene:** B2 has NO hand-lettered scene text (that is B1's
  signature). Information lives in props, signs and labels inside the world
  (a recipe card on the wall, a calendar, a shop sign), drawn as part of
  the set.

## Character acting (the part that makes or breaks B1)

- **Exaggerated, varied expressions:** emotion must read at phone size. Combine
  oval eyes, raised / pinched / asymmetric brows and a clearly changing mouth —
  surprise, frustration, strain, broad grin, deflated frown. Sweat / tear marks
  may support a strong beat. NEVER one worried face or one tiny smile all video.
- **Whole-body acting:** emotion changes gaze, head tilt, body lean, arm reach
  and stance together. Vary profile / three-quarter / sitting / standing views.
  Hands genuinely touch the keyboard, note or prop they use; feet planted,
  believable balance. Prefer purposeful asymmetry over front-facing pictograms
  with a swapped mouth.
- **New story, new acting:** build a small story-specific pose/expression batch
  per video. Do NOT recycle a fixed 3-pose library across videos. Reuse an
  accepted asset only for holds and continuity inside the same video.

## Intake — TWO-STEP, like /roblox (hard rule)

1. Send the CHECKLIST FIRST AND ALONE. Wait for the user's revision codes or
   "gas". Do not attach the scene table in the same message.
2. Only after the checklist is settled, present the scene table, wait for its
   OK, then produce.

```
JUDUL: <judul dari command>
1) JENIS KONTEN — 1A Edukasi / explainer  1B Mitos vs Sains  1C Psikologi & kebiasaan sehari-hari
   1D Cerita komedi / relatable  1E Sejarah & fakta unik  1F Bisnis / produktivitas  1G Rekomendasi Muse
2) FORMAT LAYAR — 2A Vertikal 9:16 720x1280 (default Shorts/TikTok)  2B Horizontal 16:9 1280x720 (YouTube)
   2C Kotak 1:1
3) DURASI — 3A ~60 detik  3B ~30 detik  3C ~90 detik  3D Long-form 3–8 menit (khusus 2B)  3E Ikuti suara / custom
4) FORMAT NASKAH — 4A Narasi voice-over satu tokoh (default)  4B Dialog dua tokoh bersuara
   4C Campuran (narasi + dialog)
5) SUARA — 5A Edge TTS gratis multi-voice (default sejak 2026-12-07; profil per tokoh sama
   dengan /roblox — lihat bagian Sound)  5B Rekaman suara the creator
   5C Tanpa suara orang (teks adegan + caption saja)
6) ENGAGEMENT — 6A Komentar pertanyaan spesifik  6B Kata kunci + pilih nomor  6C Pilih jalan cerita A/B
   6D Tebak lanjutan / Part 2  6E Save & share  6F Follow
7) PEMERAN — 7A Lead solo  7B Lead + 1 tokoh pendamping  7C Ansambel 3 tokoh  7D Custom
8) GAYA VISUAL — 8A B1 Kertas (line art di kertas, default)  8B B2 Kartu di Dunia
   (tokoh kartu berwarna di dunia berlayer, caption bold 1–3 kata, kamera tidak diam)
MUSIK LATAR: wajib ada, tipis di bawah narasi, CC0 atau sintesis saja
PILIHAN MUSE untuk judul ini: <kode-kode, mis. 1B 2A 3A 4A 5A 6A 7B 8A>
```

## Duration standard (platform rule, the creator 2026-12-07: "terapkan di roblox dan stickman")

- One vertical master serves YouTube Shorts, TikTok and IG Reels alike (all
  accept vertical videos up to ~3 minutes) — never produce separate
  per-platform cuts by default.
- Sweet spots by content type — the checklist recommendation must land in
  these bands: **quick fact / single punchline 15–30 s (3B) · education,
  explainer & Mitos vs Sains ±60 s (3A) · story with a plot ±60–90 s
  (3A–3C)**. Long-form 3D (3–8 minutes) is an explicit exception for
  horizontal 2B only, never the default recommendation for vertical work.
- Retention beats raw length: hook planted in the first 1–3 s and no dead
  middle (the ≤2.5 s picture-progression rule above is how this is kept).
  Over ~90 s a vertical story leaks viewers unless the plot truly sustains
  it; under ~15 s there is no room for content beyond a punchline.

## Scene table and the 20-second preview gate (borrowed from upstream, kept)

- Scene table columns: No · Waktu · Narasi/dialog (teks persis) · Aksi tokoh
  (seluruh badan, ekspresi disebut) · Teks adegan · Prop/bukti · SFX.
- **Preview gate:** for videos >60 seconds (and always for long-form 3D), render
  the first ~20 seconds WITH final audio first and send it for the user's
  approval before rendering the rest. For ≤60 seconds, go straight to full
  render after the scene table is approved.
- After the preview is accepted, reuse it as-is — never revoice or redraw
  accepted parts. Later edits repair only the affected shots.

## Rhythm and animation rules

- Voice leads at native 1× speed; never stretch speech to hit a duration.
  Pictures fit the spoken meaning, not the other way round.
- The principal picture must progress within every ~2.5 seconds — a new
  element, a state change, a prop action, a match cut. A caption change, a
  micro-zoom or a wobble does NOT count as progression.
- Character shots ≈ 60–70% of screen time; the rest is character-free close-ups
  (prop, diagram, evidence) and readable holds.
- Ordered semantic builds: text, diagram parts and prop states appear in the
  order the viewer needs them, then hold readable. Showing everything at once
  and wobbling it later is a fail.
- Micro-animation is local and meaningful: hands, head, held objects, props —
  with clear contact and weight. Whole-image zooms / pans / fades alone never
  satisfy a beat.
- Hook in the first 1–3 seconds, planted visually AND in the first narration
  line; no "halo guys" intro. For Mitos vs Sains (1B) use the pattern already
  agreed with the creator: Hook "Benarkah?" → Kepercayaan masyarakat → Tokoh skeptis
  → Eksperimen/tanda → Penjelasan sains → Penutup melingkar.
- **B2 story formula — "diketawain → terbukti benar" (from the 2026-12-13
  analysis):** for 1B/1E topics in B2, default to six beats: (1) weird action
  in the first 3 s, shown not told; (2) someone laughs / objects; (3) a
  measured test with the evidence prop (a number the viewer can hold: 15
  minutes, every 39 feet, one coin); (4) the result spreads or escalates —
  this is where the one big pull-back reveal lives; (5) the payoff lands on
  the skeptic; (6) twist closing line that reopens the question (too much
  of the good thing reverses it). One narrator voice (4A) is the B2 default;
  characters do not need dialog to carry it.

## Camera system 2D (added 2026-12-07 — the creator's correction on the Pos Ronda test v1: "yang kurang adalah angle kamera")

V1 of the Pos Ronda stickman test used ONE static flat wide shot for every beat;
the climax landed at the same distance as everything else, expressions were
unreadable, and half the vertical frame sat empty. That is now a banned pattern.
The camera is a real system, implemented in Canvas/SVG as scale + translation
toward a focal (phi) point, with easing — never a whole-video single framing.

- **Presets (design-plane zoom, focal point set per shot):** Wide 1× ·
  Medium 1.6× · Close-up 2.5× · Macro 3.5× (single object / face detail).
  Subjects in Medium occupy ≥40% of frame height; in Close-up a face fills
  the frame enough that eyes/brows/mouth read at phone size.
- **Shot grammar (hard rule):** never two beats with the same framing in a row.
  Default cycle: establishing Wide → Medium → Close-up → Macro detail →
  reaction Close-up → Wide for the release/exit. Every scene table must name
  the camera preset + focal point per beat, exactly like expressions.
- **Signature moves:** push-in (slow scale-up toward the focal point, for
  dread/realisation), pull-back reveal (start Macro on a key object, ease out
  to Wide to reveal the scene), reaction cut (hard cut to a Close-up face at
  the story turn), POV shot (camera at the lead's eye position looking at what
  he sees — mandatory at least once in first-person/POV scripts), pan-follow
  (translation follows a moving character, background layers parallax),
  still-lock (absolute zero camera AND picture movement for a silence beat —
  the contrast is the effect).
- **Beat mapping defaults:** hook = Macro/POV on the key object, not a wide ·
  briefing/rule = Medium two-shot with the object in frame · boredom/waiting =
  Medium two-shot (faces readable) · strange sound/event = Macro on the source,
  then reaction Close-up · silence = still-lock Macro · climax/reveal = POV
  push-in ending in Close-up on the threat, then reaction Close-up · exit/flee
  = pan-follow Wide with parallax.
- **Use the vertical frame:** compose stacked (sky/text top, subjects
  mid-to-lower and LARGE). A shot where all action sits in the bottom-right
  third with >40% dead paper is a QC fail. Check phi composition on pre-render
  stills at each new framing.
- **Depth:** at least two layers whenever a location repeats (foreground
  silhouette shapes low in frame, midground subjects, background set). Pans and
  push-ins move layers at different rates (foreground fastest). No flat
  single-plane stage for a whole video.
- **Night/dark beats:** darken WITH ink — a translucent navy wash over the
  paper (paper texture still visible), a warm light pool around lamps/the set,
  cast shadows under figures and bench, a larger moon. The paper never stays
  full-bright white through a night horror beat.
- **Audio camera (pairs with the picture):** sound distance matches shot
  distance — distant event = quieter + echo/reverb, close event = dry + loud;
  the drone/bed ducks before a reveal; a thin heartbeat may ride a push-in.
  A knock that is far in picture but loud/dry in audio (or the reverse) is a
  QC fail.
- **FRONTAL EXPLANATION ZOOM RULE (the creator, 2026-12-13: "angle kameranya loh"):**
  in BOTH B1 Kertas and B2 Kartu di Dunia, any zoom/push-in on readable
  explanation material — a drawn diagram, evidence prop with labels, chart,
  sign, or cutaway panel — must END FRONT-ON to that surface: the board/prop
  is drawn (or rotated in the design plane) square to frame, text flat and
  upright, camera scale settling at Close-up/Macro centred on it, held
  ~1.5–2 s. The push-in travels from the story staging angle to frontal;
  characters step to the frame edge (B2's Macro bukti keeps the character
  small behind ONLY when the prop carries no readable text), Dutch roll and
  perspective skew are OFF for that beat, and the next beat returns to the
  story angle. A 3/4-skewed diagram/label FAILS the still check even when
  the words are technically legible.

### B2 camera grammar — dose the movement by space (2026-12-13 analysis)

The two analysed videos prove the dose rule: exterior = camera flies almost
constantly; interior = short push/pan + deliberate still holds + ONE big
pull-back. B2 scene tables name the move per beat from this list:

- **Push-in konstan:** every dialog/reaction shot dollies in slowly (scale
  toward the focal point); accelerate on the punch word. A B2 reaction shot
  with zero camera movement fails unless it is a named still-hold (below).
- **Still-hold (interior only):** 1–3 s of near-zero movement for calm,
  silence or dread inside a room — the contrast is the effect. Maximum two
  per video, named in the scene table, never outdoors.
- **Pull-back reveal (once per video):** start close on the character/prop,
  scale out through the layers until the location or the spread of the
  result reads (room → street → map). This is the B2 scale gag; spending it
  twice dilutes it.
- **Tracking rendah:** pan-follow at prop height along a leading line
  (track, road, counter edge) with foreground layer fastest — POV travel
  without a vehicle.
- **Orbit palsu:** background layers shift opposite directions + character
  head-turn while the character stays centred; used when emotion rises.
- **Wipe foreground:** a foreground silhouette (door frame, passing figure,
  wall edge) sweeps the frame to hide a location change; dissolve with the
  character's face ghosted over the next scene is the interior alternative.
  Hard cuts are the last resort in B2.
- **Dutch roll halus:** rotate the whole composition 2–4° on unstable or
  comic beats; horizon returns level for the payoff.
- **Macro bukti:** evidence prop fills the lower third, character small
  behind it; camera at prop height, slight push. Every measured-test beat
  gets one macro.
- **Angle defaults:** low-angle hero (camera below eye-line, head in the top
  third) for the character who is winning/angry; high-angle wide with the
  character deliberately tiny for scale; symmetrical frontal "stage" framing
  for interiors; one-point perspective background for travel/threat beats.
  Lens feel stays wide (≈24–35 mm equiv) even in close-up — distortion is
  comedy, not an error. Framing changes every ±2–4 s; never two same
  framings in a row (shared rule above).

## ASSET GATE — no "sudah render, ternyata tidak ada X" (the creator, 2026-12-08: "Catet di semua SKILL")

Hard rule, applies before EVERY production in this skill. The render is the LAST step, never the place where a missing asset is discovered ("udah render eh ternyata gag ada X" is a process failure, not bad luck).

1. Before the scene table is locked, write a SPECIFIC named asset checklist for THIS video in its project folder (`ASSET-CHECKLIST.md`): every character + their story-specific pose/expression batch, every location drawing/layer, every prop and evidence item, every scene-text piece, font, voice profile, music bed and SFX — named item by item, never as a category.
2. Mark each item ADA (built + verified in a previous video or a still) or BELUM. Every BELUM item is drawn/built AND verified on a read-back still BEFORE the scene table is locked, before the 20-second preview, and before any full render. No exceptions for "small" items — small items are exactly the ones that get forgotten.
3. Build priority for BELUM items follows evidence/data where it exists (e.g. the Horor Desa POV pilot ranking in `projects/pilot-horor-desa-pov/ASSET-CHECKLIST.md`, ordered by verified views, not intuition). An item with no data behind it never jumps ahead of a data-backed item.
4. A new asset idea that appears mid-production goes into the checklist file FIRST, with its status — never into memory or chat only. When an item is finished, update its status to ADA and record where it lives.
5. If a missing asset is still discovered during or after rendering, stop, log it in the checklist as a gate failure, build and verify it, and repair only the affected shots — then note in delivery that the gate failed and was repaired, honestly.

## Isaac Check — anti "kelihatan AI" (added 2026-12-08 at the creator's order, from @isaaccverse's "«Cinematic» is not a camera" video, analysed and verified against this pipeline)

Run this 3-point check at the scene-table stage and again in the creative QC check. It adapts Isaac's three mistakes for AI-video generators to this 2D CODE pipeline.

1. **CHARACTER — one locked identity, never a guessing sheet.** The lead and cast come ONLY from the locked rig + `CAST.md` character sheet — one identity per character (face + full figure, plain paper/grey background, flat even light in the reference drawing), with the identity written down in words ("same person, not two": signature marker, proportions, distinguishing features). Isaac's warning is about identity, not acting: the per-video pose/expression batch in "Character acting" is acting built ON the locked rig, never a 20-pose sheet handed to a model to interpret. A new character with no single locked sheet + written identity fails this check.
2. **LOCATION — the image wins over the sentence.** Isaac: writing "dark room at night" while attaching a noon photo produces noon — the reference image overrules the text, so fix the IMAGE, not the sentence. Here the equivalents are: (a) any evidence screenshot or reference image placed in a scene must agree with what the narration/scene text says about it (time, setting, state) — if they disagree, fix or replace the image before building, never just reword the caption; (b) the drawn set itself must match its stated time/mood — a night beat must carry the night ink-wash, light pool and shadows from the Camera system section, never stay on full-bright paper because the text "says" night.
3. **CAMERA — a mood word is NOT a camera spec.** Never let the scene table specify a beat with a mood word alone ("cinematic", "dramatic", "seram"). In 2D terms every beat must name all three, alongside the existing camera preset + focal point: `angle · lens · light` — e.g. `low angle (looking up at the figure) · 85mm equiv (Close-up 2.5×, compressed/flat framing) · hard lamp light, upper left (ink wash + light pool)`. Angle = the viewpoint (low / eye-level / high / overhead / POV), stated explicitly, not implied by the zoom preset. Lens = the focal-length equivalent behind the preset choice (wide ≈ 24–35mm = Wide 1× with depth/parallax, normal ≈ 50mm = Medium 1.6×, portrait/tele ≈ 85mm = Close-up/Macro with flatter, more intimate framing). Light = source + direction + hardness as drawn (lamp upper left, moonlight from above, etc.), consistent across beats in the same location. A beat missing any of the three fails the scene-table check, and creative QC re-checks that the final frames actually show it.

## SEND CHECK — bahan · cahaya · kamera, adapted to line art (added 2026-12-08 at the creator's order "update ya", from @sendcr3ative's "Kota 3D pertama gue jelek" video, analysed and verified)

The 3D original's three points, translated to B1 line art — checked at preview and creative QC:
1. **BAHAN → ink and paper are never flat.** Paper carries grain; large ink areas carry wash variation (the night ink-wash already does this — extend the same thinking to day scenes: subtle tone patches, ground texture strokes, a wall is not one clean rectangle of nothing). A scene of pure flat white + uniform black lines with zero surface variation FAILS.
2. **CAHAYA → light pools bounce.** A lamp/moon pool tints what stands in it (figures and props inside the pool get the warm/cool wash, not just a bright circle behind them); shadows fall consistently from the one named source. Light that "only sticks" as a backdrop circle FAILS.
3. **KAMERA → framing sits at the figures' eye-line by default.** Default framings compose at the characters' eye height looking into the scene depth (foreground/mid/background layers), not a flat side-on stage view — the 2D camera system's presets serve this; a whole video in flat side view FAILS (cross-checks the Isaac Check).

## Sitting and staging rig (fixed after v1)

- Seated pose is built from segments, never a "hanging triangle": thigh
  horizontal from hip to knee at bench height, shin vertical from knee to
  foot on the ground, torso upright from the hip, arms resting on the knees or
  bench with hands visible. Verify on a still before rendering a sitting beat.
- Characters never teleport between positions: a change of place gets a
  movement beat (stand, walk, pan-follow) or an explicit motivated cut.
- In group beats, poses are asymmetric and reactive (lean back, hands up,
  step back) — identical mirrored standing poses in a fear/surprise beat are
  a QC fail.

## Captions

- Single-line phrase captions, synced to speech phrases (not word-by-word
  sticker style — that belongs to `/roblox` / `/onthel`).
- Captions sit on the paper itself in ink colour with the hand-font hierarchy:
  large scene text on top, quieter readable captions low in the frame, inside
  the safe area, checked at 1× phone size.
- NO transparent / dark background panel behind captions (the creator's standing
  rule) — the paper background is the background.
- Text on screen always matches what is spoken; check the actual font covers
  every glyph used (Indonesian + any foreign words) before encoding.
- **B2 captions replace the above:** 1–3 words at a time, bold sans-serif,
  white fill with thick dark outline, centred at about 75–80% of frame
  height, changing per spoken phrase. No panel, no hand font, no scene text.
  The caption must survive mute viewing — if the story needs a longer
  sentence on screen, the narration line is too long; shorten the line.

## Sound

- Narration: one locked voice per video (TTS profile or the creator's recording);
  never auto-revoice accepted media.
- MULTI-VOICE STANDARD (the creator, 2026-12-07 — same free source as `/roblox`;
  he declined ElevenLabs: "pake gratis dulu aja"): dialog characters are
  voiced with **Microsoft Edge TTS (edge-tts)** — base voices
  `id-ID-ArdiNeural` (male) and `id-ID-GadisNeural` (female), genuinely
  different male/female voices, separated per character by rate + pitch:
  Habibi — Ardi +5% / +0Hz · Adit — Ardi +12% / +35Hz · Pak Kades — Ardi
  −8% / −30Hz · Bu Via — Gadis +0% / −10Hz · Azzahra — Gadis +5% / +40Hz
  (full table incl. Oman/Budi in the `roblox_video` skill's Voice standard).
  Samples: `assets/contoh-suara-tokoh/`; tooling:
  `tools/voice-test/` (connect DIRECTLY — the egress proxy breaks the
  speech websocket; per-line generation with retries). Narration stays one
  locked voice; only spoken dialog (4B/4C) splits per character. Voice
  character must match the character's gender and age — never claim these
  profiles are distinct real people beyond the Ardi/Gadis bases.
  SWITCH TRIGGER (the creator, 2026-12-07): this free standard stands until his
  YouTube channel monetizes — then he plans to subscribe to ElevenLabs and
  migrate the character voices there; raise it at that milestone, not before.
- Music bed: mandatory, thin, mixed under narration (about −18 to −25 dB),
  CC0 or synthesised only, never unlicensed music.
- SFX: restrained, action-specific (pen scratch on builds, pop on prop
  entrances, ding on the payoff point), always below the voice. Source: the
  recorded CC0 library already used by `/motion` (Clipwing, in the Remotion
  project `public/sfx/`). List the chosen SFX per scene in the scene table.

## Tech / render pattern

- Default stack: Remotion project at `projects/remotion-video` (stick figures
  and props as parameterised SVG components: pose, expression, prop-contact
  variants), or the proven Canvas/HTML + playwright frame-render → ffmpeg
  pattern when a scene is easier drawn that way. Decide per project, state it
  at the scene-table step.
- Standing assets, built just-in-time on first production (never before):
  stickman rig + character sheet + paper/grid background at
  `projects/stickman/`. Build once, reuse every episode.
- Master output: 720x1280 (9:16) or 1280x720 (16:9), 30 fps, H.264 + AAC,
  verified with ffprobe before delivery.

## HIDUP overlay — penonton merasa videonya hidup (the creator, 2026-12-08: "adaptasi ke semua skill")

Companion skill `hidup_video` (`/hidup`) applies in full to every /stickman production; this section is its binding summary here. Add a `HIDUP:` line per beat in the scene table: `tokoh idle/napas · dunia gerak · kamera body · foley/bed` — an empty HIDUP line fails the creative check.
- **Tokoh bernapas:** 1–2 px torso-line breath cycle ≈3–4 s (phase offset per character), blink as an eye-line swap every 2.5–5 s seeded, one purposeful idle per non-acting character, reaction delay 0.25–0.4 s after any stimulus, follow-through on cap/scarf/hair lines when the body stops.
- **Dunia jalan sendiri:** ≥2 simple drawn ambient motions per repeated location (steam curl rising, leaf sway, moon-cloud drift, lamp glow pulse) on the background layer so parallax carries them. Ambient motion does NOT count toward the ≤2.5 s picture-progression rule. Horror: ambient life stops TOTAL 0.5–1 s before a reveal.
- **Kamera bernapas:** sub-pixel focal drift on Medium/Wide only; Macro stays steady for readability; still-lock remains reserved for silence beats — that contrast is what makes stillness scary.
- **Suara hidup:** 3 layers — continuous location bed (crossfaded across cuts in the same location), mid-distance life, mandatory foley for every visible contact (pen scratch, cup set down, bench creak), distance matched to the camera preset per the audio-camera rule.
- **Prop punya ingatan:** prop states persist in the scene continuity (coffee level drops, an opened door stays open) — a resetting prop fails the creative check.
- **HIDUP Check** runs inside creative review (check 2 below): muted 1× watch — any 3 s stretch outside a still-lock beat with no character micro-motion AND no world motion fails; plus blink/breath spot-check, reaction-delay check at the climax, prop-state check. Report it honestly in delivery.

## QC — three separate checks, never merged (borrowed from upstream, kept)

1. **Technical check:** ffprobe specs, frame/audio integrity, font glyphs.
   Passing this says nothing about quality.
2. **Creative review:** watch the ACTUAL final MP4 at 1× speed WITH sound.
   Check against this skill: slender proportions, varied exaggerated
   expressions, whole-body acting and real prop contact, picture progression
   ≤2.5s, ordered builds, readable text at phone size, caption timing, SFX
   balance, AND the camera system: no two same framings in a row, climax in
   Close-up/POV (never the same Wide as the opening), expressions readable at
   their shot size, no >40% dead frame, seated poses segment-correct, audio
   distance matching picture distance. **B2 additions:** card fills and thick
   outlines consistent, world has ≥3 layers + named light + cast shadows, one
   loud accent colour, evidence prop changes state on camera, camera dose
   matches the space (exterior moving / interior push+hold), exactly one
   pull-back reveal, captions 1–3 words bold at 75–80% height, no hand-lettered
   scene text, and no copied character/pose/set from the analysed channel.
   Stills per beat support this check; stills alone never replace
   watching. Report failures honestly — never claim a pass not actually seen.
3. **User approval:** only the user accepts the film. A technical pass or a
   creative pass is not user approval, and user silence is not approval.
- Repair only the affected shots, re-render, re-check those shots plus their
  neighbours. Keep rejected versions and their repair findings in the project
  folder.

## Delivery

- Deliver the finished video WITH the universal posting package in the same
  message: one short hook title with the topic keyword, a 1–3 sentence
  description ending with the engagement CTA / comment question, and 5–10
  hashtags (topic + discovery tags, always including **#build_with_muse**).
- **Thumbnail kit (new step, borrowed from upstream):** with the delivery,
  offer — or include when the user already asked — a matching thumbnail /
  poster: the lead in a big exaggerated expression, 3–5 words of large
  hand-lettered text, paper background, no clutter.
- After delivery, follow the standing n8n rule: ASK whether to send the video
  to the creator's own n8n, presenting the two options **Kirim** and **Jangan kirim**;
  never send without that approval (webhook: `<YOUR_N8N_WEBHOOK_URL>`; keep the
  payload schema in your own `docs/n8n-video-webhook.md` notes).

## SEND DESTINATION RULE (the creator, 2026-12-13)
After a finished video is delivered, the final send choice must name the DESTINATION, never a bare "Kirim": present each destination by name (e.g. **Kirim ke <Destination A>**, **Kirim ke <Destination B>**) plus **Jangan kirim** as the options. Each destination has its own webhook; never mix them up. Send only to the destination the creator picks, and report the HTTP status and post ID back.

## B2 FINAL STANDARD — MIRIP BANGET REFERENSI (the creator, 2026-12-13)
B2 'Kartu di Dunia' must match the Ricks Clips reference style VERY closely, not just in direction. Character = 2D card (big head, thick outline, flat torso, noodle arms/legs, face swap per beat, locked cast markers) as billboard inside a TRUE 3D world. The world is NEVER low-poly flat-colour — that was a rejected shortcut (the creator: reference does not use low-poly; maximise the VM). World = rich procedural textures (noise/dirt/roughness variation on every material per SEND CHECK), bounce lighting (key + sky + coloured fill), soft shadows, atmosphere, one dominant accent colour. Camera NEVER sits still: constant push-in (accelerating on punchline), orbit/arc, fly-through foreground wipe instead of hard cut, macro prop at table height, low-angle hero wide lens ~24mm, exactly one giant pull-back crane reveal, speed ramps, subtle dutch roll. Captions bold 1-3 words white black outline centre-bottom. Prop-as-evidence with measured proof, 'diketawain -> terbukti benar'. Principles only — never copy the reference channel's characters/poses/sets. QC compares final-MP4 frames against the reference sheets and states the remaining gap honestly; do not call a test done while it is still far from the reference.

## Anti Slop & Kebijakan Platform

Aturan bersama semua skill video dalam suite ini. Berlaku di setiap produksi, termasuk slate/seri full-auto, dan dicek di QC internal sebelum video dikirim/diposting. Bila ragu ada pelanggaran: perbaiki dulu atau laporkan — jangan kirim yang melanggar.

**Anti slop:**
- Setiap video wajib punya ide dan sudut cerita sendiri. Dilarang memakai template yang sama lalu hanya mengganti judul/teks — variasi harus nyata, bukan kosmetik.
- Fakta dicek sebelum naskah dikunci. Klaim tidak boleh dikarang atau dilebih-lebihkan; bila ada sisi sebaliknya yang material, twist jujurnya wajib masuk naskah.
- Kualitas visual dan suara wajib lolos QC gate yang berlaku di skill ini. "Yang penting upload" bukan standar — video asal jadi tidak dikirim.

**Kebijakan platform (YouTube reused/inauthentic content dan aturan sejenis di platform lain):**
- Dilarang reupload atau kompilasi karya orang lain. Referensi hanya untuk mempelajari prinsip, tidak pernah menyalin karakter, pose, set, naskah, atau kata-kata.
- Dilarang aset berhak cipta: musik tak berlisensi, tekstur/aset game, logo brand palsu/tiruan. Musik dan SFX hanya CC0, berlisensi jelas, atau sintesis sendiri.
- Video dalam satu slate/seri wajib bervariasi nyata — cerita, set, hook, dan struktur berbeda — agar tidak terbaca produksi massal templated (inauthentic content).
- Bila visual/suara hasil AI dan platform mewajibkan disclosure, paket posting wajib menginstruksikan menyalakan label AI-info/AI-generated.
- Judul, thumbnail, dan frame pertama tidak boleh clickbait kosong: yang dijanjikan harus benar-benar ada dan dibayar di dalam video.
