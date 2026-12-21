"""Anime-OP overlays copied from the FMA:B OP1 broadcast version (timing, position, typography).

Times are on the song clock (= trailer clock). Positions are 1920x1080, measured on the broadcast frame.
- LYRICS: the on-screen Japanese lyric line, verbatim.
- OPCREDITS: the staff-credit blocks. Layout, timing and role typography follow the broadcast OP; the names
  carry the 7.3 brief (characters / story beats) instead of the FMA staff, except the theme-song block, which
  credits the song that is actually used.
"""

LYRICS = [
    (1.00, 4.60, "この想いを　消してしまうには"),
    (4.60, 6.55, "まだ人生長いでしょ？"),
    (8.00, 9.67, "やり残してるコト"),
    (9.67, 13.00, "やり直してみたいから"),
    (22.00, 29.45, "夢のつづき　追いかけていたはずなのに"),
    (29.60, 35.15, "曲がりくねった　細い道　人につまずく"),
    (35.15, 39.07, "あの頃みたいにって　戻りたい訳じゃないの"),
    (39.07, 42.57, "無くしてきた空を　探してる"),
    (42.57, 44.05, "わかってくれますように"),
    (44.05, 49.10, "犠牲になったような　悲しい顔はやめてよ"),
    (49.10, 51.17, "罪の最後は涙じゃないよ"),
    (51.17, 52.60, "ずっと苦しく背負ってくんだ"),
    (52.60, 54.05, "出口見えない感情迷路に"),
    (54.05, 56.05, "誰を待ってるの？"),
    (56.05, 57.60, "白いノートに綴ったように"),
    (57.60, 59.60, "もっと素直に吐き出したいよ"),
    (59.60, 61.10, "何から　逃れたいんだ"),
    (61.10, 62.60, "・・・現実ってやつ？"),
    (62.60, 66.10, "叶えるために　生きてるんだって"),
    (66.10, 69.60, "叫びたくなるよ　聞こえていますか？"),
    (69.60, 73.50, "無難になんて　やってられないから"),
    (74.60, 76.60, "・・・帰る場所もないの"),
    (76.60, 79.60, "優しさには　いつも感謝してる"),
    (79.60, 82.00, "だから強くなりたい"),
    (83.00, 85.10, "懐かしくなる"),
    (85.10, 88.30, "こんな痛みも歓迎じゃん"),
]

# block = (t0, t1, [items]); item = (kind, x, y, text, align)
#   kind: "role" (small Mincho), "name" (big, wide-tracked), "en" (Latin name), "sub" (small line), "url"
#   x = left edge (align "l") or centre (align "c"); y = vertical centre of the line
OPCREDITS = [
    (1.00, 4.60, [("role", 1055, 142, "企　画", "l"),
                  ("en", 1308, 132, "HoYoverse", "l"), ("name", 1308, 198, "原　神", "l"),
                  ("en", 1308, 262, "Genshin Impact", "l"), ("en", 1308, 324, "Version 7.3", "l")]),
    (8.00, 12.00, [("role", 700, 770, "原　作", "l"), ("en", 955, 768, "HoYoverse「原神」", "l"),
                   ("sub", 960, 832, "（Archon Quest · Snezhnaya ── Version 7.3「The World She Loves」）", "c")]),
    (22.00, 25.35, [("role", 340, 722, "氷　神", "l"), ("en", 750, 722, "ANASTASYA ── the Cryo Archon", "l")]),
    (25.60, 29.45, [("role", 280, 722, "六年の伏線", "l"), ("en", 760, 722, "6 Years of Foreshadowing", "l")]),
    (29.93, 34.10, [("role", 950, 672, "岩　神", "l"), ("en", 1360, 672, "ZHONGLI", "l"),
                    ("role", 950, 740, "最後の契約", "l"), ("en", 1360, 740, "The Final Contract", "l"),
                    ("role", 950, 806, "神の心", "l"), ("en", 1360, 806, "7 Gnosis", "l")]),
    (37.90, 42.50, [("role", 340, 190, "七つの神の心", "l"), ("en", 690, 190, "SEVEN GNOSIS", "l"),
                    ("role", 340, 298, "収　集", "l"), ("en", 690, 298, "The Fatui Harbingers", "l"),
                    ("role", 845, 708, "舞　台", "l"), ("en", 1318, 708, "Snezhnaya", "l"),
                    ("en", 1318, 770, "Teyvat", "l"), ("en", 1318, 834, "Version 7.3", "l")]),
    (42.80, 46.80, [("role", 945, 148, "旅　人", "l"), ("en", 1290, 148, "The Traveler", "l"),
                    ("role", 945, 285, "相　棒", "l"), ("en", 1290, 285, "Paimon", "l"),
                    ("role", 310, 698, "物　語", "l"), ("en", 655, 698, "Archon Quest", "l"),
                    ("role", 310, 806, "決　戦", "l"), ("en", 655, 806, "Snezhnaya & Teyvat", "l")]),
    (55.00, 58.50, [("role", 700, 540, "旅人の片割れ", "l"), ("en", 1010, 540, "The Lost Twin & ASMODAY", "l")]),
    (59.00, 62.60, [("role", 330, 162, "ファデュイ執行官", "l"), ("en", 330, 222, "TARTAGLIA", "l"),
                    ("role", 865, 615, "天　理", "l"), ("en", 865, 672, "THE HEAVENLY PRINCIPLES", "l"),
                    ("role", 865, 752, "最終決戦", "l"), ("en", 865, 808, "#TeyvatVSPhanes", "l")]),
    (62.90, 67.60, [("role", 955, 285, "オープニングテーマ", "c"), ("name", 955, 393, "「again」", "c"),
                    ("name", 955, 488, "YUI", "c"), ("role", 925, 592, "作詞：YUI", "c"), ("role", 925, 652, "作曲：YUI", "c"),
                    ("role", 1035, 714, "編曲：HISASHI KONDO", "c"), ("sub", 965, 780, "（STUDIOSEVEN Recordings）", "c")]),
    (69.90, 72.80, [("role", 405, 328, "氷神の犠牲", "l"), ("en", 405, 392, "Anastasya", "l"),
                    ("en", 405, 456, "gives everything", "l"), ("en", 405, 520, "for", "l"), ("en", 405, 584, "Snezhnaya", "l")]),
    (76.90, 81.60, [("role", 560, 532, "物語は続く", "l"), ("en", 860, 532, "The story doesn't end with Snezhnaya", "l")]),
    (83.80, 86.40, [("role", 580, 768, "映像編集", "l"), ("en", 920, 768, "AbamKamil Gaming", "l")]),
    # final block: shifted into the left half (the right half carries the download / code end card)
    (87.00, 91.09, [("role", 505, 270, "製　作", "c"), ("en", 505, 340, "HoYoverse", "c"),
                    ("en", 505, 410, "原神 Genshin Impact", "c"), ("en", 505, 472, "Version 7.3", "c"),
                    ("en", 505, 534, "「The World She Loves」", "c"), ("name", 505, 632, "OUT NOW", "c"),
                    ("url", 505, 760, "#GenshinImpact", "c")]),
]
