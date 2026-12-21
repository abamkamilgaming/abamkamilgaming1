# Genshin 7.3 — "kalau Genshin jadi anime" (FMA OP1 shot-for-shot, landscape 16:9 1920x1080)

**STATUS: FINAL dirender 2026-12-21** — `final/genshin73-fma-opening.mp4` (1920x1080, 60fps, H.264 High, 8 Mbps, AAC, 91.1s). Command: `npx --yes hyperframes@0.9.46 render -f 60 -q delivery --video-bitrate 8M --format mp4 -o final/genshin73-fma-opening.mp4 .` (~90 min). Redeem code masih placeholder `GENSHIN73XYZ`.
Preview: `preview/fma-vs-genshin-1.jpg`, `preview/fma-vs-genshin-2.jpg` (frame FMA vs shot Genshin, setiap shot),
`preview/snapshots-*.jpg` (frame sebenar HyperFrames dengan teks/grade).

## Konsep
- Lagu: FMA OP1 penuh dari awal sampai habis (91.09 s), loudnorm −14 LUFS.
- 70 shot, setiap satu dipadankan dengan shot FMA OP1 pada timecode yang sama
  (komposisi, arah gerak, warna, tempo). Senarai penuh + deskripsi shot FMA: `build/edl.py`.
- Overlay OP versi broadcast (`build/opcredits.py`), masa/posisi/tipografi diukur dari rakaman OP episod:
  - lirik Jepun on-screen sebijik (26 baris);
  - 14 blok staff credit: layout + masa + role kanji sama, tapi nama = beat brief (Anastasya, 6 tahun
    foreshadowing, Zhongli / Final Contract, 7 Gnosis / Fatui Harbingers, Traveler & Paimon, Lost Twin & Asmoday,
    Tartaglia, Heavenly Principles / #TeyvatVSPhanes, pengorbanan Cryo Archon, cerita tak habis di Snezhnaya).
    Nama staff/syarikat FMA tak diletak atas footage Genshin (misattribution); blok lagu tema (「again」YUI) kekal sebijik.
- Semua teks lain dalam English (hook, end card).
- Hook 0–2.85 s: "WHAT IF GENSHIN 7.3 WAS AN ANIME… in the Fullmetal Alchemist opening style" (ikut search spike
  "genshin impact animations" +1,000%).
- Title drop 16.4–20.95 "原神 GENSHIN IMPACT · 7.3 THE WORLD SHE LOVES" di tempat logo FMA, kilat 21.05.
- End card 87.1–91.09: download link kat bio, redeem code (placeholder **GENSHIN73XYZ** dalam
  `build/gen.py`), #GenshinImpact #TeyvatVSPhanes #TeamCryoArchon, FOLLOW → FOLLOWING.

## Grade / lighting
- ffmpeg curves (lift shadow, rolloff highlight) + HyperFrames `deep-contrast` 0.5, trim highlight
  per shot terang, warm temp untuk shot api/padang emas, vignette + bloom.
- Slow-mo (rate < 1) guna minterpolate blend ke 60 fps.
- Cutscene: crop buang subtitle burned-in (8% bawah) + tag uploader kat bucu kanan atas.
- Shot gurun/bumbung FMA (oren) → tone sepia-oren dalam `cut.py` (TONE).
- Avatar kad follow: `assets/brand/avatar.jpg` (tak masuk git).

## Nota
- Panjang 91 s (lebih dari max STYLE.md 1:05) sebab lagu penuh diminta.
- Lagu FMA berhak cipta: risiko mute/claim di TikTok / ditolak kempen.

## Rebuild
```
python3 build/cut.py <src_dir>   # src_dir: fma_op1.mp4, trailer73.mp4, cutscenes.mkv
python3 build/gen.py
npx --yes hyperframes@0.9.46 check
# FINAL (selepas approve): npx --yes hyperframes@0.9.46 render --resolution portrait -f 60 -q delivery --video-bitrate 10M -o final/genshin73-fma.mp4
```
