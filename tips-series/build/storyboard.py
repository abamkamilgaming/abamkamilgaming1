"""Preview storyboard for one part (no render): snapshot the key beats and lay them out with timestamps.
Usage: python3 build/storyboard.py p1   -> preview/p1-storyboard.jpg"""
import json, os, subprocess, sys, glob, re
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parts import PARTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PART = sys.argv[1]
S = PARTS[PART]
WJ = json.load(open(os.path.join(ROOT, "build", f"{PART}_words.json")))
KEEP, DUR, SPEED = WJ["keep"], WJ["dur"], S.get("speed", 1.1)

def rt(src):
    acc = 0.0
    for a, b in KEEP:
        if src < a: return acc / SPEED
        if src <= b: return (acc + src - a) / SPEED
        acc += b - a
    return acc / SPEED

beats = [(0.05, "HOOK")]
for b in S.get("bubbles", []):
    if b[0] is not None: beats.append((rt(b[0]) + 0.6, "BUBBLE"))
    else: beats.append((1.4, "BUBBLE"))
for t in S.get("tags", []): beats.append((max(rt(t[0]), S.get("hook_dur", 2.4) + 0.05) + 0.5, t[2]))
for st in S.get("stickers", []): beats.append((rt(st[0]) + 0.35, st[2].replace("|", " ")))
cta = DUR - S.get("cta_lead", 0.8)
beats.append((cta + 1.0, "CTA")); beats.append((cta + 2.2, "CTA FOLLOWING"))
beats.sort()
merged = []
for t, l in beats:
    if merged and t - merged[-1][0] < 0.45: continue
    merged.append((round(t, 2), l))
beats = merged[:20]

out = os.path.join("/tmp/claude-0/s/101904363674/scratchpad", f"snap_{PART}")
subprocess.run(["npx", "--yes", "hyperframes@0.9.46", "snapshot", "--at", ",".join(str(t) for t, _ in beats), "--no-end", "-o", out],
               cwd=os.path.join(ROOT, PART), check=True, capture_output=True)
frames = sorted(glob.glob(os.path.join(out, "frame-*.png")), key=lambda p: int(re.search(r"frame-(\d+)", p).group(1)))
W, H = 270, 480
cols = 5
rows = (len(frames) + cols - 1) // cols
pad, head = 12, 90
sheet = Image.new("RGB", (cols * (W + pad) + pad, head + rows * (H + 44 + pad) + pad), (14, 16, 26))
d = ImageDraw.Draw(sheet)
try:
    fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    fs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
except OSError:
    fb = fs = ImageFont.load_default()
total = round(cta + 2.8, 1)
d.text((pad, 22), f"{' '.join(S['badge']) if 'badge' in S else 'PART ' + str(S['num'])}  ·  {total}s  ·  9:16  ·  PREVIEW (belum render)", fill=(255, 210, 63), font=fb)
for i, (p, (t, l)) in enumerate(zip(frames, beats)):
    im = Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS)
    x = pad + (i % cols) * (W + pad); y = head + (i // cols) * (H + 44 + pad)
    sheet.paste(im, (x, y))
    d.text((x, y + H + 8), f"{t:5.1f}s  {l[:22]}", fill=(235, 235, 245), font=fs)
os.makedirs(os.path.join(ROOT, "preview"), exist_ok=True)
dst = os.path.join(ROOT, "preview", f"{PART}-storyboard.jpg")
sheet.save(dst, quality=88)
print(dst, len(frames), "frames")
