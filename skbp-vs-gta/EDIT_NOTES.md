# SKBP VI vs GTA VI: Trailer Comparison (TikTok 9:16)

**Status:** PREVIEW sahaja, belum render. Storyboard: `preview-frames/storyboard.jpg`
**Format bila render:** 1080×1920, 60 fps, 93.08 s, H.264 CRF 17, AAC 192k

## Layout (atas–bawah)
| Kawasan | y (px) | Isi |
|---|---|---|
| SKBP VI | 0 – 1100 | Trailer SKBP lebar penuh, crop y 250–1350 (tajuk & logo SKBP duduk 15–50% frame, semua masuk) |
| Bar label | 1100 – 1170 | `▲ SKBP VI   VS   GTA VI ▼` di tengah, jauh dari ikon TikTok sebelah kanan |
| GTA VI | 1170 – 1778 | Trailer GTA 16:9 lebar penuh, tak crop langsung |
| Ruang bawah | 1778 – 1920 | Kosong (gelap), sebab caption TikTok tutup kawasan ni |

Label duduk dalam bar sendiri, jadi tak tutup langsung scene mana-mana trailer.

## Sync
- Logo PS5 potong ke packshot pada **3.533 s** (SKBP) dan **0.533 s** (GTA), jadi GTA mula pada **3.000 s**.
- 0 – 3.0 s: GTA pause (frame pertama, digelapkan + ikon ⏸ + teks "Mula serentak di logo PS5").
- Dua-dua tamat serentak pada 93.08 s ("Play Has No Limits" pun jatuh sama masa).

## Audio
- **Audio SKBP sahaja, GTA mute.** Kalau dua-dua bunyi, muzik dan dialog bertindih jadi bingit. Lagipun dialog GTA ada unsur dewasa, tak sesuai untuk akaun sekolah.

## Sensor (masa trailer GTA → masa dalam video akhir = +3 s)
Satu shot penuh di-blur kuat (tak nampak bentuk langsung) + tag "DISENSOR".
| GTA | Video akhir | Sebab |
|---|---|---|
| 35.80 – 37.40 | 38.80 – 40.40 | Pasangan tak berbaju, adegan intim |
| 42.77 – 46.36 | 45.77 – 49.36 | Cium dalam bilik mandi + penari kelab |
| 50.70 – 52.35 | 53.70 – 55.35 | Bilik mandi (kaki dalam shower) |
| 62.50 – 63.43 | 65.50 – 66.43 | Perempuan pakai bra / crop top |
| 66.40 – 67.93 | 69.40 – 70.93 | Pasangan berpeluk, nak bercium |
| 73.15 – 74.10 | 76.15 – 77.10 | Close-up perempuan dress pendek |

Tak disensor (boleh tambah kalau nak): 56.4–57.9 lelaki tak berbaju angkat berat di gym; 59.3–60.1 dua perempuan bertopeng pegang senjata.

## Rebuild
```
# letak trailer dari Google Drive dalam source/skbp.mp4 dan source/gta.mp4
python3 build/build.py preview          # frame PNG sahaja
python3 build/build.py render out.mp4   # render penuh (lepas approve)
```
