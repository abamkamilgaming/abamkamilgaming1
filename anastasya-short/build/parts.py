"""Keputusan edit Video 1 (reaksi Tsaritsa). Semua masa = SOURCE seconds dalam raw LIVE (Record_2026-12-18-23-54-45_vertical.mp4).
Format sama macam tips-series/build/parts.py, tambah:
cta      : rakaman CTA berasingan (green screen) -> masa dalam cta.mp4, dilekat di hujung
team     : kad team (src, [(src, img, label, sub), ...])
"""
PARTS = {
    "v1": dict(
        num=1,
        segs=[[169.32, 173.0], [176.15, 178.45],                    # hook: 6 tahun guys... she's right in front of us
              [85.4, 90.3],                                          # ya allah... absolute cinema
              [130.05, 130.85], [133.3, 134.6],                      # dekat throne dia... bercahaya weh
              [386.5, 389.9], [398.4, 399.85],                       # aura accumulating at the tips of the arrow / iron man!
              [516.0, 518.95], [563.3, 566.5], [587.7, 590.5],       # mode support / powerful gila / hold skill dps mode
              [606.7, 609.4],                                        # pull now or after archon? pull now
              [612.2, 613.4], [627.9, 636.1, "raw"],                 # "elemental burst" -> animasi burst (muka sebelum/selepas) -> wah wah wah
              [1226.0, 1227.9], [1233.1, 1238.0],                    # perlukan sustain... danica / alyosha
              [1253.0, 1255.9]],                                     # this is S tier already
        drop=[[86.4, 88.5], [1236.32, 1236.95]],
        duck=[[627.9, 632.85, 0.3]],                         # suara tak jelas masa animasi burst: perlahankan, biar bunyi game + SFX
        nocap=[[627.9, 632.85]],
        fix_src={176.2: "She's", 177.1: "right", 177.4: "in", 177.7: "front", 177.9: "of us"},
        cta_segs=[[0.0, 1.2], [1.4, 2.1], [2.8, 4.05], [4.2, 6.45], [6.85, 7.6]],
        fix={"Absoluta": "Absolute", "sinema": "cinema", "throw": "throne", "Saput": "support", "pawn": "power", "arm": "+ful",
             "Sarisa": "Tsaritsa", "Danika.": "Danica.", "Alosha": "Alyosha", "Pakaian": "Pakai", "dps": "DPS",
             "Hoyo.": "HoYo!", "already.": "already!"},
        cta_fix={"pool": "pull", "main": "komen", "Kau": "Korang", "orang": ""},
        hook=("SELEPAS 6 TAHUN...", "TSARITSA", "DAH PLAYABLE!"),
        hook_dur=2.6,
        tags=[(85.4, 2.4, "1", "IDLE ANIMATION"), (386.5, 2.4, "2", "CHARGE ATTACK"),
              (516.0, 2.6, "3", "SUPPORT MODE · TAP E"), (587.7, 2.6, "4", "DPS MODE · HOLD E"),
              (612.2, 2.4, "5", "ELEMENTAL BURST")],
        bubbles=[(606.7, 2.4, "live chat", "Pull now or after Archon?")],
        stickers=[(88.6, 1.5, "ABSOLUTE|CINEMA", "c-gold", ""),
                  (398.85, 1.7, "IRON MAN?!", "c-red", ""),
                  (563.3, 1.5, "POWERFUL|GILA!", "c-gold", ""),
                  (608.5, 1.0, "PULL NOW!", "c-green", ""),
                  (1253.6, 1.5, "S TIER", "c-pink", ""),
                  ("cta:0.0", 2.3, "PULL|ATAU SKIP?", "c-gold", "KOMEN BAWAH")],
        scenes=[(1226.0, 1238.0, "icons", dict(kicker="Tsaritsa perlukan", title="SUSTAIN",
                 items=[(1226.3, "img:tsaritsa", "Tsaritsa", "main"), (1233.3, "img:danica", "Danica", "sustain"),
                        (1236.9, "img:alyosha", "Alyosha", "ganti Danica")],
                 pill=(1234.5, "Tak ada Danica? Pakai Alyosha"), hold=0.4))],
        cta_card_at="cta:4.2",
        tail=1.4,
        memes=[(88.6, "zoomslow", 1.5), (398.85, "zoom", 1.0), (398.85, "flash", 0.2), (631.0, "flash", 0.25), (632.95, "zoom", 1.2), (1253.6, "zoom", 1.0)],
        vfx=[(398.4, "ironman", "inset", 1.05)],      # reference Iron Man repulsor, serentak dengan panah dilepaskan
        sfx=[(88.6, "cute-wow", 0.35), (398.8, "repulsor", 0.5), (563.3, "impact-bass-2", 0.45), (608.5, "yay", 0.25),
             (628.0, "riser", 0.3), (631.0, "impact-bass-1", 0.6), (632.95, "vine-boom-meme", 0.5), (1226.0, "sparkle", 0.4), ("cta:0.0", "pop", 0.5),
             (1253.6, "vine-boom-meme", 0.6), (130.05, "sparkle", 0.35)],
        # gameplay ikut sumber sendiri, kecuali bahagian team / verdict / CTA (B-roll)
        broll=[(None, 169.32), (85.4, 85.4), (130.05, 130.05), (386.5, 386.5), (398.4, 389.9), (516.0, 516.0), (563.3, 563.3),
               (587.7, 587.7), (606.7, 606.7), (612.2, 612.2), (627.9, 627.9),
               (1226.0, 1150.0), (1233.1, 1155.0), (1253.0, 1158.5)],
        cta_broll=100.0,
        # focus = kedudukan mendatar watak (0 kiri .. 1 kanan) dalam mode cover
        game=[(None, "cover", 0.55), (85.4, "cover", 0.1), (130.05, "cover", 0.3), (386.5, "cover", 0.0), (516.0, "cover", 0.0),
              (563.3, "cover", 0.4), (587.7, "cover", 0.0), (606.7, "cover", 0.45), (612.2, "cover", 0.5), (627.9, "cover", 0.5),
              (1226.0, "cover", 0.5), (1253.0, "cover", 0.55)],
        music=("knuckle", 0, 0.06),
        gold=["tsaritsa", "6", "tahun", "absolute", "cinema", "throne", "aura", "arrow", "support", "dps", "powerful", "pull",
              "burst", "seal", "sustain", "danica", "alyosha", "s", "tier", "part", "2", "follow", "komen", "skip?", "guide."],
    ),
}
