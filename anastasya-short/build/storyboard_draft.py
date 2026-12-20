"""Draf storyboard Video 1 (reaction Tsaritsa/Anastasya, ~45s) terus dari raw footage, tanpa render.
Usage: python3 build/storyboard_draft.py <raw.mp4> <Montserrat[wght].ttf>  -> preview/storyboard-v1.jpg"""
import os, subprocess, sys, io
from PIL import Image, ImageDraw, ImageFont, ImageFilter

RAW, FONT = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACE_Y0, FACE_Y1, GAME_Y0, GAME_Y1 = 0, 668, 669, 1263

def F(size, wght=850):
    f = ImageFont.truetype(FONT, size)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f

def grab(t):
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", RAW, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                         capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGB")

def face_panel(fr, zoom=1.0):
    h = (FACE_Y1 - FACE_Y0) / zoom; w = h * 1080 / 1000
    cx, cy = 540, (FACE_Y0 + FACE_Y1) / 2 - (60 if zoom > 1 else 0)
    box = (int(cx - w / 2), int(max(0, cy - h / 2)), int(cx + w / 2), int(max(0, cy - h / 2) + h))
    return fr.crop(box).resize((1080, 1000), Image.LANCZOS)

def game_panel(fr, cx):
    h = GAME_Y1 - GAME_Y0; w = h * 1080 / 920
    x0 = int(min(max(cx - w / 2, 0), 1080 - w))
    return fr.crop((x0, GAME_Y0, int(x0 + w), GAME_Y1)).resize((1080, 920), Image.LANCZOS)

def pill(d, xy, text, font, fill, outline=None, fg=(255, 255, 255), pad=(28, 14), anchor_center=True):
    tw, th = d.textbbox((0, 0), text, font=font)[2:]
    x, y = xy
    if anchor_center: x -= (tw + 2 * pad[0]) / 2
    d.rounded_rectangle((x, y, x + tw + 2 * pad[0], y + th + 2 * pad[1]), radius=(th + 2 * pad[1]) / 2, fill=fill,
                        outline=outline, width=4 if outline else 0)
    d.text((x + pad[0], y + pad[1] - 4), text, font=font, fill=fg)
    return x, y, x + tw + 2 * pad[0], y + th + 2 * pad[1]

def outlined(d, xy, text, font, fill, stroke=(0, 0, 0), sw=8):
    d.text(xy, text, font=font, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor="mm")

def sticker(img, text, xy, angle=-8, size=96, fill=(255, 214, 60)):
    f = F(size, 900)
    tmp = Image.new("RGBA", (1000, 300), (0, 0, 0, 0)); td = ImageDraw.Draw(tmp)
    td.text((500, 150), text, font=f, fill=fill, stroke_width=10, stroke_fill=(20, 0, 20), anchor="mm")
    tmp = tmp.rotate(angle, resample=Image.BICUBIC, expand=False)
    img.paste(tmp, (int(xy[0] - 500), int(xy[1] - 150)), tmp)

def divider(img):
    d = ImageDraw.Draw(img)
    for x in range(1080):
        k = x / 1079; c = (255, int(110 - 70 * k), int(30 + 82 * k))
        d.line((x, 997, x, 1003), fill=c)

def badge(d, n, text):
    f = F(40, 800); x, y, x2, y2 = pill(d, (540, 1092), "     " + text, f, (12, 8, 16), outline=(255, 120, 40))
    d.ellipse((x + 14, y + 12, x + 66, y + 64), fill=(255, 110, 30)); d.text((x + 40, y + 38), str(n), font=F(34, 900), fill=(255, 255, 255), anchor="mm")

def caption(d, text):
    outlined(d, (540, 905), text, F(74, 900), (255, 255, 255))

# (output_s, source_s, game_cx, label, extras)
BEATS = [
    (0.0, 169.6, 560, "HOOK · 0s", dict(cap="6 TAHUN...", hook=True)),
    (2.6, 177.0, 600, "HOOK · depan kita", dict(cap="DEPAN KITA", hook=True)),
    (5.3, 88.4, 380, "IDLE", dict(cap="ABSOLUTE CINEMA", badge=(1, "IDLE ANIMATION"))),
    (8.0, 131.0, 470, "IDLE · throne", dict(cap="BERCAHAYA WEH", badge=(1, "IDLE ANIMATION"), stk=("THRONE GLOW", (540, 1420), 6))),
    (10.5, 385.0, 300, "CHARGE ATTACK", dict(cap="AURA PANAH", badge=(2, "CHARGE ATTACK"))),
    (13.3, 399.6, 260, "STICKER", dict(cap="IRON MAN?!", badge=(2, "CHARGE ATTACK"), stk=("IRON MAN?!", (560, 1400), -8))),
    (15.5, 518.0, 350, "MODE 1", dict(cap="MODE SUPPORT", badge=(3, "SUPPORT MODE · TAP E"))),
    (19.5, 589.0, 260, "MODE 2", dict(cap="POWERFUL GILA", badge=(4, "DPS MODE · HOLD E"), stk=("DPS!", (800, 1420), 10))),
    (23.5, 607.0, 520, "BUBBLE LIVE CHAT", dict(cap="PULL NOW!", bubble=("live chat", "Pull now or after Archon?"))),
    (26.5, 634.0, 575, "BURST · meme zoom", dict(cap="WAH WAH WAH", badge=(5, "ELEMENTAL BURST"), zoom=1.25)),
    (30.5, 697.0, 550, "BURST · mekanik", dict(cap="KENA SEAL", badge=(5, "ELEMENTAL BURST"), warn="BURST = TEAM KENA SEAL")),
    (34.5, (1236.0, 644.0), 550, "TEAM", dict(cap="PERLUKAN SUSTAIN", team=True)),
    (38.5, (1255.0, 565.0), 420, "VERDICT", dict(cap="S TIER HOYO", stamp=True)),
    (41.5, (1258.0, 177.0), 600, "CTA", dict(cta=True)),
]

def build(beat):
    t_out, src, cx, label, ex = beat
    fsrc, gsrc = (src, src) if not isinstance(src, tuple) else src
    ff = grab(fsrc); gf = ff if gsrc == fsrc else grab(gsrc)
    img = Image.new("RGB", (1080, 1920), (7, 5, 10))
    img.paste(face_panel(ff, ex.get("zoom", 1.0)), (0, 0))
    img.paste(game_panel(gf, cx), (0, 1000))
    divider(img); d = ImageDraw.Draw(img)
    if ex.get("cap"): caption(d, ex["cap"])
    if ex.get("hook"):
        pill(d, (540, 1060), "TSARITSA DAH PLAYABLE", F(44, 850), (255, 45, 111))
    if ex.get("badge"): badge(d, *ex["badge"])
    if ex.get("stk"): sticker(img, ex["stk"][0], ex["stk"][1], ex["stk"][2])
    if ex.get("bubble"):
        who, q = ex["bubble"]; d.rounded_rectangle((90, 1110, 990, 1290), radius=34, fill=(255, 255, 255))
        d.ellipse((120, 1140, 220, 1240), fill=(255, 110, 30))
        d.text((245, 1140), who, font=F(36, 800), fill=(235, 40, 80)); d.text((245, 1190), q, font=F(40, 700), fill=(20, 20, 30))
        pill(d, (880, 1128), "TANYA", F(26, 800), (255, 45, 111), anchor_center=False, pad=(16, 8))
        sticker(img, "PULL NOW!", (560, 1470), -7)
    if ex.get("warn"):
        pill(d, (540, 1420), "X  " + ex["warn"], F(42, 850), (220, 30, 50))
    if ex.get("team"):
        d.rounded_rectangle((90, 1090, 990, 1560), radius=36, fill=(10, 8, 18), outline=(255, 120, 40), width=4)
        d.text((540, 1140), "TEAM PERLUKAN SUSTAIN", font=F(42, 900), fill=(255, 200, 70), anchor="mm")
        for i, (nm, sub) in enumerate([("TSARITSA", "main"), ("DANICA", "sustain"), ("ALYOSHA", "ganti Danica")]):
            x = 230 + i * 310
            d.ellipse((x - 95, 1190, x + 95, 1380), outline=(120, 200, 255), width=6, fill=(25, 30, 50))
            d.text((x, 1285), nm[0], font=F(90, 900), fill=(200, 230, 255), anchor="mm")
            d.text((x, 1420), nm, font=F(36, 900), fill=(255, 255, 255), anchor="mm")
            d.text((x, 1468), sub, font=F(28, 700), fill=(255, 160, 80), anchor="mm")
    if ex.get("stamp"):
        sticker(img, "S TIER", (540, 1380), -10, size=200, fill=(255, 60, 110))
    if ex.get("cta"):
        d.rounded_rectangle((90, 1090, 990, 1580), radius=40, fill=(10, 8, 18), outline=(255, 45, 111), width=5)
        d.text((540, 1170), "KORANG PULL KE SKIP?", font=F(54, 900), fill=(255, 255, 255), anchor="mm")
        d.text((540, 1240), "komen bawah  +  link download kat caption", font=F(30, 700), fill=(255, 190, 120), anchor="mm")
        d.ellipse((150, 1310, 290, 1450), fill=(255, 110, 30))
        d.text((320, 1345), "AbamKamil Gaming", font=F(44, 900), fill=(255, 255, 255))
        d.text((320, 1400), "Part 2: full guide build + team", font=F(28, 700), fill=(200, 200, 215))
        pill(d, (540, 1480), "+ FOLLOW", F(44, 900), (255, 40, 80))
    return img, t_out, label

def main():
    tiles = [build(b) for b in BEATS]
    os.makedirs(os.path.join(ROOT, "preview"), exist_ok=True)
    tiles[0][0].save(os.path.join(ROOT, "preview", "frame0-hook.jpg"), quality=90)
    W, H, cols, pad, head = 270, 480, 7, 12, 90
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (W + pad) + pad, head + rows * (H + 44 + pad) + pad), (14, 16, 26))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 24), "VIDEO 1 · Reaksi Tsaritsa · ~45s · 9:16 · DRAF STORYBOARD (belum edit/render)", fill=(255, 210, 63), font=F(30, 800))
    for i, (im, t, l) in enumerate(tiles):
        x = pad + (i % cols) * (W + pad); y = head + (i // cols) * (H + 44 + pad)
        sheet.paste(im.resize((W, H), Image.LANCZOS), (x, y))
        d.text((x, y + H + 8), f"{t:4.1f}s  {l}", fill=(235, 235, 245), font=F(18, 700))
    out = os.path.join(ROOT, "preview", "storyboard-v1.jpg"); sheet.save(out, quality=88); print(out)

main()
