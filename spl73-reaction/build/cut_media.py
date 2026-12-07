"""Cut the EDL out of the source into three synced files:
assets/media/face.mp4   (facecam crop, 1080x760)
assets/media/trailer.mp4 (trailer crop, 1080x480, no burned subs)
assets/media/mix.wav     (source audio, 8 ms fades at each cut, -14 LUFS)
Cut points snap to the quietest 10 ms within +-0.12 s so no word is clipped.
Writes build/cuts.json (timeline positions). Usage: python3 build/cut_media.py <1.mp4>"""
import json, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__)); from edl import EDL
SRC = sys.argv[1]; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "media"); os.makedirs(OUT, exist_ok=True)
FPS = 60
raw = subprocess.run(["ffmpeg","-nostdin","-v","error","-i",SRC,"-vn","-ac","1","-ar","8000","-f","f32le","-"],capture_output=True).stdout
x = np.frombuffer(raw, np.float32); w = 80
env = 10*np.log10((x[:len(x)//w*w].reshape(-1,w)**2).mean(1)+1e-12)
def snap(t):
    i = int(t*100); lo, hi = max(0, i-12), i+13
    return (lo + int(np.argmin(env[lo:hi]))) / 100
cuts, t = [], 0.0
prev_out = None
for row in EDL:
    a, b, fr, note = row[:4]; tsrc = row[4] if len(row) > 4 else None
    a2, b2 = snap(a), snap(b)
    joined = prev_out is not None and abs(a - prev_out) < 1e-6
    if joined: a2 = cuts[-1]["out"]   # contiguous: continue exactly where the last cut ended
    prev_out = b
    # whole frames so audio and both videos stay in lockstep
    n = round((b2 - a2) * FPS); b2 = a2 + n / FPS
    cuts.append({"in": a2, "out": round(b2, 4), "start": round(t, 4), "dur": round(n / FPS, 4), "framing": fr, "note": note, "tsrc": tsrc, "joined": joined})
    t += n / FPS
json.dump(cuts, open(os.path.join(ROOT, "build", "cuts.json"), "w"), indent=1)
import tempfile
tmp = tempfile.mkdtemp(prefix="cut-")
enc = ["-c:v","libx264","-preset","medium","-crf","16","-pix_fmt","yuv420p","-g","30"]
lists = {"face": [], "trailer": []}
for i, c in enumerate(cuts):
    nxt_joined = i + 1 < len(cuts) and cuts[i + 1]["joined"]
    fades = ([] if c["joined"] else ["afade=t=in:d=0.008"]) + \
            ([] if nxt_joined else [f"afade=t=out:st={c['dur'] - 0.008:.4f}:d=0.008"])
    afx = ",".join(fades) or "anull"
    fc = (f"[0:v]fps={FPS},split[v1][v2];"
          f"[v1]crop=660:464:197:0,scale=1080:760:flags=lanczos,unsharp=5:5:0.5[f];"
          + (f"[v2]crop=1080:480:0:680,unsharp=5:5:0.6[t];" if not c["tsrc"] else f"[v2]nullsink;[1:v]fps={FPS},crop=1080:480:0:680,unsharp=5:5:0.6[t];")
          + f"[0:a]{afx}[a]")
    fpath, tpath, apath = (os.path.join(tmp, f"{k}{i:03d}.{e}") for k, e in (("f","mp4"),("t","mp4"),("a","wav")))
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss",f"{c['in']:.4f}","-t",f"{c['dur']:.4f}","-i",SRC,*(["-ss",f"{c['tsrc']:.4f}","-t",f"{c['dur']:.4f}","-i",SRC] if c["tsrc"] else []),
        "-filter_complex",fc,"-map","[f]",*enc,"-frames:v",str(round(c["dur"]*FPS)),"-an",fpath,"-map","[t]",*enc,"-frames:v",str(round(c["dur"]*FPS)),"-an",tpath,
        "-map","[a]","-ar","48000","-ac","2","-c:a","pcm_s16le",apath],check=True)
    lists["face"].append(fpath); lists["trailer"].append(tpath); lists.setdefault("a", []).append(apath)
def concat(files, out, extra):
    lp = out + ".txt"; open(lp, "w").write("".join(f"file '{f}'\n" for f in files))
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",lp,*extra,out],check=True); os.remove(lp)
concat(lists["face"], os.path.join(OUT,"face.mp4"), ["-c","copy","-movflags","+faststart"])
concat(lists["trailer"], os.path.join(OUT,"trailer.mp4"), ["-c","copy","-movflags","+faststart"])
concat(lists["a"], os.path.join(OUT,"mix.wav"), ["-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000"])
subprocess.run(["rm","-rf",tmp])
print("total", round(t, 3), "s,", len(cuts), "cuts")
