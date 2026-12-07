"""Erase the baked console mark and "PlayStation" wordmark from the end card so our own
"PelikStation" text (compositions/pelik.html) can sit in its place.
Masked normalized-convolution fill: text pixels are replaced by a blur of the
surrounding background, frame by frame (the glow behind keeps changing).
usage: clean_end.py in.mp4 out.mp4"""
import subprocess, sys, numpy as np
from PIL import Image, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
W, H = 1080, 1920
X0, X1, Y0, Y1 = 140, 920, 880, 1050          # console mark + wordmark box
FROM = 45                                       # wordmark wipes in at frame 46
rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                       '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', dst], stdin=subprocess.PIPE)
def blur(a, r):
    return np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)
i = 0
while True:
    b = rd.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
    if i >= FROM:
        pad = 120
        reg = f[Y0 - pad:Y1 + pad, X0 - pad:X1 + pad].astype(np.float32)
        g = reg.mean(-1)
        m = (g > 122).astype(np.uint8) * 255
        m[:pad, :] = 0; m[-pad:, :] = 0; m[:, :pad] = 0; m[:, -pad:] = 0
        m = np.asarray(Image.fromarray(m).filter(ImageFilter.MaxFilter(17))).astype(np.float32) / 255
        keep = 1 - m
        num = np.dstack([blur(np.clip(reg[..., c] * keep, 0, 255).astype(np.uint8), 48) for c in range(3)])
        den = blur((keep * 255).astype(np.uint8), 48)[..., None] / 255
        fill = num / np.maximum(den, 1e-3)
        ms = blur((m * 255).astype(np.uint8), 4)[..., None] / 255
        out = reg * (1 - ms) + fill * ms
        f[Y0 - pad:Y1 + pad, X0 - pad:X1 + pad] = np.clip(out, 0, 255).astype(np.uint8)
    wr.stdin.write(f.tobytes()); i += 1
wr.stdin.close(); wr.wait()
print('frames', i)
