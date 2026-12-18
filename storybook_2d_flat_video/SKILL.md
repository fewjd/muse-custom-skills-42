# Storybook 2D Flat Video (/storybook)

> 本地说明（2026-12-16 用户批准安装，上游 bungrahman/muse-video-skills，MIT，纯文本 playbook，无脚本无依赖）：
> - 输出语言改中文，面向用户 son；上游印尼语/英文内容只作方法参考，角色名、吉祥物 Jangkar、素材路径（projects/…、assets/…）全部换成本地自己的，没有的素材先做定妆图给用户看。
> - **禁用 n8n webhook 发送**：上游 "Kirim / Jangan kirim" 交付后发送环节一律不执行，成品直接发聊天/下载链接；不要索要或填写 webhook URL。
> - free-only：不跑付费生成/付费 TTS（如 ElevenLabs）；配音用已获批的深沉中文男声或本地免费路子，生成走自带额度。
> - Remotion 本机未装（用户 2026-12-15 说先不装）：/motion、/stickman 里写 Remotion 的管线改用 HyperFrames / Python 逐帧 / Canvas+ffmpeg 等本地已有工具实现同等效果，真需要 Remotion 时先说明体积再等用户同意。
> - 五道 Gate 按用户习惯轻量化：故事/分镜先给、静帧或小样先确认、再渲整段；用户说"停/等等"立即停，不机械走满五关。
> - 画面遵守用户铁律：实物画大画清、装饰可认形状不撒点、人物一致先定妆、嘴小弧线、歌词/字幕对齐、交付 yuv420p 大文件给下载链接。


Flat 2D vector/storybook animation: pastel palette, simple rounded shapes, clean uncluttered environments, cute minimally-detailed characters with locked identity markers and consistent colours across scenes, clear visual symbols (sun, hills, house, path, props), cross-section views for explanations, time-lapse growth/ageing compression, parallel timelines when the story has them.

## Pipeline
- Five gates, never skipped or auto-approved: 1 Story, 2 Character, 3 Storyboard (storyboard images sheet), 4 Production/Preview, 5 Final QC. Statuses APPROVE/REVISE/REGENERATE only.
- Hook in the first 1-3 seconds (curiosity question or mystery), narration-led pacing, one beat every 5-8 seconds, emotional payoff, loop-friendly ending when natural.
- Duration: vertical 9:16 master, ~60s education/story sweet spot, 15-30s quick fact.
- Camera: slow zoom/pan with easing, parallax layers, never a stiff still; hard cut or dissolve between life stages; frontal perpendicular hold 1.5-2s on readable explanation material.
- Animation principles placed appropriately: easing, spring, squash & stretch (small accents only), follow-through, stagger, floating, sprite, motion trail.
- Subtitles burned in, readable, karaoke highlight; no speaker name labels.
- SFX mandatory CC0 only; background music skipped until the creator reopens it. Voice: TTS or the creator's recording per project decision, stated honestly at Gate 4; never voice cloning unless the creator reopens it.
- Assets: flat shapes are the style here, but every scene still needs layered depth (foreground/mid/background), soft shadows and consistent palette; semi-3D shading only as a deliberate accent, never accidental style drift.
- Asset checklist per video by Gate 3 (ADA/BELUM), BELUM built and still-verified before render.
- QC from final MP4 frames: character consistency, subtitle legibility, no overlap/tofu, audio no clipping/dead silence.
- Finished video ships with posting package (title, caption, hashtags) and an explicit send-destination choice (send to the creator's chosen destination, or do not send). Never send without the creator's approval; never mix up destination webhooks.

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
