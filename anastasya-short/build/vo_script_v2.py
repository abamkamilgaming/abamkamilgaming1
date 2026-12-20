"""Skrip voiceover Video 2 (BM + terjemahan English) untuk review developer -> docs/*.pdf"""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

OUT = sys.argv[1] if len(sys.argv) > 1 else "docs/Anastasya_Video2_VO_Script.pdf"
ACC = colors.HexColor("#3b6fd8"); DARK = colors.HexColor("#1b1f2a"); GREY = colors.HexColor("#6b7280")
H = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=DARK)
SUB = ParagraphStyle("s", fontName="Helvetica", fontSize=10, leading=14, textColor=GREY)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=ACC, spaceBefore=5, spaceAfter=2)
B = ParagraphStyle("b", fontName="Helvetica", fontSize=8, leading=10, textColor=DARK)
BI = ParagraphStyle("bi", parent=B, fontName="Helvetica-Oblique", textColor=colors.HexColor("#374151"))
TH = ParagraphStyle("th", parent=B, fontName="Helvetica-Bold", textColor=colors.white)

ROWS = [
    ("0:00 - 0:03", "Hook POV: \"DAH PULL TSARITSA... TAPI TAK ADA TEAM SULTAN DIA\". Grid 4 watak, Danica & Mitya dipangkah", "Korang dah ada Tsaritsa, tapi tak ada Danica, tak ada Mitya...", "You've got Tsaritsa, but no Danica, no Mitya..."),
    ("0:03 - 0:05", "Pengganti muncul bawah setiap watak (Alyosha, Diona, Yae Miko, Sucrose, Qiqi)", "So tenang, tenang.", "So relax, relax."),
    ("0:05 - 0:10", "BUILD TSARITSA: kad Silverdawn (weapon signature), Epochal Advent (artifact), alternatif Disenchantment in Deep Shadow", "Build dia senang. Weapon Silverdawn, artifact Epochal Advent!", "Her build is simple. Weapon: Silverdawn. Artifact: Epochal Advent!"),
    ("0:10 - 0:15", "TEAM SULTAN - Stellar Conduct", "Ini untuk team sultan, team premium: Tsaritsa dan Danica, Mitya, Odette.", "This is the whale team, the premium team: Tsaritsa with Danica, Mitya and Odette."),
    ("0:15 - 0:19", "TAK ADA DANICA? Danica -> Alyosha -> Diona + gameplay", "Tak ada Danica? Alyosha. Alyosha boleh regen HP, dia boleh buff attack. Tak ada juga Alyosha? Diona.", "No Danica? Alyosha. Alyosha can regenerate HP and buff ATK. No Alyosha either? Diona."),
    ("0:19 - 0:23", "TAK ADA MITYA? Mitya -> Yae Miko -> Sucrose + gameplay", "Kalau tak ada Mitya, Yae Miko. Tak ada juga Yae Miko? Pakai Sucrose je la bro.", "If you don't have Mitya, Yae Miko. No Yae Miko either? Just use Sucrose, bro."),
    ("0:23 - 0:28", "TAK ADA ODETTE? Odette -> Qiqi + gameplay", "Takde Odette, pakai Qiqi. Qiqi dia boleh apply Cryo dan dia boleh buff Stellar Conduct.", "No Odette? Use Qiqi. Qiqi applies Cryo and can buff Stellar Conduct."),
    ("0:28 - 0:34", "TEAM F2P - Stellar Swirl. Gameplay Sucrose + label STELLAR SWIRL", "Confirm kau ada yang ini: Tsaritsa, Alyosha, Qiqi, Sucrose. Murah tapi kuat.", "You definitely have these: Tsaritsa, Alyosha, Qiqi, Sucrose. Cheap but strong."),
    ("0:34 - 0:38", "Cheat sheet \"SCREENSHOT NI\" - semua team + pengganti", "Screenshot yang ini. Teammate mana yang korang tak ada? Comment dekat bawah, biar aku pilihkan.", "Screenshot this. Which teammate are you missing? Comment below and I'll pick for you."),
    ("0:38 - 0:40", "Sticker \"LINK DI BIO\"", "Link download ada dekat bio.", "The download link is in my bio."),
    ("0:40 - 0:45", "Kad CTA: Part 3 - Tsaritsa DPS ke support?", "Part 3, aku akan jawab: DPS atau support? Follow!", "In Part 3 I'll answer: DPS or support? Follow!"),
]

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=14*mm, rightMargin=14*mm, topMargin=9*mm, bottomMargin=8*mm,
                        title="Anastasya (Tsaritsa) - Video 2 Voiceover Script", author="AbamKamil Gaming")
st = [Paragraph("Skrip Voiceover - Video 2", H),
      Paragraph("Anastasya (Tsaritsa) Build + Team Guide &nbsp;|&nbsp; AbamKamil Gaming &nbsp;|&nbsp; TikTok 9:16 &nbsp;|&nbsp; 0:45", SUB),
      Spacer(1, 6),
      Paragraph("Ringkasan / Summary", H2),
      Paragraph("Panduan build dan team Anastasya (Tsaritsa) dalam Bahasa Melayu, dibina atas masalah utama pemain: tak ada teammate premium. Video menunjukkan weapon dan artifact, team premium Stellar Conduct (Danica), pengganti bagi setiap watak, dan team F2P Stellar Swirl (Sucrose). Ditutup dengan cheat sheet untuk di-screenshot, CTA komen, link download di bio dan teaser Part 3 (DPS atau support).", B),
      Paragraph("A Malay-language Anastasya (Tsaritsa) build and team guide built around players' main problem: missing premium teammates. It covers her weapon and artifacts, the premium Stellar Conduct team (Danica), a substitute for every teammate, and the F2P Stellar Swirl team (Sucrose). It ends with a screenshot-ready cheat sheet, a comment CTA, the download link in bio and a Part 3 teaser (DPS or support).", BI),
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
       Paragraph("""Dah pull Tsaritsa tapi takde Danica, Mitya atau Odette? Tenang. Ni full build + team Tsaritsa, siap dengan pengganti untuk setiap watak.<br/>Weapon: Silverdawn | Artifact: Epochal Advent<br/>Team Sultan (Stellar Conduct): Tsaritsa, Danica, Mitya, Odette<br/>Team F2P (Stellar Swirl): Tsaritsa, Alyosha, Qiqi, Sucrose<br/>Screenshot cheat sheet hujung video! Teammate mana korang takde? Komen bawah, aku pilihkan.<br/>Download: link di bio<br/>Primogem code: LRZB39F4U84F<br/>#GenshinImpact #TeyvatVSPhanes #TeamCryoArchon #Tsaritsa #TsaritsaBuild #TsaritsaTeam #GenshinMalaysia""", B),
       Paragraph("""Pulled Tsaritsa but missing Danica, Mitya or Odette? Relax. Here's the full Tsaritsa build and team guide, with a substitute for every teammate. Weapon: Silverdawn | Artifacts: Epochal Advent. Premium team (Stellar Conduct): Tsaritsa, Danica, Mitya, Odette. F2P team (Stellar Swirl): Tsaritsa, Alyosha, Qiqi, Sucrose. Screenshot the cheat sheet at the end! Which teammate are you missing? Comment and I'll pick for you.""", BI),
       Paragraph("Nota / Notes", H2),
       Paragraph("- Primogem code (LRZB39F4U84F) dalam caption. Dedicated link (https://hoyo.link/nWYmJBCWf) diletakkan dalam bio TikTok.<br/>"
                 "- Fakta build dan team: weapon signature Silverdawn, artifact Epochal Advent (alternatif: Disenchantment in Deep Shadow). "
                 "Team Stellar Conduct berpusat pada Danica; team Stellar Swirl berpusat pada Sucrose (Viridescent Venerer, swirl Cryo).<br/>"
                 "- Video ini Part 2 daripada siri 3 video yang diluluskan agensi: Part 1 showcase, Part 2 build + team, Part 3 main DPS atau support.", B)]
doc.build(st)
print(OUT)
