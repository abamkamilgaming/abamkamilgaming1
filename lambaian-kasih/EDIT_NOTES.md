# Lambaian Kasih — Permata Hati Tahun 6 · SK Bunut Payong 2026

**Status:** FINAL rendered: `Lambaian_Kasih_Tahun6_SKBP_2026_1080p60_HEVC.mp4` (1080×1920, 60 fps, HEVC hvc1 11 Mbps 2-pass, AAC 320k, 87.0 s, 122 MB). Not in git (over 100 MB).
**Format:** 1080×1920 (9:16 TikTok), 30 fps, **87.0 s**. Song: "Teman Sejati - Nidji" (full recording, aligned +0.583 s to the old start), ends right after "Terukir menjadi memori indah".
**Style:** follows "Rujukan video": italic serif lyrics in the lower third, quotes in quotation marks, warm film grade, polaroid ending.

## Timeline

| Time | Section | Footage | Text / audio |
|---|---|---|---|
| 0.00–2.39 | **HOOK** | 131323 @12.6s (long table full of students, no single student featured) | "TAHUN 6 · 2026 / *Enam tahun.* / Satu **lambaian** terakhir." (frame 0 = thumbnail) |
| 2.39–28.3 | Title + story (cut every 4 beats) | hall, food, students, guests, teachers serving food, cake, photo frames, gift handover | *Ada senang, ada sedih bersama / Terukir di dinding hati selamanya / Teman sejati tak pernah bertanya / Menghulurkan tangan tanpa diminta* |
| 28.3–55.03 | **EVERYONE** | 51 students, 1–2 beats each (0.4–0.8 s), each **standing still with the teacher holding the gift** (`build/ev_pose.json`) | *Apa lagi yang lebih bermakna / Persahabatan begitu berharga / Percaya, bersama semua bisa* ×2 |
| 55.03–57.07 | Photo frame | 143615 @22.4s | — |
| 57.07–64.97 | **Crowd chant** | 143516 full frame (everyone fits) | "Ok, siap?" → "**Selamat tinggal SKBP!**" → "**Terima kasih, cikgu!**", song ducked to 17% |
| 64.97–77.76 | Leaving with gifts | 143615 @0, 5, 9.3, 16, 36.6, 39.4, 43.2, 30 (the hall empties) | *Ada senang, ada sedih bersama* (verse 2) |
| 77.76–87.0 | End card | poster polaroid | lyric ***Terukir menjadi memori indah.*** → *Terima kasih, cikgu.* → fade to black |

## What was done
- Transcribed all clips (Whisper medium, ms). The song was transcribed and its lyrics checked against the subtitles in the reference video.
- Awkward pauses / repetition: only the best moment of each clip is used (around 1.6 s per shot). Clips repeating the same food table (130747, 131442, 131506) and the static clips (131534, 131933, 132003, 132055, 132258) were dropped.
- "Everyone": the handover moment for 51 students was picked by hand from the whole 7.4-minute clip and checked frame by frame.
- Colour grade: HyperFrames "Film Memory" (vintage-wash 0.55) + highlight recovery (strong daylight / white floor), +warm, vignette 0.14, fine grain. Lighting tuned per shot (Everyone & group photo: highlights −0.4).
- Motion: slow push-in/drift on each shot, beat punch on the fast cuts, warm flashes at section changes, organic light leak (hook→title, chant→end card), lyrics appear word by word following the singing.
- SFX: whoosh + sparkle (title), riser → soft impact (into Everyone), whoosh (leaving), chime + sparkle (end card).
- Mix: −14 LUFS, chant ≈ 6 dB above the ducked song.

## Please check
1. Verse 1 lyrics (28–55 s) follow the transcription of this recording (*Apa lagi yang lebih bermakna / Persahabatan begitu berharga / Percaya, bersama semua bisa*), not the reference video.
2. Approve → final render: `npx hyperframes render -q delivery -o renders/final.mp4`

## Rebuild
```
python3 build/cut_clips.py "<Drive>/Footage"            # 1080x1920 clips + Everyone montage
python3 build/mix.py <aligned Teman Sejati - Nidji.wav> "<Drive>/Footage"        # song + speech + ducking
python3 build/gen.py                                     # index.html
npm run check && npx hyperframes preview --background
```
Song: `song.wav` = audio from "Background song/Screen_Recording_…TikTok.mp4". Beats in `build/beats.json`, student detection in `build/ev_peaks.json`.

## Final export
```
npx hyperframes render --fps 60 -q delivery -o renders/master_60fps.mp4
X="-c:v libx265 -preset slow -b:v 11M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -tag:v hvc1"
ffmpeg -i renders/master_60fps.mp4 $X -x265-params pass=1:stats=x265.log -an -f null /dev/null
ffmpeg -i renders/master_60fps.mp4 $X -x265-params pass=2:stats=x265.log:vbv-maxrate=13000:vbv-bufsize=22000 \
  -c:a aac -b:a 320k -movflags +faststart Lambaian_Kasih_Tahun6_SKBP_2026_1080p60_HEVC.mp4
```

H.264 version (`Lambaian_Kasih_Tahun6_SKBP_2026_1080p60_H264.mp4`, High@4.2, 11 Mbps 2-pass), from the same master:
```
X="-c:v libx264 -preset slow -profile:v high -level 4.2 -b:v 11M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -g 120"
ffmpeg -i renders/master_60fps.mp4 $X -pass 1 -an -f null /dev/null
ffmpeg -i renders/master_60fps.mp4 $X -pass 2 -maxrate 13M -bufsize 22M -c:a aac -b:a 320k -movflags +faststart Lambaian_Kasih_Tahun6_SKBP_2026_1080p60_H264.mp4
```
