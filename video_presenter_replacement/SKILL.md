# Video Presenter Replacement (Ganti Presenter Video)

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

- **Gate 1 — Edit Concept Gate:** source video probed (ffprobe) and analysed; what gets replaced (presenter ranges, dub source: user's recording or TTS, subtitle plan) is presented and approved before any building.
- **Gate 2 — Character Gate:** the animated mascot clip/variant is produced, verified on read-back frames (SEND CHECK applied) and approved by the user; mascot identity locked for the whole job.
- **Gate 3 — Segment Map & Storyboard Gate:** the per-segment map — presenter-appearance map of the source, clean footage chosen per segment (plus substitutes/patches for presenter ranges), dub lines and subtitle timing — presented WITH storyboard images: one representative frame per segment (source frame + mascot composite preview) assembled as a storyboard sheet next to the map, and approved.
- **Gate 4 — Production Gate:** the ASSET-CHECKLIST.md is fully ADA and the per-segment production spec is presented before the full edit render starts.
- **Gate 5 — Final QC Gate:** frame-by-frame presenter-leak QC on the final file, posting package delivered with the video.

## Scope and trigger

- Start this workflow when the user uploads an existing video and asks to replace its presenter with their mascot, or when the user sends the command `/gantipresenter` with a video.

- Treat this as an edit of the original video, never as a motion graphics rebuild. Do not use Remotion and do not run the `/motion` intake checklist or its SOP gates — instead this skill runs its OWN five adapted gates (see GATE SYSTEM below, added 2026-12-09 at the creator's order that ALL skills have gates; this supersedes the earlier no-gates rule for this skill).

- Keep the original content footage as the visual source. Replace only the presenter, the spoken audio, and the subtitles, unless the user asks for more.

## ASSET GATE — no "sudah render, ternyata tidak ada X" (the creator, 2026-12-08: "Catet di semua SKILL")

Hard rule, applies before EVERY job in this skill. The final render is the LAST step, never the place where a missing piece is discovered ("udah render eh ternyata gag ada X" is a process failure, not bad luck).

1. After analysing the source video and before building the edit, write a SPECIFIC named asset checklist for THIS job in its project folder (`ASSET-CHECKLIST.md`): the complete presenter-appearance map of the source (every range, including 1–2 second punch-ins), the approved animated mascot clip, every dub segment's audio file, the subtitle file, the clean content footage chosen for every segment (and its substitute where the matching range contains the presenter), and the patch footage for any known leak range — named item by item, never as a category.
2. Mark each item ADA (exists + verified: mascot clip frames read back and approved by the user, each VO file measured with ffprobe, each footage range confirmed presenter-free on extracted frames) or BELUM. Every BELUM item is produced AND verified BEFORE the full edit render starts. No exceptions for "small" items.
3. A new needed item that appears mid-job (e.g. a newly spotted presenter range) goes into the checklist file FIRST, with its status — never into memory or chat only. When an item is finished, update its status to ADA and record its file/range.
4. If a missing piece is still discovered during or after rendering, stop, log it in the checklist as a gate failure, produce and verify it, and patch only the affected ranges — then report it honestly in delivery.

## SEND CHECK — bahan · cahaya · kamera, adapted to presenter generation (added 2026-12-08 at the creator's order "update ya", from @sendcr3ative's "Kota 3D pertama gue jelek" video, analysed and verified)

Applies to the generated mascot clip and the composite, checked on the clip's frames BEFORE the user approval step:
1. **BAHAN → the mascot must not read as flat plastic.** The generation prompt asks for material life: fabric texture on the polo, hair with strands/tone variation, skin with natural shading — a smooth flat-shaded mascot FAILS and is regenerated.
2. **CAHAYA → the room light must bounce.** Prompt for one key light plus bounce (desk/LED glow tinting nearby surfaces, soft fill on the mascot's shadow side); flat "light only sticks" streamer lighting FAILS.
3. **KAMERA → eye level.** The streamer camera sits at the mascot's eye level looking into the room's depth (desk, chair, background visible), not a flat floating straight-on paste.

## Analyse the source video first

- Probe the uploaded video with `ffprobe` and record its resolution, frame rate, duration, and size before designing anything.

- Extract frames across the whole video with `ffmpeg` and map its layout scene by scene, covering split screen sections, full screen presenter sections, and full screen content sections.

- Locate every appearance of the original presenter, including brief punch in close ups that last only a second or two. A presenter who is full screen in the source will leak into any crop taken from that range, so mark those ranges as forbidden for content footage.

- Write down the topic flow of the original narration in order, so the new dub and the footage mapping follow the same story.

## Replace the presenter with the animated mascot

- Use the Jangkar mascot as the presenter. The mascot is a 3D character, so a still image pasted into a panel is never acceptable, and neither is a still image with only a bobbing or tilting animation.

- Generate a real animated clip from the mascot master image at `assets/maskot-jangkar-presenter-transparan.png` with `media.generate_video`, asking for the mascot as a streamer in his room speaking in front of the camera, with a desk, microphone, gaming chair, and room lighting.

- Read frames from the generated clip before using it and confirm the character still matches the master, covering spiky black hair, black glasses, and the orange polo. Show the clip to the user and wait for their approval before the full render.

- Mute the generated clip audio. Loop the clip for the full duration of the edit, crop and scale it to fill the presenter panel, and tell the user plainly that the talking clip repeats on a loop.

## Dub the narration in Indonesian

- Write the Indonesian dub script from the original narration, split into numbered segments that follow the original topic flow, and save it beside the project files.

- Ask the user to choose between recording the script in their own voice and using the built in TTS voice first. Follow their choice for that job.

- Synthesise one TTS file per segment with `/opt/hatch/bin/tts speak` using `--language id` and `--speed 105` when TTS is chosen, and measure every file with `ffprobe`.

- State plainly in the delivery when the narration is the built in TTS voice and not the user's voice. Never claim a video uses the user's voice or a clone of it when it does not.

- Build the edit timeline from the dub, with each segment followed by a short gap of about 0.4 seconds, and place each subtitle cue inside its own segment.

## Build the edit

- Stack the content footage in the top panel and the animated mascot clip in the presenter panel with `ffmpeg`, matching the source layout the user approved, and keep the output at the source resolution unless the user asks otherwise.
- FRONTAL EXPLANATION ZOOM RULE (the creator, 2026-12-13: "angle kameranya loh"): when a segment's explanation material in the content footage/panel is readable text — diagram, chart, screenshot/UI, labelled board — present it FRONT-ON and flat: choose the source range/crop (or a punch-in crop) where that surface is square to frame, text upright and legible, held ~1.5–2 s, with the mascot presenter panel never covering the text. Source footage cannot be re-angled, so never fake frontality with a perspective warp that distorts the text: if every presenter-free range shows the material skewed 3/4, pick the least-skewed legible range or substitute footage and flag it honestly in delivery — a skewed-but-legible explanation panel is a named compromise, never silently passed as frontal.

- Choose the content footage for each segment from ranges that are free of the original presenter. When a segment's matching source range contains the presenter, substitute other content footage from the same video instead and note the substitution in the delivery.

- Burn Indonesian subtitles into the presenter panel area with an ASS subtitle file, split into two cues per segment, timed to the dub segments.

- Mute the original audio completely and mix the dub segments at their timeline positions with `adelay` and `amix` in `ffmpeg`.

## Check for presenter leaks and patch them

- Never judge the edit from a few sampled stills. A sampled check missed full face leaks twice on the first job done with this method.

- Extract frames from the finished edit at one frame per second across the whole video and read them, then recheck every suspected range at four frames per second.

- Patch any range where the original presenter still appears by overlaying clean content footage over that panel with `ffmpeg` overlay and an enable window, extending the patch at least half a second beyond the leak on both sides.

- Give the patched file a clearly new name and, when patching a range the user reported, use different replacement footage than the previous version so the user can see the new file is really new.

- Report exactly which ranges were checked and at what frame rate. Never claim no presenter remains based only on sampled frames.

## HIDUP overlay — penonton merasa videonya hidup (the creator, 2026-12-08: "adaptasi ke semua skill")

Companion skill `hidup_video` (`/hidup`) applies in full to every /gantipresenter job; this section is its binding summary here.
- **Mascot clip dipilih yang hidup:** when approving the animated mascot clip, prefer ranges with natural head/hand movement, blinking and breathing over near-still ranges; a mascot who barely moves for a whole segment fails this check even if the likeness is perfect.
- **Loop seam = life check:** the loop point of the presenter clip must not show a visible life "jump" (head snap, light pop, breath reset). Check the seam frames at the same 1 fps / 4 fps discipline as the leak check; a jumping seam is patched by shifting the loop start or crossfading the seam, and reported honestly like a leak patch.
- **Ruangan tidak mati:** when the source's own room tone contains no original speech, keep it at very low level under the dub so the gaps between dub segments (≈0.4 s) do not drop into dead digital silence; when it does contain speech, synthesise/keep a neutral room tone instead — never leave alternating voice/dead-air.
- **Konten ikut hidup:** prefer source content ranges with real motion (hands typing, screen activity, camera drift) over static ranges when substituting footage, all other rules (presenter-free, topic match) still taking priority.
- **HIDUP Check in delivery:** state plainly which mascot ranges were used, whether the seam passed, and what room-tone treatment was applied — alongside the existing leak/voice/substitution notes.

## Check and deliver

- Verify the finished file with `ffprobe` for duration, size, resolution, and the presence of an audio stream.

- Deliver the MP4 as an attachment in chat and state its duration, size, and format, plus honest notes covering the looped presenter clip, any substituted footage, any watermark remnants from the source, and which voice the dub uses.

- Always deliver a ready to post package in the same message as the finished video, for YouTube Shorts and TikTok (user's rule, 2026-12-06, added to this skill at the user's request). It contains exactly three things: one main title that is short, hook driven, and carries the topic keyword; a short description of 1 to 3 sentences in the video's language that ends with an engagement call to action or a question that invites comments; and 5 to 10 hashtags mixing the topic, the tool or subject, and discovery tags such as #Shorts and #FYP. Never deliver a finished video from this workflow without this posting package, and include it again when delivering a patched version the user accepts as final.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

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

Khusus skill ini: video sumber adalah karya orang lain — hasil edit hanya untuk penggunaan yang memang diizinkan pemiliknya, presenter asli tidak boleh tersisa, dan hasil tidak boleh diposting seolah karya original penuh tanpa hak atas footage sumbernya.
