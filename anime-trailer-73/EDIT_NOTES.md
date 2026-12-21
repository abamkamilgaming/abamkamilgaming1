# Genshin 7.3 — "kalau Genshin jadi anime" (FMA OP1 shot-for-shot, 9:16)

**STATUS: PREVIEW sahaja — belum render final.**
Preview: `preview/fma-vs-genshin-1.jpg`, `preview/fma-vs-genshin-2.jpg` (frame FMA vs shot Genshin, setiap shot),
`preview/snapshots-*.jpg` (frame sebenar HyperFrames dengan teks/grade).

## Konsep
- Lagu: FMA OP1 penuh dari awal sampai habis (91.09 s), loudnorm −14 LUFS.
- 70 shot, setiap satu dipadankan dengan shot FMA OP1 pada timecode yang sama
  (komposisi, arah gerak, warna, tempo). Senarai penuh + deskripsi shot FMA: `build/edl.py`.
- Kredit gaya opening (JP + EN, kiri bawah) bawa Content Angle brief:
  Anastasya / 6 tahun foreshadowing / Zhongli kontrak terakhir / 7 Gnosis Fatui /
  kembar Traveler / Furina / Asmoday / Tartaglia / VS Heavenly Principles / pengorbanan Cryo Archon.
- Hook 0–2.85 s: "KALAU GENSHIN 7.3 JADI ANIME… versi opening Fullmetal Alchemist" (ikut search spike
  "genshin impact animations" +1,000%).
- Title drop 16.4–20.95 "原神 GENSHIN IMPACT · 7.3 THE WORLD SHE LOVES" di tempat logo FMA, kilat 21.05.
- End card 87.1–91.09: download link kat bio, redeem code (placeholder **GENSHIN73XYZ** dalam
  `build/gen.py`), #GenshinImpact #TeyvatVSPhanes #TeamCryoArchon, FOLLOW → FOLLOWING.

## Grade / lighting
- ffmpeg curves (lift shadow, rolloff highlight) + HyperFrames `deep-contrast` 0.5, trim highlight
  per shot terang, warm temp untuk shot api/padang emas, vignette + bloom.
- Slow-mo (rate < 1) guna minterpolate blend ke 60 fps.
- Cutscene ada subtitle burned-in → crop buang 8% bawah.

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
