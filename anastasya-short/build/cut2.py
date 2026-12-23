"""Potong Video 2 (build + ganti watak) dari klip talking head green screen + rakaman gameplay trial.
Usage: python3 build/cut2.py <media_dir> v2 [--dry] [--game-only]
media_dir: th/<n>.mp4 (audio asal), keyed/<n>.mp4 (dibuang latar oleh cta_key.py), th_tx.json, gameplay.mp4
Masa dalam parts (segs/broll/acara) ialah masa "global" = OFFS[klip] + masa dalam klip (lihat parts.g()).
Tulis assets/v2/{face.mp4, game.mp4, voice.m4a} dan build/v2_words.json"""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEDIA, PART = sys.argv[1], sys.argv[2]
SPEED, MAXGAP, KEEP, FPS = 1.1, 0.28, 0.12, 60
sys.path.insert(0, os.path.join(ROOT, "build")); from parts import PARTS, OFFS
from cut_common import tighten, remap_words, add_holds, plen
P = PARTS[PART]
SPEED = P.get("speed", SPEED)
OFFS = P.get("offs", OFFS)                      # setiap part boleh ada set klip sendiri

tx = json.load(open(os.path.join(MEDIA, "th_tx.json")))
import numpy as np
def refine(clip, ws):
    """Whisper selalu panjangkan perkataan merentasi jeda. Ketatkan setiap perkataan ke bahagian yang ada suara (tenaga > ambang)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(MEDIA, "th", f"{clip}.mp4"), "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 160                                                    # 10 ms
    rms = np.sqrt(np.convolve(x ** 2, np.ones(400) / 400, mode="same")[::hop] + 1e-12)
    db = 20 * np.log10(rms); thr = np.percentile(db, 97) - P.get("vad_db", 32)
    voiced = db > thr
    out = []
    for a, b, w in ws:
        i0, i1 = int(a * 100), max(int(a * 100) + 1, int(b * 100))
        idx = np.nonzero(voiced[i0:i1])[0]
        if len(idx) == 0: out.append([a, b, w]); continue
        na, nb = (i0 + idx[0]) / 100, (i0 + idx[-1] + 1) / 100
        out.append([round(max(a, na - 0.03), 3), round(min(b, nb + 0.06), 3), w])
    return out
words = []
for clip, off in OFFS.items():
    for a, b, w in refine(clip, tx[f"th/{clip}.mp4"]):
        words.append([round(off + a, 3), round(off + b, 3), w])
keep = tighten(words, P["segs"], P.get("drop", []), MAXGAP, KEEP)
keep = add_holds(keep, P.get("holds", []), SPEED)          # ruang nafas: suara berhenti, gameplay/highlight terus main
dur = round(sum(plen(k) for k in keep) / SPEED, 3)
W = remap_words(words, keep, 0.0, SPEED)
W.sort(key=lambda w: w[1])
cuts, acc = [], 0.0
for k in keep[:-1]:
    acc += plen(k); cuts.append(round(acc / SPEED, 3))
print(PART, "speech", dur, "pieces", len(keep))
if "--dry" in sys.argv:
    print(" ".join(f"{w[0]}<{w[1]:.1f}>" for w in W)); sys.exit(0)

def clip_of(t):
    """masa global -> (klip, masa dalam klip)"""
    best = None
    for c, off in OFFS.items():
        if off <= t + 1e-6 and (best is None or off > best[1]): best = (c, off)
    return best[0], t - best[1]

out = os.path.join(ROOT, "assets", PART); os.makedirs(out, exist_ok=True)
def run(cmd): subprocess.run(cmd, check=True)
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p"]

def rt(src):
    acc, best = 0.0, None
    for k in keep:
        a, b = k[:2]
        if len(k) == 2 and a <= src <= b: return (acc + src - a) / SPEED
        if a > src and (best is None or a < best[0]): best = (a, acc)
        acc += plen(k)
    return best[1] / SPEED if best else acc / SPEED

if "--game-only" not in sys.argv:
    # 1) muka (dibuang latar) + suara, potongan ikut keep
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"]; fc = ""
    for i, k in enumerate(keep):
        a, b = k[:2]; c, la = clip_of(a); d = plen(k)
        if len(k) > 2:                                     # hold: muka beku (tertutup highlight full screen) + senyap
            cmd += ["-ss", f"{la:.3f}", "-t", "0.2", "-i", os.path.join(MEDIA, "keyed", f"{c}.mp4"),
                    "-f", "lavfi", "-t", f"{d + 0.1:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
            fc += f"[{2 * i}:v]fps={FPS},setsar=1,trim=end_frame=1,tpad=stop_mode=clone:stop_duration={d:.3f},trim=duration={d:.3f},setpts=PTS-STARTPTS[v{i}];"
            fc += f"[{2 * i + 1}:a]atrim=duration={d:.3f},asetpts=PTS-STARTPTS[a{i}];"
            continue
        cmd += ["-ss", f"{la:.3f}", "-t", f"{d + 0.1:.3f}", "-i", os.path.join(MEDIA, "keyed", f"{c}.mp4"),
                "-ss", f"{la:.3f}", "-t", f"{d + 0.1:.3f}", "-i", os.path.join(MEDIA, "th", f"{c}.mp4")]
        fc += f"[{2 * i}:v]fps={FPS},setsar=1,trim=duration={d:.3f},setpts=PTS-STARTPTS[v{i}];"
        fc += (f"[{2 * i + 1}:a]atrim=duration={d:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,"
               f"afade=t=out:st={max(0, d - 0.012):.3f}:d=0.012[a{i}];")
    n = len(keep)
    fc += "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0,setpts=PTS/{SPEED},tpad=stop_mode=clone:stop_duration=3.5[vo];"
    fc += "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1,atempo={SPEED},highpass=f=70,"
    fc += "acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=9[ao]"
    run(cmd + ["-filter_complex", fc, "-map", "[vo]"] + ENC + ["-crf", "16", "-movflags", "+faststart", os.path.join(out, "face.mp4"),
               "-map", "[ao]", "-c:a", "aac", "-b:a", "192k", os.path.join(out, "voice.m4a")])
    if P.get("smooth"):                                    # skin smoothing lembut atas muka
        raw_face = os.path.join(out, "face_raw.mp4"); os.replace(os.path.join(out, "face.mp4"), raw_face)
        run(["python3", os.path.join(ROOT, "build", "smooth.py"), raw_face, os.path.join(out, "face.mp4"), str(P["smooth"])])

# 2) gameplay B-roll: broll=[(masa_global_mula, saat_dalam_gameplay)] sampai hujung + ekor
marks = [(0.0 if e[0] is None else rt(e[0]), e[1], e[2] if len(e) > 2 else 1.0) for e in P["broll"]] + [(dur + 3.5, None, 1.0)]
pieces = [(gs, (t1 - t0), sp) for (t0, gs, sp), (t1, _, _) in zip(marks, marks[1:]) if t1 - t0 > 0.03]
GP = os.path.join(MEDIA, "gameplay.mp4")
cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"]; fc = ""
for i, (gs, d, sp) in enumerate(pieces):                     # sp < 1 = slow-mo (cth. 0.3 untuk angka damage)
    cmd += ["-ss", f"{gs:.3f}", "-t", f"{d * sp + 0.2:.3f}", "-i", GP]
    fc += f"[{i}:v]scale=1920:1080,setpts=(PTS-STARTPTS)/{sp},fps={FPS},setsar=1,trim=duration={d:.3f},setpts=PTS-STARTPTS[v{i}];"
n = len(pieces)
fc += "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[vo]"
run(cmd + ["-filter_complex", fc, "-map", "[vo]"] + ENC + ["-crf", "18", "-movflags", "+faststart", os.path.join(out, "game.mp4")])

vdur = round(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(out, "voice.m4a")],
                                  capture_output=True, text=True).stdout), 3)
json.dump({"dur": vdur, "dur_main": vdur, "keep": keep, "ckeep": [], "cuts": cuts, "words": W},
          open(os.path.join(ROOT, "build", f"{PART}_words.json"), "w"), ensure_ascii=False)
print(PART, "done, speech", vdur)
