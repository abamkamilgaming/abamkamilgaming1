"""Opening PS5.5 card: replace the console mark + "PS5" on both badges of
assets/img/ps5_card_src.jpg with our own icon (assets/img/pk_icon.png) + "PS5.5".
usage: make_card.py"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np
im = Image.open('assets/img/ps5_card_src.jpg').convert('RGB'); a = np.array(im).astype(int)
icon = Image.open('assets/img/pk_icon.png')
dr = ImageDraw.Draw(im)
f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 21)
NAVY = (24, 32, 72)
for y0, ty0, ty1 in [(1057, 1073, 1088), (1130, 1146, 1161)]:
    bg = tuple(int(v) for v in a[y0 + 8, 360])
    dr.rectangle([289, y0 + 3, 417, y0 + 44], fill=bg)          # clear old mark + wordmark
    ih = 30; iw = round(icon.width * ih / icon.height)
    ic = icon.resize((iw, ih), Image.LANCZOS)
    solid = Image.new('RGB', ic.size, NAVY)
    im.paste(solid, (292, y0 + 9), ic)
    bb = f.getbbox('PS5.5')
    dr.text((292 + iw + 6 - bb[0], ty0 - bb[1]), 'PS5.5', font=f, fill=NAVY)
im.save('assets/img/ps5_card.jpg', quality=95)
print('card ok')
