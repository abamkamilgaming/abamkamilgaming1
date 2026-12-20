# Video 1 — Reaksi Tsaritsa / Anastasya (~45s) · DRAF

Assignment: Content Angle 2 (5-Star Character Anastasya). Hashtag wajib: #GenshinImpact #TeyvatVSPhanes #TeamCryoArchon + link download unik dalam caption.
Raw: `Raw Footage/Record_2026-12-18-23-54-45_vertical.mp4` (LIVE 21 min; facecam y 0–668, game y 669–1263, overlay LIVE bawah dibuang).

Pelajaran dari analytics: penonton lari pada 0:01–0:02 bila frame 0 = kad tajuk / skrin hitam.
Frame 0 mesti video bergerak (muka bercakap + watak), teks hook kecil sahaja.

| Out | Babak | Sumber (s) |
|---|---|---|
| 0–5 | HOOK "6 tahun guys… dia berada di depan kita" | 169.3–173.0, 176.2–178.3 |
| 5–10 | ① Idle — absolute cinema, throne bercahaya | 86.5–90.2, 129–134.6 |
| 10–15 | ② Charge attack — aura panah, Iron Man | 381–390, 398.5–401.2 |
| 15–23 | ③ Support (tap E) → ④ DPS (hold E) | 516–519, 563.4–566, 587.8–590.4 |
| 23–26 | Bubble live chat "Pull now or after Archon?" | 606.8–609.5 |
| 26–34 | ⑤ Burst — wah wah wah, team kena seal | 612.3–616.5, 633–636, 694–700 |
| 34–38 | Team — sustain: Danica / Alyosha | 1226–1228, 1233.2–1238 |
| 38–41 | Verdict — S tier | 1253.1–1258 |
| 41–45 | CTA — pull ke skip? + link + FOLLOW (Part 2 guide) | (perlu rakam / teks) |

## Build (HyperFrames 0.9.46, diadaptasi dari tips-series)
```
python3 build/cut.py <raw.mp4> build/raw_tx.json <cta.mp4> build/cta_tx.json <selfie_segmenter.tflite> v1   # CTA_BG=<Face Cam Background.jpg>
python3 build/gen.py v1
npx --yes hyperframes@0.9.46 render --resolution portrait -f 60 -q delivery --video-bitrate 10M -o final/v1.mp4 v1
```
- `build/parts.py` — semua keputusan edit (segmen, tag, sticker, bubble, scene team, meme, SFX, B-roll, muzik)
- `build/cta_key.py` — buang latar rakaman CTA (selfie segmentation) + letak gambar bilik
- Aset (sfx, muzik, img, potongan) tiada dalam git; dari Google Drive.

Status: final dirender (final/v1.mp4, 46.9s, 60fps). Menunggu review developer sebelum post.

Video 2 (build + team): final dirender (final/v2.mp4, 44.9s, 60fps). Skrip VO: docs/Anastasya_Video2_VO_Script.pdf. Menunggu review developer sebelum post.
