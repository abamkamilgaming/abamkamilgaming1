"""Rakaman CTA (green screen + dinding) -> buang latar guna selfie segmentation, letak atas latar premium gelap.
Usage: python3 build/cta_key.py <cta.mp4> <selfie_segmenter.tflite> <out.mp4> [t0 t1] [--still t out.png]
Output 1080x1020 @60fps, tanpa audio (audio diproses dalam cut.py)."""
import subprocess, sys, json, os
import numpy as np, cv2
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision

SRC, MODEL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = 1080, 1020
ZOOM = float(os.environ.get("ZOOM", "1"))   # <1 = zoom out (kepala sampai bahu), badan diletak tengah atas latar bilik
PW = int(round(W * ZOOM / 2)) * 2                 # lebar orang dalam output
CROP_Y = int(os.environ.get("CROP_Y", "0"))      # >0 = ambil sumber lebih bawah -> kepala naik dalam frame
CROP = "crop=2160:2040:0:300" if ZOOM == 1 else f"crop=2160:{int(2040 / ZOOM) // 2 * 2}:0:{CROP_Y}"
DESPILL = os.environ.get("DESPILL", "0") == "1"   # buang tumpahan hijau green screen pada tepi badan
X0 = (W - PW) // 2

def background():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    bg = np.zeros((H, W, 3), np.float32); bg[:] = (10, 5, 7)          # BGR #07050a
    def glow(cx, cy, rx, ry, col, a):
        d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
        return np.exp(-d)[..., None] * np.array(col, np.float32) * a
    bg += glow(540, 430, 520, 420, (30, 110, 255), 0.55)             # oren tengah
    bg += glow(1080, 1020, 520, 420, (112, 40, 255), 0.45)            # pink bawah kanan
    bg += glow(0, 0, 460, 380, (255, 40, 150), 0.22)                  # ungu atas kiri
    beam = np.exp(-((x - 540) / 150) ** 2)[..., None] * np.array((40, 120, 255), np.float32) * 0.18
    return np.clip(bg + beam, 0, 255)

import os
BG_IMG = os.environ.get("CTA_BG")       # gambar bilik (Face Cam Background) -> latar sama macam setup LIVE
def room_bg(p):
    im = cv2.imread(p)
    h, w = im.shape[:2]
    ch = int(w * H / W); y0 = int(h * 0.17)                          # ambil bahagian kerusi + rak (paras muka)
    im = cv2.resize(im[y0:y0 + ch], (W, H), interpolation=cv2.INTER_AREA)
    im = cv2.GaussianBlur(im, (0, 0), 3.0)                            # depth-of-field ringan, subjek lebih tajam
    return np.clip(im.astype(np.float32) * 0.82, 0, 255)
BG = room_bg(BG_IMG) if BG_IMG else background()
RIM = 0.25 if BG_IMG else 0.6
opts = vision.ImageSegmenterOptions(base_options=mpt.BaseOptions(model_asset_path=MODEL),
                                    running_mode=vision.RunningMode.VIDEO, output_confidence_masks=True)
seg = vision.ImageSegmenter.create_from_options(opts)

def comp(fr, ts, prev):
    rgb = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
    res = seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), ts)
    m = res.confidence_masks[0].numpy_view().astype(np.float32)
    if m.ndim == 3: m = m[..., 0]
    m = cv2.resize(m, (PW, H))
    if PW < W:                                                        # tepi kiri/kanan sumber: pudar ke latar
        ramp = np.clip(np.minimum(np.arange(PW), PW - 1 - np.arange(PW)) / 45.0, 0, 1).astype(np.float32)
        m = m * ramp[None, :]
        full = np.zeros((H, W), np.float32); full[:, X0:X0 + PW] = m; m = full
        big = np.zeros((H, W, 3), np.uint8); big[:, X0:X0 + PW] = fr; fr = big
    if DESPILL:
        m = np.clip((m - 0.45) / 0.35, 0, 1)
        m = cv2.erode(m, np.ones((3, 3), np.uint8))
    else:
        m = np.clip((m - 0.35) / 0.4, 0, 1)
    m = cv2.GaussianBlur(m, (0, 0), 2.2)
    if prev is not None: m = m * 0.65 + prev * 0.35                   # kurangkan flicker tepi
    f = fr.astype(np.float32)
    if DESPILL:                                                       # hijau tak boleh lebih dari max(merah, biru)
        f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 4)
    # rim light oren halus di tepi badan supaya nampak "premium", bukan potong tampal
    edge = np.clip(cv2.GaussianBlur(m, (0, 0), 9) - m, 0, 1)[..., None]
    out = f * m[..., None] + BG * (1 - m[..., None]) + edge * np.array((40, 120, 255), np.float32) * RIM
    return np.clip(out, 0, 255).astype(np.uint8), m

if "--still" in sys.argv:
    i = sys.argv.index("--still"); t = float(sys.argv[i + 1]); dst = sys.argv[i + 2]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", SRC, "-frames:v", "1", "-vf", f"{CROP},scale={PW}:{H}",
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(H, PW, 3)
    o, _ = comp(fr, 0, None); cv2.imwrite(dst, o); sys.exit(0)

t0, t1 = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (0.0, 999.0)
dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", SRC,
                        "-vf", f"{CROP},scale={PW}:{H},fps=60", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "60",
                        "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
prev, n = None, 0
while True:
    buf = dec.stdout.read(PW * H * 3)
    if len(buf) < PW * H * 3: break
    o, prev = comp(np.frombuffer(buf, np.uint8).reshape(H, PW, 3), int(n * 1000 / 60), prev)
    enc.stdin.write(o.tobytes()); n += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("cta keyed", n, "frames")
