"""Keputusan edit Video 1 (reaksi Tsaritsa). Semua masa = SOURCE seconds dalam raw LIVE (Record_2026-12-18-23-54-45_vertical.mp4).
Format sama macam tips-series/build/parts.py, tambah:
cta      : rakaman CTA berasingan (green screen) -> masa dalam cta.mp4, dilekat di hujung
team     : kad team (src, [(src, img, label, sub), ...])
"""
PARTS = {
    "v1": dict(
        num=1,
        segs=[[169.32, 173.0], [176.15, 178.2],                     # hook: 6 tahun guys... dia berada di depan kita
              [85.4, 90.3],                                          # ya allah... absolute cinema
              [129.0, 130.85], [133.3, 134.6],                       # tengok throne dia... bercahaya weh
              [383.6, 389.9], [398.4, 401.4],                        # all the aura ... iron man
              [516.0, 518.95], [563.3, 565.8], [587.7, 590.5],       # mode support / powerful gila / hold skill dps mode
              [606.7, 609.4],                                        # pull now or after archon? pull now
              [612.2, 613.4], [632.9, 636.3], [692.5, 698.6],        # elemental burst / wah wah wah / team kena seal
              [1226.0, 1227.9], [1233.1, 1238.0],                    # perlukan sustain... danica / alyosha
              [1253.0, 1255.9]],                                     # this is S tier already
        drop=[[86.4, 88.5]],
        cta_segs=[[0.0, 1.2], [1.4, 2.1], [2.8, 4.05], [4.2, 6.45], [6.85, 7.6]],
        fix={"Absoluta": "Absolute", "sinema": "cinema", "throw": "throne", "Saput": "support", "pawn": "power", "arm": "+ful",
             "Sarisa": "Tsaritsa", "Danika.": "Danica.", "Alosha": "Alyosha", "Pakaian": "Pakai", "dps": "DPS",
             "Hoyo.": "HoYo!", "already.": "already!"},
        cta_fix={"pool": "pull", "main": "komen", "Kau": "Korang", "orang": ""},
        hook=("SELEPAS 6 TAHUN...", "TSARITSA", "DAH PLAYABLE!"),
        hook_dur=2.6,
        tags=[(85.4, 2.4, "1", "IDLE ANIMATION"), (383.6, 2.4, "2", "CHARGE ATTACK"),
              (516.0, 2.6, "3", "SUPPORT MODE · TAP E"), (587.7, 2.6, "4", "DPS MODE · HOLD E"),
              (612.2, 2.4, "5", "ELEMENTAL BURST")],
        bubbles=[(606.7, 2.4, "live chat", "Pull now or after Archon?")],
        stickers=[(88.6, 1.5, "ABSOLUTE|CINEMA", "c-gold", ""),
                  (398.85, 1.7, "IRON MAN?!", "c-red", ""),
                  (563.3, 1.5, "POWERFUL|GILA!", "c-gold", ""),
                  (608.5, 1.0, "PULL NOW!", "c-green", ""),
                  (694.4, 2.4, "KENA SEAL!", "c-red", "TEAM TAK BOLEH GERAK"),
                  (1253.6, 1.5, "S TIER", "c-pink", ""),
                  ("cta:0.0", 2.3, "PULL|ATAU SKIP?", "c-gold", "KOMEN BAWAH")],
        scenes=[(1226.0, 1238.0, "icons", dict(kicker="Tsaritsa perlukan", title="SUSTAIN",
                 items=[(1226.3, "img:tsaritsa", "Tsaritsa", "main"), (1233.3, "img:danica", "Danica", "sustain"),
                        (1236.9, "img:alyosha", "Alyosha", "ganti Danica")],
                 pill=(1234.5, "Tak ada Danica? Pakai Alyosha"), hold=0.4))],
        cta_card_at="cta:4.2",
        tail=1.4,
        memes=[(88.6, "zoomslow", 1.5), (398.85, "zoom", 1.0), (398.85, "flash", 0.2), (632.9, "zoom", 1.2), (633.0, "flash", 0.2), (1253.6, "zoom", 1.0)],
        vfx=[(398.4, "ironman", "inset", 1.05)],      # reference Iron Man repulsor, serentak dengan panah dilepaskan
        sfx=[(88.6, "cute-wow", 0.35), (398.8, "repulsor", 0.5), (563.3, "impact-bass-2", 0.45), (608.5, "yay", 0.25),
             (612.2, "riser", 0.25), (632.9, "impact-bass-1", 0.55), (694.4, "auugh", 0.3), (1226.0, "sparkle", 0.4), ("cta:0.0", "pop", 0.5),
             (1253.6, "vine-boom-meme", 0.6), (129.0, "sparkle", 0.35)],
        # gameplay ikut sumber sendiri, kecuali bahagian team / verdict / CTA (B-roll)
        broll=[(None, 169.32), (85.4, 85.4), (129.0, 129.0), (383.6, 383.6), (398.4, 389.9), (516.0, 516.0), (563.3, 563.3),
               (587.7, 587.7), (606.7, 606.7), (612.2, 612.2), (632.9, 632.9), (692.5, 692.5),
               (1226.0, 1150.0), (1233.1, 1155.0), (1253.0, 1158.5)],
        cta_broll=100.0,
        # focus = kedudukan mendatar watak (0 kiri .. 1 kanan) dalam mode cover
        game=[(None, "cover", 0.55), (85.4, "cover", 0.1), (129.0, "cover", 0.3), (383.6, "cover", 0.0), (516.0, "cover", 0.0),
              (563.3, "cover", 0.4), (587.7, "cover", 0.0), (606.7, "cover", 0.45), (612.2, "cover", 0.5), (692.5, "cover", 0.5),
              (1226.0, "cover", 0.5), (1253.0, "cover", 0.55)],
        music=("knuckle", 0, 0.06),
        gold=["tsaritsa", "6", "tahun", "absolute", "cinema", "throne", "aura", "arrow", "support", "dps", "powerful", "pull",
              "burst", "seal", "sustain", "danica", "alyosha", "s", "tier", "part", "2", "follow", "komen", "skip?", "guide."],
    ),
}
