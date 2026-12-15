"""Cut one part from the 53-min stream into tight clips.
build/parts.py PARTS[part]: {"segs": [[a,b], ...], "drop": [[a,b], ...]}   (source seconds)
Inside each seg, any gap between words longer than MAXGAP is shrunk to KEEP; drop ranges are removed.
Writes assets/<part>/face.mp4 (720x680 facecam, de-glared), game.mp4 (1080x608), voice.m4a
and build/<part>_words.json (words remapped to the cut timeline, speed applied).
Usage: python3 build/cut.py <tips.mp4> <tx.json> <part>"""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, TX, PART = sys.argv[1], sys.argv[2], sys.argv[3]
MAXGAP, KEEP = 0.28, 0.12
sys.path.insert(0, os.path.join(ROOT, "build")); from parts import PARTS
P = PARTS[PART]
SPEED = P.get("speed", 1.1)  # reaction videos use 1.0 so the cinematic plays at its real pace
words = [w for s in json.load(open(TX)) for w in s["w"]]

keep = []
for seg in P["segs"]:
    a, b = seg[0], seg[1]
    if len(seg) > 2 and seg[2] == "raw":  # keep whole (e.g. a cutscene with no talking): no pause tightening
        keep.append([a, b]); continue
    ws = [w for w in words if w[0] >= a - 0.05 and (w[0] + w[1]) / 2 <= b]
    if not ws: continue
    a = max(a, ws[0][0] - 0.06); b = min(b, ws[-1][1] + 0.1)
    cur = a
    for w0, w1 in zip(ws, ws[1:]):
        if w1[0] - w0[1] > MAXGAP:
            keep.append([cur, w0[1] + KEEP / 2]); cur = w1[0] - KEEP / 2
    keep.append([cur, b])
for da, db in P.get("drop", []):
    out = []
    for a, b in keep:
        if db <= a or da >= b: out.append([a, b]); continue
        if da > a: out.append([a, da])
        if db < b: out.append([db, b])
    keep = out
keep = [[round(a, 3), round(b, 3)] for a, b in keep if b - a > 0.06]

def remap(t):
    acc = 0.0
    for a, b in keep:
        if t < a: return None
        if t <= b: return (acc + t - a) / SPEED
        acc += b - a
    return None
W = []
for w0, w1, txt in words:
    m = (w0 + w1) / 2
    if remap(m) is None: continue
    s = remap(max(w0, next(a for a, b in keep if a <= m <= b)))
    e = remap(min(w1, next(b for a, b in keep if a <= m <= b)))
    W.append([txt, round(s, 3), round(e, 3), round(w0, 2)])
cuts, acc = [], 0.0
for a, b in keep[:-1]:
    acc += b - a; cuts.append(round(acc / SPEED, 3))
dur = round(sum(b - a for a, b in keep) / SPEED, 3)

if "--dry" in sys.argv:
    print(PART, "dur", dur, "+cta ->", round(dur + 2.0, 1))
    line = []
    for w in W:
        line.append(f"{w[0]}" + (f"<{w[3]:.1f}>" if "--t" in sys.argv else ""))
    print(" ".join(line)); sys.exit(0)
out = os.path.join(ROOT, "assets", PART); os.makedirs(out, exist_ok=True)
# select-based trim (single decode pass) for video, atrim+concat for audio with micro-fades
T0 = max(0.0, keep[0][0] - 1.0); T1 = keep[-1][1] + 1.0
expr = "+".join(f"between(t,{a-T0:.3f},{b-T0:.3f})" for a, b in keep)
fc = (f"[0:v]select='{expr}',setpts=N/FRAME_RATE/TB,setpts=PTS/{SPEED},fps=30,split[v1][v2];"
      # facecam: crop, soften blue/cyan screen reflections + roll off hot highlights (structure untouched)
      f"[v1]crop=720:680:160:0,tpad=stop_mode=clone:stop_duration=3.5[fv];"
      f"[v2]crop=1080:608:0:656,tpad=stop_mode=clone:stop_duration=3.5[gv];")
for i, (a, b) in enumerate(keep):
    fc += f"[0:a]atrim={a-T0:.3f}:{b-T0:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,b-a-0.012):.3f}:d=0.012[a{i}];"
fc += "".join(f"[a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[ac];"
fc += f"[ac]atempo={SPEED},highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=9[aout]"
open(os.path.join(out, "fc.txt"), "w").write(fc)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{T0:.3f}", "-t", f"{T1-T0:.3f}", "-i", SRC, "-filter_complex_script", os.path.join(out, "fc.txt"),
    "-map", "[fv]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", os.path.join(out, "face_raw.mp4"),
    "-map", "[gv]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(out, "game.mp4"),
    "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", os.path.join(out, "voice.m4a")], check=True)
os.remove(os.path.join(out, "fc.txt"))
# B-roll: replace the gameplay track with footage from elsewhere in the stream that matches what is being said
BR = P.get("broll")
if BR:
    def rt(src):
        acc = 0.0
        for a, b in keep:
            if src < a: return acc / SPEED
            if src <= b: return (acc + src - a) / SPEED
            acc += b - a
        return acc / SPEED
    marks = [(0.0 if a is None else rt(a), bs) for a, bs in BR] + [(dur + 3.5, None)]
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"]; fc2 = ""
    n = 0
    for (t0, bs), (t1, _) in zip(marks, marks[1:]):
        d = t1 - t0
        if d < 0.05: continue
        cmd += ["-ss", f"{bs:.3f}", "-t", f"{d + 0.05:.3f}", "-i", SRC]
        fc2 += f"[{n}:v]crop=1080:608:0:656,fps=30,trim=duration={d:.3f},setpts=PTS-STARTPTS[g{n}];"; n += 1
    fc2 += "".join(f"[g{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[gv]"
    subprocess.run(cmd + ["-filter_complex", fc2, "-map", "[gv]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                          "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(out, "game.mp4")], check=True)
    print("broll segments", n)
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "build", P.get("deglare", "deglare.py")), os.path.join(out, "face_raw.mp4"), os.path.join(out, "face.mp4")] + P.get("deglare_args", []), check=True)
os.remove(os.path.join(out, "face_raw.mp4"))
json.dump({"dur": dur, "keep": keep, "cuts": cuts, "words": W}, open(os.path.join(ROOT, "build", f"{PART}_words.json"), "w"), ensure_ascii=False)
print(PART, "segments", len(keep), "dur", dur)
