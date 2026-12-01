"""Cut 1080x1920 30fps clips from the 4K phone footage.
python3 build/cut_clips.py <Footage dir>"""
import sys, os, json, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edl
FOOT = sys.argv[1]
OUT = os.path.join(edl.ROOT, "assets", "clips"); os.makedirs(OUT, exist_ok=True)
ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "60", "-g", "30",
       "-movflags", "+faststart", "-an"]
CROP = {}
PAD = 0.5   # tail handle for zoom/transition overlap

def cut(s):
    vf = (CROP.get(s["id"], "null")) + ",scale=1080:1920:flags=lanczos,setsar=1"
    out = os.path.join(OUT, s["id"] + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["inp"]), "-i", os.path.join(FOOT, s["src"]),
                    "-t", str(s["dur"] + PAD), "-vf", vf] + ENC + [out], check=True, stdin=subprocess.DEVNULL)
    return s["id"]

# one hand-checked moment per student: standing still with the teacher, holding the gift
peaks = json.load(open(os.path.join(edl.ROOT, "build", "ev_pose.json")))
EV_CROP = "crop=1104:1960:792:520,"   # zoom on the handover spot
slots, t0, t1 = edl.everyone_cuts(peaks)

def cut_ev(args):
    k, p, (a, c) = args
    d = c - a
    nf = round((c - slots[0][0]) * 60) - round((a - slots[0][0]) * 60)
    out = os.path.join(OUT, f"ev_{k:02d}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{p - d / 2:.3f}", "-i",
                    os.path.join(FOOT, "Content/Everyone"), "-frames:v", str(nf),
                    "-vf", EV_CROP + "scale=1080:1920:flags=lanczos,setsar=1"] + ENC + [out], check=True, stdin=subprocess.DEVNULL)
    return out

def cut_group():
    src = os.path.join(FOOT, edl.GROUP_SRC)
    fc = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,fps=60[v{i}];" for i, (a, b, _) in enumerate(edl.GROUP_SEGS))
    fc += "".join(f"[v{i}]" for i in range(len(edl.GROUP_SEGS))) + f"concat=n={len(edl.GROUP_SEGS)}:v=1:a=0[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[o]"] + ENC + [os.path.join(OUT, "group.mp4")], check=True, stdin=subprocess.DEVNULL)
    return "group"

if __name__ == "__main__":
    only = [a.split("=")[1] for a in sys.argv if a.startswith("--only=")]
    shots = [s for s in edl.timeline() if s["src"] and (not only or s["id"] in only[0].split(","))] if "--ev-only" not in sys.argv else []
    if only:
        [print("cut", r) for r in map(cut, shots)]
        if "group" in only[0]: print("cut", cut_group())
        sys.exit(0)
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(cut, shots): print("cut", r, flush=True)
        if "--ev-only" not in sys.argv: print("cut", cut_group())
        parts = list(ex.map(cut_ev, [(k, p, sl) for k, (p, sl) in enumerate(zip(peaks, slots))]))
    lst = os.path.join(OUT, "ev_list.txt")
    open(lst, "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                    os.path.join(OUT, "everyone.mp4")], check=True)
    json.dump({"slots": [[round(a, 3), round(c, 3)] for a, c in slots], "t0": t0, "t1": t1, "n": len(parts)},
              open(os.path.join(edl.ROOT, "build", "everyone.json"), "w"))
    print("everyone", len(parts), "cuts", round(t0, 2), "->", round(t1, 2))
