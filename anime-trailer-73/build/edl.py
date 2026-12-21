"""Edit decision list — Genshin 7.3 "The World She Loves" anime-opening style trailer (9:16, ~60 s).

Sources (from the user's Google Drive, not in git):
  T = "Version 7.3 'The World She Loves' Trailer" (1920x1080, 60 fps)
  C = "Version 7.3 All Cutscenes Compilation" (2560x1440, 60 fps; burned subtitles at the bottom)

Structure follows the reference (anime opening): cold hook -> slow cold open -> title drop on a hit ->
character intro cards -> accelerating montage -> flash-cut climax -> tease -> end card.
"""

# ---- shots: (id, src, src_in, timeline_start, timeline_end, cx, full_height)
#   cx = horizontal centre of the 9:16 crop (0..1 of source width)
#   full_height = keep the full frame height (else crop the bottom 8% to drop burned subtitles)
SHOTS = [
    # HOOK — "I will hereby strike down a god!"
    ("h1", "C", 1342.00, 0.00, 2.70, 0.50, 0),
    ("h2", "C", 1345.05, 2.70, 3.45, 0.50, 0),
    ("h3", "C", 1346.20, 3.45, 4.30, 0.50, 0),
    # COLD OPEN — the edict from the Throne of Heaven
    ("o1", "T", 8.60, 4.30, 7.00, 0.30, 1),
    ("o2", "T", 16.00, 7.00, 10.20, 0.50, 1),
    # TITLE DROP
    ("t1", "T", 20.20, 10.20, 12.60, 0.50, 1),
    # ACT 1 — the Tsaritsa's sacrifice
    ("a1", "T", 69.10, 12.60, 14.60, 0.55, 1),
    ("a2", "T", 71.30, 14.60, 16.30, 0.62, 1),
    ("a3", "T", 107.20, 16.30, 18.70, 0.60, 1),
    ("a4", "T", 76.00, 18.70, 21.20, 0.50, 1),
    ("a5", "T", 163.40, 21.20, 23.80, 0.50, 1),
    ("a6", "T", 168.80, 23.80, 25.50, 0.50, 1),
    # ACT 2 — seven Gnosis / Zhongli's final contract
    ("b1", "C", 1099.00, 25.50, 27.40, 0.45, 0),
    ("b2", "C", 1102.20, 27.40, 28.40, 0.50, 0),
    ("b3", "C", 1108.00, 28.40, 30.70, 0.36, 0),
    ("b4", "C", 1111.10, 30.70, 31.60, 0.45, 0),
    ("b5", "C", 1310.00, 31.60, 34.00, 0.50, 0),
    # ACT 3 — against the Heavenly Principles
    ("c1", "T", 124.40, 34.00, 35.00, 0.50, 1),
    ("c2", "T", 128.30, 35.00, 36.30, 0.50, 1),
    ("c3", "T", 132.30, 36.30, 38.20, 0.50, 1),
    ("c4", "T", 140.00, 38.20, 40.10, 0.50, 1),
    ("c5", "C", 1315.00, 40.10, 41.30, 0.45, 0),
    ("c6", "C", 1317.00, 41.30, 42.60, 0.45, 0),
    ("c7", "C", 1336.00, 42.60, 43.90, 0.50, 0),
    ("c8", "T", 281.00, 43.90, 44.50, 0.50, 1),
    # flash-cut montage
    ("m1", "T", 262.00, 44.50, 44.95, 0.50, 1),
    ("m2", "T", 271.00, 44.95, 45.40, 0.45, 1),
    ("m3", "T", 277.00, 45.40, 45.80, 0.50, 1),
    ("m4", "T", 276.20, 45.80, 46.25, 0.45, 1),
    ("m5", "T", 279.50, 46.25, 46.75, 0.55, 1),
    ("m6", "T", 285.00, 46.75, 47.25, 0.50, 1),
    ("m7", "T", 278.00, 47.25, 47.85, 0.50, 1),
    ("m8", "T", 286.00, 47.85, 48.50, 0.50, 1),
    # ACT 4 — what lies beyond Snezhnaya
    ("d1", "T", 200.30, 48.50, 50.00, 0.45, 1),
    ("d2", "T", 203.00, 50.00, 51.60, 0.50, 1),
    ("d3", "C", 1488.00, 51.60, 53.20, 0.55, 0),
    ("d4", "T", 213.00, 53.20, 55.60, 0.50, 1),
    # END CARD
    ("e1", "T", 298.30, 55.60, 60.60, 0.50, 1),
]
TOTAL = 60.60

# ---- voice lines: (id, src, [(in, out), ...] spoken ranges joined with short gaps, timeline_start, who, en, bm)
#   pauses inside a line are already cut: each range is a phrase, joined with GAP seconds of air.
VO = [
    ("v_hook", "Craw", [(1341.62, 1345.95)], 0.00, "ANASTASYA",
     "I will hereby strike down a god!", "Aku akan tumbangkan tuhan!"),
    ("v_o1", "T", [(2.24, 4.58)], 4.60, "THRONE OF HEAVEN",
     "Greetings, Tsaritsa of Snezhnaya.", "Salam, Tsaritsa Snezhnaya."),
    ("v_o2", "T", [(4.80, 7.78)], 7.06, "THRONE OF HEAVEN",
     "I come to deliver an edict on behalf of the Throne of Heaven.", "Aku bawa titah daripada Takhta Syurga."),
    ("v_a1", "T", [(63.05, 64.45), (64.79, 66.90)], 12.80, "ANASTASYA",
     "I’ve no wish to be a hero, and I have no need to be mourned.", "Aku tak nak jadi hero. Tak perlu ditangisi."),
    ("v_a2", "T", [(68.03, 70.24)], 16.55, "ANASTASYA",
     "They need only remember one thing.", "Mereka cuma perlu ingat satu benda."),
    ("v_a3", "T", [(70.68, 71.45), (72.47, 74.08)], 18.95, "ANASTASYA",
     "Survive… by any means necessary.", "Teruskan hidup… walau dengan apa cara sekalipun."),
    ("v_a4", "T", [(38.74, 41.90)], 21.65, "SNEZHNAYA",
     "That sacrifice is the kind of love we cannot bear.", "Pengorbanan itu… cinta yang kami tak sanggup tanggung."),
    ("v_b1", "C", [(1097.32, 1099.78)], 25.80, "VENTI",
     "Barbatos brings you the authority of freedom.", "Barbatos beri kau kuasa kebebasan."),
    ("v_b2", "C", [(1105.94, 1108.82)], 28.45, "ZHONGLI",
     "Morax grants you the authority of contracts.", "Morax kurniakan kuasa kontrak."),
    ("v_b3", "C", [(1310.16, 1311.92)], 31.70, "ANASTASYA",
     "By the authority of love.", "Dengan kuasa cinta."),
    ("v_c1", "T", [(275.92, 277.92)], 34.15, "HEAVENLY PRINCIPLES",
     "Resistance was always expected.", "Penentangan memang dah dijangka."),
    ("v_c2", "T", [(279.22, 281.16), (282.28, 284.30)], 36.40, "HEAVENLY PRINCIPLES",
     "We must transcend this rule before the new world can dawn.", "Kita mesti lampaui hukum ini sebelum dunia baru terbit."),
    ("v_c3", "C", [(1315.84, 1318.18), (1318.68, 1319.90)], 40.75, "ANASTASYA",
     "Initiating authority transcendence. God-slaying armament.", "Mulakan transendensi kuasa. Senjata pembunuh tuhan."),
    ("v_d1", "C", [(1503.52, 1505.36), (1505.98, 1507.84)], 48.90, "???",
     "In the silence of one world, let us hear the quickening of another.", "Dalam sunyi satu dunia… dengarlah degup dunia yang lain."),
]
GAP = 0.18  # air between phrases of one line

# ---- music bed: (src_in, timeline_start, timeline_end) from the trailer's instrumental stem
BED = [
    (13.12, 4.30, 25.50),    # src 19.02 hit lands on the title drop (10.20)
    (221.00, 25.50, 48.50),  # build -> climax
    (200.00, 48.50, 55.60),  # the Asmoday reveal cue
    (296.60, 55.60, 60.60),  # finale hit + key-art tail
]
