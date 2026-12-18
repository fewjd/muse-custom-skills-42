# Living World Video (/hidup)

> 本地说明（2026-12-16 用户批准安装，上游 bungrahman/muse-video-skills，MIT，纯文本 playbook，无脚本无依赖）：
> - 输出语言改中文，面向用户 son；上游印尼语/英文内容只作方法参考，角色名、吉祥物 Jangkar、素材路径（projects/…、assets/…）全部换成本地自己的，没有的素材先做定妆图给用户看。
> - **禁用 n8n webhook 发送**：上游 "Kirim / Jangan kirim" 交付后发送环节一律不执行，成品直接发聊天/下载链接；不要索要或填写 webhook URL。
> - free-only：不跑付费生成/付费 TTS（如 ElevenLabs）；配音用已获批的深沉中文男声或本地免费路子，生成走自带额度。
> - Remotion 本机未装（用户 2026-12-15 说先不装）：/motion、/stickman 里写 Remotion 的管线改用 HyperFrames / Python 逐帧 / Canvas+ffmpeg 等本地已有工具实现同等效果，真需要 Remotion 时先说明体积再等用户同意。
> - 五道 Gate 按用户习惯轻量化：故事/分镜先给、静帧或小样先确认、再渲整段；用户说"停/等等"立即停，不机械走满五关。
> - 画面遵守用户铁律：实物画大画清、装饰可认形状不撒点、人物一致先定妆、嘴小弧线、歌词/字幕对齐、交付 yuv420p 大文件给下载链接。


Created 2026-12-08 at the creator's order: "supaya penonton merasa videonya hidup" — adapted into ALL of the creator's video skills (roblox, stickman, onthel, motion, gantipresenter), the way the Isaac Check and Asset Gate were.

## Command and scope

- Start when the user sends `/hidup`, asks to make a video "terasa hidup", or when any other video skill's production runs — this skill is a COMPANION OVERLAY on the host pipeline, never a replacement pipeline of its own.
- Host skills keep ALL their own rules, gates, intake and flow unchanged in authority: `/motion` keeps its 5 SOP gates (this skill never bypasses a gate), `/roblox` + `/stickman` keep their two-step intake, `/gantipresenter` keeps its leak-check discipline. /hidup only ADDS a life layer + a life check inside the host's existing scene table and QC.
- GATE POSITION (the creator's order, 2026-12-09: "semua skill harus ada Gate nya"): every host skill now runs its own five-gate system. /hidup itself stays an overlay with NO standalone gate — instead its items are mandatory content INSIDE the host's gates: the HIDUP line is specified at the host's scene-table/storyboard gate, life assets are cleared at the host's asset/production gates, and the HIDUP Check is a required item at the host's Final QC gate. An empty HIDUP line fails that host gate like any other missing item.
- Core principle: **life lives BETWEEN the big actions.** A character who only moves when the plot moves, a world that only changes when the camera cuts, and a camera that glides like a robot all read as a dead diorama — however good the story is. The viewer must feel the place was already alive before the scene started and keeps living after it ends.

## The 5 life systems (every production, adapted per host below)

### 1. Tokoh bernapas — characters are alive, not statues
- **Breathing:** a subtle, continuous breath cycle on every on-screen named character (≈3–4 s per cycle, chest/shoulders rise-fall a few px / slight scale on the torso group). Never synchronised between characters — offset each character's phase.
- **Blinking:** every 2.5–5 s, deterministic pseudo-random per character (seeded, so renders are reproducible). A character who never blinks reads as a corpse in close-up.
- **Idle pool:** while a character is not the actor of the beat, they do small purposeful idles from a per-character pool: weight shift, glance aside, scratch, adjust cap/peci, sip, yawn (ngantuk beats), look at the prop. One idle at a time, never a loop of fidgeting that steals focus from the speaker/actor.
- **Reaction delay:** nobody reacts in the same frame as the stimulus. A sound/event lands, THEN 0.25–0.4 s later the head turns / expression swaps / body flinches. Instant reactions read as scripted; a beat of delay reads as a mind.
- **Follow-through:** secondary parts lag the main motion — cap brim, sarung edge, jilbab edge, hair, held prop settle a few frames after the body stops. Cheap to code, huge life signal.

### 2. Dunia jalan sendiri — the world keeps moving
- Every location carries **at least 2 ambient motions** that run regardless of the plot: coffee/steam rising, leaves/beringin swaying, laundry on a line, smoke from a kitchen, water ripple, dust in a light beam, a fan turning, clouds drifting.
- **Background life:** cheap background figures/animals live their own tiny loops (villager walks past far away, chicken pecks, cat crosses, motorbike passes in the distance). They never cross the main action, never speak, and are muted/desaturated vs the cast.
- **Light lives:** a lamp/senter flickers very slightly, moonlight/clouds shift exposure a touch over a long beat, TV/phone glow pulses. Keep it subtle — if the viewer *notices* the flicker as an effect, it is too strong (horror climaxes are the exception).
- Horror rule: ambient life is the scare's fuel — it must be PRESENT and normal first, so that its **sudden total stop** (crickets cut, wind dies, steam stills) 0.5–1 s before a reveal lands as dread.

### 3. Kamera bernapas — the camera is held by someone
- **POV shots:** a tiny handheld micro-drift (breathing sway, ≈±2–4 px, slow, seeded noise — never jitter/shake-cam). The camera rises/falls a touch with the narrator's "breath" on long lines.
- **Non-POV shots:** moves keep the host's easing rules, but start/stop with a hair of settle/overshoot like a real operator, not a perfect robotic ease.
- **Fear states change the camera's body:** calm = drift minimal; tense = drift smaller but faster (held breath); panic/run = real shake allowed. State the camera's body state in the scene table for horror.
- **Still-lock is the contrast, not the default:** absolute zero camera + zero world motion is reserved for silence/reveal beats. If everything is always still, stillness means nothing.
- **Frontal explanation hold is a legitimate breathing exception (the creator, 2026-12-13: "angle kameranya loh"):** during a host skill's FRONTAL EXPLANATION ZOOM beat (diagram/board/label/screenshot held front-on, flat and upright, ~1.5–2 s), camera breathing drift STOPS for the hold — a drifting/skewing text surface fails readability, and the stillness reads as deliberate focus, not a dead camera. Life continues around it (character breath/blink at the frame edge, world ambient, foley/bed); drift resumes on the return to the story angle. This hold does NOT count against the HIDUP Check's 3-second dead-stretch rule.

### 4. Suara hidup berlapis — sound has distance and life
- **Three layers, always:** (a) world bed — crickets/wind/room tone/market murmur, continuous across cuts inside one location; (b) mid life — distant motorbike, far voices, a rooster, dishes from a neighbour's house; (c) detail foley — the actual contacts in frame: footsteps on the actual surface, sarung/cloth rustle, wood creak of the pos, cup set down, pedal/chain on a bike.
- **Distance matches picture** (extends the stickman audio-camera rule to all hosts): a far event is quiet + reverberant, a close event is dry + present. Foley for an on-screen contact the viewer can see is mandatory — a silent touch reads as fake.
- **The bed never hard-cuts between scenes in the same location** — crossfade it; a bed that restarts per scene is a top "this is assembled" tell.
- Horror: the bed DROPS OUT completely for the silence beat (measured, like the stickman v2 drone at −inf dB) — and the first sound back is the scare or a single detail (one knock, one breath).

### 5. Prop punya ingatan — prop-state continuity
- Props keep the state the story gave them: coffee level goes down when drunk, the third glass stays steaming, a door opened stays opened, a fallen kuali stays fallen until someone fixes it, a candle/lilin burns shorter.
- Keep a one-line **prop-state note per scene** in the host's continuity note/ledger. A prop that resets between scenes is a life-killer exactly like a character teleporting.
- Wear and use: a ridden bike gets dust, a sat-on bench creaks/moves a hair, wet ground stays wet. One or two per video is enough — pick the props the story touches.

## Scene-table integration (how this lands in each host)

Add ONE column / line to the host's existing scene table — `HIDUP:` — filled per beat with at least:
`tokoh idle/napas · dunia gerak · kamera body · foley/bed`
A beat whose HIDUP line is empty fails the host's pre-render still/preview check, the same way a missing camera spec fails the Isaac Check. Life items that need building (a steam loop, a blink set, a foley file) go into that video's `ASSET-CHECKLIST.md` as named BELUM items under the host's Asset Gate — built and verified before render, never discovered during it.

## Adaptation per host pipeline

- **/roblox (3D Three.js):** breathing = torso-group scale/offset loop; blink = face-texture swap on the expression system (eyes-closed variant of the CURRENT expression, identity features untouched); idles reuse the cast's action system; world motion in the kit (steam sprite loop, tree sway by vertex/group rotation, fog drift); POV micro-drift on the camera rig; foley + bed per location kit, reused across episodes.
- **/stickman (2D line art):** breathing = a 1–2 px torso-line rise/fall; blink = eye-line swap; follow-through on cap/scarf/hair lines; world motion drawn simply (steam curl rising, leaf sway, moon-cloud drift) on the background layer so parallax carries it; camera drift = a sub-pixel focal drift on Medium/Wide only (Macro stays steady for readability); paper world still obeys the ≤2.5 s progression rule — ambient motion does NOT count as progression.
- **/onthel (3D ride):** the ride itself is motion, so life = the world passing: villagers, chickens scattering, laundry, warung smoke, sawah water shimmer, other riders; rider idles at stops (breath, glance, wipe sweat); bike follow-through (bag/strap sway, chain sound, tyre on the actual surface — asphalt vs dirt vs sand foley); camera follow gets the breathing drift, FPV gets handlebar micro-vibration scaled by surface roughness.
- **/motion (Remotion):** presenter Maskot Jangkar keeps his bob but gains blink + breath scale + occasional glance (never redrawing him — transforms/overlays on the locked asset only, inside Gate rules); stage decor layers drift at parallax speeds already specified, plus one ambient motion per scene (plant sway, cloud drift, clock tick hand); SFX layer gains foley for on-screen contacts (card thock, paper slide) under the existing CC0-only rule. All of this is specified at Gate 3/4 like any other element — /hidup adds NO gate and removes NONE.
- **/gantipresenter:** life comes from the SOURCE footage and the mascot clip choice: prefer mascot loop ranges with natural head/hand movement over near-still ranges, check the loop seam (a visible life "jump" at the seam fails QC like a leak), keep the source's own room tone under the dub at very low level when it contains no original speech, so the room does not go dead-silent between dub segments.
- **Generative / Flow clips (e.g. Pak RW Gemoy):** prompt for the life in the generation itself ("breathing, blinking, steam rising, leaves moving, slight handheld feel") with the same home pose at clip start/end; Muse's join-smoothing job also matches the ambient motion phase where possible (don't cut from still steam to fast steam).

## HIDUP Check — QC (inside the host's QC, never separate approval)

1. **Mute test:** watch the final MP4 muted at 1×. If any 3-second stretch (outside an intentional still-lock beat) has NO character micro-motion AND NO world motion, it fails — fix that beat.
2. **Eyes test:** watch only the sound at 1× with eyes half-closed / screen blurred: the bed must feel continuous per location, contacts must be audible, and horror silence must be a real hole, not a fade.
3. **Blink/breath spot-check:** on the longest close-up, confirm blink + breath are visible but not cartoonish; confirm two characters are NOT breathing in sync.
4. **Reaction check:** at the biggest event (reveal, jumpscare, punchline), confirm the reaction lands 0.25–0.4 s AFTER the stimulus, not on the same frame.
5. **Prop-state check:** compare first and last still of each touched prop — its state must have evolved or stayed as the story left it, never reset.
Report the HIDUP Check result honestly in delivery, one line, alongside the host's other QC results.

## Limits and honesty

- Life is seasoning, not the meal: if ambient motion competes with the actor, captions, or the object-zoom rule, the actor wins — dim/pause the world, never the story.
- Keep it cheap: seeded loops and offsets, no per-frame unique animation for background life; if a life element would blow the render-time budget, say so at scene-table stage and pick a cheaper one.
- Never claim a life element is in the video when it was cut or never built — the delivery line states what was actually used (breath/blink set, world motions, foley layers).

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

Sebagai overlay, aturan ini tidak menggantikan QC skill host: cek Anti Slop & Kebijakan Platform dijalankan di gate host, dan lapisan HIDUP tidak boleh dipakai menutupi video yang sebenarnya templated/kosong — gerakan ambient bukan pengganti ide dan cerita sendiri.
