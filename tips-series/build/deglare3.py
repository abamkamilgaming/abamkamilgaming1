"""Natural-looking glasses de-glitch for reaction streams (the moving cutscene reflected on the lenses).
Instead of painting the lens grey, it keeps an ordinary soft screen glare: every lens is found (bright, non-skin pixels in
the eye band, holes and edge-touching dark blobs closed with a convex hull), and replaced by a smooth version of its own
glare colour, where dark blobs are filled from the surrounding bright glare and the result is smoothed over time.
So the lens looks like normal glasses under a monitor light, but the black blobs and the flicker are gone.
Usage: python3 deglare3.py in.mp4 out.mp4"""
import subprocess, sys, json
import cv2, numpy as np
CASC = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
src, dst = sys.argv[1], sys.argv[2]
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
    band = np.zeros((H, W), np.uint8)
    cv2.ellipse(band, (int(x + fw / 2), int(y + fh * 0.40)), (int(fw * 0.60), int(fh * 0.19)), 0, 0, 360, 1, -1)
    mx = f.max(-1)
    glare = ((b - r + 10) / 20 > 0.5) & (mx > 120) & (band > 0)
    ks = max(9, int(fw * 0.10)) | 1
    m = cv2.morphologyEx(glare.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ks, ks)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    mm = np.zeros((H, W), np.uint8)
    for k in sorted(range(1, n), key=lambda k: -st[k, cv2.CC_STAT_AREA])[:2]:   # at most the two lenses
        if st[k, cv2.CC_STAT_AREA] < fw * fw * 0.006: continue
        cs, _ = cv2.findContours((lab == k).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cv2.fillPoly(mm, [cv2.convexHull(np.vstack(cs))], 1)             # convex hull also covers blobs on the rim
    mm = (mm & band).astype(np.float32)
    mm = cv2.GaussianBlur(mm, (0, 0), 3.0)
    mema = mm if mema is None else mema * 0.6 + mm * 0.4
    # glare colour from bright pixels only (normalised blur), so dark blobs take the colour of the glare around them
    wgt = glare.astype(np.float32)
    num = cv2.GaussianBlur(f * wgt[..., None], (0, 0), 14); den = cv2.GaussianBlur(wgt, (0, 0), 14)[..., None]
    fill = np.where(den > 0.02, num / np.maximum(den, 1e-3), cv2.GaussianBlur(f, (0, 0), 14))
    ema = fill if ema is None else ema * 0.8 + fill * 0.2
    lum = ema.mean(-1, keepdims=True)
    tgt = (lum + (ema - lum) * 0.85) * 0.94 + 6           # a bit less saturated and dimmer than raw glare: reads as normal lens
    a = (np.clip(mema, 0, 1) * 0.92)[..., None]
    enc.stdin.write(np.clip(f * (1 - a) + tgt * a, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); dec.wait()
print("deglared3", i, "frames")
