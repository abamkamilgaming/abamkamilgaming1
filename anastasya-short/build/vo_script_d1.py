"""Skrip voiceover Danica Video 1 (BM + terjemahan English) untuk review developer -> docs/*.pdf"""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

OUT = sys.argv[1] if len(sys.argv) > 1 else "docs/Danica_Video1_VO_Script.pdf"
ACC = colors.HexColor("#3b6fd8"); DARK = colors.HexColor("#1b1f2a"); GREY = colors.HexColor("#6b7280")
H = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=DARK)
SUB = ParagraphStyle("s", fontName="Helvetica", fontSize=10, leading=14, textColor=GREY)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=ACC, spaceBefore=5, spaceAfter=2)
B = ParagraphStyle("b", fontName="Helvetica", fontSize=8, leading=10, textColor=DARK)
BI = ParagraphStyle("bi", parent=B, fontName="Helvetica-Oblique", textColor=colors.HexColor("#374151"))
TH = ParagraphStyle("th", parent=B, fontName="Helvetica-Bold", textColor=colors.white)

ROWS = [
    ("0:00 - 0:03", "Hook: gameplay Danica mod DPS full screen. Teks \"DANICA: TEKAN SKILL 2 KALI?\", pil SKILL ISSUE + vine boom", "Danica. Tekan skill dua kali? ... Skill issue.", "Danica. Pressing her skill twice? ... Skill issue."),
    ("0:03 - 0:11", "Muka masuk. Subtitle SEKALI JE, kad RES SHRED -30%. Close-up burst Danica", "Sekali je. Resist musuh turun 30 peratus. Lepas tu ada satu swap rahsia yang ramai tak tahu. Empat step je.", "Just once. Enemy RES drops by 30 percent. Then there's a secret swap most people don't know about. Just four steps."),
    ("0:11 - 0:25", "STEP 1: anchor jatuh, skrin talent dengan kotak \"RES SHRED -30%\", mod DPS, meme \"Haa, skill issue kan?\"", "Step satu. Tap skill sekali je, dia keluarkan anchor. Dalam team Tsaritsa, resist Cryo dengan Electro turun 30%. Tekan dua kali, dia masuk mode DPS. Haa, skill issue kan?", "Step one. Tap her skill just once and she drops an anchor. In a Tsaritsa team, Cryo and Electro RES drop by 30%. Press it twice and she switches to DPS mode. See? Skill issue."),
    ("0:25 - 0:33", "STEP 2: swap keluar, Danica smack dari luar (nombor pink)", "Step dua. Terus swap keluar. Setiap kali teammate serang, Danica smack dari luar.", "Step two. Swap her out right away. Every time a teammate attacks, Danica smacks from off-field."),
    ("0:33 - 0:42", "STEP 3: slow-mo, kotak \"PORTRAIT MENYALA\" pada HUD, special swap", "Haa, ini swap rahsia dia. Tengok portrait dia. Lepas dua kali smack, portrait dia menyala. Swap masuk, dapat shield, skill pun refresh.", "Here's her secret swap. Watch her portrait. After two smacks, her portrait lights up. Swap her in to get a shield, and her skill refreshes too."),
    ("0:42 - 0:52", "STEP 4: burst Danica, sticker \"ATK NAIK SATU TEAM\", burst Tsaritsa, \"BOOF!\" nombor 194,433 slow-mo + vine boom", "Last, paling penting, Danica keluarkan burst dia. Lepas tu team attack semua naik. Swap dengan Tsaritsa, Tsaritsa pun BOOF! Nuke dengan burst Tsaritsa.", "Last and most important: Danica uses her burst, and the whole team's ATK goes up. Swap to Tsaritsa and BOOF! Nuke with Tsaritsa's burst."),
    ("0:52 - 1:00", "Cheat sheet \"SCREENSHOT NI\", background gameplay blur: 4 step + ER 180% / 250%", "Energy Recharge 180% kalau ada dua Electro, 250% kalau dia seorang je Electro. Screenshot ni.", "Energy Recharge: 180% if you have two Electro characters, 250% if she's your only Electro. Screenshot this."),
    ("1:00 - 1:10", "Sticker \"PULL ATAU SIMPAN? KOMEN BAWAH\", Danica open world, \"LINK DI BIO\", kad follow \"Part 2: build Danica\"", "Korang dah pull Danica ke tengah simpan primo? Komen dekat bawah. Part 2, aku spill build dia. Link download dekat bio.", "Have you pulled Danica or are you saving primos? Comment below. In Part 2 I'll spill her build. Download link in bio."),
]

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=14*mm, rightMargin=14*mm, topMargin=9*mm, bottomMargin=8*mm,
                        title="Danica - Video 1 (How to Play) Voiceover Script", author="AbamKamil Gaming")
st = [Paragraph("Skrip Voiceover - Danica Video 1", H),
      Paragraph("Danica: Cara Main (How to Play) &nbsp;|&nbsp; AbamKamil Gaming &nbsp;|&nbsp; TikTok 9:16 &nbsp;|&nbsp; 1:10", SUB),
      Spacer(1, 6),
      Paragraph("Ringkasan / Summary", H2),
      Paragraph("Panduan cara main Danica sebagai support dalam team Snezhnaya, dalam Bahasa Melayu. Hook \"tekan skill dua kali? skill issue\" membetulkan salah faham biasa: tap E sekali je untuk res shred 30% (Cryo + Electro) dengan Anastasya dalam Stellar-Conduct. Kemudian 4 langkah: tap E, swap keluar (Danica smack dari luar), swap rahsia bila portrait menyala (shield + skill refresh), burst Danica (ATK satu team naik) lalu swap Tsaritsa untuk nuke. Ditutup dengan cheat sheet ER, CTA komen, link download di bio dan follow untuk Part 2 (build).", B),
      Paragraph("A Malay-language guide to playing Danica as a support in a Snezhnaya team. The \"press skill twice? skill issue\" hook corrects a common mistake: tap E just once for a 30% RES shred (Cryo + Electro) with Anastasya in Stellar-Conduct. Then four steps: tap E, swap out (Danica smacks from off-field), the secret swap when her portrait lights up (shield + skill refresh), and Danica's burst (team-wide ATK up) before swapping to Tsaritsa to nuke. It ends with an ER cheat sheet, a comment CTA, the download link in bio and a follow for Part 2 (build).", BI),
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
       Paragraph("""Genshin Impact Danica guide: korang tekan skill dua kali? Skill issue.<br/>Tap E SEKALI je, res Cryo + Electro musuh turun 30% dalam team Tsaritsa.<br/>4 step main Danica support + swap rahsia yang ramai tak tahu. Screenshot cheat sheet hujung video!<br/>Dah pull Danica ke simpan primo? Komen bawah. Part 2: build Danica, follow supaya tak terlepas.<br/>Download Genshin Impact: link di bio<br/>Primogem code: LRZB39F4U84F<br/>#GenshinImpact #TeyvatVSPhanes #TeamCryoArchon #Danica #DanicaGuide""", B),
       Paragraph("""Genshin Impact Danica guide: do you press her skill twice? Skill issue. Tap E just ONCE and enemy Cryo + Electro RES drops 30% in a Tsaritsa team. Four steps to play Danica as a support, plus a secret swap most people miss. Screenshot the cheat sheet at the end! Pulled Danica or saving primos? Comment below. Part 2 is her build, so follow so you don't miss it.""", BI),
       Paragraph("Nota / Notes", H2),
       Paragraph("- Primogem code (LRZB39F4U84F) dalam caption. Dedicated hoyo.link baru untuk video ini diletakkan dalam bio TikTok.<br/>"
                 "- Fakta kit (disahkan dari skrin talent dalam game): Storm Anchor kurangkan Electro RES 15%; Stellar-Conduct tambah 15% Electro RES dan kurangkan Cryo RES 30%. Portrait menyala selepas 2 smack: swap masuk untuk shield + skill refresh. ER 180% (2 Electro) / 250% (Danica satu-satunya Electro).<br/>"
                 "- Content Angle 3 (Danica): Video 1 cara main (ini), Video 2 build + idle showcase. Caption dibuka dengan frasa \\"Genshin Impact Danica guide\\". Hashtag #Danica #DanicaGuide mengikut carian yang masih naik dalam TikTok Search: genshin impact danica 301K, genshin danica 290K, genshin impact danica guide 52.4K.", B)]
doc.build(st)
print(OUT)
