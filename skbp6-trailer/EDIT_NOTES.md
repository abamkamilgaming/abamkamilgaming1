# SK Bunut Payong 6 — Trailer (gaya GTA VI Launch Trailer)

**Format:** 1080×1920 (9:16 TikTok), 30 fps, **93.08 s** = hook 3 s + trailer 90.08 s
**Status:** PREVIEW sahaja — belum render. Storyboard: `preview-frames/storyboard.jpg`

## Struktur (masa filem = masa trailer asal + 3 s)

| Masa filem | Trailer GTA VI | Versi SKBP |
|---|---|---|
| 0.00–3.00 | — | **HOOK**: dewan meletup lempar kertas (slow-mo) → penari pentas mall → budak pilot; teks "GTA 6 DAH KELUAR?" → "BUKAN. INI SK BUNUT PAYONG 6"; audio lirik "Like a flower in a hurricane" |
| 3.00–5.03 | Logo PS + "Plays best on PS5" | Logo PS (dari trailer) + kad **PS5 SKBP** |
| 5.03–17.53 | Establishing + suara Jason/Lucia | Rooftop SKBP, papan "Selamat Datang ke SK Bunut Payong", suara host *"Guys… kami berada di SK Bunut Payong!"*, budak pilot *"Well, well, well. Look what we have here."* + ChatGPT box-head + cikgu silang tangan |
| 17.53–23.53 | ROCKSTAR GAMES PRESENTS | **SKBPGAMES PRESENTS** → kawasan kejiranan dari rooftop |
| 23.53–25.00 | Iguana | Budak dengan belon lembu |
| 25.00–28.73 | Logo GTA VI (0:22) | **Animated text Intro** (sound dimute) atas bangunan sekolah (footage folder Intro animated, HDR → SDR) |
| 28.73–55.00 | Montaj + lirik lagu | Duo mic, tari koridor, lompat tayar (slow-mo), pentas mall, ChatGPT, dewan, larian, kertas terbang… |
| 65.10–69.65 | "Are we gonna be okay?" | *"Mate, just stop. You're embarrassing yourself. Do you even hear yourself?"* |
| 70.90–78.70 | Klimaks | Bas, host selfie, penari, kertas terbang slow-mo → flash |
| 79.03–89.00 | Logo + tarikh (1:16) | **Animated text End** (green screen dikey) atas Surrounding SKBP; VO ElevenLabs *"SK Bunut Payong 6. Coming January 4th, 2027. Rated K for Kelantan."* + badge RATED K |
| 89.00–91.03 | Logo Rockstar | Badge **SKBP GAMES** |
| 91.03–93.08 | PLAY HAS NO LIMITS | Sama (dari trailer) |

## Audio
- `bed.wav` = audio trailer asal GTA VI (lagu + SFX + PS chime). Di bahagian dialog GTA (2.45–13.55, 61.95–67.45, 78.45–83.1 s trailer) dialog dibuang dengan Demucs (stem no_vocals) supaya suara footage / VO duduk atas muzik.
- Dialog footage dipotong, pause dibuang (`build/make_dialogue.py`), denoise, −16 LUFS.
- Animated text Intro & End: audio dimute.

## Grade
`build/grade.json` (media-treatment shader, semua shot footage): kontras + highlight oren-pink sunset, shadow biru-ungu, vibrance, vignette 0.4, grain halus.

## Rebuild
```
python3 build/make_bed.py <trailer_audio.wav> <no_vocals.wav> assets/audio
python3 build/cut_shots.py <Footage dir> <mezz dir> assets/clips     # potong terus dari fail 4K asal
python3 build/make_dialogue.py <Footage dir> assets/audio
python3 build/key_anim.py <video> dark|green <out> 0 10.03           # lepas tu encode VP9 alpha
./build/build.sh                                                     # jana HTML + grade
npx hyperframes render -q delivery -o renders/skbp6.mp4              # BILA DILULUSKAN
```
Edit shot: ubah `build/shots.py` (setiap baris = satu shot trailer GTA), padam klip berkenaan dalam `assets/clips`, jalankan semula `cut_shots.py` dan `build.sh`.

## Semakan v2 (maklum balas 7 Dis)
- Grade dilembutkan (`build/grade.json`): saturation/temperature hampir neutral, contrast & vignette & grain dikurangkan.
- Key animated text (`build/key_anim.py`): buang asap kelabu, pantulan lantai, halo kelabu & glow ungu gelap.
- VO ElevenLabs: `assets/audio/vo.wav` (loudnorm −12 LUFS); muzik di-duck −9 dB semasa VO (`build/make_bed.py`).
- End card: teks "PLAY HAS NO LIMITS" dipadam → "KELANTAN / HAS NO LIMITS." (`compositions/kelantan.html`).
- Logo akhir: wordmark dipadam (`build/clean_end.py`) → "PelikStation" (`compositions/pelik.html`).
- 0:38 → Ustaz Saidin menulis (K 21.0s); 0:40 → Zhafira, muka di tengah (H 0.15s).

Bina semula play_end: `ffmpeg … play_end_src.mp4 → play_end_noplay.mp4` (band blur), kemudian `python3 -I build/clean_end.py assets/clips/play_end_noplay.mp4 assets/clips/play_end.mp4`.

## Ikon sendiri (ganti logo PS)
- `build/make_icon.py` → `assets/img/pk_icon.png` (P berdiri + 5 terbaring).
- `build/make_card.py` → badge "PLAYS BEST ON [ikon] PS5.5" pada `assets/img/ps5_card.jpg`.
- `build/make_open_logo.py` → logo besar pembukaan `assets/clips/ps_logo.mp4`.
- `build/clean_end.py` padam ikon + wordmark di hujung; `compositions/pelik.html` letak ikon + "PelikStation".
