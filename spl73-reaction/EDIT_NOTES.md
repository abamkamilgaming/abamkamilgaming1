# SPL 7.3 Trailer Reaction — TikTok (9:16)

**Sumber:** `Main footage/1.mp4` (9:49). Footage `2.mp4` TIDAK digunakan.
**Format:** 1080×1920 (TikTok 9:16), 30 fps, **5:17.2** (rujukan Thejonathon 5:12). **Status:** PREVIEW — belum render.

## Struktur — full reaction trailer sahaja
| Masa | Beat |
|---|---|
| 0:00 | HOOK 3.6 s (flash-forward): "NO! NO! NO!" masa Asmodeus muncul + tajuk "TRAILER GENSHIN PALING GILA DALAM SEJARAH BARU KELUAR!" |
| 0:03.6 | "Trailer!" → trailer 7.3 main PENUH, tanpa dipotong (sumber 2:53.5 → 8:02.8) |
| 5:00 | Kad "The World She Loves" + "Ah! Ah! NO WAY!" (fit + latar blur) |
| 5:12.9 | ENDING: "Jangan lupa FOLLOW ABAMKAMIL GAMING untuk reaksi Genshin seterusnya!" + butang + FOLLOW |

Dibuang (tiada kaitan dengan reaksi trailer): sembang sebelum trailer & dev talk Special Program (0:00–2:53),
gift alert, sembang selepas trailer (8:07 ke atas).

## Apa yang dibuat
- Transcribe penuh (Whisper large-v3, BM + English); suara mic diasingkan dari audio trailer (channel tengah) untuk cari setiap reaksi.
- Subtitle trailer: OCR subtitle asal (66 baris), dipapar semula dalam safe zone TikTok; subtitle asal di-crop keluar.
- Layout Thejonathon: facecam atas (760 px), trailer crop penuh bawah; kad poster guna fit + latar blur.
- Caption reaksi pop (emas/merah): TRAILER!, WOW!, WOOHOOO!, YAAAHAHAHA!, OH MY GOD!, NO! NO! NOOO!, ASMODEUS!, YUHUUU!, WOAH! NOOOO!, YA TUHAN!, YOOOO!, NO WAY!
- Callout TSARITSA ANASTASYA / ASMODEUS?!, flash + shake + impact SFX pada reveal (Danica, Anastasya, slash, Asmodeus, The World She Loves), riser ke kad tajuk, punch-in muka setiap jeritan.
- Grade: facecam skin-soft + angkat shadow/turunkan highlight; trailer contrast + vibrance + vignette; latar blur digelapkan (`build/grades.json`).
- Audio −14 LUFS, true peak −1.5 dBTP (diukur, bukan didengar).

## Rebuild
```
python3 build/cut_media.py <1.mp4>   # potong face/trailer/audio ikut build/edl.py
python3 build/gen.py                  # jana index.html + compositions/ + grade
npx hyperframes check
npx hyperframes preview               # preview
npx hyperframes render -o out.mp4     # BILA DAH APPROVE
```
