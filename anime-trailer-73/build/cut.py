"""Cut the 16:9 landscape shots and the song for the FMA-OP-style 7.3 trailer.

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
# FMA's desert / rooftop-fire shots are orange-sepia: tone the matched Genshin shots into that family (0..1 strength)
TONE = {"s60": 1.0, "s61": 1.0, "s62": 1.0, "s63": 1.0, "s49": 0.6, "s50": 0.6, "s51": 0.6, "s52": 0.45,
        "s53": 0.35, "s54": 0.35, "s55": 0.35, "s46": 0.5, "s48": 0.5}


def tone(sid):
    m = TONE.get(sid)
    if not m:
        return ""
    k = lambda v, d: f"{d + (v - d) * m:.3f}"
    mix = (f"colorchannelmixer=rr={k(.393, 1)}:rg={k(.769, 0)}:rb={k(.189, 0)}:gr={k(.349, 0)}:gg={k(.686, 1)}:gb={k(.168, 0)}"
           f":br={k(.272, 0)}:bg={k(.534, 0)}:bb={k(.131, 1)},")
    return mix + f"colorbalance=rs={.22 * m:.3f}:gs={.04 * m:.3f}:bs={-.22 * m:.3f}:rm={.18 * m:.3f}:bm={-.18 * m:.3f},"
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
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r=60:d={dur:.3f}"] + ENC + [out])
        return sid
    W, H = DIMS[src]
    if src == "C":   # cutscenes: drop burned subtitles (bottom 8%) and the uploader tag (top-right, x>=2345, y<64)
        y, ch = 64, 1260
        cw = 2240
        x = int(max(0, min(2345 - cw, cx * W - cw / 2)))
    else:
        y, ch, cw, x = 0, H, W, 0
    vf = (f"crop={cw}:{ch}:{x}:{y},setpts=PTS/{rate},scale=1920:1080:flags=lanczos,"
          + ("minterpolate=fps=60:mi_mode=blend," if rate < 1 else "fps=60,")
          + tone(sid) + "curves=all='0/0.02 0.25/0.24 0.75/0.77 1/0.97'")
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
