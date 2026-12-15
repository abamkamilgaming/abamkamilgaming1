"""Assemble source clips in a NEW order (e.g. a flash-forward hook first) into one intermediate source file,
plus a matching transcript, so cut.py/gen.py can treat it as a normal chronological source.
Usage: python3 build/reorder.py <src.mp4> <tx.json> <out_dir> a1:b1 a2:b2 ...
Writes out_dir/src.mp4, out_dir/tx.json and prints where each clip starts in the new file."""
import json, os, subprocess, sys
src, tx, out = sys.argv[1], sys.argv[2], sys.argv[3]
clips = [tuple(map(float, c.split(":"))) for c in sys.argv[4:]]
os.makedirs(out, exist_ok=True)
cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"]; fc = ""
for i, (a, b) in enumerate(clips):
    cmd += ["-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", src]
    fc += f"[{i}:v]setpts=PTS-STARTPTS,fps=60[v{i}];[{i}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b - a - 0.02:.3f}:d=0.02[a{i}];"
fc += "".join(f"[v{i}][a{i}]" for i in range(len(clips))) + f"concat=n={len(clips)}:v=1:a=1[v][a]"
subprocess.run(cmd + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "fast", "-crf", "12",
                      "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", os.path.join(out, "src.mp4")], check=True)
words = [w for s in json.load(open(tx)) for w in s["w"]]
segs, acc = [], 0.0
for a, b in clips:
    ws = [[round(w0 - a + acc, 2), round(w1 - a + acc, 2), t] for w0, w1, t in words if w0 >= a and (w0 + w1) / 2 <= b]
    if ws: segs.append({"w": ws})
    print(f"clip {a:7.2f}-{b:7.2f}  ->  {acc:6.2f}-{acc + b - a:6.2f}")
    acc += b - a
json.dump(segs, open(os.path.join(out, "tx.json"), "w"), ensure_ascii=False)
print("total", round(acc, 2))
