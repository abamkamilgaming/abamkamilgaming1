# Pandai Lensa Challenge — Task 2: Feedback Guru & Murid (SK Bunut Payong)

**Format:** 1080×1920 (9:16), 30 fps, **58.7 s**
**Status:** PREVIEW v2. Final render belum dibuat (tunggu approval).

## Struktur (timeline v2)

| Masa | Babak | Siapa | Ayat |
|---|---|---|---|
| 0.0 | HOOK | Murid nyanyi depan dewan | ♫ "It's a damn cold night" + pil "I'M WITH YOU TREND"; color bar TV asal kekal (3.95–4.4s) |
| 4.4 | INTRO | 2 murid hos + logo kecil | "Apa pendapat mereka tentang Pandai School Tour?" (penuh hingga hujung) |
| 7.9 | KENALI MEREKA | Pn. Suzila bt Darus (Guru Besar) | "Saya Suzila binti Darus, Guru Besar SK Bunut Payong" |
| 12.3 | | Pn. Julaiha binti Dollah (PK Pentadbiran) | "Saya Cikgu Julaiha binti Dollah, Penolong Kanan Pentadbiran" |
| 15.1 | | En. Zulkifli bin Razali (PK HEM) | "Saya Cikgu Zulkifli bin Razali, PK HEM" (potong sebelum "SK...") |
| 17.3 | | Ustazah Hasroha | "Saya Cikgu Hasroha dari SK Bunut Payong" |
| 19.6 | | Ahmad Daris Hasif (5 Cemerlang) | "Nama saya Ahmad Daris Hasif dari kelas 5 Cemerlang" |
| 22.9 | SOALAN 1/3 | Daris → Ustazah → PK Pentadbiran | aktiviti paling best |
| 36.0 | SOALAN 2/3 | Ustazah → PK Pentadbiran → Guru Besar | impak pada murid |
| 47.6 | SOALAN 3/3 | Ustazah | "Satu perkataan... MANTAP!" |
| 50.6 | OUTRO | Daris → Guru Besar | "Senangnya nak pandai!" → "Jom layari Pandai!" |
| 56.1 | END CARD | — | logo + CTA |

Perubahan v2: tulisan "Versi satu sekolah..." dibuang, color bar dikekalkan, logo intro dikecilkan (tak tutup muka host), dialog host diambil penuh, lagu dikuatkan (0.34 bawah suara, 0.85 di end card), pusingan perkenalan nama ditambah (1.12×, kad nama besar), klip aktiviti PK HEM dibuang supaya bawah 60s.

## Keputusan edit

- **Durasi 58.7s:** bawah 60s. Ucapan dilajukan 1.06×, pusingan nama 1.12× (hook nyanyian kekal 1.0×).
- **Dibuang:** semua "Okey", "Assalamualaikum", pause, "Assalamualaikum" dalam klip nama, ayat berulang, "Jom kita belajar pandai" (PKP) dan chant outro PKP/PKHEM yang berulang, ayat PKHEM "impak" (audio tak jelas).
- **Lagu:** *Ivory Check-in (1 min version)*, bermula tepat atas beat pada intro, duck ke 0.34 di bawah suara, naik ke 0.85 pada end card.
- **SFX:** bunyi color bar asal (hook→intro), whoosh setiap kad nama, sparkle (logo), whoosh (setiap soalan), pop/klik lembut (lower-third), impact bass (MANTAP), pop (chant), impact+sparkle (end card).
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

## Versi 45s (`index-45s.html`, 48.9 s) — PILIHAN USER

Sama dengan versi penuh, kecuali: klip "hadiah" PK Pentadbiran dan "Semoga... pandai-pandai" Guru Besar dibuang, Ustazah (Soalan 1) terus ke "murid boleh mencuba kuis online", end card 2.0 s, muzik lebih kuat (0.45 bawah suara, 0.95 end card).

```
VARIANT=45 python3 build/cut.py && VARIANT=45 python3 build/gen.py && VARIANT=45 python3 build/grade.py
npx hyperframes render -c index-45s.html -q looks --fps 30 -o renders/final-45s.mp4   # SELEPAS approve
```

v4: nama Guru Besar disebut penuh ("Guru Besar SK Bunut Payong"); klip nama PKHEM berhenti tepat selepas "PK HEM" (bunyi "S" dibuang) — terpakai pada kedua-dua versi.
v5 (45s sahaja): klip aktiviti PK HEM ditambah dalam Soalan 1 selepas Ustazah: "Penggunaan DELIMa yang menggunakan apps Pandai" (3.1 s). Chip soalan dikekalkan. Final: H.264 1080x1920 60 fps 10 Mbps.

## Hook backup (`index-45s-althook.html`) — tanpa nyanyian "I'm With You"

Untuk kes tuntutan hak cipta. Hook diganti dengan ice-breaker "Gosok... gosok... TEPUK!" (Drive: *Alternatives of 3 second hook* / `20261203_085455.mp4`, 14.0–15.0 s + 15.6–18.7 s): fasilitator meluru ke kamera sambil tunjuk jari, kemudian "TEPUK!" + tepukan dewan. Spektrogram disemak: tiada muzik latar, hanya suara + tepukan. Color bar TV asal (`hook.mp4` 4.10–4.36 s) dikekalkan. Teks: pil "ENERGI LEVEL MAX", lirik "♫ Gosok... gosok... ♫", "TEPUK!" besar + impact.

```
VARIANT=45 HOOK=alt python3 build/cut.py && VARIANT=45 HOOK=alt python3 build/gen.py && VARIANT=45 HOOK=alt python3 build/grade.py
```
(`src/hook_alt.mp4` dibina dengan ffmpeg daripada klip 4K di atas + ekor color bar `src/hook.mp4`.)

## SFX pengguna (Drive "SFX")
- **Awkward**: 7.2 s, sejurus selepas hos tanya "...Pandai School Tour, eh?" (dalam ruang senyap sebelum pusingan nama).
- **Fahhh**: 40.65 s, sejurus selepas Ustazah sebut "MANTAP!".
Final 8 Mbps `*_SFX.mp4` dicampur terus (video disalin, tanpa encode semula); fail projek (`build/gen.py`) juga dikemaskini supaya render akan datang sama.
