# Roblox-Style 3D Video (/roblox)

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

- **Gate 1 — Checklist Gate:** the coded intake checklist (existing two-step intake, step one), presented alone. Script concept/theme/hook/engagement are settled here.
- **Gate 2 — Asset & Character Gate:** the per-video ASSET-CHECKLIST.md is complete; every BELUM asset (cast builders, expressions, kit, props, ghost) is built and verified on read-back stills; character identities locked to their builders.
- **Gate 3 — Scene Table & Storyboard Gate:** the scene table (two-step intake, step two) with per-beat camera (angle · lens · light, Isaac Check), expression per character, and a HIDUP line per beat — presented WITH storyboard images: one verified still per scene, assembled as a storyboard sheet next to the table. No render before this is approved.
- **Gate 4 — Production Gate:** VO files generated and measured, per-scene stills checked, music/SFX chosen (CC0 only) — the full production spec is presented before the full render starts.
- **Gate 5 — Final QC Gate:** QC proven on frames from the FINAL MP4 (Uji Pro QC Proof Rule), posting package delivered, then the n8n Kirim/Jangan kirim ask.

## Command and scope

- Start this workflow when the user sends `/roblox` followed by a video title/topic, or an equivalent phrase such as "bikin video roblox" plus a title.
- This is the 3D blocky-video pipeline (Three.js, code-rendered). It is NOT the `/motion` Remotion pipeline and does not copy its SOP gates — it runs its OWN five-gate system (see GATE SYSTEM below, added 2026-12-09 at the creator's order).
- The world style is "Roblox-inspired": blocky R6-style avatars, studded baseplate, saturated glossy plastic blocks. Never use official Roblox logos, ripped game assets/textures, or the copyrighted "oof" sound. All props and the avatar are original code-built blocks.

## Standing assets (reuse, never rebuild from scratch)

- Lead avatar: Maskot Jangkar blocky avatar module at `projects/roblox-avatar-jangkar/avatar.js` — `createJangkarAvatar(THREE)`, parts in `group.userData.parts` (head, armL, armR, legL, legR, torso) with pivots for stiff animation. Identity locked: spiky black box hair, 3D black glasses over brown eyes, orange polo with turquoise trim + chip chest logo, black watch on LEFT wrist, tool belt with screwdriver/wrench/pliers, blue block pants, dark shoes.
- Camera library: `projects/camera-library/camera-moves.js` — `applyCameraMove(name, camera, p, opts)`, 12 deterministic moves (snapZoom, overheadDive, follow, dollyIn, dollyOut, closeUp, risingSpiral, groundSkim, counterMotion, fpv, pendulumSwing, crane). README in the same folder maps moves to uses.
- Render pattern: deterministic `render(t)` scene + playwright-core + Chromium Headless Shell + SwiftShader, frames piped to ffmpeg, as proven in `projects/bioflok-roblox/` and `projects/horor-sumur-tua/`. Reference render speed ~0.65–0.8 s/frame for sparse sets and **1.21 s/frame measured for the locked ROBLOX PADAT standard** (2026-12-15 test) at 720x1280 — keep scenes low-poly and use InstancedMesh for repeated elements (e.g. baseplate studs).
- Supporting characters: build variants from the same box system (villager, friend, ghost — the horror test's pale unlit blocky ghost with hollow black eyes worked well for jumpscares).

## Intake checklist

TWO-STEP INTAKE (the creator, 2026-12-07: "CHECKLIST /roblox nya lu kasih gwa dulu apa saja biar gwa bisa bales jika ada revisi"): present the CHECKLIST FIRST AND ALONE — do not attach the scene table in the same message. Wait for the user to reply with revision codes (or "gas"). Only after the checklist is settled, present the scene table (for >30 s videos) as the second step and wait for its OK before producing. Never bundle checklist + scene table + production into one step.

Ask back before production, pre-checking anything the user already stated. Defaults in brackets:

Present the checklist with LETTERED options per item (like the user's /motion answering style) and pre-mark Muse's recommended choice for the title. The user answers with codes (e.g. "3C 6A") for the items they want changed, or says "gas" to accept all recommendations. Only ask again about items they actually change.

```
JUDUL: <judul dari command>
1) KIT LOKASI — 1A Desa  1B Kota  1C Horor  1D Pekarangan/kolam (kit bioflok)  1E Campuran/custom
2) TEMA — 2A Edukasi Step-by-Step  2B Horor & Misteri  2C Fakta Unik  2D Cerita Rakyat & Legenda
   2E Komedi  2F Drama & Slice of Life  2G Petualangan  2H Simulasi/Tycoon  2I Rekomendasi Muse
3) FORMAT NASKAH — 3A Narasi voice-over (orang ketiga)  3B Dialog gelembung chat  3C Campuran (narasi + dialog bubble)
   3D POV orang pertama + dialog BERSUARA — DEFAULT BARU untuk semua tema (keputusan the creator 2026-12-07):
   tokoh utama bercerita sebagai "aku", dialog diucapkan pakai suara tokoh, bukan bubble saja
4) DURASI — 4A Ikuti suara ~60 detik  4B 30 detik  4C ~90 detik  4D Custom
5) PAKET KAMERA — 5A Paket Edukasi  5B Paket Horor  5C Paket Gameplay  5D Custom
6) ENGAGEMENT — 6A Komentar pertanyaan spesifik  6B Kata kunci + pilih nomor  6C Pilih jalan cerita A/B
   6D Tebak lanjutan / Part 2  6E Save & share  6F Follow
7) SUARA — 7A TTS bawaan (profil per tokoh)  7B Rekaman suara the creator  7C Tanpa suara orang (dialog bubble saja)
8) PEMERAN — 8A Habibi solo  8B Habibi + Adit (duo default)  8C Ansambel 3–5 tokoh  8D Custom
MUSIK LATAR: Muse pilih sesuai tema (WAJIB ada — lihat aturan musik)
PILIHAN MUSE untuk judul ini: <kode-kode, mis. 1E 2B 3C 4C 5B 6C 7A 8C>
```

## Duration standard (platform rule, the creator 2026-12-07: "terapkan di roblox dan stickman")

- One vertical master serves YouTube Shorts, TikTok and IG Reels alike (all accept vertical videos up to ~3 minutes) — never produce separate per-platform cuts by default.
- Sweet spots by content type — the checklist recommendation must land in these bands: **quick fact / single punchline 15–30 s · education & unique facts ±60 s · story with a plot (horror, POV, drama) 60–90 s**. In checklist codes: 4C (~90 s) for plotted horror/POV, 4A (~60 s) for education/facts, 4B (30 s) only for single-point content, 4D custom only when the user asks.
- Retention beats raw length: hook planted in the first 1–3 s and no dead middle (picture keeps progressing, stakes keep rising). Over ~90 s a story leaks viewers unless the plot truly sustains it; under ~15 s there is no room for content beyond a punchline.

## Cast (pemeran) — stories with several actors

- LEAD CHANGE (the creator, 2026-12-07): the series lead is now **Habibi** — he is the "aku" of the first-person POV format (checklist 3D, the default). His model is built: `createHabibiAvatar(THREE)` in `projects/cast/builders.js` (green cap worn backwards, tosca-green shirt). His regular partner is **Adit** — a NEW character (the creator, 2026-12-07): not yet built; build him on first use from the same box system with one signature accessory, save the builder, and record his locked look in ROSTER.md. **Oman** (the Jangkar avatar, `projects/roblox-avatar-jangkar/avatar.js`) remains an established roster character and can still appear, or lead a third-person (3A/3C) video when the user picks that — he is no longer the default lead. The canonical cast roster lives at `projects/cast/ROSTER.md` — read it before any production and keep it updated: Habibi (lead, built), Adit (partner, to build), Oman/Jangkar (built), Budi (friend, red cap, blue shirt, built), Azzahra/Zahra (younger sister, built — the family is Muslim, she always wears a jilbab), Pak Mamat (father, built), Bu Via (mother, built — always wears a jilbab), Pak Kades (village head, peci + brown, built). Supporting actors are variants built from the same box-avatar system: same R6 block proportions, different colour scheme, hair style/colour, face variant, and one signature accessory each. Build a new supporting character once, save its builder, record it in ROSTER.md, and reuse it across episodes exactly like location kits.
- Every actor gets a fixed name and a fixed look for the whole series; record both in the scene table's continuity note. Never recolour or rename an established supporting actor mid-series without the user's OK.
- Roles in the scene table: each scene lists every actor present with their own action line (e.g. "Jangkar: mundur ketakutan; Budi: lari duluan; Sosok: diam di mulut sumur"). Actors animate independently — one can flee while another freezes; that contrast is a storytelling tool, especially in horror and comedy.
- FACIAL EXPRESSION SYSTEM (the creator, 2026-12-07 — he noticed every character only ever smiles): every named actor has a set of face-expression variants of their locked face texture, swapped at story beats. The set: **senyum** (the locked default), **kaget** (wide eyes, O mouth), **takut** (raised angled brows, trembling small mouth), **serius** (flat straight mouth, level brows), **ngantuk** (half-closed eyes, small yawn mouth). ONLY eyes, brows, and mouth change between expressions — identity features NEVER change (Oman's glasses, Adit's rosy cheeks, moustaches, jilbab, face shape stay identical in every expression). The scene table carries an expression per actor per beat (default senyum; horror mandates kaget at the climax beat and takut in the beats right after; briefing/authority beats use serius; night-duty openings may use ngantuk). Swap the texture exactly at the beat's first frame — no mid-line swaps. QC stills must include at least one non-default expression beat read back for correctness.
- Dialogue attribution: in bubble format, each actor's chat bubble carries their name and a consistent bubble accent colour per actor. In the POV format (3D), dialog is VOICED: each spoken line is its own TTS segment in that character's locked voice profile (see Voice standard), shown on screen as a name-labelled caption synced to the voice; a chat bubble may accompany it but never replaces the voice. In third-person narration format (3A), the narrator stays one voice; supporting actors mostly act, not speak.
- Crowds: background villagers are cheap duplicates (same builder, muted colours, no individual animation beyond idle bob/walk loops) — use them to make locations feel alive, never as named actors.
- Practical cast sizes for this VM's render speed: up to ~5 named actors + a few background figures per scene stays light; more than that needs a render-time warning at checklist stage.

## Themes (tema) and their default packages

Pick one main theme before writing. The theme drives narration style, camera package, lighting preset, and music mood — never change it mid-video without the user's consent.

DEFAULT FORMAT FOR ALL THEMES (the creator, 2026-12-07): checklist **3D — first-person POV narration by the lead + voiced dialog**. The lead tells his own story ("aku..."), narration bridges into spoken dialog, and the other characters answer in their own voice profiles. This applies to every theme; it matters MOST for Horor & Misteri — the hook, the rule, the violation, and the climax are all told as "aku" (e.g. hook: "Malam itu aku melanggar satu aturan di pos ronda..."), which makes the scare personal. Edukasi/Fakta Unik may still use third-person 3A when the topic is purely explanatory and the user picks it, but the checklist recommendation defaults to 3D.

| Tema | Isi khas | Paket kamera default | Cahaya | Musik/ambience |
|---|---|---|---|---|
| Edukasi Step-by-Step | bangun sesuatu tahap demi tahap (kolam, rumah, kebun) | overheadDive, snapZoom, groundSkim, risingSpiral, crane | Siang cerah | Ceria ringan, tempo sedang |
| Horor & Misteri | larangan dilanggar, sosok, jumpscare | fpv, follow, pendulumSwing, groundSkim, snapZoom (jumpscare) | Malam + fog + senter/bulan | Ambience gelap, drone pelan, hening sebelum klimaks, sting di jumpscare |
| Fakta Unik | satu keanehan alam/tempat dijelaskan (pola video Labuan Cermin; sub-pola Mitos vs Sains: pola video Es Puter) | overheadDive, dollyIn, closeUp, risingSpiral | Siang / sesuai lokasi | Penasaran ringan, misterius tipis |
| Cerita Rakyat & Legenda | dongeng daerah, asal-usul tempat | dollyOut, pendulumSwing, crane, follow | Sore oranye / malam | Tradisional lembut, gamelan-ish kalau tersedia CC0 |
| Komedi | kejadian konyol, salah paham, slapstick blok (jatuh, terpeleset) | snapZoom, counterMotion, closeUp | Siang cerah | Ceria cepat, SFX komedi dominan |
| Drama & Slice of Life | pertemanan, keluarga, kerja sehari-hari | follow, closeUp, pendulumSwing | Sore hangat | Lembut emosional |
| Petualangan | perjalanan antar lokasi, misi, harta | follow, groundSkim, crane, dollyIn | Berganti per lokasi | Semangat, tempo naik |
| Simulasi/Tycoon | mulai dari nol sampai sukses (usaha, ternak, toko) | overheadDive, risingSpiral, crane | Siang, time-lapse terasa | Optimis, progresif |

Multi-location stories are normal: each location is a separate object group in the scene, toggled by segment time; sets are modular kits reused across episodes (build a kit once, keep it in the project library). Location kits are built just-in-time per theme — Kit Desa was planned first (bioflok + most Indonesian horror start there); do not build kits nobody asked for yet.

## Hook library (first 1–3 seconds, mandatory)

Every video opens with one hook type, planted visually AND in the first narration/dialog line. No "halo guys" intros.

**FRAME-1 RULE (2026-12-13, from the 3,098-Shorts data study):** the very first frame must already show the ghost / oddity / payoff object AND a big readable title text — the format must be understood in one second, before any narration lands. No slow establishing shot, no empty kampung pan, no character walking in first. Shorts distribution tests the video on a small seed group first; a weak first second means swipe-away and the video stalls at the ~1K wall. Gate 3 storyboard still #1 and Gate 5 final-MP4 frame #1 must both prove this: oddity visible + title text readable in frame one.

- **Hook Larangan** — "Jangan pernah ... setelah maghrib." (horor)
- **Hook Keanehan** — "Bayangin ada danau yang punya 2 rasa..." (fakta unik, pola Labuan Cermin)
- **Hook Pertanyaan** — "Kenapa kolam ini bikin lelenya nggak mati?"
- **Hook Angka** — "3.000 ikan. Satu kolam. Tanpa ganti air."
- **Hook Hasil Dulu** — show the finished/payoff shot first, then rewind: "Ini kolamnya pas jadi. Mundur 3 hari..."
- **Hook Klimaks Dulu** — flash 1 second of the scariest/funniest moment, then start from the beginning (horor/komedi)

The hook must be paid off at the end — no empty clickbait.

## Engagement library

Plant the engagement once early (first third) and repeat it big at the closing. Pick per checklist item 6.

- **Komentar pertanyaan spesifik** — one easy question tied to the story ("Kalau kamu yang dengar namanya dipanggil, kamu nengok nggak?"). Default, works for every theme.
- **Komentar kata kunci + pilih nomor** — like /motion: keyword + numbered choices, most-picked number gets a promised follow-up.
- **Pilih jalan cerita A/B** — closing shows two options ("Besoknya Jangkar balik ke sumur (A) atau lapor Pak Kades (B)?"); the most-voted option becomes the next episode's actual plot. Signature engagement for story series.
- **Tebak lanjutan / Part 2** — end on a cliffhanger, ask viewers to guess what happens; promise Part 2.
- **Save & Share** — for useful edukasi/fakta unik ("Simpan biar nggak lupa pas bikin kolam").
- **Follow** — series promise ("Follow buat episode desa berikutnya").

## Voice standard (locked by the creator 2026-12-06: "tetapkan dulu, tokoh utama pakai yang sudah ada")

- The TTS tool's `default` voice IS Muse's speaking voice as selected by the user in Settings → Voice and avatar → Voice. All test videos so far (bioflok, Roblox, horror sumur, Pos Ronda) already use it. NEVER change the user's voice selection for a production, and never switch voices between episodes — voice consistency is channel identity.
- **POV narrator + Habibi (lead): the existing default voice**, `--language id`. Speed locked: **105** for normal themes, **100** for horror. Habibi's narration AND his spoken dialog lines use this same profile, so the "aku" voice never changes inside a video.
- PRINCIPLE (the creator, 2026-12-06): every character's voice character must match their gender and age — a young girl must not sound like an old man. This governs all voiced dialog choices.
- VOICED DIALOG IS THE DEFAULT in format 3D (the creator, 2026-12-07) — dialog is spoken, not bubble-only. Locked per-character profiles (also in ROSTER.md): Habibi — main voice, 105 (100 horror); **Adit — second voice, speed 112** (the partner must sound clearly different from the lead); Budi — main voice, speed 115; Oman — main voice, speed 100; Pak Kades & Pak Mamat — main voice, speed 92 (older men, slower); Bu Via — second voice, speed 100; Azzahra — second voice, speed 105 (youngest, lightest). Each dialog line is generated as its own TTS segment in the speaker's profile. State plainly in delivery that all character voices are TTS profiles (main/second voice + speed), never claim they are different real voices.
- TOOL LIMIT (verified by live test 2026-12-06): the TTS CLI resolves every requested --voice ID — including names from the Settings voice picker and even nonsense IDs — to the user's ONE currently selected voice (`avocado_v2:MAI_03` at test time). Per-character picker voices therefore CANNOT be assigned from the CLI today; the speed/second-voice profiles above are the honest approximation. True per-gender/age voices would need the user to record, or a multi-voice TTS source the user approves — never silently claim a render used distinct character voices when it used the profiles above.
- Option 7B in the checklist (the creator's own recorded voice for narration) remains available per job when the user picks it; it never silently replaces this standard.
- APPROVED FREE MULTI-VOICE SOURCE (the creator, 2026-12-07 — he declined ElevenLabs: "gag usahlah, pake gratis dulu aja"): **Microsoft Edge TTS via edge-tts** is the working multi-voice source for character dialog until he says otherwise. Indonesian base voices: `id-ID-ArdiNeural` (male) and `id-ID-GadisNeural` (female) — male/female are genuinely different voices; age/character separation comes from rate+pitch per character: Habibi — Ardi, rate +5%, pitch +0Hz; Adit — Ardi, +12%, +35Hz; Oman — Ardi, +0%, −5Hz; Budi — Ardi, +15%, +15Hz; Pak Kades & Pak Mamat — Ardi, −8%, −30Hz; Bu Via — Gadis, +0%, −10Hz; Azzahra — Gadis, +5%, +40Hz. Samples approved as a test set 2026-12-07: `assets/contoh-suara-tokoh/` (combined sampler + per-character files). Tooling: `tools/voice-test/` (venv + `gen.py`). Quirks verified live: edge-tts must connect DIRECTLY (the egress proxy breaks the speech websocket handshake and its CA is not in certifi — patch `edge_tts.network.SSL_CTX` with a plain certifi context and pass no proxy); connections can time out, so generate per line with retries and skip files already done. The lead/narrator default-voice standard above still stands for narration unless the user picks otherwise; this source covers voiced dialog characters. SWITCH TRIGGER (the creator, 2026-12-07): this free standard stands until his YouTube channel monetizes — at that point he plans to subscribe to ElevenLabs and migrate the character voices there; raise it when monetization happens, not before.

## Camera composition and object focus (the creator, 2026-12-07)

- OBJECT FOCUS RULE: whenever the story names or leans on an object — a sign or any readable text (papan nama, jadwal, tulisan di dinding), a key prop (kentongan, senter, surat, kunci), a clue — the camera MUST travel to it: a dedicated zoom beat (dollyIn / snapZoom ending in closeUp from the camera library) that ends with the object large in frame and any text fully legible, held at least ~1.5–2 s. An important object may never stay a background detail the viewer has to hunt for. Mark these beats in the scene table's camera column as `ZOOM OBJEK: <nama objek>`.
- FRONTAL EXPLANATION ZOOM RULE (Ujang, 2026-12-13: "angle kameranya loh" — diagram beats were zoomed from a 3/4 staging angle, so the text sat skewed in perspective): every ZOOM OBJEK beat on readable explanation material — diagram boards, signs, labels, charts, cutaway panels — must END FRONT-ON: camera square/perpendicular to the board's face, eye-level with its centre, text flat and upright in frame, held ~1.5–2 s. The camera travels/rotates from the story staging angle to frontal during the zoom; characters step aside or become edge-of-frame silhouettes for that beat, then the next beat returns to the story angle. A 3/4 perspective view of explanation text FAILS the still check even when the words are technically legible. (Symmetric-reveal exception in the phi rule below covers this frontal end frame.)
- GOLDEN RATIO COMPOSITION RULE: compose every shot on the golden ratio — place the main subject on a phi grid line or at the golden-spiral focal point (≈ the 0.618 division of the frame), put horizons, doorways, and key props on phi lines, and let camera moves END on a phi-composed frame (the zoom beats above land the object at a phi point, not dead centre, unless the object is a symmetric reveal like a jumpscare face). Dead-centre framing is the exception, not the default.
- VERIFY IT: the pre-render still check (see QC) must include a phi-grid overlay pass on the beat stills — subject placement checked against the grid, adjusted before rendering if the composition sits off-phi. Report the phi check result in delivery alongside the safe-zone result.

## ASSET GATE — no "sudah render, ternyata tidak ada X" (the creator, 2026-12-08: "Catet di semua SKILL")

Hard rule, applies before EVERY production in this skill. The render is the LAST step, never the place where a missing asset is discovered ("udah render eh ternyata gag ada X" is a process failure, not bad luck).

1. Before the scene table is locked, write a SPECIFIC named asset checklist for THIS video in its project folder (`ASSET-CHECKLIST.md`): every character + expression set, every set/location piece, every named prop, every ghost/figure variant, every voice profile, music bed, ambience and SFX, every text board/sign — named item by item, never as a category ("pohon" is not an item; "beringin besar dengan akar gantung" is).
2. Mark each item ADA (built + verified in a previous video or a still) or BELUM. Every BELUM item is built AND verified on a read-back still BEFORE the scene table is locked and BEFORE any frame render starts. No exceptions for "small" items — small items are exactly the ones that get forgotten.
3. Build priority for BELUM items follows evidence/data where it exists (e.g. the Horor Desa POV pilot ranking in `projects/pilot-horor-desa-pov/ASSET-CHECKLIST.md`: P1 Pocong, P2 Palasik, P3 Ondel-ondel/Wewe — ordered by verified views, not by intuition or village completeness). An item with no data behind it never jumps ahead of a data-backed item.
4. A new asset idea that appears mid-production goes into the checklist file FIRST, with its status — never into memory or chat only. When a built item is finished, update its status to ADA and record its builder file in the checklist.
5. If a missing asset is still discovered during or after rendering, stop, log it in the checklist as a gate failure, build and verify it, and repair only the affected shots — then note in delivery that the gate failed and was repaired, honestly.

## Isaac Check — anti "kelihatan AI" (added 2026-12-08 at the creator's order, from @isaaccverse's "«Cinematic» is not a camera" video, analysed and verified against this pipeline)

Run this 3-point check at the scene-table stage and again in the pre-render still check. It adapts Isaac's three mistakes for AI-video generators to this CODE pipeline — points 1–2 are mostly already solved here by construction, point 3 is a real gap this section closes.

1. **CHARACTER — one locked identity, never a guessing sheet.** Named actors come ONLY from their locked builder in `builders.js` / ROSTER.md — never from a multi-pose image sheet a model has to interpret (Isaac: a 20-pose sheet = "twenty guesses"). If a job ever uses a generative image/reference for a character (thumbnail, Flow clip, image asset): use ONE clean sheet only — face + full body, plain grey background, flat light — and write the identity down in words ("same person, not two": accessories, colours, distinguishing marks). A character whose look is described only in prose, with no locked builder or single clean sheet, fails this check.
2. **LOCATION — the image wins over the sentence.** Isaac: writing "dark room at night" while attaching a noon photo produces noon — the reference image overrules the text, so fix the IMAGE, not the sentence. Here locations are code kits, so the equivalent rule is: the kit's actual lighting / time-of-day state must match what the scene table and narration say (a beat narrated as night must be rendered with the night state — fog, moon/senter light — never left on the siang preset). If a reference photo/image is used for a set or asset, fix or re-pick that image until its light and time of day agree with the scene text BEFORE building; never try to out-prompt a contradicting reference.
3. **CAMERA — "cinematic" / a package name is NOT a camera spec.** Never let the scene table's camera column say only a package ("Paket Horor", "Paket Edukasi") or a mood word. EVERY beat must name all three, in the camera column, in this form: `angle · lens · light` — e.g. `low angle · 85mm equiv (narrow FOV, closeUp) · hard moonlight, upper left`. Angle = low / eye-level / high / overhead / FPV, stated explicitly. Lens = the focal-length equivalent that sets the Three.js FOV (wide ≈ 24–35mm for establishing/space, normal ≈ 50mm, portrait/tele ≈ 85mm for close-ups and compressed horror reveals) — pick it per beat, not one FOV for the whole video. Light = source + direction + hardness (e.g. hard sun upper left, soft warm lamp from the right, senter beam from camera) and it must stay consistent with the location state in point 2. A beat missing any of the three fails the pre-render still check until it is specified and the still actually shows it.

## SEND CHECK — bahan · cahaya · kamera (added 2026-12-08 at the creator's order "update ya", from @sendcr3ative's "Kota 3D pertama gue jelek" video, analysed frame-by-frame + verified transcript)

Companion to the Isaac Check — Isaac governs identity/location/camera-spec; Send Check governs whether the rendered world reads as a place or as an empty stage. Three points, checked on pre-render stills and again at QC. NOTE (2026-12-15): point 1 BAHAN is SUPERSEDED for this skill by the ROBLOX PADAT standard below — realistic procedural textures made the world stop reading as Roblox; points 2 CAHAYA and 3 KAMERA stand unchanged.

1. **BAHAN — see ROBLOX PADAT below.** (The original 2026-12-08 wording demanded procedural texture variation on every kit material; the creator's 2026-12-15 verdict on the rich-texture test — "kalau textur kaya, roblox malah bukan seperti roblox" ["with rich textures it stops looking like Roblox"] — replaced it for this skill with flat plastic Roblox materials + set density.)
2. **CAHAYA — light must bounce.** One key light (sun/moon/lamp) + sky/hemisphere ambient + a COLOURED BOUNCE FILL tinted by the dominant nearby surface (warm/reddish near brick or earth, greenish near trees/rice, cool near water) placed opposite the key at low intensity. Flat "light only sticks to the surface it hits" lighting FAILS. NOTE: this is the PRINCIPLE of path tracing, not the engine — never path-trace this headless Three.js pipeline (render time explodes); fake the bounce with the tinted fill.
3. **KAMERA — eye level is the default ground.** POV and establishing shots default to the character's eye height (≈1.6 m in world scale), wide-ish lens, looking INTO the space (down the road/into the set), not floating flat side-on. Deviations (high/low angles) are allowed when the beat's emotion calls for them and are named in the scene table — a default floating flat camera FAILS (cross-checks the Isaac Check camera spec and the Kamera V2 lens discipline from the Uji Pro tests).

## ROBLOX PADAT — set standard (locked 2026-12-15, after the 5 s test)

Proven reference: `examples/roblox-padat-pos-ronda.mp4` (5.25 s, night-watch post street scene). The reasoning: a rich realistic-textured environment (tested the same night at 3.8 s/frame) stops reading as Roblox — only the characters remain Roblox. The locked standard is therefore **dense, not textured**: richness comes from set density, layering, lighting and living motion, never from realistic materials.

- **ROBLOX IDENTITY FIRST:** blocky forms everywhere, plastic matte/glossy materials, studs on ground/road/platform surfaces, flat but VARIED colours (pastel house rows, colour-blocked roofs/props). Procedural realistic textures (wood grain, brick, dirt, stains), alpha foliage and photoreal surfaces are an identity QC FAIL in this skill. Variation comes from colour blocking, studs, trim pieces and prop density — not texture maps.
- **THREE DENSE LAYERS IN EVERY SHOT:** foreground framing props (post pillars, bicycle, pots, fence, cart edge), midground anchors (small shop with readable signage, pushcart, utility poles with sagging cables, laundry lines, crates, barrels, cones, parked bicycle), background depth (varied house rows with lit windows, the hero/empty house, block trees/palms, hills, moon/stars, fog). An empty layer, a plain sky, or a street of identical bare boxes FAILS the still check. Houses vary in colour, height and roof; windows glow at night; signage the story leans on stays readable (the frontal zoom rule still applies).
- **CINEMATIC LIGHT, ROBLOX MATERIALS:** SEND CHECK cahaya stands — key light + hemisphere ambient + coloured bounce fill, practical lights (hanging lamp, street lamp, lit windows), ground fog at night, night scenes dark but never pitch black. Lighting carries the mood; materials stay plastic.
- **LIVING SET:** the /hidup overlay is part of this standard — at least two ambient motions per segment (cat crossing, laundry flutter, cooking smoke, falling leaves, flickering lamp, fireflies), stopping/ducking before a horror climax as the beat requires.
- **PERFORMANCE DISCIPLINE (measured):** InstancedMesh for studs and repeated props, shared materials, at most ONE shadow-casting light, no alpha-foliage or heavy transparent stacks. Measured render: **1.21 s/frame** at 720x1280 (vs 0.65–0.8 sparse, 3.8 rich-textured) — roughly 1.5–1.9x the old sparse cost, so estimate render time before any long production and state it at Gate 4. Build location kits ONCE (village street, night-watch post, small shop, empty house) and reuse/rearrange/recolour them across titles; per-title set building from zero is what makes this standard unaffordable on a daily slate.
- **QC:** Gate 3 storyboard stills and Gate 5 final-MP4 frames must prove, at a glance: reads as Roblox (blocky/plastic/studs) AND the set is dense in all three layers. Either half missing fails — sparse-but-Roblox and rich-but-not-Roblox are both rejects.

## Music and sound rules (user feedback 2026-12-06: the horror test was great but lacked theme-matched background music)

- A background music / ambience layer matched to the theme is MANDATORY in every /roblox video — never ship narration-only again. The horror test only had a wind bed + sting and the user flagged the missing music.
- Mix music well below narration (roughly −18 to −25 dB under the voice); duck or cut it entirely for 0.5–1.5 s before a climax/jumpscare so the sting lands.
- Sources, in order of preference: (1) CC0 music — build and keep a small library at `projects/music-library/` with licence notes per track, (2) synthesised ambient beds (ffmpeg tones/noise — the horror test's brown-noise wind bed and dissonant sting synthesis are proven patterns), (3) CC0 SFX from the Clipwing library for beats. Never use unlicensed commercial music or ripped game sounds. Recorded SFX must be verifiably CC0 (the /motion rule); synthesised sounds are the fallback, never unlicensed rips.
- SFX beat map (adapted from /motion — map sounds to motion beats in every video): a pop on every object pop-in and every dialog bubble, a whoosh on scene transitions and fast camera moves (snapZoom, groundSkim), a tick on build steps/checklist-like beats, a ding on caption keyword highlights and reveals, a success chime on the closing payoff for non-horror themes; horror replaces the chime with its sting and uses silence as a beat. List the chosen music/SFX per scene in the scene table so the user can see the sound design before render.

- GHOST LAUGHTER IS NEVER TTS TEXT (the creator, 2026-12-10 — Edge TTS reading "hihihi" in Indonesian came out as "hai hai hai", a greeting, funny not scary): laughter is a non-verbal vocal sound and must come from a synthesised laugh pack (e.g. `projects/sfx-library/tawa-hantu/`) or a verifiably CC0 recorded laugh — never from any TTS voice reading laugh text in any language. THE CREATOR'S VERDICT (2026-12-12, "ini ajalah" on the sampler): the DEFAULT/approved ghost laugh is `kunti-cekikik-jauh.mp3` (wet reverb, as if from inside an empty house) — use this one unless the creator asks otherwise; the other three variants (kunti dekat, nenek serak, pelan mengancam) stay in the library unapproved as defaults.

## Script and scene table

- Write narration/dialog in simple Bahasa Indonesia (Bahasa Bayi when it fits). Narration timing ≈ 2.2 words/second; one scene = one narration segment = one visual state, 3–10 s per scene. Set each scene's length to its audio length + ~0.8 s so the picture never cuts the voice (the /motion timing rule).
- COLLISION RULE (the creator feedback, 2026-12-07 — in the POV Pos Ronda the actors clipped through the pos posts and trees): characters NEVER pass through solid objects. Route every movement path around props (pos posts, trees, wells, fences, walls) with visible clearance — curve the path or add a waypoint; never animate a straight line through a solid. When blocking a scene, list which props each path passes NEAR, and in the pre-render still check include stills at those passing moments to prove there is no clipping/interpenetration (limbs inside posts count as clipping too). A path that clips is a failed still — fix the path, not the camera.
- POV + VOICED DIALOG GRAMMAR (format 3D, the creator 2026-12-07 — the pattern he specified): the lead narrates in first person and BRIDGES into dialog, the dialog is then spoken aloud by the characters, then narration resumes. Example: narration (Habibi): "Aku bertanya sama Adit..." → spoken (Habibi): "Dit, malam ini giliran siapa yang ronda?" → spoken (Adit): "Kita berdua, Bi. Sampai subuh." → narration (Habibi): "Dan di situlah semuanya mulai aneh." Rules: narration never quotes the dialog it bridges into (no double-telling); dialog lines stay short (≤ ~10 words) and sound like real speech; every dialog beat names its speaker in the scene table (extra column or line: `Dialog bersuara: Habibi: "..." / Adit: "..."`); horror keeps dialog sparse — the quieter the night, the scarier the one spoken line lands.
- For videos over ~30 s, present a scene table before rendering and wait for the user's OK: columns = scene #, narration/dialog text, location (kit), avatar action, camera move, music/SFX. For short tests (≤ ~30 s) Gates 1–2 may be presented as one combined package, but no gate is skipped (the creator's all-skills gate order, 2026-12-09).
- Story structure: hook (1–3 s) → stakes/promise → cause-and-effect chain of scenes → climax at ~75% → payoff that answers the hook → closing engagement. Horror adds: rule → violation → small signs → climax → one unanswered thread for comments.
- POLA MITOS VS SAINS (Fakta Unik sub-pattern — from the reference video "Kenapa Tukang Es Puter Ini Menabur Garam ke Esnya?" by Konon Loh Yaaaa, analysed 2026-12-07; added to the skill at the creator's order 2026-12-07): for everyday-strange-habit topics (street food, farming, fishing, household tricks). Beats: (1) HOOK — the strange habit shown up close ("Kenapa tukang es puter ini menabur garam ke esnya?"); (2) the folk/mystical explanation, whispered by the crowd ("garamnya buat mengusir setan..."); (3) a SCEPTIC character questions it on logic/cost grounds; (4) strange observations pile up that the myth cannot explain; (5) a simple EXPERIMENT — the key element is removed/hidden and the result visibly fails; (6) the element is restored and the SCIENCE pays off (there: salt lowers the freezing point — the explanation must satisfy the technical-accuracy rule, with a cutaway/diagram set when the mechanism is invisible); (7) CIRCULAR closing — the final beat mirrors the opening image. In POV format the lead plays either the sceptic or the practitioner; the other role goes to the partner/authority character.
- Keep a simple continuity note per scene (avatar position, props present, location state) so later scenes never contradict earlier ones. Props accumulate; sets are never reset mid-story.
- Isometric mode is a camera option, not a separate format: swap to an OrthographicCamera at a fixed angle for diorama-style build videos when the checklist/story calls for it.

## Accuracy rules (adapted from /motion)

- Technical accuracy: when a scene explains something technical or scientific (edukasi, fakta unik), its visual must be a real, accurate technical visual — a correct cross-section, diagram, or process view built as a dedicated set (e.g. the halocline cutaway in the Labuan Cermin reference, the pond cutaway in the Untabiru video) — never a decorative generic stand-in that teaches the wrong thing.
- Brand accuracy: when the story names a real brand or product, use its real official assets or plain typography for the name — never draw an imitation logo. (The ban on official Roblox logos/assets in this skill is part of this same rule.)

## Captions

- Kinetic captions like the reference style: bold white text, thick black outline, synced per narration segment, bottom safe area. Dialog-bubble format instead shows chat bubbles above the speaking character's head with a pop sound per bubble.
- NO BACKGROUND PANEL BEHIND CAPTIONS (the creator, 2026-12-07: "latar transparan di subtitle jangan dipake"): captions carry NO translucent/dark backing band or box behind the text block — the words float directly on the picture. Legibility comes from the thick outline and the per-word sticker backing on the active word only. (This removes the earlier "dark backing when the scene is dark" practice.)
- NO NAME CHIPS ON DIALOG CAPTIONS + NO SELF-NAMING (the creator, 2026-12-07: the partner "menyebutkan namanya sendiri — harusnya kan enggak"): dialog captions show ONLY the spoken line — no speaker name label/chip above it (on screen it reads as the character announcing his own name; who is speaking must be clear from the voice profile and the framing instead). As a script rule, no character ever says their own name in a dialog line; the lead's narration naming OTHER characters ("Aku jaga berdua sama Adit") is fine and is not self-naming.
- KINETIC TYPOGRAPHY IS PER WORD (the creator feedback, 2026-12-07 — group-at-once captions in the POV Pos Ronda were called out as not kinetic): within a caption line, the highlight (yellow rounded box) must travel WORD BY WORD, landing on each word as it is spoken — word timings derived from the segment's speech (distribute by word length when no finer timing exists). Showing the whole line with one static group highlight is NOT kinetic typography and fails QC. Words may stay visible after being highlighted, but the active-word highlight must move per word.
- SUBTITLE STYLE = STICKER STYLE (the creator, 2026-12-07, same identity as the /motion hybrid sticker subtitles): each word reads as a sticker — bold letterforms with a thick dark outline and a solid backing shape behind the active word — and words POP IN with a small spring/scale bounce as they become active, not a flat fade. Flat plain-text captions are off-brand for this series.
- Caption discipline (from /motion): at most 2 lines at a time, text matches the spoken words exactly, and a caption group never appears before its voice starts. No on-screen credit lines anywhere in the video (no "made by" text in frame) — the user removed those in /motion and the same rule applies here.

## HIDUP overlay — penonton merasa videonya hidup (the creator, 2026-12-08: "adaptasi ke semua skill")

Companion skill `hidup_video` (`/hidup`) applies in full to every /roblox production; this section is its binding summary here. Add a `HIDUP:` line per beat in the scene table: `tokoh idle/napas · dunia gerak · kamera body · foley/bed` — an empty HIDUP line fails the pre-render still check.
- **Tokoh bernapas:** breath cycle ≈3–4 s (torso-group loop, phase offset per character, never in sync), blink every 2.5–5 s seeded (eyes-closed variant of the CURRENT expression, identity features untouched), one purposeful idle per non-acting character (glance, weight shift, sip, adjust peci/cap), reaction delay 0.25–0.4 s after any stimulus before expression swap/flinch, follow-through lag on cap/sarung/held props.
- **Dunia jalan sendiri:** ≥2 ambient motions per location kit (kopi steam, beringin sway, fog drift, laundry, water) + muted background life passing far from the action. Horror: ambient life runs normal first, then stops TOTAL 0.5–1 s before a reveal.
- **Kamera bernapas:** POV gets seeded handheld micro-drift (±2–4 px, slow); calm/tense/panic change the drift's speed and size; absolute still-lock is reserved for silence/reveal beats only.
- **Suara hidup:** 3 layers — continuous location bed (crossfaded, never restarted per scene), mid-distance life, and mandatory foley for every visible contact (footsteps on the actual surface, cup set down, pos wood creak), distance matched to picture.
- **Prop punya ingatan:** prop states persist and evolve in the continuity note (coffee level drops, fallen kuali stays fallen, opened door stays open) — a resetting prop fails QC.
- **HIDUP Check in QC:** muted 1× watch — any 3 s stretch outside a still-lock beat with no character micro-motion AND no world motion fails; plus blink/breath spot-check on the longest close-up, reaction-delay check at the climax, and prop-state first-vs-last still check. Report the result in delivery in one honest line.

## QC and delivery

- PRE-RENDER STILL CHECK (adapted from /motion, mandatory for videos over ~30 s): after the scene table is approved and the scene is built, render one still per story beat FIRST and read them back — framing, actor positions, bubble/caption placement, lighting readability — and fix problems at this stage. Only start the full frame render once the beat stills pass. (The horror sumur project needed 3 re-renders for framing problems this check would have caught.) The same still pass includes the golden-ratio overlay check and the object-legibility check from the Camera composition section: every `ZOOM OBJEK` beat's still must show its object large and readable.
- Before delivering, extract stills at every story beat from the FINAL MP4 (including the exact climax/jumpscare frame) and read them back: avatar identity intact, face/glasses oriented to camera where intended, captions legible and unclipped, night scenes dark but never pitch black, no prop from a later scene leaking into an earlier one.
- SAFE-ZONE CHECK (adapted from /motion): check one composited still against the TikTok/Shorts safe zone — critical text (caption keywords, dialog bubbles, the closing engagement) must stay clear of the right-side interaction strip and the bottom description area. Report the result honestly, naming anything that sits outside the safe area; never claim it passed when it did not.
- Verify the final MP4 with ffprobe (resolution, fps, duration, size, audio stream present) and state honestly: voice source (TTS vs user recording), music source, and any compromise.
- Deliver the MP4 as an attachment WITH the ready-to-post package (title, 1–3 sentence description ending in the same engagement CTA, 5–10 hashtags) — the user's universal rule for every finished video. The hashtag set must ALWAYS include **#build_with_muse** (the creator, 2026-12-07).
- Format master: 720x1280, 30 fps, H.264 + AAC unless the checklist says otherwise.

## UJI PRO V3 STANDARD (approved 2026-12-08 — the craft baseline for every /roblox production)

Proven across the three Uji Pro craft tests (project `projects/uji-pro-20dtk/` — modules `anim-v2.js`, `depth-pack.js`, `materials3.js`) and approved by the user as the standing baseline: "Lolos — jadikan standar pipeline". This section sits ON TOP of the Asset Gate, Isaac Check, Send Check and HIDUP overlay — where they state a principle, this section is its concrete, enforceable form.

### MOVEMENT (anim-v2)

- **Weighted walk cycle** (`walkParams`: bob, sway, weighted arm swing) — a gliding or sliding step reads as amateur instantly.
- **Head leads the body:** on walks the head locks toward the light/camera (head-lock) and the body follows at ~0.38× — a body that turns first drags a dark, dead face through the frame (V2's Shot-1 face failure).
- **Anticipation before sitting** (`sitParams`: bend/touch first, then settle bounce) — a character who snaps into a seat breaks physics belief.
- **Heavy props are carried with TWO hands (the thermos rule)** and every prop is SET DOWN with visible contact, never teleported or vanished — the hands must honour the same prop continuity /hidup demands of the set.
- **Glance-away-and-back pause before a dialog line** (`glanceAway`, ≥0.4 s hold) — people look away before they speak; a line delivered staring dead-ahead reads robotic.
- **Emphasis lean-in + head-tilt on the beat's key line** (`emphasisLean`) — the body underlines the same sentence the caption highlights.
- **Startle = rise + half-step BACK with weight shift** (`riseParams` + `startleParams`), staggered per character by the /hidup reaction delay — a flinch without displacement is a sticker, not a reaction.
- **The antagonist gets ONE slow micro-movement before the sting** (`microTilt` head-tilt) — total stillness snapping to a jumpscare reads cheap; a creeping tilt builds the dread the sting releases.
- **ZERO linear joint interpolation** — every joint moves on easing (`easeInOutCubic` / `springOut` / `easeOutBack`); linear joint motion is the single clearest "cheap render" tell.

### CAMERA (camera-v2)

- **Lens locked by function:** 35mm equiv for wide/establishing · 50mm for dialog · 85mm for close-ups and still-lock — one FOV for a whole video flattens every beat to the same emotional distance.
- **DEFAULT FRAMING IS PULLED BACK (user note 2026-12-08, added the same day the standard was approved):** shots sit too close to the characters by default — pull the camera BACK so dialog and establishing framings are medium-wide: characters share the frame with their environment and the depth-pack stays visible around them (as a working guide, pull back roughly 20–30% beyond the Uji Pro V3 distances and keep a standing figure's head under ~⅓ of frame height in dialog shots). Tight framing is a RESERVED emphasis device — close-ups, the tight two-shot and the still-lock dread beat only — never the default distance for a whole block.
- **Every camera move is motivated** (follows an actor, reveals an object, builds to the sting) — an unmotivated drift is decoration, not cinematography.
- **TRUE OVER-THE-SHOULDER IS MANDATORY wherever dialog staging allows — and staging is DESIGNED for it:** dialog pairs sit FACE-TO-FACE ACROSS A TABLE so the OTS camera has somewhere to be. V1 lesson: side-by-side benches make a true OTS geometrically impossible; if the set forbids the shot, restage the set, never fake the shot.
- **TWO-SHOT RULE:** every dialog block needs at least one frame with BOTH faces readable. A face-to-face pair geometrically cannot show both faces to any single camera (proven by facing dot-products in V3), so the approved cheat is PERMITTED: during the two-shot only, both heads cheat-yaw toward camera, enveloped in and out, bodies/benches/table continuity untouched — and its use MUST be disclosed in the delivery QC notes.
- **One slow push-in runs across each dialog block**, tightening toward the climax — static dialog framing leaks the tension the scene is building.
- **A foreground framing element** (post, gate, shoulder, wall lip) appears in ≥2 shots — empty flat foregrounds are why renders read as "stage", not "place".
- **Still-lock is reserved for dread/emphasis beats**, shot from a LOW angle when a figure must dominate — and dominance is measured, not maximal: the Sosok fills ~35–40% of frame, never ~50% crowding the cast out of their own scare.

### SET DEPTH (depth-pack)

- **Standing depth checklist for lived-in sets** (from `depth-pack.js`, adapted per location, never a bare stage): floor covering (tikar) · heat source + vessel (tungku + teko) · hanging lamp WITH visible cord + light cone · crate + cups · fence + gate · background house with LIT window + clothesline · ground stones + puddle · fireflies/ambient particles · seating props · broom.
- **VISIBILITY RULE:** every depth item must be VISIBLE in at least one FINAL frame, or it is flagged "partial" in the delivery — an asset nobody can see does not exist (V1 built sandals and a lit window that never landed in a single final frame).

### MATERIALS (superseded by ROBLOX PADAT, 2026-12-15)

- **World/kit surfaces are flat plastic Roblox materials** — colour blocking, studs and trim pieces carry the variation; procedural grain/dirt/grime textures on wood, ground, roofs and walls are retired for this skill (they broke the Roblox read in the 2026-12-15 rich-texture test). `materials3.js` remains only as a historical reference, not the standard.
- **Character identity patterns stay** (locked design, e.g. shirt weave/plaid, the Sosok's flat white sheet) — identity beats material rules, and any other exception must be named in the delivery.

### LIGHT

- **Three-part rig:** key = a practical in-scene source (the hanging lamp) · hemisphere sky ambient · warm BOUNCE FILL tinted by the ground/wood colour, placed low and front — the Send Check bounce principle, made concrete.
- **No dialog face may fall to silhouette** in any checked frame; when a walk crosses dark ground, a fill rides on the camera side of the actor's facing (the walkFill pattern).
- **Reflective props sit ON their surface:** check the surface height before placing them (V2's puddle sat at y 0.012 under a road slab topping at y 0.05 — half-buried, its reflection invisible). A puddle lives inside the key light's wedge and carries an elongated, flicker-synced reflection streak — bright core + smear aimed along the lamp direction — that still reads in a single still.

### QC PROOF RULE (the V3 rule — overrides any looser reading of the QC section)

- **Every "fixed / passed / visible" claim in a delivery must be proven on frames EXTRACTED FROM THE FINAL RENDERED MP4** (ffmpeg grabs at named timestamps), never from one-off pre-render stills — the sequential render can and does diverge from single stills (V2's Shot-1 face-lighting claim passed in stills and failed in the final file).
- **The delivery report lists the evidence timestamp for each claim** (e.g. "two-shot: t9.5 & t11.0"); anything that cannot be proven this way is reported as partial, honestly.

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
