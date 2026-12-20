"""Reduce blue/cyan screen reflections on the glasses, frame by frame.
Only pixels inside an eye-band ellipse (from face detection) that are bright AND blue-dominant are touched;
skin is red-dominant so it is never selected. Luminance detail is kept, so eyes, lens edges and expression stay.
Usage: python3 deglare.py in.mp4 out.mp4   (in = 720x680 facecam crop)"""
import subprocess, sys, json
import cv2, numpy as np
CASC = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
src, dst = sys.argv[1], sys.argv[2]
info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                                  "-of", "json", src], capture_output=True, text=True).stdout)["streams"][0]
W, H = info["width"], info["height"]
dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", info["r_frame_rate"],
                        "-i", "-", "-vf", "scale=1080:1020:flags=lanczos", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                        "-pix_fmt", "yuv420p", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
box, sm, i = None, None, 0
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    im = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    if i % 5 == 0:
        fs = CASC.detectMultiScale(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 1.15, 5, minSize=(140, 140))
        if len(fs):
            nb = np.array(max(fs, key=lambda r: r[2] * r[3]), np.float32)
            box = nb if box is None else box
            sm = nb if sm is None else sm * 0.6 + nb * 0.4
    i += 1
    if sm is None:
        enc.stdin.write(im.tobytes()); continue
    x, y, fw, fh = sm
    f = im.astype(np.float32); b, g, r = f[..., 0], f[..., 1], f[..., 2]
    band = np.zeros((H, W), np.float32)
    cv2.ellipse(band, (int(x + fw / 2), int(y + fh * 0.40)), (int(fw * 0.62), int(fh * 0.20)), 0, 0, 360, 1.0, -1)
    band = cv2.GaussianBlur(band, (0, 0), fh * 0.04)
    m = np.clip((b - r + 4) / 24, 0, 1) * np.clip((f.max(-1) - 90) / 50, 0, 1) * band
    if m.max() < 0.02:
        enc.stdin.write(im.tobytes()); continue
    m = cv2.GaussianBlur(m, (0, 0), 1.6)
    base = cv2.GaussianBlur(f, (0, 0), 2.5)
    L = 0.299 * r + 0.587 * g + 0.114 * b
    BL = 0.299 * base[..., 2] + 0.587 * base[..., 1] + 0.114 * base[..., 0]
    tgt = np.stack([BL, BL, BL * 1.02], -1) * 0.58 + (L - BL)[..., None]
    a = (m * 0.92)[..., None]
    enc.stdin.write(np.clip(f * (1 - a) + tgt * a, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); dec.wait()
print("deglared", i, "frames")
