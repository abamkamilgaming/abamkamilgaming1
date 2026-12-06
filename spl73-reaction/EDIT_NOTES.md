# SPL 7.3 Trailer Reaction — TikTok (9:16)

**Sumber:** `Main footage/1.mp4` (9:49). Footage `2.mp4` TIDAK digunakan.
**Format:** 1080×1920, 30 fps, **2:29.7**. **Status:** PREVIEW — belum render.

## Struktur
| Masa | Beat |
|---|---|
| 0:00 | HOOK (flash-forward): "NO! NO! NO!" masa Asmodeus muncul + tajuk "TRAILER GENSHIN PALING GILA DALAM SEJARAH" |
| 0:04 | "Baiklah, ini dia!" → trailer mula |
| 0:06–1:59 | Trailer + reaksi: Tsaritsa, Hollowing, Danica (WOW), Anastasya (YAAAHAHA), Heavenly Principles, Morax/kontrak, **NO NO NO / ASMODEUS!**, Matrix of Eternally Transcendent Algorithms, "strike down a god" |
| 1:59 | Kad "The World She Loves" + "No way!" |
| 2:09 | Aftermath: "Asmodee keluar weh", "Absolute cinema", "poster takde Asmode", "Main gila", "I cannot even comprehend…" |
| 2:27 | CTA: "Asmodeus ni kawan ke musuh? Komen!" + Follow |

## Apa yang dibuat
- Transcribe penuh (Whisper large-v3, BM + English), asingkan suara mic vs audio trailer (channel tengah).
- Dead air & pause dibuang (2:52 → 2:29), titik potong snap ke bunyi paling senyap (tiada perkataan terpotong), fade 8 ms setiap potongan.
- Line berulang dibuang: "Absolute cinema" ×3 → 1, "Best best", "Main gila" ×2 → 1, "Guys guys", "10 10 sepuluh", "Gila gila gila", "Matrix…" yang kau ulang, chatter dev talk & pre-trailer.
- Layout Thejonathon: facecam atas (760 px), trailer crop penuh bawah; kad poster guna fit + latar blur.
- Caption reaksi pop (emas/merah), subtitle trailer, callout TSARITSA ANASTASYA / ASMODEUS?!, flash + shake + impact SFX pada reveal, riser ke "The World She Loves", punch-in muka setiap jeritan.
- Grade: facecam skin-soft + angkat shadow/turunkan highlight; trailer contrast + vibrance + vignette; latar blur digelapkan. (`build/grades.json`)
- Audio −14 LUFS, true peak −1.5 dBTP (diukur, bukan didengar).

## Rebuild
```
python3 build/cut_media.py <1.mp4>   # potong face/trailer/audio ikut build/edl.py
python3 build/gen.py                  # jana index.html + compositions/ + grade
npx hyperframes check
npx hyperframes preview               # preview
npx hyperframes render -o out.mp4     # BILA DAH APPROVE
```
