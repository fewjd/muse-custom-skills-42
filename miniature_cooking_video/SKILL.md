# Miniature Cooking Video (/mini-cooking)

> 本地说明（2026-12-16 用户批准安装，上游 bungrahman/muse-video-skills，MIT，纯文本 playbook，无脚本无依赖）：
> - 输出语言改中文，面向用户 son；上游印尼语/英文内容只作方法参考，角色名、吉祥物 Jangkar、素材路径（projects/…、assets/…）全部换成本地自己的，没有的素材先做定妆图给用户看。
> - **禁用 n8n webhook 发送**：上游 "Kirim / Jangan kirim" 交付后发送环节一律不执行，成品直接发聊天/下载链接；不要索要或填写 webhook URL。
> - free-only：不跑付费生成/付费 TTS（如 ElevenLabs）；配音用已获批的深沉中文男声或本地免费路子，生成走自带额度。
> - Remotion 本机未装（用户 2026-12-15 说先不装）：/motion、/stickman 里写 Remotion 的管线改用 HyperFrames / Python 逐帧 / Canvas+ffmpeg 等本地已有工具实现同等效果，真需要 Remotion 时先说明体积再等用户同意。
> - 五道 Gate 按用户习惯轻量化：故事/分镜先给、静帧或小样先确认、再渲整段；用户说"停/等等"立即停，不机械走满五关。
> - 画面遵守用户铁律：实物画大画清、装饰可认形状不撒点、人物一致先定妆、嘴小弧线、歌词/字幕对齐、交付 yuv420p 大文件给下载链接。


Skill video memasak fotorealistik dengan **semua alat masak mini**
seukuran mainan, tapi **bahan-bahannya ukuran asli** dan masakannya
dimasak beneran mengikuti langkah resep yang benar. Dibuat
dari tes nasi goreng 15 detik yang di-approve kreator. Inti formatnya
adalah kontras skala yang langsung kerasa dari frame pertama: kompor,
wajan, dan spatula mini berhadapan dengan bahan asli yang jauh lebih
besar dari alatnya, dipegang jari manusia ukuran normal.

## Pemicu

- `/mini-cooking` + menu, mis. `/mini-cooking nasi goreng`,
  `/mini-cooking sate 15 detik`, `/mini-cooking mie goreng 30 detik`.
- Tanpa detail: tawarkan checklist intake singkat (kode di bawah),
  tunggu jawaban kreator atau "gas" untuk rekomendasi default.

## Intake (kode)

1. Menu: A=nasi goreng (default) · B=mie goreng · C=sate · D=acak dari
   bank menu · E=sebut sendiri
2. Durasi: A=5 detik tes satu langkah · B=15 detik versi cepat
   (default, 3 segmen) · C=30 detik versi lengkap (5–6 segmen)
3. Audio: A=ASMR desis masak natural, tanpa musik (default) ·
   B=ASMR + musik CC0 pelan di bawah desis · C=narasi langkah singkat
4. Teks langkah: A=tanpa teks (default) · B=label langkah kecil
   ditambahkan di post-production (bukan teks hasil generate)
5. Sajian akhir: A=wadah saji mini + pendamping ukuran asli di
   sebelahnya, mis. kerupuk utuh (default) · B=wadah saji mini saja ·
   C=punchline suapan sendok ukuran normal

Default rekomendasi: 1A 2B 3A 4A 5A.

## ATURAN SKALA TERKUNCI (inti skill ini, koreksi kreator)

Ini yang membedakan format ini dari masak biasa yang di-zoom. Melanggar
salah satu = gagal QC, regenerate segmennya.

1. **Semua alat masak mini.** Kompor, wajan/panci/panggangan, spatula,
   sendok, talenan, pisau — semuanya seukuran mainan, kira-kira selebar
   ibu jari manusia. Jari/tangan yang memegangnya ukuran normal, itu
   pembanding skalanya.
2. **Bahan ukuran asli, ditampilkan di sebelah alatnya.** Bahan utuh
   (cabai merah utuh, bawang merah utuh, sepiring nasi normal, botol
   kecap normal, mangkuk normal) berjajar di sebelah kompor mini
   sebagai pembanding skala, terlihat sejak pembuka (mise en place).
3. **Bahan tidak pernah ikut diskala mini.** Kalau semua bahan ikut
   mengecil proporsional, hasilnya cuma kelihatan seperti masak biasa
   yang di-zoom — "gag kerasa" (koreksi kreator). Butir nasi tetap
   sebesar butir nasi asli, potongan daging tetap potongan asli.
4. **Kalau bahan kebesaran, potongan kecilnya ada di sebelahnya.**
   Yang masuk ke wajan mini hanya potongan kecil dari bahan asli itu
   (irisan kecil bawang/cabai dari bawang dan cabai utuh yang terlihat
   di sebelah kompor), dan potongan kecil itu ditampilkan di sebelah
   bahan utuhnya supaya penonton paham asalnya.
5. **Telur tidak dituang utuh.** Telur dipecah dan dikocok di mangkuk
   ukuran normal dulu (mangkuknya lebih besar dari kompor mini), baru
   disendok sedikit-sedikit masuk wajan mini.
6. **Cairan lewat sendok kecil dulu.** Minyak, kecap, santan, air:
   dituang dari wadah/botol normal ke sendok kecil, baru diteteskan
   atau dituang ke alat mini. Botol normal tidak pernah dituang
   langsung ke wajan mini. Garam/gula sejumput pakai ujung sendok kecil.
7. **Dihidangkan paling terakhir.** Wadah saji baru muncul setelah
   masakan benar-benar matang. Selama proses masak semuanya tetap di
   alat mini, dan hasil jadi tidak dipamerkan di awal — sajian akhir
   adalah kejutan penutup yang ditunggu penonton.

## Langkah masak harus benar (urutan resep asli)

Urutan langkah mengikuti cara masak sebenarnya, tidak boleh asal —
penonton yang biasa masak langsung ngeh kalau salah. Pola umumnya:
mise en place bahan asli → panaskan alat mini + minyak disendok →
tumis bumbu aromatik (bawang/cabai) sampai harum → protein/telur →
bahan utama (nasi/mie/daging) → bumbu cair dan garam belakangan →
aduk/bolak-balik sampai matang → baru dihidangkan di wadahnya,
taburan/pendamping asli di sebelahnya. Contoh nasi goreng yang sudah
terbukti: bahan berjajar → minyak → tumis irisan bawang+cabai → telur
disendok dari mangkuk lalu diorak-arik → nasi disendok dari piring
normal → kecap diteteskan pakai sendok kecil + garam sejumput → aduk
sampai matang → hidangkan, taburi bawang goreng, kerupuk utuh di
sebelahnya.

## Set terkunci (konsistensi antar-segmen)

Video dibuat per segmen langkah, jadi set-nya dikunci dan deskripsi
set yang sama persis diulang di prompt setiap segmen (set bible):
meja dapur kayu, kompor mini merah bentuk persegi dengan api biru
kecil, wajan mini yang sama, cahaya pagi hangat dari jendela, tangan
yang sama. Kompor/wajan berubah bentuk antar-segmen = gagal QC,
regenerate segmen itu (kejadian nyata di tes pertama: kompor bagian
tengah berubah bentuk). Potongan cabai harus tetap cabai, bukan
berubah jadi irisan tomat.

- **Tanpa teks terbaca**: label botol, tulisan di kompor, dan papan
  nama dibuat polos/blur — teks hasil generate adalah artefak paling
  gampang ketahuan.
- **Tangan saja, tanpa wajah.** Jari natural, tidak berubah bentuk,
  kuku konsisten.
- **Fisika sepadan**: desis terdengar saat bahan menyentuh minyak
  panas, uap naik saat masakan panas, api biru kecil sepadan ukuran
  kompor mini, cipratan minyak wajar tidak berlebihan.

## Bank menu (jangan ulang menu sama dalam satu batch)

Nasi goreng, mie goreng, sate (daging potongan asli di tusuk kecil,
panggangan mini, olesan kecap pakai kuas kecil), telur dadar, bakwan
jagung, pisang goreng, martabak mini, nasi uduk, capcay, ayam goreng
tepung, bubur ayam, sambal terasi (ulek di cobek mini, cabai utuh di
sebelahnya), rendang versi cepat, kwetiau goreng, nasi kuning.
Menu berkuah (soto, rawon) boleh, kuahnya disendok dari panci normal
ke panci mini.

## Lima gerbang (tidak dilewati, tidak auto-approve)

Status tiap gerbang hanya APPROVE / REVISE / REGENERATE.

1. **Gate 1 — Checklist & resep**: kode intake + daftar langkah masak
   berurutan sesuai resep asli + pembagian segmen per durasi.
2. **Gate 2 — Asset & set lock**: daftar alat mini, bahan asli yang
   ditampilkan di sebelahnya, potongan kecil tiap bahan, dan set bible
   (kompor, wajan, meja, cahaya, tangan) yang dikunci.
3. **Gate 3 — Tabel langkah & storyboard**: tabel per segmen (langkah,
   bahan yang masuk, bahan asli yang terlihat, kamera angle · lensa ·
   cahaya) + storyboard images satu still referensi per segmen.
4. **Gate 4 — Produksi/preview**: generate segmen, contact sheet tiap
   segmen diperiksa (skala, urutan, konsistensi set) sebelum disambung.
5. **Gate 5 — Final QC**: frame dari MP4 final, audio, dan paket kirim.

## Produksi

- Generate per segmen langkah dengan media.generate_video: vertikal
  9:16, ±10 detik per klip mentah. Maksimal 6 video generate per pesan
  kreator — hitung segmennya sebelum mulai.
- Durasi akhir: 5 detik = 1 segmen; 15 detik = 3 segmen × 5 detik;
  30 detik = 5–6 segmen × 5–6 detik. Klip mentah ±10 detik dipadatkan
  jadi ±5 detik per segmen (percepat 2× dengan setpts+atempo, atau
  trim bagian terbaiknya) lalu disambung ffmpeg concat.
- Prompt tiap segmen wajib memuat: set bible yang sama persis, aturan
  skala terkunci di atas, langkah segmen itu saja (jangan lompat
  langkah), "fotorealistik, makro close-up", dan audio "suara ASMR
  desis masak natural, tanpa musik, tanpa suara orang" kecuali kode
  intake memilih lain. Wadah saji hanya boleh disebut di prompt segmen
  terakhir.
- Simpan hasil ke folder output proyekmu (mis. `projects/miniature-cooking/`)
  dengan nama `<menu>-miniature-cooking-<durasi>-detik.mp4`, segmen
  mentah di subfolder per produksi.

## QC wajib sebelum kirim

- ffprobe: 720×1280, durasi sesuai target (5/15/30 detik), ada audio.
- Contact sheet frame MP4 final (tiap ±1 detik) diperiksa visual:
  alat mini vs bahan asli kontrasnya kerasa dari frame pertama, bahan
  tidak ikut mini, telur disendok dari mangkuk (bukan dituang utuh),
  urutan langkah benar, wadah saji hanya muncul di akhir, kompor dan
  wajan konsisten bentuknya antar-segmen, potongan cabai tetap cabai,
  tidak ada teks terbaca, tangan natural.
- Audio: desis sepadan gambar, tidak bisu, tidak clipping parah,
  tidak ada musik/suara orang kecuali dipilih di intake.
- Segmen yang gagal QC: regenerate segmen itu sekali; kalau masih
  gagal, laporkan apa adanya, jangan diam-diam mengganti menu/langkah.

## Paket kirim + approval

- Kirim video sebagai lampiran + judul + caption siap salin + hashtag
  secukupnya (mis. #miniaturecooking #masakmini #asmr #nasigoreng) —
  caption tidak mengklaim rekaman asli; label AI-generated dipakai
  saat posting.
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
