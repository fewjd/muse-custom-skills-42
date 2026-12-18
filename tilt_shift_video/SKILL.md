# Tilt-Shift Video (/tilt-shift)

> 本地说明（2026-12-16 用户批准安装，上游 bungrahman/muse-video-skills，MIT，纯文本 playbook，无脚本无依赖）：
> - 输出语言改中文，面向用户 son；上游印尼语/英文内容只作方法参考，角色名、吉祥物 Jangkar、素材路径（projects/…、assets/…）全部换成本地自己的，没有的素材先做定妆图给用户看。
> - **禁用 n8n webhook 发送**：上游 "Kirim / Jangan kirim" 交付后发送环节一律不执行，成品直接发聊天/下载链接；不要索要或填写 webhook URL。
> - free-only：不跑付费生成/付费 TTS（如 ElevenLabs）；配音用已获批的深沉中文男声或本地免费路子，生成走自带额度。
> - Remotion 本机未装（用户 2026-12-15 说先不装）：/motion、/stickman 里写 Remotion 的管线改用 HyperFrames / Python 逐帧 / Canvas+ffmpeg 等本地已有工具实现同等效果，真需要 Remotion 时先说明体积再等用户同意。
> - 五道 Gate 按用户习惯轻量化：故事/分镜先给、静帧或小样先确认、再渲整段；用户说"停/等等"立即停，不机械走满五关。
> - 画面遵守用户铁律：实物画大画清、装饰可认形状不撒点、人物一致先定妆、嘴小弧线、歌词/字幕对齐、交付 yuv420p 大文件给下载链接。


Skill video efek **tilt-shift miniature**: dunia ukuran normal —
kampung, kota, pasar, jalan, pelabuhan — dibuat terlihat seperti
maket mainan. Dibuat 2026-12-14 dari tes "kampung jadi maket" 5 detik
yang di-approve kreator, lalu dijadikan skill atas perintahnya.

Tilt-shift aslinya dua gerakan lensa khusus: **shift** menggeser lensa
sejajar sensor untuk mengoreksi perspektif gedung (garis vertikal tetap
tegak), dan **tilt** memiringkan bidang fokus. Mode utama skill ini
adalah tilt untuk efek miniature: bidang tajam dibuat sangat tipis,
diambil dari sudut tinggi, saturasi dinaikkan — otak membaca blur
tipis itu sebagai objek kecil yang difoto dari dekat, jadi kota
beneran pun terasa seperti diorama. Lensa aslinya mahal dan manual;
di pipeline kita efeknya dibuat di post-production dengan mask blur
bergradasi, hasilnya sama.

## Pemicu

- `/tilt-shift` + subjek, mis. `/tilt-shift kampung dari atas`,
  `/tilt-shift pasar pagi 10 detik`, `/tilt-shift pelabuhan sore`.
- Juga bisa dipakai sebagai preset establishing shot di dalam produksi
  skill lain (pembuka kampung/kota dari atas di /roblox atau /onthel)
  bila kreator memintanya di tengah produksi itu.
- Tanpa detail: tawarkan checklist intake singkat (kode di bawah),
  tunggu jawaban kreator atau "gas" untuk rekomendasi default.

## Intake (kode)

1. Subjek: A=kampung/kota dari atas (default) · B=pasar/jalan ramai ·
   C=pelabuhan/stasiun/terminal · D=arsitektur mode shift (koreksi
   perspektif gedung) · E=sebut sendiri
2. Durasi: A=5 detik tes · B=10 detik (default) · C=15 detik
3. Gerakan kamera: A=push-in pelan ke pita tajam (default) ·
   B=pan pelan menyapu subjek · C=diam, subjeknya yang bergerak
4. Sumber gambar: A=generate video aerial bergerak fotorealistik (default) ·
   B=foto/video dari kreator · C=scene 3D produksi kita yang sudah ada
5. Audio: A=ambien natural pelan / pluck lembut (default) ·
   B=tanpa audio · C=musik CC0
6. Label teks: A=tanpa teks (default) · B=label kecil di post-production
   (mis. "TILT-SHIFT — kampung jadi maket", bukan teks hasil generate)

Default rekomendasi: 1A 2B 3A 4A 5A 6A.

## ATURAN EFEK TERKUNCI (inti skill ini)

1. **Sudut tinggi.** Kamera dari atas sekitar 30–60 derajat memandang
   subjek. Tilt-shift dari sudut mata manusia tidak menghasilkan efek
   maket — itu cuma blur biasa.
2. **Subjeknya wajib bergerak beneran.** Ini video, bukan gambar yang
   di-zoom: kendaraan lewat, orang berjalan, alat berat bekerja —
   seperti contoh tambang dari kreator: excavator menggali, truk tambang
   berjalan di jalan tanah, buldozer mendorong, pekerja kecil bergerak
   di pita tajam. Gambar diam + push-in pelan saja = gagal, itu baru
   tes efek, bukan video tilt-shift. Sumber default adalah video
   bergerak; gambar diam hanya untuk tes efek atau preset singkat yang
   memang diminta begitu.
3. **Satu pita tajam mengikuti subjek utama.** Pita fokus tipis
   (horizontal, atau diagonal mengikuti jalan/sungai/rel) diletakkan
   tepat di subjek yang mau ditonjolkan: jalan dengan kendaraan,
   deretan lapak pasar, dermaga. Subjek utama tidak boleh terpotong
   blur di tengahnya.
4. **Blur bergradasi halus, bukan garis keras.** Ketajaman memudar
   smoothstep dari pita tajam ke atas (latar jauh) dan ke bawah
   (foreground). Tepi mask yang keras atau halo di sekitar atap/pohon
   = gagal QC.
5. **Saturasi naik, kontras ringan.** Warna dibuat lebih jenuh dari
   aslinya seperti cat maket, tapi tidak neon. Resep terbukti dari
   tes pertama: saturasi ±1,38×, kontras ±1,08×, sharpen ringan pada
   pita tajam.
6. **Gambar dasar harus tajam di mana-mana dulu.** Efek dibuat di
   post-production dari gambar/video yang tajam menyeluruh; jangan
   minta generator membuat blur-nya langsung (pita tajamnya tidak
   terkendali). Tanpa teks terbaca di gambar dasar — papan nama dan
   label dibuat polos, teks adalah artefak paling gampang ketahuan.
7. **Gerakan pelan dan mantap.** Push-in atau pan sangat pelan menjaga
   ilusi maket; gerakan cepat/merayap ala drone merusaknya. Subjek
   yang bergerak (kendaraan, orang) boleh dipercepat sedikit supaya
   terasa seperti stop-motion mainan, bila dipilih di intake.
8. **Mode shift (arsitektur) berbeda aturan.** Untuk gedung: kamera
   tegak, perspektif dikoreksi sampai garis vertikal lurus, tanpa
   pita blur miniature kecuali kreator minta dua-duanya.

## Resep teknis terbukti (tes kampung 2026-12-14)

- Basis: gambar aerial vertikal 9:16 tajam menyeluruh (generate atau
  dari kreator), dikerjakan di resolusi 1,5× output (1080×1920 untuk
  output 720×1280) supaya push-in halus.
- Grading: saturasi 1,38×, kontras 1,08×, sharpness 1,25×.
- Versi blur: Gaussian blur radius ±26 pada 1080×1920, saturasi
  tambahan 1,12×.
- Mask pita tajam: tajam penuh di y 0,43–0,67 (area jalan/subjek),
  feather smoothstep 0,10→0,43 ke atas dan 0,67→0,95 ke bawah.
  Sesuaikan posisi pita dengan subjek, jangan asal tengah.
- Gerakan: push-in crop 100% → 88% selama durasi, titik fokus crop
  tetap di pita tajam; easing smoothstep, 30fps.
- Untuk video bergerak: mask yang sama diterapkan per frame; pita
  boleh mengikuti subjek utama pelan-pelan (tracking), tidak melompat.
- Selalu buat gambar perbandingan ASLI vs TILT-SHIFT (frame tengah,
  berdampingan) sebagai bukti efek dan bahan QC.
- Audio default: ambien natural pelan atau pluck pentatonik lembut
  hasil sintesis sendiri; tanpa suara orang.

## Bank subjek (jangan ulang subjek sama dalam satu batch)

Tambang dengan excavator menggali dan truk tambang berjalan, kampung dengan jalan dan warung dari atas, pasar pagi, perempatan
kota dengan kendaraan, pelabuhan dan perahu nelayan, stasiun dan
kereta lewat, terminal bus, sawah berpetak dengan jalan desa,
perumahan padat atap warna-warni, jembatan di atas sungai, lapangan
dan anak-anak bermain bola, kebun teh berundak, tambak garam,
dermaga feri, alun-alun kota, kawasan wisata pantai dari bukit.

## Lima gerbang (tidak dilewati, tidak auto-approve)

Status tiap gerbang hanya APPROVE / REVISE / REGENERATE.

1. **Gate 1 — Checklist & subjek**: kode intake + subjek dan pita
   tajamnya mau diletakkan di mana.
2. **Gate 2 — Asset & gambar dasar**: gambar/video dasar tajam
   menyeluruh diperiksa (sudut tinggi, subjek utama jelas, tanpa teks
   terbaca); yang belum ada di-generate dan diverifikasi still-nya.
3. **Gate 3 — Tabel shot & storyboard**: per shot (subjek, posisi pita
   tajam, gerakan kamera angle · lensa · cahaya) + storyboard image
   hasil efeknya, termasuk perbandingan asli vs tilt-shift.
4. **Gate 4 — Produksi/preview**: render efek, contact sheet frame
   diperiksa (gradasi blur, pita tajam, gerakan) sebelum final.
5. **Gate 5 — Final QC**: frame dari MP4 final, audio, dan paket kirim.

## Produksi

- Video dasar generate: vertikal 9:16, fotorealistik, sudut tinggi, subjeknya benar-benar bergerak (kendaraan/orang/alat bekerja melintasi pita tajam)
  ±45 derajat, subjek utama melintang di tengah frame, tajam dan
  detail di mana-mana, warna natural, tanpa teks/watermark. Periksa
  still-nya sebelum diproses; buang bagian gambar yang aneh (mis.
  strip lanskap nyasar di tepi) dengan crop.
- Efek dan gerakan dirender dengan kode (PIL/ffmpeg) memakai resep
  teknis di atas; jangan menyerahkan blur ke generator video.
- Simpan hasil ke folder output proyekmu (mis. `projects/tilt-shift/`)
  dengan nama `tilt-shift-<subjek>-<durasi>-detik.mp4` plus
  `perbandingan-tilt-shift-<subjek>.jpg`.

## QC wajib sebelum kirim

- ffprobe: 720×1280, durasi sesuai target (5/10/15 detik), ada audio
  kecuali dipilih tanpa audio.
- Contact sheet frame MP4 final diperiksa visual: efek maket langsung
  kerasa, subjek benar-benar berpindah antar-frame (diam + zoom saja = gagal), pita tajam tepat di subjek utama dan tidak memotongnya,
  blur bergradasi tanpa tepi keras/halo, saturasi jenuh tapi tidak
  neon, gerakan pelan mantap, tidak ada teks terbaca.
- Perbandingan asli vs tilt-shift wajib ada dan benar-benar
  menunjukkan bedanya; kalau bedanya tipis, efeknya diperkuat
  (blur/saturasi) atau subjeknya diganti, bukan dikirim apa adanya.
- Audio tidak bisu/clipping dan sepadan suasana; tidak ada suara
  orang kecuali diminta.

## Paket kirim + approval

- Kirim video sebagai lampiran + gambar perbandingan + judul/caption
  siap salin + hashtag secukupnya (mis. #tiltshift #miniatureeffect
  #kampung) — caption tidak mengklaim rekaman lensa asli; label
  AI-generated dipakai saat posting bila gambar dasarnya generate.
- Berhenti di approval kreator. Jangan posting, menjadwalkan, atau
  mengirim ke webhook/platform mana pun (mis. `<YOUR_N8N_WEBHOOK_URL>`)
  tanpa ACC eksplisit di chat; kalau kreator menyetujui pengiriman,
  laporkan status HTTP + post ID setelah terkirim.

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
