"""Skin smoothing lembut untuk face.mp4 (talking head): licinkan kulit sahaja, kekalkan tepi (cermin mata, rambut, janggut).
Usage: python3 build/smooth.py <in.mp4> <out.mp4> [kekuatan 0..1, default 0.6]"""
import subprocess, sys
import numpy as np, cv2
SRC, OUT = sys.argv[1], sys.argv[2]
K = float(sys.argv[3]) if len(sys.argv) > 3 else 0.6
w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", SRC],
                               capture_output=True, text=True).stdout.strip().split(",")[:2])
fps = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", SRC],
                     capture_output=True, text=True).stdout.strip()
dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", fps, "-i", "-",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
n = 0
while True:
    b = dec.stdout.read(w * h * 3)
    if len(b) < w * h * 3: break
    f = np.frombuffer(b, np.uint8).reshape(h, w, 3)
    ycc = cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb)
    skin = cv2.inRange(ycc, (40, 135, 85), (240, 178, 130))                  # julat warna kulit
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.GaussianBlur(skin.astype(np.float32) / 255, (0, 0), 6)[..., None] * K
    sm = cv2.bilateralFilter(f, 11, 38, 9).astype(np.float32)              # licin tapi tepi kekal
    ff = f.astype(np.float32)
    detail = ff - cv2.GaussianBlur(ff, (0, 0), 1.2)                         # kekalkan sedikit tekstur halus
    out = ff * (1 - m) + (sm + detail * 0.3) * m
    out = out + m * np.array((4, 6, 8), np.float32)                         # cerah + hangat sikit pada kulit
    enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes()); n += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("smoothed", n, "frames")
