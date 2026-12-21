# Genshin 7.3 "The World She Loves" — anime trailer (9:16)

**STATUS: PREVIEW sahaja — belum render final.** Storyboard: `preview/storyboard-1.jpg`, `preview/storyboard-2.jpg`; audio: `preview/audio-mix-preview.mp3`.

- Brief: Content Angle 1 — 7.3 Archon Quest (klimaks Snezhnaya, pengorbanan Cryo Archon, 7 Gnosis / kontrak terakhir Zhongli, kembar Traveler + Asmoday).
- Creator Search Insight: "genshin impact animations" (+1,000%) → anime-inspired scenes + character showcase edit.
- Reference: struktur anime opening (hook → cold open perlahan → title drop dengan kilat → kad watak → montaj makin laju → flash-cut klimaks → teaser → end card). Hanya struktur/gaya, tiada aset atau lagu reference dipakai.
- Wajib brief: redeem code (`CODE` dalam `build/gen.py`, sekarang placeholder **GENSHIN73XYZ**), CTA download link, hashtag #GenshinImpact #TeyvatVSPhanes #TeamCryoArchon.

## Timeline (60.6 s)
| Masa | Bahagian | VO |
|---|---|---|
| 0.0–4.3 | HOOK "6 TAHUN DITUNGGU… CRYO ARCHON LAWAN LANGIT!" | "I will hereby strike down a god!" |
| 4.3–10.2 | Cold open (bar sinematik) + sticker 6 TAHUN FORESHADOW | Edict Throne of Heaven |
| 10.2–12.6 | Title drop THE WORLD SHE LOVES / 彼女が愛した世界 | — |
| 12.6–25.5 | Bab 1 Pengorbanan Tsaritsa + kad ANASTASYA | "No wish to be a hero… Survive…" |
| 25.5–34.0 | Bab 2 7 Gnosis · Kontrak Terakhir + kad VENTI, ZHONGLI | authority of freedom / contracts / love |
| 34.0–48.5 | Bab 3 Lawan Heavenly Principles → montaj flash-cut + speed lines | "transcend this rule…", "God-slaying armament" |
| 48.5–55.6 | Bab 4 Apa Lepas Snezhnaya? + kad ASMODAY, KEMBAR TRAVELER | "In the silence of one world…" |
| 55.6–60.6 | End card: download, redeem code, hashtag, FOLLOW → FOLLOWING | — |

## Proses
- Transcribe (faster-whisper small.en, word timestamps) trailer + cutscene compilation.
- VO dipotong ikut perkataan; pause dalam ayat dipendekkan ke 0.18 s; tiada line/shot diulang.
- Demucs: vokal diasingkan dari muzik → VO bersih atas music bed trailer (4 chunk, crossfade, cut ikut beat; title drop jatuh atas hit muzik). Ducking sidechain, loudnorm −14 LUFS.
- Crop 9:16 per shot; cutscene dipotong 8% bawah untuk buang subtitle burned-in.
- Grade: curves lift shadow + highlight rolloff (ffmpeg) + HyperFrames `deep-contrast` (contrast, vibrance, vignette, bloom), trim highlight untuk shot terang.

## Rebuild
```
python3 build/cut.py <src_dir>   # src_dir: trailer73.mp4, cutscenes.mkv, htdemucs/trailer_hq/{vocals,no_vocals}.wav
python3 build/gen.py
npx --yes hyperframes@0.9.46 check
# FINAL (selepas approve): npx --yes hyperframes@0.9.46 render --resolution portrait -f 60 -q delivery --video-bitrate 10M -o final/genshin73-trailer.mp4
```
