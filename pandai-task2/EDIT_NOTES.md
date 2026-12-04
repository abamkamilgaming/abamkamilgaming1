# Pandai Lensa Challenge — Task 2: Feedback Guru & Murid (SK Bunut Payung)

**Format:** 1080×1920 (9:16), 30 fps, **44.9 s**
**Status:** PREVIEW. Final render belum dibuat (tunggu approval).

## Struktur (timeline)

| Masa | Babak | Siapa | Ayat (selepas buang pause/filler) |
|---|---|---|---|
| 0.0 | HOOK | Murid nyanyi depan dewan | ♫ "It's a damn cold night" (trend I'm With You) + teks "Versi satu sekolah SK BUNUT PAYUNG!" |
| 3.4 | INTRO | 2 murid hos + logo Pandai School Tour | "Apa pendapat mereka tentang Pandai School Tour?" |
| 6.0 | SOALAN 1/3: Aktiviti paling best? | Ahmad Daris Hasif (murid) | "Saya suka aktiviti yang bermain game kali ni, sebab saya suka main game" |
| 9.5 | | Ustazah Hasroha | "Aktiviti yang paling best dalam tour kali ini, murid boleh mencuba kuis online" |
| 13.8 | | Cikgu Julaiha (PK Pentadbiran) | "Menyediakan hadiah yang paling menarik untuk murid-murid sertai game di dalam apps Pandai DELIMa" |
| 19.1 | | Cikgu Zulkifli (PK HEM) | "Penggunaan DELIMa yang menggunakan apps Pandai" |
| 22.2 | SOALAN 2/3: Impak pada murid? | Ustazah Hasroha | "Impaknya, murid teruja untuk mencuba" |
| 25.0 | | Cikgu Julaiha | "Dengan adanya apps Pandai, murid akan aktif di DELIMa dan seronok untuk belajar" |
| 29.1 | | Puan Suzilla (Guru Besar) | "Semoga dengan hari ini, murid SK Bunut Payung akan lebih pandai-pandai" |
| 33.8 | SOALAN 3/3: Satu perkataan? | Ustazah Hasroha | "Satu perkataan yang saya boleh bagi... **MANTAP!**" (stamp + impact) |
| 36.8 | OUTRO chant | Daris → Guru Besar | "Senangnya nak pandai!" ×2 → "Jom layari Pandai!" |
| 42.3 | END CARD | — | Logo + "Jom layari Pandai!" + CTA "Komen MANTAP kalau setuju!" |

## Keputusan edit

- **Durasi 44.9s:** sweet spot testimoni TikTok (completion rate tinggi, rewatch). Ucapan dilajukan 1.06× (hook nyanyian kekal 1.0×).
- **Dibuang:** semua "Okey", "Assalamualaikum", pause, klip perkenalan nama (nama+jawatan kini lower-third di skrin = syarat task), ayat berulang, "Jom kita belajar pandai" (PKP) dan chant outro PKP/PKHEM yang berulang, ayat PKHEM "impak" (audio tak jelas).
- **Lagu:** *Ivory Check-in (1 min version)*, bermula tepat atas beat pada intro, duck ke 0.20 di bawah suara, naik ke 0.62 pada end card.
- **SFX:** glitch+flash (hook→intro), sparkle (logo), whoosh (setiap soalan), pop/klik lembut (lower-third), impact bass (MANTAP), pop (chant), impact+sparkle (end card).
- **Color grade:** HyperFrames media-treatment "Natural Portrait" (skin-soft 0.6), exposure +0.04–0.10 ikut klip, shadows +0.14, highlights −0.12, suhu disejukkan (lampu dewan terlalu merah), vibrance +0.05, vignette 0.18.
- **Audio suara:** highpass 85 Hz, noise reduction ringan, compressor, loudnorm −15 LUFS.
- **Layout:** semua teks dalam safe zone TikTok (y 240–1260; x 120–780 di bawah y 840, elak rail butang kanan). Tiada teks tutup muka.

## Rebuild

```
python3 build/cut.py     # potong A-roll dari src/ (proxy 1080x1920 dari Drive)
python3 build/gen.py     # jana index.html
python3 build/grade.py   # color grade (media-treatment) setiap klip
npx hyperframes check --safe-zone tiktok
npx hyperframes render -q looks --fps 30 -o renders/final.mp4   # SELEPAS approve
```
