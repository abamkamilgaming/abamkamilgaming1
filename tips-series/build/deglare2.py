"""Stronger, flicker-free glasses de-glare for reaction streams where the screen reflection itself is moving video.
Inside an eye-band ellipse (face detection, smoothed), lens pixels = bright & not skin-red. They are replaced by a
heavily blurred, darkened, *temporally smoothed* version of the lens, plus a little of the original fine detail, so
the moving cutscene pattern on the lenses stops flickering. Skin (red-dominant) and everything outside the band is untouched.
Usage: python3 deglare2.py in.mp4 out.mp4 [A|B]   (in = facecam crop)"""
import subprocess, sys, json
import cv2, numpy as np
CASC = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
src, dst = sys.argv[1], sys.argv[2]
STYLE = sys.argv[3] if len(sys.argv) > 3 else "A"   # A = dark, fully stable lens; B = lighter, more natural clear-grey lens
K = 0.9 if STYLE == "A" else 0.8
info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                                  "-of", "json", src], capture_output=True, text=True).stdout)["streams"][0]
W, H = info["width"], info["height"]
dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", info["r_frame_rate"],
                        "-i", "-", "-vf", "scale=1080:1020:flags=lanczos", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                        "-pix_fmt", "yuv420p", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
sm, i, ema, mema = None, 0, None, None
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    im = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    if i % 3 == 0:
        fs = CASC.detectMultiScale(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 1.15, 5, minSize=(120, 120))
        if len(fs):
            nb = np.array(max(fs, key=lambda r: r[2] * r[3]), np.float32)
            sm = nb if sm is None else sm * 0.7 + nb * 0.3
    i += 1
    if sm is None:
        enc.stdin.write(im.tobytes()); continue
    x, y, fw, fh = sm
    f = im.astype(np.float32); b, g, r = f[..., 0], f[..., 1], f[..., 2]
    band = np.zeros((H, W), np.float32)
    cv2.ellipse(band, (int(x + fw / 2), int(y + fh * 0.40)), (int(fw * 0.60), int(fh * 0.19)), 0, 0, 360, 1.0, -1)
    band = cv2.GaussianBlur(band, (0, 0), fh * 0.03)
    mx = f.max(-1)
    notskin = np.clip((b - r + 10) / 20, 0, 1)            # skin has r >> b
    bright = np.clip((mx - 95) / 45, 0, 1)
    m = notskin * bright * band
    # fill the dark blobs of the reflected video inside each lens: closing with a big kernel, then keep to the band
    ks = max(9, int(fw * 0.12)) | 1
    m = cv2.morphologyEx((m > 0.35).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ks, ks)))
    m = m * (band > 0.5).astype(np.uint8)
    # fill enclosed holes (dark parts of the reflection) per lens
    ff = np.pad(m, 1).copy(); cv2.floodFill(ff, None, (0, 0), 2)
    m = ((ff[1:-1, 1:-1] != 2)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros(n, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] > (fw * fw * 0.004)
    m = keep[lab].astype(np.uint8)
    m = cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 2.5)
    mema = m if mema is None else mema * 0.55 + m * 0.45     # temporal smoothing of the mask
    base = cv2.GaussianBlur(f, (0, 0), 7.0)
    ema = base if ema is None else ema * 0.7 + base * 0.3    # temporal smoothing of the lens tone (kills flicker)
    L = 0.299 * r + 0.587 * g + 0.114 * b
    BL = 0.299 * base[..., 2] + 0.587 * base[..., 1] + 0.114 * base[..., 0]
    EL = 0.299 * ema[..., 2] + 0.587 * ema[..., 1] + 0.114 * ema[..., 0]
    # lens tone: one smoothed level per frame (ignores the moving picture on the lens), soft vertical gradient
    sel = m > 0.5
    lv = float(np.clip(EL[sel].mean() if sel.any() else 140, 60, 200)) * (0.5 if STYLE == "A" else 0.55) + (22 if STYLE == "A" else 68)
    tg = lv if not hasattr(sys, "_lv") else sys._lv * 0.85 + lv * 0.15
    sys._lv = tg
    yy = np.linspace(-1, 1, H, dtype=np.float32)[:, None] * 10
    tone = tg + yy + np.zeros((H, W), np.float32)
    tgt = np.stack([tone * 1.05, tone, tone * 0.96], -1) + (L - BL)[..., None] * (0.0 if STYLE == "A" else 0.18)
    a = (np.clip(mema, 0, 1) * K)[..., None]
    enc.stdin.write(np.clip(f * (1 - a) + tgt * a, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); dec.wait()
print("deglared2", i, "frames")
