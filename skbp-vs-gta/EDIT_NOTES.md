# SKBP VI vs GTA VI: Trailer Comparison (TikTok 9:16)

**Status:** PREVIEW sahaja, belum render. Storyboard: `preview-frames/storyboard.jpg`
**Format bila render:** 1080×1920, 60 fps, 93.08 s, H.264 CRF 17, AAC 192k

## Layout (atas–bawah)
| Kawasan | y (px) | Isi |
|---|---|---|
| SKBP VI | 0 – 1000 | Trailer SKBP lebar penuh, crop y 290–1290. Shot ending (dari 79.05 s) zoom-out sikit (y 300–1440) supaya logo + lencana **RATED K Kelantan** nampak penuh |
| Bar label | 1000 – 1070 | `▲ SKBP VI   VS   GTA VI ▼` di tengah, jauh dari ikon TikTok sebelah kanan |
| GTA VI | 1070 – 1678 | Trailer GTA 16:9 lebar penuh, tak crop langsung |
| Ruang bawah | 1678 – 1920 | Kosong (gelap), sebab caption TikTok tutup kawasan ni |

Label duduk dalam bar sendiri, jadi tak tutup langsung scene mana-mana trailer.

## Sync
- Logo PS5 potong ke packshot pada **3.533 s** (SKBP) dan **0.533 s** (GTA), jadi GTA mula pada **3.000 s**.
- 0 – 3.0 s: GTA pause (frame pertama, digelapkan + ikon ⏸ + teks "Mula serentak di logo PS5").
- Dua-dua tamat serentak pada 93.08 s ("Play Has No Limits" pun jatuh sama masa).

## Audio (2 versi preview)
- **A, `preview_A_gta_mute.mp4`:** audio SKBP sahaja, GTA mute.
- **B, `preview_B_dua2_bunyi.mp4`:** dua-dua bunyi serentak. Kekuatan dua-dua trailer disamakan dulu, kemudian campuran diratakan ke −14 LUFS. Kekuatan bunyi A dan B lebih kurang sama.
- Render final: `render out.mp4 skbp` (A) atau `render out.mp4 mix` (B).

## Sensor (masa trailer GTA → masa dalam video akhir = +3 s)
Tag: **CENSORED** (supaya penonton luar negara faham).

**Satu frame penuh di-blur kuat:**
| GTA | Video akhir | Sebab |
|---|---|---|
| 35.80 – 37.40 | 38.80 – 40.40 | Pasangan tak berbaju, adegan intim |
| 42.77 – 46.36 | 45.77 – 49.36 | Cium dalam bilik mandi + penari kelab |
| 50.70 – 52.35 | 53.70 – 55.35 | Bilik mandi (kaki dalam shower) |
| 59.24 – 60.15 | 62.24 – 63.15 | Dua perempuan bertopeng, baju ketat |
| 62.50 – 63.43 | 65.50 – 66.43 | Perempuan pakai bra / crop top |
| 66.40 – 67.93 | 69.40 – 70.93 | Pasangan berpeluk, nak bercium |
| 73.15 – 74.10 | 76.15 – 77.10 | Close-up perempuan dress pendek |

**Blur kawasan badan sahaja (muka/scene lain masih nampak):**
| GTA | Video akhir | Kawasan |
|---|---|---|
| 25.70 – 27.22 | 28.70 – 30.22 | Lucia dalam kereta: bahu, dada, lengan |
| 39.78 – 41.72 | 42.78 – 44.72 | Lucia pakai skirt pendek: badan |

Tak disensor: 56.4–57.9 lelaki tak berbaju angkat berat di gym.

## Rebuild
```
# letak trailer dari Google Drive dalam source/skbp.mp4 dan source/gta.mp4
python3 build/build.py preview          # frame PNG sahaja
python3 build/build.py preview-video    # 2 video preview 540p (A & B)
python3 build/build.py render out.mp4 skbp|mix   # render penuh (lepas approve)
```
