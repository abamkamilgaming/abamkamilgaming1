"""Keputusan edit Video 1 (reaksi Tsaritsa). Semua masa = SOURCE seconds dalam raw LIVE (Record_2026-12-18-23-54-45_vertical.mp4).
Format sama macam tips-series/build/parts.py, tambah:
cta      : rakaman CTA berasingan (green screen) -> masa dalam cta.mp4, dilekat di hujung
team     : kad team (src, [(src, img, label, sub), ...])
"""
OFFS = {c: c * 100.0 for c in (1, 3, 4, 5, 6, 7, 8, 9, 10, 11)}   # Video 2: masa global = 100*klip + saat
def g(c, t): return round(OFFS[c] + t, 3)
OFFS3 = {c: c * 100.0 for c in (1, 2, 3, 4, 5)}   # Video 3: 1 hook, 2 support, 3 DPS, 4 cheat sheet, 5 CTA
def g3(c, t): return round(OFFS3[c] + t, 3)
OFFSD = {c: c * 100.0 for c in (1, 4, 5, 6, 7, 8, 9)}   # Danica V1
def gd(c, t): return round(OFFSD[c] + t, 3)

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
              [1226.0, 1228.45], [1233.1, 1238.0],                    # perlukan sustain... danica / alyosha
              [1253.0, 1255.9]],                                     # this is S tier already
        drop=[[86.4, 88.5], [1236.32, 1236.95]],
        duck=[[627.9, 632.85, 0.3]],                         # suara tak jelas masa animasi burst: perlahankan, biar bunyi game + SFX
        nocap=[[627.9, 632.85]],
        fix_src={176.2: "She's", 177.1: "right", 177.4: "in", 177.7: "front", 177.9: "of us"},
        cta_segs=[[0.0, 1.2], [1.4, 2.1], [2.8, 4.05], [4.2, 6.45], [6.85, 7.6]],
        fix={"Absoluta": "Absolute", "sinema": "cinema", "throw": "throne", "Saput": "support", "pawn": "Pole", "arm": "+arm",
             "Sarisa": "Tsaritsa", "Danika.": "Danica.", "Alosha": "Alyosha", "Pakaian": "Pakai", "dps": "DPS",
             "Hoyo.": "HoYo!", "already.": "already!"},
        cta_fix={"pool": "pull", "main": "komen", "Kau": "Korang", "orang": ""},
        hook=("SELEPAS 6 TAHUN...", "TSARITSA", "DAH PLAYABLE!"),
        hook_dur=2.6,
        tags=[(85.4, 2.4, "1", "IDLE ANIMATION"), (386.5, 2.4, "2", "CHARGE ATTACK"),
              (516.0, 2.6, "3", "SUPPORT MODE · TAP E"), (587.7, 1.6, "4", "DPS MODE · HOLD E"),
              (612.2, 2.4, "5", "ELEMENTAL BURST")],
        bubbles=[(606.7, 2.3, "live chat", "Pull now or after Archon?")],
        stickers=[(398.85, 1.7, "IRON MAN?!", "c-red", ""),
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
        game=[(None, "cover", 0.5), (85.4, "cover", 0.47), (130.05, "cover", 0.6), (386.5, "cover", 0.0), (516.0, "cover", 0.4),
              (563.3, "cover", 0.5), (587.7, "cover", 0.25), (606.7, "cover", 0.42), (612.2, "cover", 0.5), (627.9, "cover", 0.5),
              (1226.0, "cover", 0.5), (1253.0, "cover", 0.4)],
        music=("knuckle", 0, 0.06),
        gold=["tsaritsa", "6", "tahun", "absolute", "cinema", "throne", "aura", "arrow", "support", "dps", "polearm", "pull",
              "burst", "seal", "sustain", "danica", "alyosha", "s", "tier", "part", "2", "follow", "komen", "skip?", "guide."],
    ),
    # ---------------- Video 2: build + ganti watak (substitution), ±48-50s ----------------
    # masa = g(klip, saat dalam klip talking head). Klip 2 (janji) dibuang (pilihan B).
    "v2": dict(
        num=2,
        segs=[[g(1, 1.0), g(1, 9.6)],                       # korang dah ada Tsaritsa, tapi tak ada Danica, tak ada Mitya... tenang
              [g(3, 0.0), g(3, 7.0)],                       # build: Silverdawn, Epochal Advent
              [g(4, 1.0), g(4, 7.0)],                       # team sultan: Tsaritsa, Danica, Mitya, Odette
              [g(5, 0.5), g(5, 9.0)],                       # tak ada Danica -> Alyosha -> Diona
              [g(6, 1.2), g(6, 3.6)], [g(6, 6.5), g(6, 9.9)],   # tak ada Mitya -> Yae ... (buang "off-field") ... -> Sucrose
              [g(7, 0.0), g(7, 7.6)],                       # tak ada Odette -> Qiqi
              [g(8, 3.8), g(8, 10.5)], [g(8, 11.5), g(8, 14.5)],  # (buang "kalau semua tak ada") team F2P ... murah tapi kuat
              [g(9, 0.9), g(9, 7.2)],                       # screenshot, teammate mana tak ada, komen
              [g(10, 0.5), g(10, 3.0)],                     # link download di bio
              [g(11, 0.0), g(11, 5.9)]],                    # part 3 DPS atau support, follow!
        fix={"Sarissa,": "Tsaritsa,", "Sarissa": "Tsaritsa", "Danika,": "Danica,", "Danika?": "Danica?", "Mitia,": "Mitya,",
             "mitya,": "Mitya,", "Silver": "Silverdawn", "Dawn": "", "Epoical": "Epochal", "Tim": "team", "Nika": "Danica,",
             "Media": "Mitya,", "Audet.": "Odette.", "Al": "Alyosha", "-Yosha.": "", "-Yosha": "", "-Yosha?": "",
             "Yemiko.": "Yae Miko.", "-fill.": "-field.", "suku": "Sucrose", "ros": "", "Pake": "Pakai", "pake": "pakai",
             "Tadi": "Takde", "odek,": "Odette,", "cici.": "Qiqi.", "Cici": "Qiqi", "Cici,": "Qiqi,", "di": "dia", "cryo": "Cryo",
             "stela": "Stellar", "konda.": "Conduct.", "Sukrus.": "Sucrose.", "bayo.": "bio.", "HP,": "HP,"},
        hook=("POV: DAH PULL TSARITSA...", "TAPI TAK ADA", "TEAM SULTAN DIA"),
        hook_dur=3.0,
        badge=("TSARITSA", "BUILD + TEAM"),
        fix_src={301.16: "dia", 301.32: "senang.", 903.28: "korang", 903.44: "tak"},
        nocap=[(g(1, 0.0), g(1, 6.0))],          # hook: POV text + pangkah je, subtitle masuk balik pada "So tenang"
        cta_sub="<b>Part 3</b>: Tsaritsa<br />DPS ke support?",
        tags=[(g(8, 3.85), 1.8, "STELLAR SWIRL", "SUCROSE")],
        bubbles=[],
        stickers=[(g(10, 0.72), 1.8, "LINK|DI BIO", "c-gold", "")],
        scenes=[
            (g(1, 1.0), g(1, 9.6), "grid", dict(at0=True, top=200, hold=0.3, lead=0.0, stagger=0.04, cols=[
                ("img:tsaritsa", "Tsaritsa", None, None, []),
                ("img:danica", "Danica", None, g(1, 1.55), [(g(1, 6.2), "img:alyosha", "Alyosha"), (g(1, 6.2), "img:diona", "Diona")]),
                ("img:mitya", "Mitya", None, g(1, 1.95), [(g(1, 6.2), "img:yae", "Yae Miko"), (g(1, 6.2), "img:sucrose", "Sucrose")]),
                ("img:odette", "Odette", None, None, [(g(1, 6.2), "img:qiqi", "Qiqi"), (g(1, 6.2), "img:sucrose", "Sucrose")])])),
            (g(3, 0.0), g(3, 7.0), "build", dict(kicker="Build Tsaritsa", hold=0.6, cards=[
                (g(3, 2.28), "jpg:w_silverdawn", "SILVERDAWN", "WEAPON SIGNATURE"),
                (g(3, 3.72), "jpg:a_epochal", "EPOCHAL ADVENT", "ARTIFACT")],
                pill=(g(3, 5.82), "Alternatif: Disenchantment in Deep Shadow"))),
            (g(4, 1.0), g(4, 7.0), "icons", dict(kicker="Stellar Conduct", title="TEAM SULTAN", hold=1.0, items=[
                (g(4, 3.64), "img:tsaritsa", "Tsaritsa", "main"), (g(4, 4.78), "img:danica", "Danica", "sustain"),
                (g(4, 5.3), "img:mitya", "Mitya", "buffer"), (g(4, 6.06), "img:odette", "Odette", "cryo")],
                pill=(g(4, 6.2), "Mitya: lagi kuat kalau ada constellation"))),
            (g(5, 0.5), g(5, 9.0), "swap", dict(half=True, title="TAK ADA DANICA?", hold=0.5, out=("img:danica", "Danica", None),
                subs=[(g(5, 2.58), "img:alyosha", "Alyosha", "regen HP + buff ATK"), (g(5, 8.12), "img:diona", "Diona", "")])),
            (g(6, 1.2), g(6, 9.9), "swap", dict(half=True, title="TAK ADA MITYA?", hold=0.5, out=("img:mitya", "Mitya", None),
                subs=[(g(6, 2.8), "img:yae", "Yae Miko", "DMG off-field"), (g(6, 8.62), "img:sucrose", "Sucrose", "")])),
            (g(7, 0.0), g(7, 7.6), "swap", dict(half=True, title="TAK ADA ODETTE?", hold=0.5, out=("img:odette", "Odette", None),
                subs=[(g(7, 2.36), "img:qiqi", "Qiqi", "apply Cryo + buff")])),
            (g(8, 5.9), g(8, 14.5), "icons", dict(kicker="Stellar Swirl", title="TEAM F2P", hold=0.6, items=[
                (g(8, 6.08), "img:tsaritsa", "Tsaritsa", "main"), (g(8, 7.42), "img:alyosha", "Alyosha", "sustain"),
                (g(8, 8.52), "img:qiqi", "Qiqi", "cryo"), (g(8, 9.56), "img:sucrose", "Sucrose", "swirl")],
                pill=(g(8, 11.84), "Sucrose: Viridescent, full EM, swirl Cryo"))),
            (g(9, 0.9), g(9, 7.2), "grid", dict(kicker="Screenshot ni", hold=0.3, cols=[
                ("img:tsaritsa", "Tsaritsa", None, None, []),
                ("img:danica", "Danica", None, None, [(None, "img:alyosha", "Alyosha"), (None, "img:diona", "Diona")]),
                ("img:mitya", "Mitya", None, None, [(None, "img:yae", "Yae Miko"), (None, "img:sucrose", "Sucrose")]),
                ("img:odette", "Odette", None, None, [(None, "img:qiqi", "Qiqi"), (None, "img:sucrose", "Sucrose")])])),
        ],
        cta_card_at=g(11, 0.0),
        tail=1.4,
        memes=[(g(4, 1.74), "zoom", 0.9), (g(8, 13.36), "zoom", 1.0)],
        vfx=[],
        sfx=[(g(1, 3.32), "pop", 0.45), (g(1, 4.58), "pop", 0.45), (g(1, 6.2), "sparkle", 0.4),
             (g(3, 2.28), "pop", 0.4), (g(3, 3.72), "pop", 0.4), (g(4, 1.74), "vine-boom-meme", 0.45),
             (g(5, 2.58), "whoosh-short", 0.4), (g(5, 8.12), "whoosh-short", 0.4), (g(6, 2.8), "whoosh-short", 0.4),
             (g(6, 8.62), "whoosh-short", 0.4), (g(7, 2.36), "whoosh-short", 0.4), (g(8, 3.85), "impact-bass-2", 0.4),
             (g(8, 13.36), "impact-bass-1", 0.5), (g(9, 0.9), "sparkle", 0.35)],
        # gameplay B-roll: (masa global mula, saat dalam gameplay.mp4)
        broll=[(None, 9.0), (g(3, 0.0), 24.0), (g(4, 6.3), 69.0), (g(5, 0.5), 186.0), (g(6, 1.2), 104.0),
               (g(7, 0.0), 236.0), (g(8, 3.8), 168.8), (g(8, 5.9), 246.0), (g(9, 0.9), 252.0), (g(10, 0.5), 32.5),
               (g(11, 0.0), 274.0)],
        game=[(None, "cover", 0.5)],
        music=("knuckle", 0, 0.06),
        gold=["tsaritsa", "danica", "mitya", "odette", "alyosha", "diona", "yae", "miko", "qiqi", "sucrose", "sultan", "premium",
              "silverdawn", "epochal", "advent", "murah", "kuat", "stellar", "conduct", "screenshot", "comment", "bio", "dps",
              "support", "part", "3", "f2p", "cryo"],
    ),
    # ---------------- Video 3: DPS atau support (gameplay PS5 sendiri) ----------------
    "v3": dict(
        num=3,
        offs=OFFS3,
        smooth=0.75,                               # skin smoothing lembut (build/smooth.py)
        segs=[[g3(1, 1.42), g3(1, 14.4)],                    # mula tepat sebelum "Damage" (buang bunyi telan air liur 1.02-1.35s)
              [g3(2, 0.0), g3(2, 14.6)],                    # support: tap E crown ... terus nuke
              [g3(3, 0.0), g3(3, 14.8)],                    # DPS: hold E, burst, lokap 3 teammate, 48%, 5 NA + skill 3x
              [g3(4, 0.0), g3(4, 13.9)],                    # cheat sheet (habis tepat lepas "2000", buang "minimum")
              [g3(5, 0.0), g3(5, 8.3)]],                    # CTA
        fix={"Saritsa": "Tsaritsa", "kecil.": "kecik?", "Trit": "Trick", "lockup": "lokap", "lockup.": "lokap.", "lock": "lokap",
             "up.": "", "di": "", "Tep": "Tap", "feel.": "field.", "timit": "teammate", "BOW!": "nuke!", "Hole": "Hold",
             "antara": "atas", "saya,": "air,", "daugang,": "dorang,", "kau": "korang", "orang": "", "-fill,": "-field,",
             "DPSK": "DPS ke", "16": "16%", "%": "", "3": "tiga", "-3": "-tiga", "Comment": "Komen", "2": "Dua", "1": "Satu"},
        hook=("DAMAGE TSARITSA KECIK?", "541K DAMAGE", "GUNA TRICK LOKAP"),
        hook_dur=2.6,
        # ruang nafas (masa sumber, saat): suara berhenti kejap, gameplay / highlight full screen terus main supaya viewers sempat hadam
        holds=[(g3(1, 8.5), 1.0),     # lepas "48%": 610,838 slow-mo
               (g3(1, 11.16), 0.6),   # lepas "satu kunci team": petak 3 sangkar
               (g3(1, 13.05), 0.6),   # lepas "satu dia masuk lokap": petak sangkar Tsaritsa
               (g3(2, 2.42), 0.5),    # lepas "dia keluarkan crown"
               (g3(2, 6.95), 0.6),    # lepas "dia masuk lokap" (support)
               (g3(2, 14.3), 0.8),    # lepas "terus nuke!": 610,838 slow-mo
               (g3(3, 6.95), 0.6)],   # lepas "3 teammate masuk lokap" (DPS)
        hook_big=True,
        hk3_at=g3(1, 3.3),                         # "GUNA TRICK LOKAP" masuk tepat bila "Trick lokap" disebut (hook 2 baris pada frame 0)                             # bayang gelap + teks besar (frame 0 burst putih silau)
        badge=("TSARITSA", "DPS / SUPPORT"),
        nocap=[(g3(1, 0.0), g3(1, 8.5))],              # hook: text + nombor damage je, subtitle masuk pada "Dua mode"
        cta_sub="<b>Siri Tsaritsa</b><br />Part 1–3 di profile",
        tags=[(g3(2, 0.0), 2.2, "SUPPORT", "TAP E"), (g3(3, 2.6), 2.2, "DPS", "HOLD E")],
        bubbles=[],
        statcards=[(g3(1, 5.8), ("until", g3(1, 8.2)), "CRIT DMG", "+48%", g3(1, 6.82))],   # "crit" -> sebelum 610838
        stickers=[
                  (g3(2, 9.5), 1.7, "+16%|CRIT DMG", "c-gold", "SEMUA TEAMMATE"),
                  (g3(3, 9.1), 1.7, "+48%|CRIT DMG", "c-pink", ""),
                  (g3(5, 0.0), 2.6, "DPS|ATAU SUPPORT?", "c-gold", "KOMEN BAWAH"),
                  (g3(5, 4.34), 1.8, "LINK|DI BIO", "c-gold", "")],
        scenes=[
            (g3(4, 2.1), g3(4, 13.9), "list", dict(kicker="Screenshot ni", title="DPS ATAU SUPPORT?", hold=1.0, blurbg=True, items=[
                (g3(4, 3.8), "ok", "DPS: Tsaritsa on-field", "Hold E · naikkan SKILL dulu"),
                (g3(4, 7.7), "ok", "SUPPORT: watak lain on-field", "Tap E · naikkan BURST dulu"),
                (g3(4, 11.7), "ok", "ATK 2000", "full buff Stellar")])),
        ],
        cta_card_at=g3(5, 6.6),
        tail=1.4,
        memes=[(g3(1, 8.45), "flash", 0.15), (g3(2, 13.58), "flash", 0.25), (g3(2, 13.58), "zoom", 1.1),
               (g3(3, 5.7), "flash", 0.2), (g3(3, 9.1), "zoom", 0.9)],
        vfx=[],
        sfx=[(g3(1, 5.75), "whoosh-short", 0.35), (g3(1, 6.82), "pop", 0.45), (g3(1, 8.45), "vine-boom-meme", 0.6), (g3(1, 9.75), "whoosh-short", 0.4), (g3(1, 11.4), "glitch-1", 0.35), (g3(2, 6.2), "glitch-1", 0.35),
             (g3(2, 9.5), "pop", 0.4), (g3(2, 13.58), "impact-bass-1", 0.45), (g3(2, 13.58), "vine-boom-meme", 0.6), (g3(3, 5.7), "glitch-1", 0.4),
             (g3(3, 9.1), "vine-boom-meme", 0.45), (g3(4, 2.1), "sparkle", 0.35), (g3(4, 12.2), "ping", 0.4)],
        # gameplay B-roll (gp.mp4 PS5): 745 = burst DPS, 541K + 3 teammate dalam sangkar; 733 = nuke 610K; 687 = burst Tsaritsa
        # entry ke-3 = kelajuan (0.3 = slow-mo supaya angka damage sempat dibaca)
        broll=[(None, 745.31, 0.6), (g3(1, 8.2), 732.9, 0.3), (g3(1, 9.75), 197.0), (g3(1, 11.45), 516.8), (g3(1, 13.4), 760.0),
               (g3(2, 0.0), 762.0), (g3(2, 1.9), 764.0),
               (g3(2, 4.0), 503.65),                      # burst support betul: close-up + gerbang kristal + flash
               (g3(2, 5.2), 506.0), (g3(2, 6.0), 516.8),  # swap keluar -> Tsaritsa dalam lokap (sangkar atas slot Anastasya)
               (g3(2, 7.08), 726.0), (g3(2, 10.7), 729.6), (g3(2, 13.3), 732.85, 0.35),
               (g3(3, 0.0), 156.0), (g3(3, 2.6), 390.0), (g3(3, 5.0), 191.6), (g3(3, 5.7), 195.4), (g3(3, 10.4), 203.0),
               (g3(3, 12.9), 188.0),
               (g3(4, 0.0), 538.0), (g3(4, 2.1), 503.65, 0.35), (g3(4, 7.7), 742.6, 0.45),
               (g3(5, 0.0), 731.0)],
        game=[(None, "cover", 0.5), (g3(1, 8.2), "cover", 0.95), (g3(1, 9.75), "cover", 0.95), (g3(1, 11.45), "cover", 0.9),
              (g3(1, 13.4), "cover", 0.5), (g3(2, 4.0), "cover", 0.5), (g3(2, 6.0), "cover", 0.9), (g3(2, 7.08), "cover", 0.5),
              (g3(3, 5.7), "cover", 0.95), (g3(3, 10.4), "cover", 0.5), (g3(4, 0.0), "cover", 0.45)],
        # highlight full screen: (src, durasi, x, y, jejari, label, zoom) dalam piksel gameplay 1920x1080; jejari 0 = full screen je
        hl=[(g3(1, 1.42), 1.3, 840, 260, 0, "", 1.0),                        # hook: full screen gameplay 541207 sampai habis "Damage Tsaritsa kecik?" (suara tetap jalan, muka masuk lepas tu)
            (g3(1, 8.2), ("until", g3(1, 8.54)), 1200, 380, 0, "", 1.0),                       # 610,838 slow-mo full screen
            (g3(1, 10.0), 3.0, 1670, 475, 105, "3 TEAMMATE DALAM LOKAP", 1.6, (175, 108)),  # "satu kunci team" (petak 3 sangkar)
            (g3(1, 11.45), ("until", g3(1, 13.46)), 1635, 330, 45, "TSARITSA DALAM LOKAP", 1.9, (145, 45)),      # "satu dia masuk lokap" (petak sangkar Anastasya)
            (g3(2, 1.95), 1.5, 950, 300, 85, "", 1.0),
            (g3(2, 6.0), 3.0, 1635, 330, 45, "TSARITSA DALAM LOKAP", 1.9, (145, 45)),
            (g3(2, 13.5), 3.0, 1200, 380, 0, "", 1.0),                       # nuke 610,838 slow-mo full screen
            (g3(3, 6.3), ("until", g3(3, 7.24)), 1670, 475, 105, "3 TEAMMATE DALAM LOKAP", 1.6, (175, 108))],
        g_game={"preset": "deep-contrast", "intensity": 0.22,
                "adjust": {"exposure": -0.06, "contrast": 0.06, "highlights": -0.45, "whites": -0.3, "shadows": 0.06,
                           "vibrance": -0.05, "saturation": -0.16}},
        avatar="abamkamil_v3",
        music=("tsaritsa", 0, 0.07),
        gold=["tsaritsa", "lokap", "lokap.", "48%", "16%", "crit", "dps", "support", "support.", "crown", "nuke", "burst", "skill",
              "2000", "screenshot", "bio", "air", "teammate", "komen"],
    ),
    # ---------------- Danica Video 1: How to Play (media: /home/user/media/danica_v1) ----------------
    # klip: 1 hook "skill issue", 4 step 1, 5 step 2, 6 step 3, 7 step 4, 8 cheat sheet ER, 9 CTA (2, 3 = hook simpanan)
    # gameplay.mp4 = support.mp4 (0) + dps.mp4 (+340) + openworld.mp4 (+510)
    "d1": dict(
        num=1,
        offs=OFFSD,
        speed=1.2,                                 # cakap dalam rakaman agak perlahan: 1.2x supaya tak meleret
        face_top=-115,                             # framing badan naik sikit: subtitle tak tutup dagu
        smooth=0.75,
        segs=[[gd(1, 2.8), gd(1, 18.0)],                    # hook: "Danica. Tekan skill dua kali? Skill issue. Sekali je..." -> "Empat step je"
              [gd(4, 0.0), gd(4, 21.7)],                    # step 1
              [gd(5, 0.0), gd(5, 13.7)],                    # step 2
              [gd(6, 0.0), gd(6, 18.0)],                    # step 3 (swap rahsia)
              [gd(7, 1.4), gd(7, 14.9)],                    # step 4 (buang "And")
              [gd(8, 0.0), gd(8, 11.85)],                   # cheat sheet ER (buang "sekarang")
              [gd(9, 1.45), gd(9, 15.5)]],                  # CTA (buang "So,")
        drop=[[gd(4, 4.84), gd(4, 5.0)], [gd(4, 11.48), gd(4, 12.08)], [gd(4, 15.94), gd(4, 16.26)],   # akan / sebanyak / akan
              [gd(5, 11.14), gd(5, 11.76)], [gd(6, 16.86), gd(6, 17.48)], [gd(9, 13.84), gd(9, 14.06)]],  # akan / akan / ada
        fix={"Danika": "Danica", "Danika,": "Danica,", "Resisten": "resist", "itu": "tu", "swipe": "swap", "Swipe": "Swap",
             "berhasil": "rahsia", "tim": "team", "Sariksa,": "Tsaritsa,", "Sariksa": "Tsaritsa", "resistant": "resist",
             "cryo": "Cryo", "elektro": "Electro", "timid": "teammate", "potret": "portrait", "BOOF,": "BOOF!", "eletro,": "Electro,",
             "eletro": "Electro", "180": "180%", "250": "250%", "%": "", "2": "dua", "dan": "", "nikah": "Danica", "Primo?": "primo?",
             "1.": "satu.", "2,": "dua,", "Haaa": "Haa"},
        hook=("DANICA: TEKAN SKILL", "2 KALI?", "SKILL ISSUE"),
        hook_big=True,
        hk3_at=gd(1, 6.58),                        # pil "SKILL ISSUE" masuk tepat bila disebut
        hook_dur=3.2,
        holds=[(gd(1, 4.9), 0.5),     # jeda punchline sebelum "Skill issue"
               (gd(5, 13.4), 0.6),    # lepas "smack dari luar"
               (gd(7, 11.2), 1.0)],   # lepas "BOOF": nuke slow-mo
        badge=("DANICA", "GAMEPLAY GUIDE"),
        nocap=[(gd(1, 0.0), gd(1, 8.0)), (gd(1, 9.2), gd(1, 11.4))],   # hook; "SEKALI JE" ikut suara; lepas tu kad ganti subtitle
        scard_top=650,                             # kad RES SHRED duduk tempat subtitle
        cta_sub="<b>Part 2</b>: build Danica<br />follow supaya tak terlepas",
        tags=[(gd(4, 0.0), 2.0, "STEP 1", "TAP E SEKALI"), (gd(5, 0.0), 2.0, "STEP 2", "SWAP KELUAR"),
              (gd(6, 0.0), 2.0, "STEP 3", "SWAP RAHSIA"), (gd(7, 0.0), 2.0, "STEP 4", "BURST")],
        bubbles=[],
        statcards=[(gd(1, 9.2), ("until", gd(1, 11.4)), "RES SHRED", "-30%", gd(1, 10.6))],    # ganti "resist musuh turun 30%"
        stickers=[(gd(7, 5.6), 1.8, "ATK NAIK|SATU TEAM", "c-gold", ""),
                  (gd(9, 0.0), 2.6, "PULL|ATAU SIMPAN?", "c-gold", "KOMEN BAWAH"),
                  (gd(9, 12.6), 1.8, "LINK|DI BIO", "c-gold", "")],
        scenes=[
            (gd(8, 0.0), gd(8, 12.3), "list", dict(kicker="Screenshot ni · Danica support", hold=1.2, blurbg=True, stagger=0.35, items=[
                (None, "ok", "1. Tap E SEKALI", "res shred -30%"),
                (None, "ok", "2. Swap keluar", "Danica smack dari luar"),
                (None, "ok", "3. Portrait menyala", "swap masuk: shield + skill refresh"),
                (None, "ok", "4. Burst - swap Tsaritsa", "ATK team naik - nuke"),
                (gd(8, 0.0), "ok", "ER 180% / 250%", "2 Electro / Danica sorang Electro")])),
        ],
        cta_card_at=gd(9, 14.88),
        tail=1.4,
        memes=[(gd(1, 6.58), "zoom", 0.9), (gd(4, 19.7), "zoom", 0.8), (gd(7, 10.9), "flash", 0.25), (gd(7, 10.9), "zoom", 1.1)],
        vfx=[],
        sfx=[(gd(1, 6.58), "vine-boom-meme", 0.6), (gd(1, 8.14), "whoosh-short", 0.35), (gd(1, 10.6), "pop", 0.45),
             (gd(1, 11.44), "glitch-1", 0.35), (gd(4, 5.9), "impact-bass-2", 0.4), (gd(4, 19.7), "faaah", 0.45),
             (gd(5, 10.6), "glitch-1", 0.3), (gd(6, 9.12), "sparkle", 0.4), (gd(7, 3.56), "riser", 0.3), (gd(7, 5.6), "pop", 0.4),
             (gd(7, 10.9), "impact-bass-1", 0.45), (gd(7, 10.9), "vine-boom-meme", 0.6), (gd(8, 0.0), "sparkle", 0.35),
             (gd(8, 10.38), "ping", 0.4)],
        # broll: (masa sumber, saat dalam gameplay.mp4[, kelajuan])
        broll=[(None, 399.55),                                  # frame 0: close-up muka Danica (burst), terus masuk mode DPS + nombor
               (gd(1, 8.0), 6.2),                               # "sekali je": anchor jatuh
               (gd(1, 11.4), 128.9),                            # "swap rahsia": close-up muka Danica (burst)
               (gd(4, 0.0), 119.6),                             # step 1: anchor jatuh (pusingan 3)
               (gd(4, 7.9), 538.5),                             # teks talent: RES 30%
               (gd(4, 13.7), 404.0), (gd(4, 19.6), 406.0),      # mode DPS
               (gd(5, 0.0), 122.8),                             # swap keluar (Tsaritsa / Alyosha)
               (gd(5, 7.5), 124.0),                             # smack Electro dari luar
               (gd(6, 0.0), 8.0, 0.35),                         # smack pusingan 1 (perlahan) ...
               (gd(6, 7.0), 9.95, 0.35),                        # ... portrait Danica menyala
               (gd(6, 11.7), 11.0, 0.4),                        # special swap: Danica masuk semula
               (gd(7, 0.0), 12.0), (gd(7, 5.5), 14.0),          # burst Danica, team ATK naik
               (gd(7, 8.5), 16.8),                              # swap Tsaritsa: burst
               (gd(7, 10.9), 24.05, 0.3),                       # nuke 194,433 slow-mo
               (gd(7, 12.9), 26.0),
               (gd(8, 0.0), 128.0, 0.4),                        # latar cheat sheet (blur)
               (gd(9, 0.0), 586.0)],                            # CTA: Danica open world
        game=[(None, "cover", 0.5), (gd(4, 7.9), "cover", 0.2), (gd(4, 13.7), "cover", 0.5)],
        hl=[(gd(1, 2.8), ("until", gd(1, 8.0)), 960, 540, 0, "", 1.0),                       # hook full screen (muka masuk pada "Sekali je")
            (gd(4, 7.9), ("until", gd(4, 13.7)), 370, 322, 45, "RES SHRED -30%", 1.05, (290, 48)),
            (gd(6, 7.0), ("until", gd(6, 11.7)), 1690, 400, 40, "PORTRAIT MENYALA", 1.8, (150, 40)),
            (gd(7, 10.9), ("until", gd(7, 12.9)), 860, 300, 0, "", 1.0)],
        g_game={"preset": "deep-contrast", "intensity": 0.22,
                "adjust": {"exposure": -0.06, "contrast": 0.06, "highlights": -0.45, "whites": -0.3, "shadows": 0.06,
                           "vibrance": -0.05, "saturation": -0.16}},
        avatar="abamkamil_v3",
        music=("danica", 0, 0.1),
        gold=["danica", "anchor", "30%", "swap", "portrait", "shield", "burst", "tsaritsa", "tsaritsa,", "nuke", "skill", "180%", "250%",
              "screenshot", "bio", "komen", "rahsia", "smack", "dps", "issue", "issue.", "electro", "boof!"],
    ),
}

from parts_s1 import S1   # EN Video 1 (skip Tsaritsa, pull Danica)
PARTS["s1"] = S1

from parts_d2 import D2   # Danica Video 2 (skit signature vs Lionfang)
PARTS["d2"] = D2
