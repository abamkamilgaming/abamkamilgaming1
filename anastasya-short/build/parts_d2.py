"""Danica Video 2: skit 2 watak (A = kawan gacha, topi; B = kawan F2P). Signature vs Blazing Lionfang.
Klip (media/d2): 1 hook A, 2..14 dialog ikut turutan skrip, 15 reaksi A (tanpa suara, untuk cutaway), 16 A "Oh, paham paham".
Masa = gs(klip, saat dalam klip). Footage gameplay = video ujian sorahoshina (kredit atas skrin)."""
OFFS = {c: c * 100.0 for c in list(range(1, 15)) + [16]}
def gs(c, t): return c * 100.0 + t

D2 = dict(
    offs=OFFS, speed=1.1, vad_db=24,
    segs=[[gs(1, 0.9), gs(1, 6.8)],     # Weh, aku nak burn primo untuk signature Danica. Let's go!
          [gs(2, 0.8), gs(2, 5.6)],     # Kau tahu tak, signature dia tu cuma 10% lagi kuat je
          [gs(3, 0.0), gs(3, 4.9)],     # Ha? 10% je? Serius lah?
          [gs(4, 2.1), gs(4, 8.6)],     # daripada free weapon ni, Blazing Lionfang. Free je kau dapat R5 daripada event ni
          [gs(5, 0.0), gs(5, 5.8)],     # Energy recharge dia pun dah 45.9% tau
          [gs(6, 1.2), gs(6, 6.15)],    # kau off-field 5 saat je, ATK kau dah naik 40%
          [gs(7, 0.0), gs(7, 5.8)], [gs(16, 0.5), gs(16, 3.15)],   # A: "Oh, paham paham"
              # Kau swap masuk balik, memang meletup lah
          [gs(8, 1.2), gs(8, 12.6)],    # test creator lain: signature 159k, Lionfang 145k damage
          [gs(9, 0.0), gs(9, 4.5)],     # Habis tu, signature tak guna lah
          [gs(10, 2.3), gs(10, 11.8)],  # Guna, tapi kalau main DPS / damage max. Tapi support, Lionfang cukup dah
          [gs(11, 1.1), gs(11, 8.6)],   # Cuma satu: on-field lebih 10 sec, buff dia akan hilang
          [gs(12, 1.1), gs(12, 4.5)],   # ok lah ok lah... primo aku simpan lah
          [gs(13, 0.0), gs(13, 5.5)],   # Tapi kau kena ingat tau, kau kena claim sebelum 18 Januari
          [gs(14, 1.5), gs(14, 8.6)]],  # korang team signature Danica ke, team Lionfang? Komen
    drop=[(gs(1, 6.0), gs(1, 6.9)),     # "Let's go!" (hook lebih padat)
          (gs(12, 2.36), gs(12, 2.9))],  # "ok ok ok ok"
    holds=[(gs(7, 5.8), 0.5),          # lepas "meletup lah": AoE terus main, bagi nafas
           (gs(8, 12.6), 0.6)],        # lepas "145k damage": biar orang baca kotak keputusan
    broll=[(None, 306.0)],
)
