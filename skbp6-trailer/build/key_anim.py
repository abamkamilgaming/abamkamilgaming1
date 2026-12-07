"""Key the background out of the user's animated title videos -> RGBA PNG frames.
mode 'dark': background ~ (30,30,38) charcoal; mode 'green': green screen (6,134,16)."""
import subprocess, sys, numpy as np, os
from PIL import Image
src, mode, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
t0, t1 = float(sys.argv[4]), float(sys.argv[5])
os.makedirs(outdir, exist_ok=True)
W, H = 720, 1280
p = subprocess.Popen(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE)
n = 0
while True:
    b = p.stdout.read(W*H*3)
    if len(b) < W*H*3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
    if mode == 'dark':
        c0 = np.array([30, 30, 38], np.float32)
        d = np.sqrt(((f - c0)**2).sum(-1))
        a = np.clip((d - 14) / 26, 0, 1)
        mx, mn = f.max(-1), f.min(-1)
        smoke = (mx - mn < 18) & (mx < 120)
        a = np.where(smoke, a * 0.45, a)
        yy = np.arange(H)[:, None] / H
        a = a * np.clip((0.70 - yy) / 0.06, 0, 1)   # drop the floor reflection
        # dim purple glow halo -> translucent instead of a solid smudge
        a = np.minimum(a, np.clip((mx - 50) / 90, 0, 1) ** 1.4)
    else:
        c0 = np.array([6, 134, 16], np.float32)
        gd = f[...,1] - np.maximum(f[...,0], f[...,2])
        a = np.clip(1 - (gd - 4) / 18, 0, 1)
        yy = np.arange(H)[:, None] / H
        a = a * np.clip((0.79 - yy) / 0.01, 0, 1)
    a3 = np.maximum(a, 1e-3)[..., None]
    dec = (f - (1 - a)[..., None] * c0) / a3
    w = np.clip((a - 0.35) / 0.4, 0, 1)[..., None]   # decontaminate only solid pixels
    rgb = dec * w + f * (1 - w)
    if mode == 'green':
        rgb[...,1] = np.minimum(rgb[...,1], np.maximum(rgb[...,0], rgb[...,2]) * 1.05 + 8)
    rgb = np.clip(rgb, 0, 255)
    # drop dim, colourless smoke / floor reflection; keep logo, type and sparks
    mx2, mn2 = rgb.max(-1), rgb.min(-1)
    smoky = ((mx2 - mn2) < 50) & (mx2 < 175) & (a < 0.985)
    a = np.where(smoky, a * 0.06, a)
    # dark glow smudges: soft + dim pixels fade out
    soft = a < 0.985
    a = np.where(soft, a * np.clip((mx2 - 60) / 60.0, 0, 1), a)
    # lower area (reflection zone): keep only bright detail (type, date, sparks)
    yy2 = np.linspace(0, 1, a.shape[0])[:, None]
    if mode == 'green':
        # under the logo only the date block is wanted; drop the dim floor reflection there
        # pink glow over green mixes to a grey edge halo: drop dim, colourless pixels even if solid
        halo = ((mx2 - mn2) < 32) & (mx2 < 125)
        a = np.where(halo, a * 0.08, a)
        low = (yy2 > 0.64) & (mx2 < 120)
        a = np.where(low, 0.0, a)
    out = np.dstack([rgb, a * 255]).astype(np.uint8)
    Image.fromarray(out, 'RGBA').save(f'{outdir}/f{n:04d}.png', compress_level=1)
    n += 1
print('frames', n)
