# Onthel-Life-Style 3D Video (/onthel)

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
- **Gate 2 — Asset & Character Gate:** the per-video ASSET-CHECKLIST.md is complete; rider/bike builders (spoked wheels, pedal-leg sync), town kits and props are built and verified on read-back stills; rider identities locked.
- **Gate 3 — Scene Table & Storyboard Gate:** the scene table for videos >30 s, with per-beat camera (angle · lens · light, Isaac Check) and a HIDUP line per beat — presented WITH storyboard images: one verified still per scene, assembled as a storyboard sheet next to the table. No render before approval.
- **Gate 4 — Production Gate:** VO measured, per-scene stills checked, music/SFX chosen (CC0 only) — full production spec presented before the full render.
- **Gate 5 — Final QC Gate:** QC proven on frames from the FINAL MP4, posting package delivered, then the n8n Kirim/Jangan kirim ask.

## Command and scope

- Start this workflow when the user sends `/onthel` followed by a video title/topic, or says "bikin video onthel" plus a title.
- This is an ADAPTATION of the `/roblox` Three.js pipeline (same render pattern, camera library, caption/music/QC rules), but with a completely different art direction: **Onthel Life: Street Bike-inspired**, NOT Roblox.
- Flow mirrors `/roblox` (coded intake checklist, scene table for videos >30s, build, QC, deliver) and now runs its own five-gate system (see GATE SYSTEM below, added 2026-12-09 at the creator's order) — not a copy of /motion's SOP gates.
- Legal/originality: inspired by the game's world and mood only. Never rip the game's assets, models, logo, music or UI. Every model (bike, character, village, rice fields, beach) is original code built in Three.js.

## Art direction — Onthel, not Roblox (locked by the creator 2026-12-07)

- **World:** an Indonesian mini town — village lanes (gang kampung), main road, rice fields (sawah berpetak), beach at the end of the route, warung, village houses with tile roofs, coconut palms, fences, utility poles. Local atmosphere over photorealism.
- **Ground/props:** real surfaces — asphalt with markings, dirt village paths, sand, water in rice fields and sea. NO studded baseplate, NO plastic building blocks anywhere.
- **Characters:** human-proportioned 3D low-poly / semi-cartoon riders (normal head/body ratio, rounded limbs, hair, clothes, accessories) — NOT blocky R6 avatars, NOT chibi. Cast defaults: Habibi (lead) and Adit (partner), rebuilt in this human style on first production and saved as builders; record locked looks in a roster note for this series.
- **The bike (hero object):** a detailed classic Dutch-style onthel rebuilt as a street bike — frame, curved handlebar, rims with spokes, tyres, saddle, gear/chain, pedals. Wheels rotate, pedals and legs pedal in sync with speed. Bike parts are swappable in garage/modif scenes (frame, stang, velg, ban, jok, gear, paint, decal) exactly like the game's main draw.
- **Lighting/mood:** warm bright daylight for village/field rides, golden late-afternoon for beach, dynamic weather possible (clouds, rain) when the story calls for it. Relaxed "gowes santai keliling kampung" feeling by default.
- **Camera:** game-like third-person follow behind/side of the rider is the signature shot, plus FPV handlebar view, close-ups on pedalling feet/wheels, and cinematic garage angles. Reuse `projects/camera-library/camera-moves.js` (follow, groundSkim, dollyIn, closeUp, crane, risingSpiral, fpv).

## SET KAYA PENUH — locked rich-environment standard (creator, 2026-12-15)

Proven by a 5-second rich-set test (village warung → rice-field arc shot, the showcase example in this repo), approved by the creator as the set standard. Any earlier sparse test (flat asphalt, cone rice, crude palm, box houses, plain sky) is SUPERSEDED as a visual reference — never match it again.

- **Rule:** rider + bike may stay low-poly stylized (that is the format identity); the ENVIRONMENT must never be plain low-poly. Every set is rich, textured, and layered in depth (foreground / mid / background in every establishing and follow shot).
- **Mandatory set density per route segment:** textured road (cracks, patches, worn markings, dirt/grass edges); varied village houses (plaster/wood/brick textures, textured tile roofs, detailed doors/windows, porches, planters, moving laundry); a lived-in anchor prop with readable signage where the story passes one (warung with display jars, benches, customers, cooking smoke); utility poles with sagging cables; detailed coconut palms (curved textured trunks, many curved fronds, fruit) and banana/shade trees; rice fields as bunded plots with real rice clumps (alpha foliage, NEVER cones), reflective water, field hut, scarecrow; gradient sky with layered clouds, low sun glow, distant hills/mountains, atmospheric fog.
- **Materials/lighting:** procedural canvas textures + bump/roughness variation on every surface (asphalt, tile, wood, plaster, brick, woven basket, foliage); soft shadows; ACES tone mapping; SEND CHECK bounce fills (warm from ground/asphalt, green from sawah). Flat color surfaces, cone vegetation, box houses, and plain-color sky are QC FAILS at still stage.
- **Living world (/hidup) is part of the set, not decoration:** chickens pecking/scattering, cat, idle villagers/warung keeper/customers, waving child, birds, falling leaves, laundry flutter, warung smoke, sawah water shimmer — at least 2 ambient motions per route segment, checked on stills/video QC.
- **Render cost warning (measured):** rich sets rendered ±3.7 s/frame in the test (156 frames ≈ 570 s); a 60 s video at this density ≈ 1.8 h render alone. Before any long production, optimize (smaller shadow map, aggressive instancing for foliage/houses/poles, reuse proven builders) and give a conservative render estimate at Gate 4.

## Signature game elements to use as story props

Energy/stamina system (rider tires, cruises to recover), getting off the bike and walking, running/jumping/wheelie, emotes, in-game phone (missions, teleport to drag start, music, redeem codes), Photo Mode moments, and **drag races 100–400 m** at several locations. Use only what the chosen story needs.

## Intake checklist (coded, like /roblox and /motion)

Present pre-marked recommendations; user replies with changed codes only, or "gas".

```
JUDUL: <judul dari command>
1) RUTE/LOKASI — 1A Gang kampung  1B Sawah  1C Pantai  1D Jalan raya  1E Garasi/modif  1F Campuran/rute panjang
2) TEMA — 2A Gowes santai / slice of life  2B Balap drag  2C Modif sepeda  2D Petualangan keliling kota mini
   2E Komedi  2F Edukasi/fakta unik onthel  2G Misi harian / simulasi  2H Rekomendasi Muse
3) FORMAT NASKAH — 3A Narasi orang ketiga  3B Dialog bubble  3C Campuran  3D POV orang pertama + dialog BERSUARA (default, pola /roblox 3D)
4) DURASI — 4A 10-15 detik (tes)  4B ~30 detik  4C ~60 detik  4D Ikuti suara / custom
5) PAKET KAMERA — 5A Follow gowes (default)  5B Sinematik garasi  5C Balap (groundSkim + FPV)  5D Custom
6) ENGAGEMENT — 6A Komentar pertanyaan spesifik  6B Kata kunci + pilih nomor  6C Pilih jalan cerita A/B
   6D Tebak lanjutan / Part 2  6E Save & share  6F Follow
7) SUARA — 7A TTS bawaan (profil per tokoh, sama seperti /roblox)  7B Rekaman suara the creator  7C Tanpa suara orang
8) PEMERAN — 8A Habibi solo  8B Habibi + Adit  8C Ansambel  8D Custom
MUSIK LATAR: wajib ada, sesuai tema (santai ceria / tegang balap), CC0 atau sintesis saja
PILIHAN MUSE untuk judul ini: <kode-kode>
```

## ASSET GATE — no "sudah render, ternyata tidak ada X" (the creator, 2026-12-08: "Catet di semua SKILL")

Hard rule, applies before EVERY production in this skill. The render is the LAST step, never the place where a missing asset is discovered ("udah render eh ternyata gag ada X" is a process failure, not bad luck).

1. Before the scene table is locked, write a SPECIFIC named asset checklist for THIS video in its project folder (`ASSET-CHECKLIST.md`): every rider/character in this human style, the bike + every modif part the story names, every route segment (gang, sawah, pantai, jalan raya, garasi) piece by piece, every named prop (phone, sign, finish line), voice profiles, music and SFX — named item by item, never as a category.
2. Mark each item ADA (built + verified in a previous video or a still) or BELUM. Every BELUM item is built AND verified on a read-back still BEFORE the scene table is locked and BEFORE any frame render starts. No exceptions for "small" items.
3. Build priority for BELUM items follows evidence/data where it exists, not intuition or completeness.
4. A new asset idea that appears mid-production goes into the checklist file FIRST, with its status — never into memory or chat only. When an item is finished, update its status to ADA and record its builder file.
5. If a missing asset is still discovered during or after rendering, stop, log it in the checklist as a gate failure, build and verify it, and repair only the affected shots — then note it honestly in delivery.

## SEND CHECK — bahan · cahaya · kamera (added 2026-12-08 at the creator's order "update ya", from @sendcr3ative's "Kota 3D pertama gue jelek" video, analysed and verified)

Applies in full to this 3D pipeline, checked on pre-render stills and at QC:
1. **BAHAN — no flat colors.** Procedural variation as a world standard: asphalt with texture and patches, dirt paths with tone scatter, rice-field water with tonal variation, tile roofs and walls with grain/stains, bike paint with subtle roughness variation (the hero bike especially — flat glossy plastic FAILS).
2. **CAHAYA — light must bounce.** One sun key + sky hemisphere + a coloured bounce fill tinted by the dominant nearby surface (greenish over sawah, warm over tanah/asphalt, bright sand bounce at the beach). Fake the bounce with the fill — never path-trace this pipeline.
3. **KAMERA — eye level is the default ground.** Follow/establishing shots default to rider eye height looking down the road/route into the space; the game-style follow cam sits at that height unless the beat names a deviation (cross-checks the Isaac Check discipline inherited from /roblox).

## Inherited rules from /roblox (apply unchanged)

- Hook in first 1–3 s, paid off at the end; no "halo guys" intro.
- Object focus rule: a named/important object (bike part, sign, phone, finish line) gets a dedicated zoom beat ending in close-up, legible, held ~1.5–2 s, marked `ZOOM OBJEK:` in the scene table.
- FRONTAL EXPLANATION ZOOM RULE (the creator, 2026-12-13: "angle kameranya loh"): when the ZOOM OBJEK target is readable explanation material — a sign/board, route map, price/spec label, phone screen, diagram panel — the zoom must END FRONT-ON: camera square/perpendicular to that surface, eye-level with its centre, text flat and upright, held ~1.5–2 s. The camera travels/rotates from the follow/garage staging angle to frontal during the zoom; rider/bike sit at the frame edge for that beat, then the next beat returns to the ride angle. A 3/4 perspective view of explanation text FAILS the still check even when the words are technically legible.
- Golden ratio / phi composition for every shot; verify with phi-grid overlay on pre-render stills.
- Collision rule: riders, bikes and characters never clip through solid objects; paths curve around props with clearance; stills at passing moments prove it.
- Kinetic per-word sticker captions: bold, thick dark outline, backing shape behind the active word, words pop in with a small spring bounce, highlight moves word by word, max 2 lines, text exactly matches speech.
- Background music mandatory, mixed −18 to −25 dB under narration, CC0 or synthesised only; SFX beat map (whoosh transitions, pop pop-ins, tick build/modif steps, ding highlights, success chime at payoff).
- Scene table for videos >30 s before rendering; pre-render still check per beat; final-MP4 beat stills; honest safe-zone report; ffprobe verification.
- Delivery always with the universal posting package (title, 1–3 sentence description ending in the engagement CTA, 5–10 hashtags) and the hashtag set must always include **#build_with_muse**.
- Format master: 720x1280, 30 fps, H.264 + AAC unless the checklist says otherwise.

## HIDUP overlay — penonton merasa videonya hidup (the creator, 2026-12-08: "adaptasi ke semua skill")

Companion skill `hidup_video` (`/hidup`) applies in full to every /onthel production; this section is its binding summary here. Add a `HIDUP:` line per beat in the scene table: `tokoh idle/napas · dunia gerak · kamera body · foley/bed` — an empty HIDUP line fails the pre-render still check.
- **Tokoh bernapas:** breath cycle ≈3–4 s and blink every 2.5–5 s seeded for riders at stops and in close-ups; at stops a rider does one purposeful idle (glance around, wipe sweat, adjust cap, sip); reaction delay 0.25–0.4 s (e.g. a chicken darts out, THEN the rider brakes/flinches).
- **Dunia jalan sendiri:** the ride passes a living world — villagers on their own loops, chickens pecking/scattering, laundry, warung smoke, sawah water shimmer, other riders in the distance, muted vs the cast and never blocking the route. ≥2 ambient motions per route segment.
- **Kamera bernapas:** follow camera gets a slow breathing drift; FPV gets handlebar micro-vibration scaled by surface (smooth asphalt < dirt < sand); garage/static shots keep a hair of operator settle, never robotic perfection.
- **Suara hidup:** 3 layers — continuous route bed (wind, village/market murmur, crossfaded per segment), mid-distance life (far motorbike, rooster, distant voices), mandatory foley for contacts: chain/pedals, tyre sound per actual surface, brake squeak, bell, feet on the ground at stops.
- **Prop/bike punya ingatan:** dust accumulates on the ridden bike, a modif part fitted in the garage stays fitted for the rest of the video, stamina/energy state persists — a resetting bike or prop fails QC.
- **HIDUP Check in QC:** muted 1× watch — any 3 s stretch with no rider micro-motion AND no world motion fails (a pure ride shot passes on world life alone); plus surface-foley check and bike-state first-vs-last check. Report the result in delivery in one honest line.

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
