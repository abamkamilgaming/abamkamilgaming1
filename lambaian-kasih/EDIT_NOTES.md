# Lambaian Kasih — Permata Hati Tahun 6 · SK Bunut Payong 2026

**Status:** PREVIEW only. The final render has not been made yet; waiting for approval.
**Format:** 1080×1920 (9:16 TikTok), 30 fps, **61.16 s** (matches the length of the "Teman Sejati" song)
**Style:** follows "Rujukan video": italic serif lyrics in the lower third, quotes in quotation marks, warm film grade, polaroid ending.

## Timeline

| Time | Section | Footage | Text / audio |
|---|---|---|---|
| 0.00–2.39 | **HOOK** | 131323 @12.6s (long table full of students, so no single student is featured) | "TAHUN 6 · 2026 / *Enam tahun.* / Satu **lambaian** terakhir." (visible from frame 0 = thumbnail) + light leak |
| 2.39–6.6 | Title | s01–s02 | "Lambaian Kasih · PERMATA HATI TAHUN 6 · 2026 · SK Bunut Payong" |
| 2.39–28.3 | Story (cut every 4 beats) | hall, food, students waving/smiling, eating together, guests, teachers serving food, cake, photo frames, gift handover | lyrics: *Ada senang, ada sedih bersama / Terukir di dinding hati selamanya / Teman sejati tak pernah bertanya / Menghulurkan tangan tanpa diminta* |
| 28.3–43.26 | **EVERYONE fast cut** | 51 students, one per beat (some half-beats). Each shows the moment the student **stands still with the teacher holding the gift** (hand-picked, list in `build/ev_pose.json`), zoomed on the handover spot | viewfinder frame + "SETIAP PERMATA HATI"; lyrics *Apa yang bisa lebih berharga / Persahabatan seperti emas / Bersinar selamanya* |
| 43.26–45.0 | Student shows the photo frame | 143615 @22.4s (moved here from the hook) | *Percaya, bersama semua bisa* |
| 45.0–52.95 | **Crowd chant** | 143516 group photo, **full frame, everyone fits** | "Ok, siap?" → "**Selamat tinggal SKBP!**" → "**Terima kasih, cikgu!**" (pauses between the shouts trimmed), **song ducked to 17%**, text above the group |
| 52.95–61.16 | End card | poster in a polaroid + blurred group background | "Langkahmu bermula di sini, kejayaanmu menanti di sana." / *Terima kasih, cikgu.* / song back to full → fade to black |

## What was done
- Transcribed all clips (Whisper medium, ms). The song was transcribed and its lyrics checked against the subtitles in the reference video.
- Awkward pauses / repetition: only the best moment of each clip is used (around 1.6 s per shot). Clips repeating the same food table (130747, 131442, 131506) and the static clips (131534, 131933, 132003, 132055, 132258) were dropped.
- "Everyone": motion detection found 50 moments of students passing the camera. 4 were dropped (student too far away or blocked), leaving 46.
- Colour grade: HyperFrames "Film Memory" (vintage-wash 0.55) + highlight recovery (strong daylight / white floor), +warm, vignette 0.14, fine grain. Lighting tuned per shot (Everyone & group photo: highlights −0.4).
- Motion: slow push-in/drift on each shot, beat punch on the fast cuts, warm flashes at section changes, organic light leak (hook→title, chant→end card), lyrics appear word by word following the singing.
- SFX: whoosh + sparkle (title), riser → soft impact (into Everyone), whoosh (leaving), chime + sparkle (end card).
- Mix: −14 LUFS, chant ≈ 6 dB above the ducked song.

## Please check
1. The lyric **"Percaya, bersama semua bisa"** (43.5 s) comes from the transcription only. It did not appear in the reference video. Correct it if it's wrong.
2. Approve → final render: `npx hyperframes render -q delivery -o renders/final.mp4`

## Rebuild
```
python3 build/cut_clips.py "<Drive>/Footage"            # 1080x1920 clips + Everyone montage
python3 build/mix.py <song.wav> "<Drive>/Footage"        # song + speech + ducking
python3 build/gen.py                                     # index.html
npm run check && npx hyperframes preview --background
```
Song: `song.wav` = audio from "Background song/Screen_Recording_…TikTok.mp4". Beats in `build/beats.json`, student detection in `build/ev_peaks.json`.
