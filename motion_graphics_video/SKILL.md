# Motion Graphics Video (/motion)

> 本地说明（2026-12-16 用户批准安装，上游 bungrahman/muse-video-skills，MIT，纯文本 playbook，无脚本无依赖）：
> - 输出语言改中文，面向用户 son；上游印尼语/英文内容只作方法参考，角色名、吉祥物 Jangkar、素材路径（projects/…、assets/…）全部换成本地自己的，没有的素材先做定妆图给用户看。
> - **禁用 n8n webhook 发送**：上游 "Kirim / Jangan kirim" 交付后发送环节一律不执行，成品直接发聊天/下载链接；不要索要或填写 webhook URL。
> - free-only：不跑付费生成/付费 TTS（如 ElevenLabs）；配音用已获批的深沉中文男声或本地免费路子，生成走自带额度。
> - Remotion 本机未装（用户 2026-12-15 说先不装）：/motion、/stickman 里写 Remotion 的管线改用 HyperFrames / Python 逐帧 / Canvas+ffmpeg 等本地已有工具实现同等效果，真需要 Remotion 时先说明体积再等用户同意。
> - 五道 Gate 按用户习惯轻量化：故事/分镜先给、静帧或小样先确认、再渲整段；用户说"停/等等"立即停，不机械走满五关。
> - 画面遵守用户铁律：实物画大画清、装饰可认形状不撒点、人物一致先定妆、嘴小弧线、歌词/字幕对齐、交付 yuv420p 大文件给下载链接。


## Command and intake gate

- Start this workflow when the user sends the command `/motion` followed by a video title, or an equivalent phrase such as "bikin motion" plus a title.

- Ask back before any production work. Send one checklist message with the coded choices below and wait for the user to reply in code, unless the user already gave a choice in the command or says to use the defaults.

- CODED REPLY RULE (user's order, 2026-12-09): the expected reply is short codes only, in the form `1A 2B 3A` — number = question, letter = option. Never present the old checkbox `[ ]` checklist. Mark the default for each question, tell the user that any question they omit stays on its default, and that `gas` alone means all defaults. Parse a coded reply as the complete spec; only ask again if a code is invalid or ambiguous.

- Pre-check any choice the user already stated in the command and only ask about the ones still missing.

```
JUDUL: <judul dari command>
Balas pakai kode aja, misal: 1A 2B 3A — yang nggak disebut = default. "gas" = semua default.

1) FORMAT & PANGGUNG
   1A Vertikal 9:16 720x1280, panggung Kertas Grid + Browser Bar (default)
   1B Vertikal 9:16, panggung Polos Studio
   1C Horizontal 16:9 1280x720, panggung Kertas Grid + Browser Bar
   1D Kotak 1:1 1080x1080, panggung Kertas Grid + Browser Bar
   1E Vertikal 9:16, panggung Visual Topik per Scene — every scene's FULL-STAGE BACKGROUND is a topic-matched image (silhouette/generated image or topic SVG scene; see the per-scene topic visual rule), a DIFFERENT image per scene is expected. Cards, captions and presenter sit on top of it. User-approved on the Rajab Isra Mi'raj samples, 2026-12-09: "nah gitu sesuai tema" + "full sebagai background video perscene, boleh beda-beda gambar".
2) JENIS ENGAGEMENT
   2A Komentar kata kunci + pilih nomor (default)
   2B Komentar pertanyaan terbuka
   2C Save dan Share
   2D Follow
   2E Polling
3) DURASI
   3A Ikuti suara, sekitar 90 detik (default)
   3B 60 detik
   3C 30 detik
   3D Custom, isi sendiri
4) PALET WARNA
   4A Hijau Sage (default) #6da544, #f2c94c, #1d2a30, #fffef6, #f2762e
   4B Biru Langit
   4C Oranye Jangkar
   4D Custom, isi sendiri
5) ELEMEN WHITEBOARD (tidak wajib)
   5A Tanpa whiteboard (default)
   5B Pakai whiteboard
6) GENRE
   6A Rekomendasi Muse dari judul (default, sesuai SOP Bab 2)
   6B Horror & Mystery
   6C Comedy
   6D Drama & Emotional
   6E Adventure & Fantasy
   6F Thriller & Suspense
   6G Folklore, Legend & History
   6H Educational Storytelling
   6I Sci-Fi
   6J Slice of Life
   6K Hybrid Genre
7) GAYA VISUAL TEKNIS (untuk scene teknis)
   7A Campuran, Muse putuskan per scene dan tunjukkan di Storyboard Gate (default)
   7B Mock UI produk
   7C Diagram / skema
   7D Screenshot produk asli
8) PRESENTER
   8A Maskot Jangkar (default)
   8B Tanpa presenter
9) NARASI
   9A Bahasa Bayi Indonesia (default)
   9B Gaya lain, isi sendiri
10) SUARA NARASI
   10A Rekaman suara Ujang sendiri membaca naskah (default)
   10B TTS bawaan (fallback, dinyatakan plain di Gate 4)
```

- Treat the coded answers as the spec for the whole job. Do not silently change format, engagement type, duration or palette later.

- The whiteboard element is optional and never mandatory (user's rule, 2026-12-06). Only include a whiteboard when the coded reply selects 5B "Pakai whiteboard"; otherwise design the scenes without one and never add it on your own initiative.

- Genre is a checklist choice (added by the user, 2026-12-06). If the user picks a genre, follow that genre, following Bab 2 of the SOP. If the user leaves it on the default, analyse the title, recommend the best genre, and explain the genre, mood, main conflict and engagement potential in the Gate 1 package. The approved genre drives narration style, the Bab 7 subtitle adaptation, mood, colour mood, editing rhythm and the ending, and never change the genre after the Story Gate is approved without the user's consent.

- The technical visual style is a checklist choice (added by the user, 2026-12-06). Apply the chosen style to every technical scene. On the default mixed setting, decide per scene between a product UI mock, a diagram or schematic, and a real product screenshot, and show the choice in the storyboard at Gate 3.

## Analyse the reference

- Probe any reference video the user gives with `ffprobe` and record its size, frame rate and duration before designing anything.

- Extract frames with `ffmpeg` at one frame per five seconds and write down the motion grammar of the reference, covering word entrances, highlight sweeps, card entrances, transitions and presenter behaviour.

- Match the reference motion grammar in the new video and change only the topic, words and assets, unless the user asks for a new style.

## Write the script

- Structure the script as a hook question, a short rebuttal, a numbered teaser list, one feature per scene, and a closing call to action.

- Write in Bahasa Bayi when chosen, meaning very simple words and one everyday analogy per point, such as a helpful robot, a good friend who remembers, or a mother who reminds you.

- Place the engagement action twice, once early in the video and once big at the end. For comment engagement, plant a keyword plus a numbered choice early and repeat it in the closing scene with a promise tied to the most picked number.

- Keep each scene script near 20 to 25 words so one scene of voice-over runs about 7 to 10 seconds, and scale the scene count to the chosen duration.

## Build the assets

- Draw original SVG vectors for the cards in the chosen palette, using a thick ink outline near 10 units, rounded joins and a flat fill style, and save the pack under `assets/vector-pack/` plus a copy in the project at `public/vector/`.

- Validate every SVG by parsing it as XML before using it. Do not put any on-screen credit line in the video (no "Vector: buatan Muse" or similar); the user explicitly removed on-screen credits on 2026-12-06.

- Use free external vectors from ManyPixels or Storyset only when the user asks for them, and record the source of each file in `ASSETS/CREDITS.md` in the project.

- Brand accuracy rule (user's rule, 2026-12-06). When the script names a specific brand or product, the visuals for that brand must be the real official brand assets, meaning the official logo or official product imagery, taken from the brand's official source or provided by the user. Never draw an imitation logo or a generic stand-in and present it as the brand. If no official asset can be obtained, show the brand name as plain typography instead and flag the missing asset at the Story or Production Gate rather than faking it.

- Technical accuracy rule (user's rule, 2026-12-06). When a scene explains something technical, its illustration must be a real technical visual, meaning an accurate diagram, schematic, chart, or a screenshot of the actual product or interface being explained, not a decorative generic cartoon. Hand-drawn generic SVG vectors are only for abstract, non-technical concepts such as memory, reminders or chatting.

- FRONTAL EXPLANATION ZOOM RULE (the creator, 2026-12-13: "angle kameranya loh"): any zoom/push-in on readable explanation material — diagram/schematic panel, chart, screenshot, product UI, labelled cutaway — must END FRONT-ON and flat: panel square to frame, no perspective tilt/skew/rotation on the text surface, held ~1.5–2 s at readable size. The move travels from the scene's staging angle to frontal during the zoom; the presenter shrinks or shifts to the frame edge and NEVER covers the explanation text, and Ken Burns drift stops during the frontal hold. This is the named exception to the SEND CHECK "panels are framed, not pasted flat" depth rule — depth may live AROUND the panel, never as skew ON its text. A 3/4-tilted diagram/screenshot FAILS the Gate 4 still / Gate 5 check even when the words are technically legible.

- Use the Jangkar mascot as presenter when chosen, from the transparent PNG at `projects/remotion-video/public/avatar/maskot-presenter.png`, regenerated from `assets/maskot-jangkar-presenter-transparan.png` when missing. For religious videos use the Muslim variant at `public/avatar/maskot-rajab-muslim.png` instead; the orange-polo master is never overwritten.

- ANIMATED PRESENTER FIRST (the creator's order, 2026-12-10: "Generate Animasi Presenter dulu (default / muslim) seolah iya menjelaskan dengan gerakan bibir, lalu tempel"): before production, at Gate 2, FIRST check whether a locked animated loop already exists for the variant the job needs (default orange polo and/or Muslim) — if it does, reuse it as-is and do NOT generate a new one; generate the presenter ANIMATION from the locked reference image ONLY when no locked loop exists for that variant (the creator's clarification, 2026-12-10: "hanya kalau gag ada" — only if there isn't one yet), or when the creator explicitly asks for a regenerate / the variant changes — as a short clip of the mascot facing the camera and explaining, with continuous lip movement as if speaking, natural small hand gestures, blinking and slight head movement, waist-up, on a plain solid flat background. Then key that background out to a transparent alpha WebM and composite ("tempel") the loop into the Remotion stage as the presenter overlay, muted — the narration track is the only voice; any generated clip audio is discarded. A static PNG with a bob is no longer the default presenter treatment; it is only a fallback, flagged honestly at Gate 2, when animation generation fails. Verify the generated loop on extracted frames before locking it: identity matches the locked reference (face, glasses, outfit, watch), the mouth visibly opens and closes across frames, at least one blink, and the keyed edges are clean over a dark stage colour. The lip movement is illustrative explaining motion — never claim it is exact lip-sync to the narration words. Locked loops live in `projects/remotion-video/public/avatar/animated/` (`presenter-default-animasi-alpha.webm`, `presenter-muslim-animasi-alpha.webm`, with their source MP4s alongside); reuse a locked loop instead of regenerating it for every video, and regenerate only when the creator asks or the variant changes.

- MOTION OFFSET RULE (the creator's order, 2026-12-10: "gerakan latar belakang per scene dan presenter bedakan jangan barengan ada jeda dikit"): the per-scene background motion (Ken Burns zoom, ambient drift) and the presenter motion must be DIFFERENT movements and must NEVER start or peak on the same frame. Stagger them with a small gap: the background motion starts on the scene cut and the presenter entrance/loop phase starts about 0.3–0.5 seconds later (9–15 frames at 30 fps), or the reverse on alternating scenes, with different direction and easing so the eye reads two separate living layers, not one block moving together. Vary the presenter loop's start offset per scene so the same gesture does not land on the same narration beat in every scene. State the offset in each Gate 3 panel note and re-check it at Gate 5; a scene where background and presenter move in sync fails QC.

- Per-scene topic visual rule (user's order, 2026-12-09, after the Rajab video shipped with empty backgrounds and typography-only cards; added to the intake as stage option **1E** the same evening at the user's order — "tambahkan jadi pilihan aja di FORMAT & PANGGUNG nya"): WHEN 1E IS SELECTED, EVERY scene automatically gets a MAIN VISUAL matched to the topic that scene is discussing — Muse generates/sources it on his own, never asks the user to pick visuals, exactly like the SFX rule. The visual is either (a) a generated image from the media pipeline, or (b) an original SVG vector drawn specifically for that scene's topic, or (c) for technical/brand scenes, the real technical/brand visual per the accuracy rules above. A scene whose topic has a concrete visual (a place, object, event, process) may NOT ship as a typography-only card or a small diagram floating on an empty stage. FULL-BACKGROUND PLACEMENT (user's correction, 2026-12-09): the topic visual is the scene's full-stage BACKGROUND image, not a panel inset — do not box it into a cropped card. Generate/source it in vertical 9:16 (or taller) so cover-fit crops at most a sliver; set objectPosition so the subject (e.g. silhouettes at the bottom) stays in frame; a slow Ken Burns zoom (1.0→~1.07) is the default motion. Cards, headline, captions and presenter render ON TOP of it, with a soft dark veil gradient at top/bottom when the image is busy or dark so text stays legible. Each scene gets its OWN background image matched to its own topic — different images per scene are expected, not a single shared backdrop. (The earlier empty-stage failure mode this rule kills: no scene may read as a plain empty background in the Gate 4 stills or Gate 5 final frames.) For the other stage options (1A–1D) this big-panel rule does not apply; their scenes keep the standard card/SVG visual system — but a scene whose topic has a concrete visual should still prefer a topic SVG over a purely typographic card whenever the layout allows it. Name each scene's main visual in the Gate 4 production spec and in the ASSET-CHECKLIST (ADA = generated/drawn + verified on a read-back still). Religious-content guardrail: never generate a depiction of the Prophet Muhammad — for such scenes use symbolic visuals (mosque, light, staircase to the sky, calendar, prayer beads). SILHOUETTE STYLE is user-approved for these topic visuals (the creator, 2026-12-09: "siluet OK sih") — flat dark silhouettes against the scene's sky/palette gradient are the default look for generated per-scene imagery, especially religious and symbolic scenes, and drawn SVG silhouettes are equally acceptable. **NAIK KELAS visual standard (the creator's order, 2026-12-13: "Naik Kelas lah bray animasinya", after reviewing the Paham 60 Detik batches whose code-drawn flat silhouette backgrounds read as not realistic enough):** for 1E productions from that date, per-scene backgrounds are AI-GENERATED rich painterly illustrations by default — layered depth (foreground/mid/background), mist/atmosphere, soft light rays, textured surfaces, cinematic lighting in the locked palette (deep navy night, teal/sage accents, warm gold highlights for religious topics) — with the scene's symbol as a detailed centerpiece in the center-lower half, a calmer darker upper third for headline/cards, and an uncluttered darker bottom-right for the presenter overlay; no text, no words, no people, no watermark in the generated background. Code-drawn flat silhouette backgrounds are now the FALLBACK only (generation unavailable/fails), flagged honestly at Gate 4. Every generated background is verified on a read-back still before Gate 4 (symbol matches narration, no garbled text/artefacts, cards/subtitle/presenter legible on top with veil if needed). Animation also naik kelas: two-layer parallax on the background, ambient living elements matched to the scene (drifting mist/clouds, twinkling stars, flowing sand/light), and the MOTION OFFSET RULE still applies. AI-label duty: when the platform requires disclosure for realistic AI audio/visuals, the posting package must instruct enabling the AI-info label.

## Produce in Remotion

- Build in the existing project at `projects/remotion-video` and reuse the components in `src/MuseFeatures.tsx`, covering the stage, kinetic headline, card, checklist rows, presenter and captions.

- Apply the kinetic typography rules from the reference. Pop each word in one by one with a five frame stagger and a scale from 0.7 to 1, sweep a green or yellow highlight behind the keyword over eight frames after it lands, punch the headline to scale 1.07 with a two frame shake on the scene beat, spring cards in from scale 0.82 with a rotation from minus 2.5 degrees, stagger card rows by nine frames, and slide each new scene in from the right with a page label such as "hal 2".

- Motion quality standards (user's rule, 2026-12-06): easing, parallax, and light and shadow are mandatory systems, not decoration.
  - Easing. Every movement uses smooth easing, never linear motion, except constant loops such as the presenter bob. Entrances use a spring (damping about 10 to 12) or an ease-out curve, scene slides ease out, exits ease in, and any camera-like move eases in and out. In Remotion use `spring()` or `Easing.bezier` / `Easing.out(Easing.cubic)` inside `interpolate`; word pops keep their slight overshoot from the spring.
  - Parallax. Build every stage in depth layers and move them at different speeds during scene transitions and subtle idle drift: the background layer (grid or plain decor, soft blobs) moves at 30 to 50 percent of the foreground speed, the card layer at about 70 percent, and the foreground (headline, presenter, captions) at full speed. Keep parallax subtle and never let it push the presenter out of the bottom right or the captions out of their band; those two positions stay locked.
  - Light and shadow. One consistent light direction for the whole video, from the top left. Cards and pills keep the hard offset shadow falling down and to the right in the ink colour, the presenter carries a soft drop shadow that grounds him at the bottom of the stage, and the keyword highlight sweep reads as the light pass over the headline. Shadows always use the palette ink colour at reduced opacity, never a heavy pure black blur, and the same direction and weight must appear in every scene; check this on the QA stills and again at the Final QC Gate.

- Synthesise one voice-over file per scene with `/opt/hatch/bin/tts speak` using `--language id` and `--speed 105`, saving to `public/vo/` in the project, and measure each file with `ffprobe`.

- Narration voice rule (user's rule, final form 2026-12-06): every /motion video uses the creator's own real voice — he records himself reading the approved per-scene scripts, and those recordings are the voice-over. His reference master is the fixed recording at `assets/voice/creator-voice-master.mp3` (clean at the source, speech-to-noise 36.3 dB; light normalized copy alongside it). Workflow: after the Gate 1 script is approved, send the user the numbered per-scene script list to record (one file per scene, or one long take to be split); when the recordings arrive, clean them lightly only if needed (trim silence, loudnorm), measure each with ffprobe, and build scene timing and subtitle timing from his real audio exactly as with TTS files. The user cancelled voice cloning services (Fish Audio, 2026-12-06) — do not propose cloning again unless he reopens the topic. If a job has no user recording yet, fall back to the built-in TTS voice and state plainly in the Gate 4 spec that the narration is the built-in voice, not the user's. Never claim a video uses the user's voice when it does not.

- Set each scene length to the audio length plus 0.8 seconds, in frames at 30 fps, so the picture and the voice stay in sync, and mount each audio file inside its own `Sequence` with the `Audio` component from `remotion`.

- Render word by word sticker subtitles from the exact spoken script of each scene. Show four words at a time in the bottom left band, time the words in proportion to their length across the scene audio, make the word being spoken a green sticker and the spoken words white stickers, and keep the band clear of the presenter at the bottom right and of the card above it.

- Keep the presenter at the bottom right near 252 pixels wide, as the muted alpha-WebM animated loop (see ANIMATED PRESENTER FIRST above) with a spring entrance offset from the background motion per the MOTION OFFSET RULE, looped for the scene's length with a per-scene start offset, and keep cards ending above the caption band.

- Add a sound effects layer to every video (user's rule, 2026-12-06). Muse chooses and sources the sounds automatically; never ask the user to pick sounds. Map sounds to the motion beats: a whoosh on each scene transition, a pop on the card spring entrance, a soft tick or click on each checklist row, a sweep or ding on the keyword highlight, and a success chime on the closing call to action. Use recorded CC0 sound effects only (user's decision, 2026-12-06). The primary library is the Real SFX pack from Clipwing/skills (uisfx: 78 CC0 UI cues in 12 style packs, 936 MP3 files) stored under `public/sfx/clipwing/` in the project. The standard beat set, all from the minimal pack, sits directly in `public/sfx/`: `whoosh.mp3` (transition), `pop.mp3` (card entrance), `click.mp3` (checklist rows), `ding.mp3` (highlight), `success.mp3` (closing CTA) and `tick.mp3` (steps). Use these MP3 files; older locally synthesised WAV files with similar names in the same folder are not the standard set. other sounds must come from a verifiable CC0 source. Do not run the earshot tool for this pipeline, even though it is installed on the VM, and never use a sound whose licence cannot be verified. Note every sound's source in `ASSETS/CREDITS.md`. Mount each sound in its own Sequence at the exact frame of its beat with the Audio component, mixed well below the narration (about volume 0.2 to 0.35, narration always dominant), and list the chosen sounds per scene in the Gate 4 production spec. If no sound source is available on a job, say so honestly at Gate 4 instead of shipping a silent video without telling the user.

## Check and deliver

- Render three stills with `npx remotion still` across different scenes and read them back to check for overlaps between card, captions and presenter before the full render.

- Fix any overlap by moving the captions or shrinking the card content, never by shrinking the subtitle text below a readable size.

- Render the final video with `npx remotion render` to `out/` in the project with the h264 codec, then verify the file with `ffprobe` for duration, size and the presence of an audio stream.

- Deliver the MP4 as an attachment in chat and state its duration, size, format and what is inside it, covering presenter, voice, subtitles, vectors and the engagement call to action.

- Always deliver a ready-to-post package in the same message as the finished video, for YouTube Shorts and TikTok (user's rule, 2026-12-06). It contains exactly three things: one main title that is short, hook-driven and carries the topic keyword; a short description of 1 to 3 sentences in the video's language that ends with the same engagement call to action used inside the video; and 5 to 10 hashtags mixing the topic, the tool or brand, and discovery tags such as #Shorts and #FYP. Never deliver a finished video without this posting package.

## HIDUP overlay — penonton merasa videonya hidup (the creator, 2026-12-08: "adaptasi ke semua skill")

Companion skill `hidup_video` (`/hidup`) applies in full to every /motion production, specified at Gate 3 (storyboard) and Gate 4 (production spec) and re-checked at Gate 5 — it adds NO gate and removes or bypasses NONE.
- **Presenter hidup:** Maskot Jangkar keeps his locked Master Character Reference — never redrawn — and his life comes from the generated animated presenter loop (lip movement, gestures, blinking; see ANIMATED PRESENTER FIRST), composited as a muted alpha overlay with its motion offset from the background per the MOTION OFFSET RULE. Only when animation generation has failed and the static-PNG fallback is in use does he gain life by transform/overlay only (breath scale ≈3–4 s, blink overlay if possible without altering the locked asset), flagged honestly at Gate 2.
- **Panggung jalan sendiri:** besides the existing two-layer parallax, every scene carries ≥1 ambient motion in the decor layer (plant sway, cloud drift, clock hand, blob breathing) at the background parallax speed — subtle enough that it is felt, not noticed.
- **Suara hidup:** the existing CC0 SFX layer gains foley for on-screen contacts (card thock on landing, paper slide, checklist pen tick is already foley) plus a very low continuous room/stage tone under the narration so scene cuts never drop into dead digital silence; all sources stay CC0-only and are listed at Gate 4 as usual.
- **Prop/kartu punya ingatan:** a card, checklist state, or vector prop that changes in a scene keeps that state in later scenes (checked rows stay checked) — tracked in the Continuity Ledger and re-checked at Gate 5.
- **HIDUP Check at Gate 5:** muted 1× watch — any 3 s stretch with no presenter micro-motion AND no stage ambient motion fails; presenter blink/breath spot-check; room-tone continuity check. Report the result honestly in the Gate 5 report.

## ASSET GATE — no "sudah render, ternyata tidak ada X" (the creator, 2026-12-08: "Catet di semua SKILL")

Hard rule, applies before EVERY production in this skill, enforced inside the existing SOP gates (it does not replace or bypass any gate). The render is the LAST step, never the place where a missing asset is discovered ("udah render eh ternyata gag ada X" is a process failure, not bad luck).

1. By Gate 3 at the latest, write a SPECIFIC named asset checklist for THIS video in its project folder (`ASSET-CHECKLIST.md`): the locked presenter reference AND its animated loop (source MP4 + keyed alpha WebM, frame-verified), every vector/card per scene, every official brand asset, every technical visual/screenshot, every voice-over file per scene, every SFX file, fonts — named item by item, never as a category.
2. Mark each item ADA (exists + verified — SVG parses, asset is the real official one, VO file measured with ffprobe, still read back) or BELUM. Every BELUM item is built/obtained AND verified BEFORE Gate 4's production spec is presented and BEFORE any full render starts. No exceptions for "small" items — small items are exactly the ones that get forgotten.
3. Build priority for BELUM items follows evidence/data where it exists, not intuition or completeness. An item with no data behind it never jumps ahead of a data-backed item.
4. A new asset idea that appears mid-production goes into the checklist file FIRST, with its status — never into memory or chat only. When an item is finished, update its status to ADA and record its file path in the checklist.
5. If a missing asset is still discovered during or after rendering, stop, log it in the checklist as a gate failure, build and verify it, and repair only the affected scenes — then report it honestly at Gate 5.

## Isaac Check — anti "kelihatan AI" (added 2026-12-08 at the creator's order, from @isaaccverse's "«Cinematic» is not a camera" video, analysed and verified against this pipeline)

Run this 3-point check at Gate 2 (character), Gate 3 (storyboard) and Gate 5 (Final QC). It adapts Isaac's three mistakes for AI-video generators to this Remotion pipeline.

1. **CHARACTER — one locked identity, never a guessing sheet.** The presenter comes ONLY from the Master Character Reference (Gate 2 lock) — never redrawn, never re-interpreted from a multi-pose sheet (Isaac: a 20-pose sheet = "twenty guesses"). The same rule covers any character or product visual generated or sourced for a scene: use ONE clean reference only — face/subject + full view, plain grey background, flat light — and write the identity down in words ("same person/object, not two": colours, marks, distinguishing features). A visual whose identity exists only as loose prose, with no single locked reference, fails Gate 2/3.
2. **LOCATION / STAGE — the image wins over the sentence.** Isaac: writing "dark room at night" while attaching a noon photo produces noon — the reference image overrules the text, so fix the IMAGE, not the sentence. Here: any reference image, screenshot or asset placed in a scene overrules what the script or storyboard note says about it. Before Gate 3 approval, check every referenced asset against its scene text (time of day, lighting, setting, product state) — if they disagree, fix or replace the ASSET, never just reword the note and hope. The stage/palette state must likewise match the scene's stated mood (a night/horror beat never ships on the bright default stage state).
3. **CAMERA — "cinematic" is NOT a camera spec.** The /motion stage is a static eye-level shot by design, so this rule binds every visual INSIDE the stage (illustrations, screenshots, product visuals, any generated imagery) and the storyboard's shot notes: never specify a visual with a mood word alone ("cinematic", "dramatic", "epic"). Every Gate 3 panel note must name all three, in this form: `angle · lens · light` — e.g. `low angle · 85mm equiv · hard sun, upper left`. Angle = low / eye-level / high / overhead, stated explicitly. Lens = focal-length equivalent (wide ≈ 24–35mm, normal ≈ 50mm, portrait/tele ≈ 85mm) matching the framing/crop chosen. Light = source + direction + hardness, consistent with this skill's one-light-system rule (top-left) unless the panel deliberately specifies otherwise. A panel missing any of the three fails Gate 3, and Gate 5 Final QC re-checks that the rendered scenes actually show the specified angle/lens/light.

## SEND CHECK — bahan · cahaya · kamera, adapted to motion graphics (added 2026-12-08 at the creator's order "update ya", from @sendcr3ative's "Kota 3D pertama gue jelek" video, analysed and verified)

Checked at Gate 3 (storyboard) and Gate 5 (final QC):
1. **BAHAN → no large flat fills.** The stage paper, browser bar, cards and vector scenes carry subtle texture/grain and the established hard-offset shadow system — a big surface of one flat colour with no grain, shadow or tonal variation reads as "flat plastic" and FAILS. (Brand assets stay exact per the accuracy rules; this governs OUR drawn surfaces.)
2. **CAHAYA → one light system, with bounce.** The locked top-left light system extends to a bounce tint: elements near a strongly coloured object pick up a faint tint of it (card edges, presenter shadow warmth), so light feels like it travels instead of only sticking. Flat, untinted, shadowless panels FAIL.
3. **KAMERA → panels are framed, not pasted flat.** Internal visual panels/storyboard frames compose at the presenter's/subject's eye level with depth (foreground/mid/background) where the visual allows it; a video where every panel is the same flat straight-on paste FAILS (cross-checks the Isaac Check at Gate 3).

## SOP Video Storytelling adaptation

- Follow the user's SOP Video Storytelling document (`docs/sop-video-storytelling.docx`) as adapted here for the Remotion motion graphics pipeline. The SOP was written for 3D cinematic storytelling, so apply its gates, story rules, subtitle system, character lock and QC, and adapt only the parts that assume a video generator.

- Run five approval gates in order and never skip one. Use only the three statuses from the SOP, which are APPROVE, REVISE and REGENERATE.

- The gates are never automatic (user's clarification, 2026-12-06). Never auto-run, auto-approve or bypass Gates 1 to 5, and never start building, recording voice-over or rendering before the user approves each gate in order. The user's "berjalan otomatis tanpa konfirmasi" instruction applies only to saving the image asset rules (the brand accuracy rule and the technical accuracy rule) into this skill without a confirmation message. It does not apply to gate approvals, which always wait for the user.

  - Gate 1, Story Gate. After the intake checklist, present the concept package and wait for approval before building anything. Cover the title, the main genre and any supporting genre from the SOP genre list, the target audience emotion, mood, premise, main conflict, the full script, the ending, and the closing engagement question or call to action.
  - Gate 2, Character Gate. Lock the presenter to the Master Character Reference, meaning the Jangkar mascot with black spiky hair, black glasses, brown eyes, orange polo with turquoise trim and chest logo, black watch on the left wrist, tool belt and blue pants — or, for religious videos, his Muslim variant (round white peci, white koko, same face/glasses/watch). Never redraw or alter the mascot. Generate (or reuse the locked) animated presenter loop for the chosen variant at this gate (ANIMATED PRESENTER FIRST) and present one sample still showing the subtitle style on a representative frame, plus the presenter loop itself for approval.
  - Gate 3, Storyboard Gate. Present ONE preview image only — a single representative scene still — plus the shot note for each panel in text. (the creator's order, 2026-12-09: /motion is the exception among the skills — NO per-scene storyboard sheet here, because every shot is the same static eye-level stage, so one preview image represents it; all OTHER video skills present full storyboard images at their Gate 3.) In this pipeline every shot is a static eye-level stage shot, and rhythm comes from cuts between scenes every 2 to 10 seconds, following Bab 14 of the SOP.
  - Gate 4, Production Gate. Present the per scene production spec before the full render, covering narration text, voice file, vector used, headline, subtitle highlights, scene duration, transition and the sound effects chosen for that scene.
  - Gate 5, Final QC Gate. Check the finished video against the adapted QC checklist below and report the result honestly, naming any scene that fails.

- Pick one main genre before the Story Gate, following Bab 2 of the SOP. Let the genre drive narration style, subtitle emphasis and ending, and use the Bab 7 subtitle adaptation for that genre, such as keyword highlighting and clear information hierarchy for Educational Storytelling.

- Keep the story rules from Bab 1 and Bab 5 of the SOP. Hook in the first 1 to 3 seconds, a clear cause and effect chain, a payoff that answers the hook, no empty clickbait, facts kept separate from fiction, and a specific closing question or call to action that gives the audience a reason to respond.

- Keep a simple Continuity Ledger per scene in the project notes, covering presenter position and pose, stage and palette, props and vectors, narration, and subtitle style ID, and recheck it at the Final QC Gate.

- Render the master at 1080 by 1920 following Bab 7 and Bab 10 of the SOP. Compose at 720 by 1280 and render with `--scale=1.5`, then verify the output size with `ffprobe`.

- Check the safe zone with an overlay still at the Final QC Gate, using the SOP Universal Safe Zone scaled to the working canvas, which is x 80 to 592 and y 192 to 832 on a 720 by 1280 canvas. Report honestly which elements sit outside that conservative zone, such as the top stage pill, the bottom caption band and the presenter, and never claim the safe zone passed when it did not, following Bab 11 of the SOP. Keep information critical text, meaning headline keywords, card content and the call to action, away from the far right interaction strip whenever the layout allows it.

- Apply the adapted Final QC checklist before delivery. Character matches the Master Character Reference in every scene, the animated presenter loop is present and muted with visible lip movement and clean keyed edges, background and presenter motion are offset with a small gap and never move in sync (MOTION OFFSET RULE), story structure is complete from hook to payoff, audio is clear and continuous, sound effects are present on the motion beats and mixed below the narration without masking any word, subtitle text is accurate against the audio with no typos, every subtitle word is in sync and never appears before its voice, the hybrid sticker and kinetic system is consistent with at most two lines at a time, transitions are clean hard cuts, all motion follows the standard easing with two layer parallax and one consistent light direction for shadows in every scene, and the master is vertical 1080 by 1920 with an audio stream present.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [ManyPixels Gallery](https://www.manypixels.co/gallery) for free vector illustrations when the user asks for external assets. Download the SVG files behind the gallery images and record each title and style in the project credits file.

- [Storyset](https://storyset.com/) for free animated style illustrations when the user asks for them. Remember that free use needs attribution on screen or in the credits.

## Alternatives for better results

- Offer a 60 second cut when the checked duration is near 90 seconds and the user plans to post on TikTok or Reels, and keep the long version as the master.

- Draw a missing vector yourself in the same palette instead of mixing in an external asset with a different style, when only one or two illustrations are missing.

## SEND DESTINATION RULE (the creator, 2026-12-13)
After a finished video is delivered, the final send choice must name the DESTINATION, never a bare "Kirim": present each destination by name (e.g. **Kirim ke <Destination A>**, **Kirim ke <Destination B>**) plus **Jangan kirim** as the options. Each destination has its own webhook; never mix them up. Send only to the destination the creator picks, and report the HTTP status and post ID back.

## REALISTIC ASSETS RULE (the creator, 2026-12-13)
Every visual asset shown for a topic — backgrounds, props, objects, scene illustrations, diagram imagery — must be REALISTIC / rich painterly naik-kelas quality, AI-generated and verified on a read-back still. Flat code-drawn pictures and flat icons are no longer acceptable as topic assets. Code keeps only what needs precision: layout, headline/subtitle text, numbers, diagram structure and labels, easing motion, parallax and ambient effects. When a diagram needs imagery, its pictures are realistic generated assets placed inside the code-built diagram frame.

## ANIMATION PRINCIPLES RULE (the creator, 2026-12-13)
Every /motion video uses these eight principles, each placed where it belongs — never all at once on one element:
- **Easing** — every movement accelerates/decelerates (ease-out entrances, ease-in-out travels); no linear constant-speed motion except ambient drift.
- **Spring** — cards, headline stickers, badges and the presenter entrance pop in with a soft spring settle, no excessive bounce.
- **Squash & stretch** — only on playful accents: icon/badge pops, button presses, symbol landings; subtle (max ~8% scale deformation), never on text blocks, diagrams or the presenter face.
- **Follow-through** — trailing elements keep moving after the main element stops: card shadow/labels settle a beat later, presenter gestures overshoot slightly, ambient particles drift on.
- **Stagger** — list rows, diagram parts, pill labels and headline lines enter in sequence with ~0.12–0.18s gaps, guiding the eye in reading order.
- **Floating** — hero symbols and pill labels idle-float gently (slow sine, small amplitude) so the stage stays alive; background ambient (mist, sparkles) floats at parallax speed, offset from presenter motion.
- **Sprite** — frame-based sprite accents where they fit: sparkle bursts, star twinkles, small looping icon animations; clean alpha, matched palette, never covering text.
- **Motion trail** — fast-moving elements (flying labels, scanning light, falling items, route drawing) leave a short fading trail/ghost so speed reads clearly; trails fade within ~0.3s and never smear readable text.
Placement check at Gate 3 shot notes (name which principles each scene uses) and Gate 5 QC (no linear motion, no misplaced squash on text/diagram, trails clean).

## PER-ITEM ASSET RULE (the creator, 2026-12-13)
Checklist/explanation scenes keep their point rows (check + text) as-is, and BELOW the checklist box sits ONE large realistic 2D animated illustration matching the scene/item theme — the image does NOT replace the points and is NOT a small thumbnail beside each row (the creator's correction, 2026-12-13). Backgrounds and item illustrations are super-realistic 2D painterly animation assets (AI-generated, verified on read-back stills); code animates them (easing/spring/floating/motion trail) and keeps text/numbers precise. A checklist scene without the large illustration panel below its box fails Gate 4/5 QC.

## CHECKLIST CARD LAYOUT (the creator, 2026-12-13, contoh disetujui)
No outer checklist box. Each checklist/explanation item is its OWN floating card (check badge + text) over the background, entering staggered with spring; below the item cards sits the large realistic 2D illustration panel, which CHANGES image per point: each point has its own realistic image shown large in the panel in turn, synced with that point card's highlight/stagger — never one static image for all points. Headline stickers above, presenter bottom-right, subtitle sticker bottom-left. This replaces the boxed-checklist layout.

## FLAT-REAL TRANSPARENT ILLUSTRATION (the creator, 2026-12-13, contoh disetujui)
Per-point illustrations are flat-design but highly detailed/realistic rendered objects on TRANSPARENT background, floating directly over the scene background with a soft shadow — NO panel box. They change per point, synced with the highlighted card, entering with spring + motion trail, idle floating. Backgrounds are never stiff stills: slow Ken Burns with easing, two-layer parallax (mist/light layers drifting), sparkle sprites, light sweep, ambient floating — all eased, motion offset from presenter.

## SCENE TRANSITION STANDARD (the creator, 2026-12-13)
- Hard cut on the narration beat is the default scene/background change; headline/cards spring in staggered, background Ken Burns easing starts on the cut, presenter enters 0.3-0.5s later (motion offset).
- Slide-push transition for tutorial step changes.
- Zoom-through (ending frontal, held 1.5-2s) when entering a diagram/explanation material.
- Fade only for the closing/outro.
- Per-point illustration swaps use spring + motion-trail ghost.
No slow crossfades between regular scenes.

## MUSIC SYNC + DISTINCT PER-POINT IMAGES (the creator, 2026-12-13)
- Background music is SKIPPED for now (the creator, 2026-12-13: "musik latar skip dulu") until the creator reopens it; when reopened, music is beat-analysed and motion is synchronised to it: scene cuts, card entrances and per-point illustration swaps land on beats/accents; music ducks under narration; CC0/licensed-safe music only (soft instrumental/nasheed-style for religious topics).
- Each point's illustration is a DIFFERENT image matching that point — reusing one image across points fails QC, even in samples presented as final-standard.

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
