"""Preview sheet of every explainer scene in a part (snapshot near each scene's end, no render)."""
import re, subprocess, sys, glob, os, shutil
from PIL import Image, ImageDraw, ImageFont
part = sys.argv[1]
html = open(f"{part}/index.html").read()
ts = [0.6]
for m in re.finditer(r'class="clip scene" data-start="([\d.]+)" data-duration="([\d.]+)"', html):
    ts.append(round(float(m.group(1)) + float(m.group(2)) - 0.45, 2))
out = f"/tmp/claude-0/s/101904363674/scratchpad/sheet_{part}"
shutil.rmtree(out, ignore_errors=True)
subprocess.run(["npx", "--yes", "hyperframes@0.9.46", "snapshot", "--at", ",".join(map(str, ts)), "--no-end", "-o", out],
               cwd=part, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
fs = sorted(glob.glob(f"{out}/frame-*.png"))
W, H = 432, 768
sheet = Image.new("RGB", (W * len(fs), H + 50), (12, 10, 14))
d = ImageDraw.Draw(sheet)
try: font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
except Exception: font = None
for i, (f, t) in enumerate(zip(fs, ts)):
    sheet.paste(Image.open(f).convert("RGB").resize((W, H)), (i * W, 50))
    d.text((i * W + 12, 10), ("HOOK" if i == 0 else f"KAD {i}") + f"  {t:.1f}s", fill=(255, 200, 80), font=font)
dst = f"preview/{part}-premium.jpg"
sheet.save(dst, quality=86)
print(dst, len(fs))
