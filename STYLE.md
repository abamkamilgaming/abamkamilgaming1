# Gaya Editing — AbamKamil Gaming

Panduan rasmi gaya video TikTok AbamKamil Gaming. Guna fail ni setiap kali edit video baru.
Contoh rujukan yang dah siap: `tips-series/` (siri "Tips Beginner Genshin", Part 3 ke atas).

## 1. Format

| Perkara | Nilai |
|---|---|
| Nisbah | 9:16 portrait (1080x1920) |
| Durasi | ~60 saat untuk tips; content pulling ikut cerita (~1:20–1:30) |
| Render final | 1080x1920, 60fps, H.264, bitrate 8 Mbps, audio AAC (terkini; siri tips dulu 10 Mbps) |
| Bahasa | Bahasa Melayu santai (bukan baku) |
| Siri panjang | Pecahkan video panjang kepada beberapa part, guna semua kandungan |

## 2. Susun atur skrin

Layout terkini yang diluluskan (`pull-pool/`, Dis 2026). Guna ni untuk edit baru:

- **Atas (0–820px):** facecam. **Muka mesti bersih — tiada text, sticker atau kad atas muka.**
- **Garis pemisah (y≈820):** garis cahaya oren → merah jambu (bertukar emas masa moment gold).
- **Bawah (820–1920px):** gameplay / B-roll. Panel tinggi 1100px.
  - **Badge** duduk rapat bawah garis pemisah (y≈842).
  - **Footage gameplay** (mode "fit", 1080x560) naik **rapat bawah badge** (y≈950), jangan biar
    tengah-tengah panel. Ruang bawah diisi blur footage yang sama.
  - **Kad scene** (target, stat, result) pun mula **rapat bawah badge** (atas, bukan tengah).
    Pill kad duduk dekat dengan isi kad, bukan di bahagian paling bawah (elak UI TikTok).
  - **Splash art watak** (cth. Danica, Tsaritsa) tunjuk **full frame, muka nampak, center**.
    Jangan guna mode "cover" yang zoom/crop watak. Sticker untuk moment tu letak bawah footage.
- **Caption:** paras dada, tepat atas garis pemisah (y≈740), satu baris, maks 3 perkataan.
- (Siri lama `tips-series/` guna garis pemisah y≈1000. Itu versi lama.)

## 3. Rupa "premium" (motion graphic)

Rujukan: video tutorial gaya gelap-bercahaya (latar gelap + cahaya oren/merah jambu).

- **Latar kad:** hitam (#07050a) dengan glow radial oren (#ff6e1e) di tengah, merah jambu (#ff2870)
  di bucu bawah kanan, ungu halus di bucu atas kiri. Satu "beam" cahaya oren menegak di tengah
  yang berdenyut perlahan, dan 3–4 garis cahaya nipis yang bergerak melintang.
- **Font:** Montserrat 800–900 untuk semua tulisan grafik (bersih, tebal, moden).
- **Badge tips:** pil gelap, border oren bercahaya, bulatan oren bernombor →
  `⑤ TIPS 5/20 · Kenali Resin`.
- **Badge part:** pil gelap `PART 3 · TIPS BEGINNER GENSHIN` (PART dalam pil gradient oren-merah).
- **Pil bawah (kesimpulan):** pil merah jambu (#ff2d6f) bercahaya, ayat pendek santai
  (cth. "Empat-empat kau kena kenal").
- **Hook (0–2.4s):** baris 1 putih bercahaya, baris 2 besar gradient emas → oren dengan glow,
  baris 3 pil merah jambu. Duduk dalam panel bawah, bukan atas muka.

### Jenis kad penerangan (scene)
Bila bercakap tentang sesuatu konsep, panel gameplay bertukar jadi kad. Isi muncul satu-satu
**tepat pada masa perkataan itu disebut** (ikut timestamp transcript).

| Jenis | Guna bila | Isi |
|---|---|---|
| `icons` | senarai benda (jenis item) | ikon dalam cincin bercahaya + label + sub-label |
| `stat` | satu nombor penting | nombor gergasi gradient emas-oren + unit + chip kecil |
| `list` | do/don't | kad baris dengan ✓ (oren), ✗ (merah), ⏳ (kuning) |
| `warn` | amaran "jangan buat" | ikon item + ✗ merah besar + pil amaran |

- Guna **ikon asli dalam game** (item Genshin) — potong dari latar, letak glow kebiruan.
  Ikon tersimpan dalam `tips-series/assets/img/` (resin/, items/: mora, heros-wit, primogem, intertwined).
- **Fakta mesti betul.** Semak nilai item (cth. Original=1, Fragile=60, Condensed=40, Transient=60).

## 4. Unsur lawak (kekal — ini identiti channel)

Gaya rujukan: Doro44 / Thejonathon (lawak) + SultanRiq (gaming explainer).

- **Sticker meme** besar senget (cth. "SAMPAH!", "AR 55!", "JANGAN TANYA!") pada moment lucu.
- **Meme effect pada muka:** zoom + shake, zoom perlahan, hitam-putih, flash putih.
- **Jump-cut punch-in:** muka zoom selang-seli 1.0 / 1.09 pada setiap cut.
- **SFX:** vine boom, ping, whoosh untuk badge, illuminati, sad violin, dll. dari folder "Sound Effects".
- **Lagu latar** perlahan (vol ~0.06) dari koleksi rujukan.

## 5. Interaksi penonton

- Soalan penonton naik sebagai **bubble chat** gaya TikTok (kad putih, avatar, nama merah, chip "TANYA").
- Soalan utama siri (cth. naufal ed: "Bang, saya baru main Genshin…") keluar sejurus lepas hook.
- Soalan live chat lain → nama "live chat".

## 6. Suntingan audio & visual

- Transcribe dulu (Whisper, word timestamps) sebelum letak apa-apa grafik.
- Buang awkward pause (jurang > 0.28s dipendekkan ke 0.12s) dan ayat berulang.
- Laju 1.1x, loudnorm -15 LUFS.
- Colour grade: kontras dalam, highlight ditekan, warna lebih hidup; gameplay sikit bloom.
- Kurangkan pantulan skrin pada spek mata **tanpa ubah muka, ekspresi, tekstur kulit atau badan**.
  Guna de-glare **lembut** (kurangkan biru sahaja). De-glare kuat jadi tompok kelabu atas kanta — jangan.
- **Jangan potong ayat separuh jalan.** Kalau ayat ada jeda (cth. "C3 ... R2"), ambil sampai habis.

## 7. Penutup (CTA) — 2.8 saat terakhir

Kad gelap dalam panel bawah: avatar, **"AbamKamil Gaming"**, "for more tips & trick Genshin Impact",
butang merah **+ FOLLOW** → bertukar **✓ FOLLOWING**, dengan tangan menunjuk.

## 8. Proses kerja

1. Transcribe → pecah ikut topik → tetapkan hook paling kuat setiap part.
2. Tunjuk **preview dulu** (storyboard / draf) — jangan render final tanpa kebenaran.
3. Render final hanya selepas diluluskan.

## 9. Content pulling / gacha

Rujukan: `pull-pool/` (pull akaun viewer Pool, Tsaritsa C3 → C5 double).

- **Durasi:** ikut cerita — content pulling boleh ~1:20–1:30 sebab perlu build-up sebelum payoff.
- **Hook (cold open ~5s):** terus tunjuk moment paling kuat (cth. result 2 gold + reaction),
  dengan text hook 3 baris. Lepas tu baru cerita dari awal.
- **Jalan cerita:** akaun siapa → target (kad TARGET) → progress / struggle (sticker lawak) →
  status semasa (kad stat) → LAST PULL → reveal → aftermath → kad HASIL → CTA.
- **Viewer punya akaun:** naikkan bubble chat viewer dengan **DP dia** (ambil dari leaderboard live
  kalau tiada gambar), dan badge "AKAUN <NAMA> · PULLING SESSION". Terima kasih kat viewer di hujung.
- **Tracker constellation** di penjuru kanan (cth. TSARITSA C3 → C4 → C5), flip setiap kali dapat gold.
- **Lagu:** lagu latar tension sepanjang pulling, **volume kuat sikit** (~0.16). Bila meteor jadi
  **gold**, tukar terus ke chorus lagu hype — **Persona 5 "Last Surprise"** (chorus slam ~46.95s
  dalam fail, lepas "you'll never see it coming"), volume ~0.24.
- **Moment gold:** flash emas, frame panel emas berdenyut, sinar cahaya, percikan emas, screen shake,
  seam jadi emas, SFX impact + sparkle, sticker "GOLD!!!".
- Animasi wish / reveal **jangan dipercepat atau dipotong** (speed 1.0) — bahagian lain 1.1x.
- Tutup skrin login / maklumat akaun yang tak patut keluar (guna kad scene atau CTA).
