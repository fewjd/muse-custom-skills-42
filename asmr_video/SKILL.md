# ASMR Video (/asmr)

> 本地说明（2026-12-16 用户批准安装，上游 bungrahman/muse-video-skills，MIT，纯文本 playbook，无脚本无依赖）：
> - 输出语言改中文，面向用户 son；上游印尼语/英文内容只作方法参考，角色名、吉祥物 Jangkar、素材路径（projects/…、assets/…）全部换成本地自己的，没有的素材先做定妆图给用户看。
> - **禁用 n8n webhook 发送**：上游 "Kirim / Jangan kirim" 交付后发送环节一律不执行，成品直接发聊天/下载链接；不要索要或填写 webhook URL。
> - free-only：不跑付费生成/付费 TTS（如 ElevenLabs）；配音用已获批的深沉中文男声或本地免费路子，生成走自带额度。
> - Remotion 本机未装（用户 2026-12-15 说先不装）：/motion、/stickman 里写 Remotion 的管线改用 HyperFrames / Python 逐帧 / Canvas+ffmpeg 等本地已有工具实现同等效果，真需要 Remotion 时先说明体积再等用户同意。
> - 五道 Gate 按用户习惯轻量化：故事/分镜先给、静帧或小样先确认、再渲整段；用户说"停/等等"立即停，不机械走满五关。
> - 画面遵守用户铁律：实物画大画清、装饰可认形状不撒点、人物一致先定妆、嘴小弧线、歌词/字幕对齐、交付 yuv420p 大文件给下载链接。


Skill video ASMR fotorealistik gaya rekaman HP asli. ASMR (Autonomous
Sensory Meridian Response) adalah sensasi rileks/merinding halus dari
suara lembut yang detail dan dekat; intinya pemicu suara (trigger),
bukan gambarnya. **Hujan hanya salah satu kategori, bukan keseluruhan
skill** (diperluas 2026-12-14 atas koreksi kreator). Dibuat 2026-12-13
dari format ASMR hujan yang beredar di media sosial (batch video pendek
untuk halaman video pendek), lalu diperluas jadi ASMR umum.

## Pemicu

- `/asmr` + tema/jumlah, mis. `/asmr 6 video acak`, `/asmr sawah mendung`,
  `/asmr api unggun malam`, `/asmr potong sabun`, `/asmr ombak pantai pagi`.
- Tanpa detail: tawarkan checklist intake singkat (kode di bawah), tunggu
  jawaban kreator atau "gas" untuk rekomendasi default.

## Kategori trigger

1. **Alam** — tujuh keluarga suara alam: **hujan** (default; teras atap
   seng, gang basah, sawah mendung, jendela berembun, hutan hujan, kolam
   riak), **ombak/pantai** (debur, buih surut, dermaga kayu),
   **sungai/air terjun** (gemericik, kolam alami, parit sawah), **hutan
   pagi** (kicau burung, kabut, rumpun bambu), **api unggun/perapian**
   (gemeretak, bara, anglo), **sawah/angin** (gelombang padi, daun
   bertepuk), **malam desa** (jangkrik, kodok, lampu teras). Judul
   menentukan keluarga: kata ombak/pantai = ombak, sungai/air terjun =
   sungai, hutan/burung pagi = hutan pagi, api unggun/perapian = api,
   sawah/angin = sawah, jangkrik/malam desa = malam desa; tanpa petunjuk
   keluarga, default hujan.
2. **Benda / tapping**: ketukan kuku di kayu/kaca, potong sabun, halaman
   buku dibalik, sisir/brush di permukaan, es batu di gelas, kerikil di air.
3. **Masak / dapur**: potong sayur di talenan kayu, goreng berdesis pelan,
   tuang teh/kopi, aduk es, ulek bumbu.
4. **Suara lembut lain** sesuai permintaan kreator, selama aman dan masuk
   akal direkam HP.

Aturan tanpa orang berlaku untuk kategori alam. Kategori benda/masak boleh
menampilkan tangan saja (tanpa wajah) bila trigger-nya memang butuh tangan,
dan hanya bila kreator tidak melarang; tangan harus natural, tidak berubah
bentuk, kuku/jari konsisten.

## Intake (kode)

1. Jumlah: A=1 · B=3 · C=6 (maksimal 6 video per pesan; batch lebih besar
   dibagi per pesan berikutnya, jangan janji lebih)
2. Kategori/adegan: A=acak dari bank adegan · B=alam hujan · C=alam non-hujan
   (sungai/ombak/api/angin) · D=benda/tapping · E=masak · F=sebut sendiri
3. Intensitas suara: A=lembut sekali · B=natural (default) · C=deras/penuh
   (mis. hujan deras, ombak besar, desis goreng ramai)
4. Waktu: A=sore mendung (default hujan) / cahaya natural sesuai adegan ·
   B=pagi berkabut · C=malam lampu hangat
5. Kamera: A=diam handheld halus (default) · B=push-in sangat pelan ·
   C=tilt/pan pelan mengikuti subjek
6. Durasi hasil: A=10 detik apa adanya · B=diperlambat 0,8× jadi ±12 detik
   (ffmpeg setpts+atempo, audio ikut melambat natural)

Default rekomendasi: 1C 2A 3B 4A 5A 6A.

## Kamera mengikuti judul (kreator, 2026-12-13)

Gerak kamera ditentukan makna judul/tema yang kreator kasih, bukan default
diam. Judul menang atas kode kamera intake; kalau kode yang dipilih
bertentangan dengan judul, tanyakan dulu sebelum generate.

- **Judul aktivitas/gerak** (marathon, mendaki, berjalan, menyusuri,
  bersepeda, berlayar): kamera POV orang pertama bergerak maju mengikuti
  aktivitasnya, seperti mata pelakunya — cone/pohon/batu lewat di samping,
  goyangan handheld ritme langkah. Orang tetap tidak terlihat (aturan tanpa
  orang berlaku) kecuali kreator eksplisit minta ada orangnya.
  Contoh: "/asmr Marathon di atas jembatan" dan "/asmr Mendaki
  Gunung di tengah hujan" → POV maju mengikuti rute/tanjakan.
- **Judul landscape/pemandangan** (landscape, pemandangan, panorama):
  kamera pan pelan kiri-kanan menyapu pemandangan, handheld halus.
  Contoh: "/asmr Landscape Hujan di Hutan" → pan kiri-kanan.
- **Judul adegan diam** (teras, jendela, atap seng, gang, kolam, api unggun,
  potong sabun): kamera diam handheld halus di satu titik (kode 5A), atau
  push-in/tilt bila dipilih.

## Aturan realisme terkunci (inti skill ini)

Target: terlihat seperti rekaman HP asli, BUKAN sinematik AI. Kelemahan
referensi yang wajib dihindari: teks papan nama ngaco/berubah, objek pindah
posisi sendiri, fisika suara-gambar tidak sepadan, warna oversaturated,
kamera melayang terlalu mulus.

- **Tanpa teks sama sekali**: tidak ada papan nama, poster, tulisan di dinding,
  watermark, logo. Teks adalah sumber artefak AI paling gampang ketahuan.
- **Tanpa orang dan hewan** untuk kategori alam: tidak ada tangan/kaki
  nyempil di tepi frame. Kategori benda/masak: tangan saja boleh (lihat
  kategori trigger), tanpa wajah.
- **Cuaca/cahaya konsisten dengan trigger**: hujan deras = langit mendung
  kelabu natural, dilarang sunset cerah/neon kecuali kreator minta eksplisit.
  Malam = satu sumber lampu hangat realistis, bukan neon warna-warni.
  Adegan cerah (ombak pagi, sawah berangin) boleh terang natural.
- **Fisika sepadan suara-gambar**: yang terdengar harus yang terlihat,
  satu intensitas. Suara keras dari sumber yang terlihat kecil/lemah =
  gagal. Per keluarga alam: hujan deras di udara = cipratan + riak ramai
  di tanah dan tetesan atap (air atap deras tapi cipratan minim = gagal);
  ombak = debur terdengar saat ombak pecah terlihat, buih maju-surut
  seirama suara, pasir basah mengkilap di zona surut; sungai/air terjun =
  gemericik sepadan kecepatan arus, percik dan buih di batu, permukaan
  bergerak terus searah aliran; hutan pagi = kicau berjarak wajar (tidak
  semua dekat dan keras sekaligus), daun bergerak sepadan desau, kabut
  tipis bergerak pelan; api unggun = gemeretak sepadan lidah api dan
  bara, percik naik dan padam wajar, cahaya berkedip di tanah sekitar;
  sawah/angin = gelombang padi searah angin dan sepadan desau, tidak ada
  padi bergoyang melawan tetangganya; malam desa = jangkrik/kodok
  berlapis jarak (dekat-jauh), tidak serempak seperti paduan suara, gelap
  natural bukan hitam pekat kosong. Benda/masak: potong sabun = irisan
  jatuh satu-satu seirama bunyi; ketukan = kontak terlihat saat bunyi
  terdengar; goreng = desis sepadan buih minyak; tuang = aliran dan uap
  sepadan bunyi tuangan.
- **Warna natural**, kontras wajar, tidak ada vignette berat,
  tidak ada bokeh tetesan raksasa.
- **Kamera HP**: diam dengan goyangan handheld sangat halus atau gerak sangat
  pelan; dilarang glide melayang mulus ala drone.
- **Adegan Indonesia yang masuk akal**: teras + atap seng, halaman tanah,
  daun pisang, pagar kayu, jalan tanah, sawah, warung tanpa tulisan,
  jendela berembun, sungai berbatu, pantai pasir, dapur kampung. Detail
  boleh kaya tapi tidak ada yang mustahil.

## Bank adegan (untuk mode acak, jangan ulang adegan sama dalam satu batch)

Alam hujan:
1. Teras kampung, atap seng netes, halaman tanah + genangan, daun pisang
2. Gang kampung basah sore mendung, dinding polos tanpa poster/tulisan
3. Jalan tanah tepi sawah mendung, genangan beriak, padi hijau (bukan sunset)
4. Jendela kamar berembun, tetesan mengalir di kaca, luar blur hijau basah
5. Kebun/hutan tropis, hujan di daun lebar, tanah berlumpur, kabut tipis
6. Tepi sungai berbatu, hujan memercik di permukaan air, arus pelan
7. Atap seng malam, lampu teras hangat satu, hujan deras + petir jauh samar
8. Halaman masjid/surau kampung kosong (tanpa tulisan), lantai basah memantul
9. Kolam ikan pekarangan, riak hujan rapat, daun talas di tepi
10. Jalan desa aspal basah, lampu jalan satu, genangan memantulkan cahaya wajar

Alam non-hujan:
11. Sungai jernih berbatu, air mengalir di sela batu, daun hanyut pelan
12. Ombak pantai pagi, buih menyapu pasir, jejak air surut berkilau natural
13. Api unggun malam, bara oranye, percik naik, kayu berderak
14. Angin di sawah, padi bergelombang, daun kelapa berdesir
15. Hutan pagi berkabut, burung jauh samar, tetes embun jatuh dari daun
16. Air terjun kecil di tebing lumut, kabut air tipis

Benda / tapping:
17. Potong sabun batangan warna pastel, irisan tipis jatuh satu-satu
18. Ketukan kuku pelan di meja kayu, ritme tidak beraturan natural
19. Halaman buku tua dibalik pelan, kertas berdesir
20. Es batu dituang ke gelas, bunyi klinting jernih

Masak:
21. Potong timun/wortel di talenan kayu, pisau ritme pelan
22. Goreng tempe berdesis pelan di wajan hitam, minyak berbuih halus
23. Tuang teh panas ke gelas, uap naik, sendok berdenting pelan
24. Ulek cabai di cobek batu, gerakan memutar pelan

Alam tambahan per keluarga (variasi bank, jangan ulang dalam satu batch):
- Ombak: batu karang dihantam ombak memercik wajar; dermaga kayu tua
  kosong, air berdebur pelan di tiang; muara sungai bertemu laut, buih
  dan arus beradu pelan.
- Sungai: parit sawah mengalir jernih di antara pematang; mata air di
  kaki bukit menyembur pelan dari celah batu.
- Hutan pagi: kebun kopi/karet pagi berembun, burung bersahutan jauh;
  jalan setapak hutan berkabut rendah, tetesan embun jatuh sesekali;
  rumpun bambu berderit pelan kena angin.
- Api: perapian tungku kayu dapur kampung; api unggun tepi pantai malam
  dengan ombak samar; bara arang di anglo tanah liat.
- Sawah/angin: pematang dan pohon kelapa berdesir; ladang jagung/tebu
  bergoyang searah; kebun pisang sore, daun lebar bertepuk pelan.
- Malam desa: halaman rumah kampung, lampu teras hangat satu, jangkrik
  ramai; tepi kolam pekarangan, kodok dan jangkrik berlapis; jalan desa
  malam sepi, lampu jalan satu; teras rumah panggung, suara hutan jauh
  samar.

## Produksi

- Generate per video dengan media.generate_video: vertikal 9:16, ±10 detik.
- Prompt wajib memuat: adegan spesifik, "fotorealistik seperti rekaman HP
  asli, bukan sinematik berlebihan", aturan realisme di atas yang relevan,
  dan audio: "suara ASMR natural saja sesuai trigger adegan (sebutkan
  suaranya, mis. hujan di atap seng / ombak / derak api / irisan sabun),
  dekat dan detail, tanpa musik, tanpa suara orang" — kecuali kreator
  eksplisit minta bisikan/narasi.
- Batch: maksimal 6 video per pesan kreator. Kalau satu adegan gagal,
  laporkan apa adanya, jangan diam-diam mengganti tema.
- Simpan hasil ke folder output proyekmu (mis. `projects/asmr/`) dengan nama
  `asmr-<kategori>-<adegan>-<n>.mp4`.

## QC wajib sebelum kirim

- ffprobe: 720×1280 (atau 9:16), durasi ±10 detik (atau ±12 bila 0,8×),
  ada stream audio.
- Contact sheet frame (tiap ±2 detik) diperiksa visual: tidak ada teks,
  tidak ada orang/hewan (tangan saja hanya untuk benda/masak), objek tidak
  berubah bentuk/posisi secara mustahil, warna natural, dan gerakan gambar
  sepadan dengan trigger suaranya.
- Audio dicek levelnya (volumedetect): tidak bisu, tidak clipping parah,
  dan suaranya memang trigger yang diminta, bukan musik/suara orang.
- Video yang gagal QC: regenerate adegan itu sekali; kalau masih gagal,
  kirim yang lolos dan sebutkan yang gagal beserta alasannya.

## Paket kirim + approval

- Kirim video sebagai lampiran + caption siap salin + hashtag secukupnya
  sesuai kategori (mis. #asmr #asmrindonesia #suarahujan / #apiunggun /
  #ombak) — caption tidak mengklaim rekaman asli; label AI-generated
  dipakai saat posting.
- Berhenti di approval kreator. Jangan posting, menjadwalkan, atau mengirim
  ke webhook/platform mana pun tanpa ACC eksplisit di chat.
- Jadwal upload (mis. per jam untuk halaman video pendek) hanya dibuat bila kreator minta,
  dan posting tetap keputusan dia.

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

Khusus skill ini: caption tidak boleh mengklaim rekaman asli bila videonya hasil generate, dan adegan antar-kiriman wajib bervariasi nyata (lokasi, cuaca, sudut kamera, jenis suara), bukan satu adegan yang sama diulang dengan caption berbeda.
