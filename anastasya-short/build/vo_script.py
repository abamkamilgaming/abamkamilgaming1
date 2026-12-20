"""Skrip voiceover Video 1 (BM + terjemahan English) untuk review developer -> docs/*.pdf"""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

OUT = sys.argv[1] if len(sys.argv) > 1 else "docs/Anastasya_Video1_VO_Script.pdf"
ACC = colors.HexColor("#3b6fd8"); DARK = colors.HexColor("#1b1f2a"); GREY = colors.HexColor("#6b7280")
H = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=DARK)
SUB = ParagraphStyle("s", fontName="Helvetica", fontSize=10, leading=14, textColor=GREY)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=ACC, spaceBefore=7, spaceAfter=3)
B = ParagraphStyle("b", fontName="Helvetica", fontSize=8.5, leading=11, textColor=DARK)
BI = ParagraphStyle("bi", parent=B, fontName="Helvetica-Oblique", textColor=colors.HexColor("#374151"))
TH = ParagraphStyle("th", parent=B, fontName="Helvetica-Bold", textColor=colors.white)

ROWS = [
    ("0:00 - 0:02", "Hook: \"SELEPAS 6 TAHUN... TSARITSA DAH PLAYABLE!\" Close-up Tsaritsa", "6 tahun guys...", "Six years, guys..."),
    ("0:02 - 0:05", "Close-up Tsaritsa", "Kita tunggu dia. She's right in front of us.", "We waited for her. She's right in front of us."),
    ("0:05 - 0:10", "Label 1: IDLE ANIMATION (Tsaritsa di singgahsana)", "Ya Allah... absolute cinema. Dekat throne dia... bercahaya weh.", "Oh my God... absolute cinema. On her throne... she's glowing!"),
    ("0:10 - 0:14", "Label 2: CHARGE ATTACK + inset rujukan Iron Man (1 saat)", "Aura accumulating at the tips of the arrow... Iron Man!", "Aura accumulating at the tips of the arrow... just like Iron Man!"),
    ("0:14 - 0:19", "Label 3: SUPPORT MODE - TAP E", "Ini aku rasa mode support ni. Nampak jadi polearm, gila.", "I think this is her support mode. The bow turns into a polearm, insane."),
    ("0:19 - 0:21", "Label 4: DPS MODE - HOLD E", "Ya, hold skill, DPS mode.", "Yes, hold the skill for DPS mode."),
    ("0:21 - 0:23", "Bubble live chat: \"Pull now or after Archon?\"", "Pull now or after Archon? Pull now.", "Pull now or after the Archon? Pull now."),
    ("0:23 - 0:31", "Label 5: ELEMENTAL BURST - animasi burst penuh + reaksi muka sebelum & selepas", "Elemental burst... [animasi burst, bunyi game] ... Wah... wah, wah!", "Elemental burst... [burst animation, game audio] ... Wow... wow, wow!"),
    ("0:31 - 0:37", "Scene team: Tsaritsa (main), Danica (sustain), Alyosha (ganti Danica)", "Sebabnya Tsaritsa ni dia perlukan sustain, which is Danica. Kalau kau tak ada Danica, pakai lah Alyosha ke.", "Because Tsaritsa needs a sustain unit, which is Danica. If you don't have Danica, you can use Alyosha instead."),
    ("0:37 - 0:40", "Gameplay team + sticker \"S TIER\"", "This is S tier already. S tier, HoYo!", "This is S tier already. S tier, HoYo!"),
    ("0:40 - 0:47", "CTA (green screen). Sticker \"PULL ATAU SKIP? KOMEN BAWAH\", kad Part 2", "Korang pull ke? Korang skip? Komen dekat bawah. Part 2 aku buat full guide. Follow!", "Are you pulling or skipping? Comment below. In Part 2 I'll make a full guide. Follow!"),
]

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=14*mm, rightMargin=14*mm, topMargin=11*mm, bottomMargin=10*mm,
                        title="Anastasya (Tsaritsa) - Video 1 Voiceover Script", author="AbamKamil Gaming")
st = [Paragraph("Skrip Voiceover - Video 1", H),
      Paragraph("Anastasya (Tsaritsa) First Impression &nbsp;|&nbsp; AbamKamil Gaming &nbsp;|&nbsp; TikTok 9:16 &nbsp;|&nbsp; 0:47", SUB),
      Spacer(1, 6),
      Paragraph("Ringkasan / Summary", H2),
      Paragraph("Video reaksi dan showcase pertama Anastasya (Tsaritsa) dalam Bahasa Melayu: rupa dan idle animation, "
                "charge attack, mod support (tap E) dan mod DPS (hold E), animasi Elemental Burst, serta team dengan sustain. "
                "Ditutup dengan CTA komen dan pengumuman Part 2 (full guide).", B),
      Paragraph("A Malay-language first-impression and showcase of Anastasya (Tsaritsa): appearance and idle animation, "
                "charged attack, support mode (tap E) and main DPS mode (hold E), the Elemental Burst animation, and a team "
                "pairing with a sustain unit. Ends with a comment CTA and a Part 2 (full guide) teaser.", BI),
      Paragraph("Skrip / Script", H2)]

data = [[Paragraph(x, TH) for x in ("Masa", "Visual", "VO (Bahasa Melayu)", "English translation")]]
for t, v, bm, en in ROWS:
    data.append([Paragraph(t, B), Paragraph(v, B), Paragraph(bm, B), Paragraph(en, BI)])
tb = Table(data, colWidths=[20*mm, 46*mm, 58*mm, 58*mm], repeatRows=1)
tb.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), ACC), ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f1f5fb")]),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#d5dbe6")),
    ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
st += [tb, Paragraph("Caption cadangan / Suggested post caption", H2),
       Paragraph("6 tahun tunggu... akhirnya Tsaritsa PLAYABLE! Bow bertukar jadi polearm, support boleh, DPS pun boleh. "
                 "Burst dia? Absolute cinema.<br/>Korang PULL ke SKIP? Teammate mana korang tak ada? Komen bawah, "
                 "Part 2 aku jawab dengan full guide build + team.<br/>Download: link di bio<br/>Primogem code: LRZB39F4U84F<br/>"
                 "#GenshinImpact #TeyvatVSPhanes #TeamCryoArchon #Tsaritsa #Anastasya #GenshinMalaysia", B),
       Paragraph("6 years of waiting... Tsaritsa is finally PLAYABLE! Her bow turns into a polearm; she can be a support or a main DPS. "
                 "Her burst? Absolute cinema. Are you pulling or skipping? Which teammate are you missing? Comment below - "
                 "Part 2 answers with a full build and team guide.", BI),
       Paragraph("Nota / Notes", H2),
       Paragraph("- Primogem code (LRZB39F4U84F) dalam caption. Dedicated link (https://hoyo.link/nWYmJBCWf) diletakkan dalam bio TikTok.<br/>"
                 "- Masa 0:23 - 0:31: suara kreator diperlahankan semasa animasi burst; yang kedengaran ialah bunyi game.<br/>"
                 "- 0:10 - 0:14 mengandungi klip rujukan Iron Man selama kira-kira 1 saat (parodi / rujukan).", B)]
doc.build(st)
print(OUT)
