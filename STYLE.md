# Gaya Editing — AbamKamil Gaming

Panduan rasmi gaya video TikTok AbamKamil Gaming. Guna fail ni setiap kali edit video baru.
Contoh rujukan yang dah siap: `tips-series/` (siri "Tips Beginner Genshin", Part 3 ke atas).

## 1. Format

| Perkara | Nilai |
|---|---|
| Nisbah | 9:16 portrait (1080x1920) |
| Durasi | ~60 saat (maksimum 1:05) |
| Render final | 60fps, H.264, bitrate 10 Mbps, audio AAC |
| Bahasa | Bahasa Melayu santai (bukan baku) |
| Siri panjang | Pecahkan video panjang kepada beberapa part, guna semua kandungan |

## 2. Susun atur skrin

- **Atas (0–1000px):** facecam. **Muka mesti bersih — tiada text, sticker atau kad atas muka.**
  Muka biasanya berada pada y 100–650px; dada/mic 650–1000px.
- **Garis pemisah (y≈1000):** garis cahaya oren → merah jambu.
- **Bawah (1000–1920px):** gameplay / B-roll. Semua grafik duduk di sini, dalam zon y 1088–1600
  (elak bahagian paling bawah sebab UI TikTok).
- **Caption:** paras dada, tepat atas garis pemisah (y≈920), satu baris, maks 3 perkataan.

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
- **Micro-zoom pada muka (WAJIB, sepanjang video):** formula "MrBeast zoom". Muka zoom in perlahan
  ke 105% dalam 3 saat, kemudian zoom out balik ke 100% dalam 2 saat, dan ulang kitaran 5 saat ni
  sampai habis video (ease sine). Tujuannya: shot talking-head tak pernah statik, jadi mata
  penonton terus fokus. Diletak pada wrapper sendiri (`#facemicro`), jadi ia bertindih dengan
  punch-in jump-cut dan meme zoom tanpa bergaduh. Mula guna dari Part 10 siri tips.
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

## 7. Penutup (CTA) — 2.8 saat terakhir

Kad gelap dalam panel bawah: avatar, **"AbamKamil Gaming"**, "for more tips & trick Genshin Impact",
butang merah **+ FOLLOW** → bertukar **✓ FOLLOWING**, dengan tangan menunjuk.

## 8. Proses kerja

1. Transcribe → pecah ikut topik → tetapkan hook paling kuat setiap part.
2. Tunjuk **preview dulu** (storyboard / draf) — jangan render final tanpa kebenaran.
3. Render final hanya selepas diluluskan.
