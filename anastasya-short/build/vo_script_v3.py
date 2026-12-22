"""Skrip voiceover Video 3 (BM + terjemahan English) untuk review developer -> docs/*.pdf"""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

OUT = sys.argv[1] if len(sys.argv) > 1 else "docs/Anastasya_Video3_VO_Script.pdf"
ACC = colors.HexColor("#3b6fd8"); DARK = colors.HexColor("#1b1f2a"); GREY = colors.HexColor("#6b7280")
H = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=DARK)
SUB = ParagraphStyle("s", fontName="Helvetica", fontSize=10, leading=14, textColor=GREY)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=ACC, spaceBefore=5, spaceAfter=2)
B = ParagraphStyle("b", fontName="Helvetica", fontSize=8, leading=10, textColor=DARK)
BI = ParagraphStyle("bi", parent=B, fontName="Helvetica-Oblique", textColor=colors.HexColor("#374151"))
TH = ParagraphStyle("th", parent=B, fontName="Helvetica-Bold", textColor=colors.white)

ROWS = [
    ("0:00 - 0:06", "Hook: burst mod DPS full screen, nombor 541207 DAMAGE. Kad CRIT DMG +48% keluar ikut sebutan; 610838 slow-mo + vine boom", "Damage Tsaritsa kecik? Trick lokap ni, Crit korang naik 48 peratus.", "Is your Tsaritsa's damage low? With this cage trick, your Crit goes up by 48 percent."),
    ("0:06 - 0:11", "Muka masuk. Kotak highlight: DPS kunci team, Tsaritsa dalam lokap", "Dua mode. Satu kunci team, satu dia masuk lokap. Mula support.", "Two modes. One locks the team, one puts her in the cage. Let's start with support."),
    ("0:11 - 0:25", "MOD SUPPORT: Tap E, crown ikut watak on-field (arrow dari atas), burst support, Tsaritsa dalam lokap, nuke + vine boom", "Tap E, dia keluarkan crown, ikut siapa on-field. Lepas burst, swap dia keluar, dia masuk lokap. Tapi semua teammate dapat Crit Damage sampai 16 peratus. Bila dia bebas, swap balik, terus nuke!", "Tap E and she summons a crown that follows whoever is on-field. After her burst, swap her out and she goes into the cage, but every teammate gets up to 16% Crit DMG. When she's free, swap back and nuke right away!"),
    ("0:25 - 0:38", "MOD DPS: Hold E, jalan atas air, burst DPS, kotak \"3 TEAMMATE DALAM LOKAP\", 5 normal attack, special skill 3 kali", "Tapi mode DPS dia lagi gila. Hold E, dia jalan atas air. Burst dia, tiga-tiga teammate masuk lokap, dia curi buff dorang, Crit Damage dia naik 48 peratus. Lima normal attack lepaskan dorang, lepas tu special skill tiga kali.", "But her DPS mode is even crazier. Hold E and she walks on water. Her burst puts all three teammates in the cage and she steals their buffs: her Crit DMG goes up by 48%. Five normal attacks release them, then use her special skill three times."),
    ("0:38 - 0:50", "Cheat sheet \"SCREENSHOT NI\", background gameplay blur (burst support, kemudian burst DPS)", "So korang patut main yang mana? Senang, screenshot ni. Kalau nak dia on-field, main DPS, naikkan skill dulu. Nak character lain on-field, main support, naikkan burst dulu. Tapi attack wajib 2000.", "So which one should you play? Easy, screenshot this. Want her on-field? Play DPS and level her skill first. Want someone else on-field? Play support and level her burst first. Either way, you need 2000 ATK."),
    ("0:50 - 0:57", "Kad CTA: komen, \"LINK DI BIO\", follow", "So korang main dia DPS ke support? Komen dekat bawah. Link download dekat bio. Follow!", "So do you play her as DPS or support? Comment below. The download link is in my bio. Follow!"),
]

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=14*mm, rightMargin=14*mm, topMargin=9*mm, bottomMargin=8*mm,
                        title="Anastasya (Tsaritsa) - Video 3 Voiceover Script", author="AbamKamil Gaming")
st = [Paragraph("Skrip Voiceover - Video 3", H),
      Paragraph("Anastasya (Tsaritsa): DPS ke Support? &nbsp;|&nbsp; AbamKamil Gaming &nbsp;|&nbsp; TikTok 9:16 &nbsp;|&nbsp; 0:57", SUB),
      Spacer(1, 6),
      Paragraph("Ringkasan / Summary", H2),
      Paragraph("Panduan pantas dua mode Anastasya (Tsaritsa) dalam Bahasa Melayu. Hook dibuka terus dengan burst mod DPS dan nombor damage besar, kemudian menerangkan mod support (Tap E: crown, Tsaritsa masuk lokap, teammate dapat sehingga 16% Crit DMG) dan mod DPS (Hold E: 3 teammate masuk lokap, Tsaritsa dapat +48% Crit DMG). Ditutup dengan cheat sheet untuk di-screenshot (talent dan 2000 ATK), CTA komen, link download di bio dan follow.", B),
      Paragraph("A quick Malay-language guide to Anastasya (Tsaritsa)'s two modes. The hook opens straight on her DPS-mode burst and a big damage number. It then explains support mode (Tap E: her crown, Tsaritsa goes into the cage, teammates get up to 16% Crit DMG) and DPS mode (Hold E: three teammates go into the cage, Tsaritsa gets +48% Crit DMG). It ends with a screenshot-ready cheat sheet (talent priority and 2000 ATK), a comment CTA, the download link in bio and a follow.", BI),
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
       Paragraph("""Tsaritsa DPS ke support? Dua-dua boleh, kalau korang tahu trick lokap ni.<br/>Support: Tap E, burst, swap keluar. Teammate dapat Crit DMG sampai 16%.<br/>DPS: Hold E, burst, 3 teammate masuk lokap. Crit DMG Tsaritsa naik 48%.<br/>Screenshot cheat sheet hujung video! Korang main dia DPS ke support? Komen bawah.<br/>Download Genshin Impact: link di bio<br/>Primogem code: LRZB39F4U84F<br/>#GenshinImpact #TeyvatVSPhanes #TeamCryoArchon #Tsaritsa #GenshinHelp""", B),
       Paragraph("""Tsaritsa: DPS or support? She can do both if you know this cage trick. Support: Tap E, burst, swap out, and teammates get up to 16% Crit DMG. DPS: Hold E, burst, and three teammates go into the cage while Tsaritsa gets +48% Crit DMG. Screenshot the cheat sheet at the end! Do you play her as DPS or support? Comment below.""", BI),
       Paragraph("Nota / Notes", H2),
       Paragraph("- Primogem code (LRZB39F4U84F) dalam caption. Dedicated link (https://hoyo.link/nWYmJBCWf) diletakkan dalam bio TikTok.<br/>"
                 "- Fakta kit: mod support (Tap E) memberi teammate sehingga 16% Crit DMG semasa Tsaritsa dalam lokap; mod DPS (Hold E) mengunci 3 teammate dan memberi Tsaritsa +48% Crit DMG; 2000 ATK untuk buff Stellar penuh.<br/>"
                 "- Video ini Part 3 daripada siri 3 video yang diluluskan agensi: Part 1 showcase, Part 2 build + team, Part 3 main DPS atau support.", B)]
doc.build(st)
print(OUT)
