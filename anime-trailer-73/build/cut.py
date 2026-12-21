"""Cut the 9:16 shots and the song for the FMA-OP-style 7.3 trailer.

usage: python3 build/cut.py <src_dir> [--only s01,s02] [--audio-only] [--video-only]
  <src_dir>: trailer73.mp4, cutscenes.mkv, fma_op1.mp4 (reference, for the song)
"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from edl import SHOTS, TOTAL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.abspath(sys.argv[1]); ARGS = sys.argv[2:]
ONLY = ARGS[ARGS.index("--only") + 1].split(",") if "--only" in ARGS else None
FILES = {"T": os.path.join(SRC, "trailer73.mp4"), "C": os.path.join(SRC, "cutscenes.mkv")}
DIMS = {"T": (1920, 1080), "C": (2560, 1440)}
TAIL = 0.30
OUT = os.path.join(ROOT, "assets", "clips"); AUD = os.path.join(ROOT, "assets", "audio")
ENC = ["-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-g", "30", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(" ".join(cmd) + "\n" + r.stderr[-800:])


def shot(s):
    sid, src, ss, t0, t1, cx, full, rate, move, _ = s
    dur = t1 - t0 + TAIL
    out = os.path.join(OUT, f"{sid}.mp4")
    if src == "-":
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r=60:d={dur:.3f}"] + ENC + [out])
        return sid
    W, H = DIMS[src]
    ch = H if full else int(H * 0.92) // 2 * 2          # drop burned subtitles on cutscenes
    cw = int(ch * 9 / 16) // 2 * 2
    x = int(max(0, min(W - cw, cx * W - cw / 2)))
    vf = (f"crop={cw}:{ch}:{x}:0,setpts=PTS/{rate},scale=1080:1920:flags=lanczos,"
          + ("minterpolate=fps=60:mi_mode=blend," if rate < 1 else "fps=60,")
          + "curves=all='0/0.02 0.25/0.24 0.75/0.77 1/0.97'")
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-t", f"{dur * rate + 0.1:.3f}", "-i", FILES[src],
         "-vf", vf, "-t", f"{dur:.3f}"] + ENC + [out])
    return sid


def audio():
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", os.path.join(SRC, "fma_op1.mp4"), "-vn", "-t", f"{TOTAL:.3f}",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", os.path.join(AUD, "song.wav")])
    print("audio ok")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); os.makedirs(AUD, exist_ok=True)
    if "--audio-only" not in ARGS:
        with ThreadPoolExecutor(4) as ex:
            for sid in ex.map(shot, [s for s in SHOTS if not ONLY or s[0] in ONLY]):
                print("clip", sid, flush=True)
    if "--video-only" not in ARGS:
        audio()
