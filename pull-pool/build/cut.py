"""Cut the pulling-session short from the 50-min vertical stream recording.
Source layout (1080x1920): facecam y 0-668, gameplay 1080x560 at y 681, TikTok live overlay below 1241.
edit.py SEGS = [(a, b, opts)] in SOURCE seconds; opts: tight (shrink word gaps > MAXGAP to KEEP), speed.
Writes assets/cut/face.mp4 (1080x1000 facecam, de-glared), game.mp4 (1080x560), voice.m4a and build/words.json.
Usage: python3 build/cut.py [--dry]"""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "build"))
from edit import SEGS, DEFAULT_SPEED, SUFFIX
SRC = os.path.join(ROOT, "assets", "src", "raw.mp4")
MAXGAP, KEEP = 0.28, 0.12
words = [w for s in json.load(open(os.path.join(ROOT, "build", "tx.json"))) for w in s["w"]]

# pieces: [src_a, src_b, speed]
pieces = []
for a, b, o in SEGS:
    sp = o.get("speed", DEFAULT_SPEED)
    br = o.get("broll")
    if not o.get("tight", True):
        pieces.append([a, b, sp, br]); continue
    ws = [w for w in words if w[0] >= a - 0.05 and (w[0] + w[1]) / 2 <= b]
    if not ws: pieces.append([a, b, sp, br]); continue
    cur = a
    for w0, w1 in zip(ws, ws[1:]):
        if w1[0] - w0[1] > MAXGAP:
            pieces.append([cur, w0[1] + KEEP / 2, sp, None if br is None else br + cur - a]); cur = w1[0] - KEEP / 2
    pieces.append([cur, b, sp, None if br is None else br + cur - a])
pieces = [[round(a, 3), round(b, 3), s, br] for a, b, s, br in pieces if b - a > 0.06]

W, acc = [], 0.0
for a, b, s, _ in pieces:
    for w0, w1, txt in words:
        m = (w0 + w1) / 2
        if a <= m <= b:
            W.append([txt, round(acc + (max(w0, a) - a) / s, 3), round(acc + (min(w1, b) - a) / s, 3), round(w0, 2)])
    acc += (b - a) / s
W.sort(key=lambda x: x[1])
cuts, acc = [], 0.0
for a, b, s, _ in pieces[:-1]:
    acc += (b - a) / s; cuts.append(round(acc, 3))
dur = round(sum((b - a) / s for a, b, s, _ in pieces), 3)
if "--words" in sys.argv:
    json.dump({"dur": dur, "pieces": pieces, "cuts": cuts, "words": W}, open(os.path.join(ROOT, "build", f"words{SUFFIX}.json"), "w"), ensure_ascii=False)
    print("words only", dur); sys.exit(0)
if "--dry" in sys.argv:
    print("pieces", len(pieces), "dur", dur)
    for x in W: print(f"{x[1]:7.2f} {x[0]}  <{x[3]}>")
    sys.exit(0)

out = os.path.join(ROOT, "assets", f"cut{SUFFIX}"); os.makedirs(out, exist_ok=True)
cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
fc = ""
k = 0
for i, (a, b, s, br) in enumerate(pieces):
    cmd += ["-ss", f"{max(0, a - 0.5):.3f}", "-t", f"{b - a + 1.0:.3f}", "-i", SRC]
    off = a - max(0, a - 0.5); mi = k; k += 1
    fc += (f"[{mi}:v]trim={off:.3f}:{off + b - a:.3f},setpts=(PTS-STARTPTS)/{s},fps=60,split[f{i}][g{i}];[f{i}]crop=720:668:180:0[v{i}];")
    if br is None:
        fc += f"[g{i}]crop=1080:560:0:681[q{i}];"
    else:
        cmd += ["-ss", f"{max(0, br - 0.5):.3f}", "-t", f"{b - a + 1.0:.3f}", "-i", SRC]
        bo = br - max(0, br - 0.5); gi = k; k += 1
        fc += (f"[g{i}]nullsink;[{gi}:v]trim={bo:.3f}:{bo + b - a:.3f},setpts=(PTS-STARTPTS)/{s},fps=60,crop=1080:560:0:681[q{i}];")
    fc += (f"[{mi}:a]atrim={off:.3f}:{off + b - a:.3f},asetpts=PTS-STARTPTS,"
           + (f"atempo={s}," if abs(s - 1) > 1e-3 else "")
           + f"afade=t=in:d=0.008,afade=t=out:st={max(0, (b - a) / s - 0.01):.3f}:d=0.01[a{i}];")
n = len(pieces)
fc += "".join(f"[v{i}][q{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=2:a=1[vc][gc][ac];"
fc += ("[vc]tpad=stop_mode=clone:stop_duration=4[fv];"
       "[gc]tpad=stop_mode=clone:stop_duration=4[gv];"
       "[ac]highpass=f=60,acompressor=threshold=-18dB:ratio=3:attack=5:release=90,loudnorm=I=-15:TP=-1.5:LRA=9[aout]")
open(os.path.join(out, "fc.txt"), "w").write(fc)
subprocess.run(cmd + ["-filter_complex_script", os.path.join(out, "fc.txt"),
    "-map", "[fv]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "13", "-pix_fmt", "yuv420p", os.path.join(out, "face_raw.mp4"),
    "-map", "[gv]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(out, "game.mp4"),
    "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", os.path.join(out, "voice.m4a")], check=True)
os.remove(os.path.join(out, "fc.txt"))
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "build", "deglare.py"), os.path.join(out, "face_raw.mp4"), os.path.join(out, "face.mp4")], check=True)
os.remove(os.path.join(out, "face_raw.mp4"))
json.dump({"dur": dur, "pieces": pieces, "cuts": cuts, "words": W}, open(os.path.join(ROOT, "build", f"words{SUFFIX}.json"), "w"), ensure_ascii=False)
print("pieces", n, "dur", dur)
