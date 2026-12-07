"""Opening logo (first 0.53 s): erase the console mark from the trailer's gradient
frame and put our own icon (assets/img/pk_icon.png) in its place.
usage: make_open_logo.py"""
import subprocess, numpy as np
from PIL import Image, ImageFilter
W, H = 1080, 1920
b = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'assets/clips/ps_logo_src.mp4', '-frames:v', '1',
                    '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
f = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
# the gradient is smooth: rebuild the logo box row by row from its left/right edges
X0, X1, Y0, Y1 = 50, 1030, 570, 1350
clean = f.copy()
L = f[Y0:Y1, X0 - 12:X0].mean(1); R = f[Y0:Y1, X1:X1 + 12].mean(1)
t = np.linspace(0, 1, X1 - X0)[None, :, None]
clean[Y0:Y1, X0:X1] = L[:, None, :] * (1 - t) + R[:, None, :] * t
def blur(x, r): return np.asarray(Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)
# feather the box edge into the original frame
mk = np.zeros((H, W), np.float32); mk[Y0 + 20:Y1 - 20, X0 + 20:X1 - 20] = 255
ms = blur(mk, 14)[..., None] / 255
sm = np.dstack([blur(clean[..., c], 6) for c in range(3)])
clean = f * (1 - ms) + sm * ms
bg = Image.fromarray(np.clip(clean, 0, 255).astype(np.uint8))
icon = Image.open('assets/img/pk_icon.png')
ih = 640; iw = round(icon.width * ih / icon.height)
ic = icon.resize((iw, ih), Image.LANCZOS)
bg.paste(Image.new('RGB', ic.size, (255, 255, 255)), ((W - iw) // 2, 960 - ih // 2), ic)
bg.save('assets/img/open_logo.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', 'assets/img/open_logo.png', '-t', '0.6', '-r', '30',
                '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', 'assets/clips/ps_logo.mp4'], check=True)
print('open logo ok')
