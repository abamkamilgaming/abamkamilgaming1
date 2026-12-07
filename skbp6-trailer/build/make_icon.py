"""Original stand-in for the console mark: an upright "P" with a "5" lying flat in
perspective at its foot (a nod to "PS5.5"). Writes a white RGBA icon.
usage: make_icon.py out.png"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
S = 1200
out = sys.argv[1]

# upright P
p = Image.new('L', (S, S), 0); d = ImageDraw.Draw(p)
d.rectangle([470, 90, 600, 940], fill=255)                       # stem
d.rounded_rectangle([470, 90, 860, 560], radius=235, fill=255)   # bowl
d.rounded_rectangle([600, 215, 730, 435], radius=110, fill=0)    # counter
d.rectangle([470, 215, 600, 940], fill=255)

# "5" lying flat: render, then perspective-squash it onto the floor
five = Image.new('L', (S, S), 0)
f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', 900)
ImageDraw.Draw(five).text((S / 2, S / 2), '5', font=f, fill=255, anchor='mm')
bb = five.getbbox(); five = five.crop(bb)
w, h = five.size
# target quad (tl, tr, br, bl) on the floor: far edge narrow, near edge wide
dst = [(470, 770), (1010, 770), (1170, 1010), (380, 1010)]
src = [(0, 0), (w, 0), (w, h), (0, h)]
A = []; B = []
for (x, y), (u, v) in zip(dst, src):
    A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
    A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
coef = np.linalg.solve(np.array(A, float), np.array(B, float))
flat = five.transform((S, S), Image.PERSPECTIVE, tuple(coef), Image.BICUBIC)

# a thin gap where the stem crosses the 5, so the two read as separate pieces
gap = Image.new('L', (S, S), 0); ImageDraw.Draw(gap).rectangle([450, 740, 625, 960], fill=255)
flat = Image.fromarray(np.where(np.array(gap) > 0, 0, np.array(flat)).astype(np.uint8))
stem_front = Image.new('L', (S, S), 0); ImageDraw.Draw(stem_front).rectangle([470, 740, 600, 940], fill=255)
# a matching left wing so the mark keeps the classic wide footprint
wing = Image.new('L', (S, S), 0); ImageDraw.Draw(wing).polygon([(430, 880), (450, 880), (450, 960), (40, 960), (150, 900)], fill=255)
a = np.maximum(np.maximum(np.array(p), np.array(flat)), np.array(stem_front)); a = np.maximum(a, np.array(wing))
img = Image.new('RGBA', (S, S), (255, 255, 255, 0))
img.putalpha(Image.fromarray(a.astype(np.uint8)))
img = img.crop(img.getbbox())
img.save(out)
print(out, img.size)
