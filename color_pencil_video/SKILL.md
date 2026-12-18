# Color Pencil Video (/color-pencil)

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
- **Gate 2 — Asset & Style Gate:** the per-video ASSET-CHECKLIST.md is complete; character drawing functions, expression sets, backgrounds, props and the named-colour palette are built and verified on read-back stills (line-boil/hatching sample included).
- **Gate 3 — Scene Table & Storyboard Gate:** the scene table with per-shot camera (angle · lens equivalent · light, Isaac Check) and a HIDUP line per shot — presented WITH storyboard images: one verified still per shot/scene, assembled as a storyboard sheet next to the table. No render before approval.
- **Gate 4 — Preview/Production Gate:** the preview (mandatory for longer videos) plus the full production spec, presented and approved before the full render.
- **Gate 5 — Final QC Gate:** the three separate QC checks proven on the final file, posting package delivered, then the n8n Kirim/Jangan kirim ask.

## Command and scope

- Start this workflow when the user sends `/color-pencil` followed by a video title/topic, or says "bikin video pensil warna" plus a title.
- This is a hand-drawn-look 2D video pipeline: every frame is drawn with CODE (Canvas 2D rendered headlessly, the same engine family as `/stickman`) but finished to look like a **colored-pencil drawing on paper** — visible pencil strokes, hatched shading, paper grain, colors that never fully cover the paper.
- It is NOT generative video and uses no video-generation credits. All drawings are original code drawings; never trace or copy an existing artist's work, character, or a copyrighted illustration.
- Flow mirrors `/stickman`: two-step coded intake, scene table, preview gate for longer videos, three separate QC checks, delivery with the universal posting package — formalised as this skill's own five-gate system (see GATE SYSTEM below, added 2026-12-09 at the creator's order), not a copy of /motion's SOP gates.

## Art direction — colored pencil on paper (locked)

- **Paper:** warm off-white paper with visible grain/fibres as the base of every frame. Night scenes = deep blue-grey paper (colored pencils on dark paper) with light pencils for highlights — never a flat black fill.
- **Strokes:** outlines are multi-pass jittered strokes (2–3 passes, slight offsets, varying pressure/opacity) — a single clean vector line FAILS the look. Stroke texture comes from a procedural pencil-stroke renderer (segmented dashes with grain noise along the line), reused by every drawing function.
- **Color fills:** directional hatching / scribble fills laid in one consistent direction per object, 2–3 layered passes at slightly different angles for richness; the paper always shows through a little (fills at 70–90% effective coverage). Flat solid fills FAIL (Send Check: bahan).
- **Shading:** cross-hatching, darker pencil of the same hue family; highlights are left paper or white/cream pencil on dark paper. No airbrush gradients, no soft digital blur shadows.
- **Palette:** a limited pencil-box palette per video (12–18 named pencil colors, listed in the scene table) — characters and recurring objects keep the SAME pencil color across scenes and videos. Slightly desaturated, waxy colors; neon/digital-saturated fills FAIL.
- **Line boil (the life of the style):** every held drawing exists in 2–3 boil variants (same drawing, re-jittered strokes) cycled at ~8 fps while the pose holds, so the picture breathes like hand-drawn animation. Boil amplitude is small (1–2 px) — boil that makes lines swim or text unreadable FAILS. On-screen text/captions are NOT boiled (legibility first).

## Drawing system (build once, reuse)

- A pencil renderer module (`pencil.js` in the series project, promoted to a shared rig folder after the first production): `strokePath(ctx, points, pencil)` multi-pass jittered stroke, `hatchFill(ctx, path, pencil, angle, density)` directional fill, `crossHatch(...)` shading, `paperTexture(w,h,tone)` grain base, `boilVariant(drawFn, seed)` variant generator.
- Characters are built as layered drawing functions (body, head, face, signature accessories) with pose/expression parameters — the same rig discipline as `/stickman`: identity is the locked drawing function + locked pencil colors, never redrawn freehand per scene.
- Expressions are drawn, not swapped textures: brow/mouth/eye line variants per character, named in the scene table per beat (senyum/kaget/takut/serius/ngantuk set, same as the other pipelines).
- Depth: at least 2 layers (background sketch lighter/less detailed, foreground full detail) with parallax on camera moves — background strokes are thinner and paler, like a real pencil drawing's depth.

## Intake checklist — TWO-STEP, like /roblox and /stickman (hard rule)

Present the CHECKLIST FIRST AND ALONE; wait for the user's codes or "gas"; only then present the scene table and wait for its OK. Never bundle checklist + scene table + production into one step.

```
JUDUL: <judul dari command>
1) GAYA WARNA — 1A Pensil warna penuh (default)  1B Duotone (2 warna dominan)  1C Pensil + aksen cat air tipis  1D Pensil di kertas gelap (khusus malam/horor)
2) TEMA — 2A Horor & misteri  2B Edukasi/fakta  2C Cerita anak/dongeng  2D Slice of life/nostalgia  2E Komedi  2F Rekomendasi Muse
3) FORMAT NASKAH — 3A Narasi orang ketiga  3B POV orang pertama + dialog BERSUARA (default seri)  3C Dialog bubble saja
4) DURASI — 4A ~30 detik  4B ~60 detik  4C 60–90 detik (cerita berplot)  4D Custom
5) KAMERA — 5A Sistem kamera 2D (Wide/Medium/Close-up/Macro, pola /stickman)  5B Statis bergaya buku cerita  5C Custom
6) ENGAGEMENT — 6A Komentar pertanyaan spesifik  6B Kata kunci + pilih nomor  6C Pilih jalan cerita A/B  6D Tebak lanjutan/Part 2  6E Save & share  6F Follow
7) SUARA — 7A TTS bawaan (profil per tokoh, sama seperti /roblox)  7B Rekaman suara the creator  7C Tanpa suara orang
8) PEMERAN — 8A Duo Habibi + Adit (digambar ulang gaya pensil)  8B Solo  8C Ansambel  8D Custom/tokoh baru
MUSIK LATAR: wajib ada, sesuai tema, CC0 atau sintesis saja, di bawah narasi
PILIHAN MUSE untuk judul ini: <kode-kode>
```

- Duration standard applies (one vertical master for Shorts/TikTok/Reels; quick fact 15–30s, education ±60s, plotted story 60–90s; hook in the first 1–3s, no dead middle).
- Cast note: Habibi/Adit and other series characters MAY appear, redrawn in pencil style from their locked identity markers (Habibi's backwards green cap, Adit's rosy cheeks, jilbab for Azzahra/Bu Via — identity rules from the roster carry over; the pencil version's locked look is recorded in the series' cast note on first production).

## Scene table and preview gate

- Scene table columns: beat, narration/dialog text, drawing/pose + expression per character, camera (2D preset + move), **ISAAC: angle · lens-equivalent · light**, **HIDUP: what moves/boils in this beat**, pencil palette notes for new objects, music/SFX.
- Videos >60s or long-form: a 20-second preview is rendered and judged (creative QC) before the full render, same as /stickman.
- Picture progression ≤2.5s per drawing change in story beats (the boil does not count as progression).

## House checks — all apply, adapted

- **ASSET GATE** (all-skills rule, the creator 2026-12-08): before the scene table is locked, a named per-video `ASSET-CHECKLIST.md` lists every character drawing function, expression set, background, prop and palette entry as ADA/BELUM; every BELUM is built + verified on a read-back still BEFORE any render. No "sudah render, ternyata tidak ada X".
- **ISAAC CHECK**: locked character identity (one drawing function, never per-scene freehand), location drawings win over contradicting text, and every beat names angle · lens-equivalent (2D presets: Wide ≈24–35mm, Medium ≈50mm, Close-up/Macro ≈85mm) · light (source + direction; in pencil terms: where the hatching darkens and where the paper stays light).
- **SEND CHECK**: bahan = the pencil texture itself (flat digital fills fail; strokes/hatching/paper grain must read in a still at 100%); cahaya = hatching direction and density follow ONE named light source per scene, highlights left as paper; kamera = eye-line default framing with depth layers, not flat side-on staging for a whole video.
- **FRONTAL EXPLANATION ZOOM RULE (the creator, 2026-12-13: "angle kameranya loh"):** any zoom/push-in on readable explanation material — a drawn diagram, labelled cutaway, chart, sign or board in the scene — must END FRONT-ON to that surface: the drawing plane square to frame, labels flat and upright (clean bold label font, never pencil-boiled), camera settling at Close-up/Macro on it, held ~1.5–2 s with the boil continuing but no skew/rotation on the text. The move travels from the story staging angle to frontal; characters step to the frame edge for that beat, then the next beat returns to the story angle. A 3/4-skewed diagram/label FAILS the still check even when the words are technically legible.
- **HIDUP overlay**: line boil on held drawings, small drawn motions (smoke curls, leaf sway, cloth flutter as 2–3 frame cycles), layered living ambience (room/village/night), prop state persists (a drawn glass empties and stays emptier). No 3 dead seconds outside an intentional held beat.

## Captions, sound, delivery

- Captions: kinetic per-word sticker captions, thick outline + active-word backing, NO background panel, NO speaker-name chips, no character says their own name — same discipline as /roblox and /stickman. Caption text itself is rendered in a clean bold font (never pencil-boiled) for legibility. **Active-word contrast rule (learned 2026-12-14):** the active word must stay readable at phone size after compression — dark text with a thick dark outline on a mid-tone (mustard/yellow) backing FAILS because the letters merge. Use high contrast instead: clean white text on a solid dark backing, or dark text on a light backing WITHOUT the thick outline. QC must read actual rendered frames at small size, not just check that captions do not overflow.
- Sound: theme-matched music bed (CC0 or synthesised only) under narration, ducked before climaxes; pencil/paper SFX where fitting (soft scribble under drawing-reveal beats, page-turn whoosh on scene changes) from CC0/synthesis only.
- Voices: Edge TTS locked per-character profiles (same table as /roblox) unless the checklist picks the user's recording.
- Format master: 720x1280, 30fps, H.264 + AAC.
- Delivery: finished MP4 + universal posting package (hook title, 1–3 sentence description ending in the engagement CTA, 5–10 hashtags incl. **#build_with_muse**), honest QC notes, then ask Kirim / Jangan kirim for the n8n webhook per the standing rule (except where the user has given a standing send instruction for a series).
- QC is three separate checks, never merged: technical (ffprobe, frame integrity), creative (watch the actual video: does it READ as colored pencil, does the boil feel alive not noisy, expressions land), user approval.

## SEND DESTINATION RULE (the creator, 2026-12-13)
After a finished video is delivered, the final send choice must name the DESTINATION, never a bare "Kirim": present each destination by name (e.g. **Kirim ke <Destination A>**, **Kirim ke <Destination B>**) plus **Jangan kirim** as the options. Each destination has its own webhook; never mix them up. Send only to the destination the creator picks, and report the HTTP status and post ID back.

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
