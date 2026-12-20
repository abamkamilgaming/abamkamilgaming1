"""Potong Video 1 dari raw LIVE + lekat rakaman CTA (green screen, dibuang latar).
Usage: python3 build/cut.py <raw.mp4> <raw_tx.json> <cta.mp4> <cta_tx.json> <selfie_segmenter.tflite> v1 [--dry]
tx format: [{"w": [[start, end, text], ...]}]  (sama macam tips-series)
Tulis assets/v1/{face.mp4 1080x1020, game.mp4 1056x594, voice.m4a} dan build/v1_words.json"""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, TX, CTA, CTX, MODEL, PART = sys.argv[1:7]
SPEED, MAXGAP, KEEP, FPS = 1.1, 0.28, 0.12, 60
sys.path.insert(0, os.path.join(ROOT, "build")); from parts import PARTS
P = PARTS[PART]
os.environ.setdefault("CTA_BG", os.path.join(ROOT, "assets", "img", "facecam_bg.jpg"))   # latar bilik untuk CTA
FACE_CROP, GAME_CROP = "crop=720:668:180:0", "crop=1056:594:12:669"

def tighten(words, segs, drops):
    keep = []
    for seg in segs:
        a, b = seg[:2]
        if len(seg) > 2 and seg[2] == "raw":           # simpan bulat-bulat (animasi tanpa potong jeda)
            keep.append([a, b]); continue
        ws = [w for w in words if w[0] >= a - 0.05 and (w[0] + w[1]) / 2 <= b]
        if not ws: continue
        a = max(a, ws[0][0] - 0.06); b = min(b, ws[-1][1] + 0.12)
        cur = a
        for w0, w1 in zip(ws, ws[1:]):
            if w1[0] - w0[1] > MAXGAP:
                keep.append([cur, w0[1] + KEEP / 2]); cur = w1[0] - KEEP / 2
        keep.append([cur, b])
    for da, db in drops:
        out = []
        for a, b in keep:
            if db <= a or da >= b: out.append([a, b]); continue
            if da > a: out.append([a, da])
            if db < b: out.append([db, b])
        keep = out
    return [[round(a, 3), round(b, 3)] for a, b in keep if b - a > 0.06]

def remap_words(words, keep, offset):
    def remap(t):
        acc = 0.0
        for a, b in keep:            # potongan tak semestinya ikut turutan sumber
            if a <= t <= b: return offset + (acc + t - a) / SPEED
            acc += b - a
        return None
    W = []
    for w0, w1, txt in words:
        m = (w0 + w1) / 2
        seg = next(((a, b) for a, b in keep if a <= m <= b), None)
        if not seg: continue
        W.append([txt, round(remap(max(w0, seg[0])), 3), round(remap(min(w1, seg[1])), 3), round(w0, 2)])
    return W

words = [w for s in json.load(open(TX)) for w in s["w"]]
cwords = [w for s in json.load(open(CTX)) for w in s["w"]]
keep = tighten(words, P["segs"], P.get("drop", []))
ckeep = tighten(cwords, P["cta_segs"], [])
dur_main = round(sum(b - a for a, b in keep) / SPEED, 3)
dur_cta = round(sum(b - a for a, b in ckeep) / SPEED, 3)
W = remap_words(words, keep, 0.0) + [w + ["cta"] for w in remap_words(cwords, ckeep, dur_main)]
W.sort(key=lambda w: w[1])
cuts, acc = [], 0.0
for a, b in keep:
    acc += b - a; cuts.append(round(acc / SPEED, 3))
acc = 0.0
for a, b in ckeep[:-1]:
    acc += b - a; cuts.append(round(dur_main + acc / SPEED, 3))
print(PART, "main", dur_main, "cta", dur_cta, "total speech", round(dur_main + dur_cta, 2), "pieces", len(keep), "+", len(ckeep))
if "--dry" in sys.argv:
    print(" ".join(f"{w[0]}<{w[1]:.1f}>" for w in W)); sys.exit(0)

out = os.path.join(ROOT, "assets", PART); os.makedirs(out, exist_ok=True)
def run(cmd): subprocess.run(cmd, check=True)
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p"]

def duck_expr(a, d):
    """perlahankan suara dalam julat parts.duck (masa sumber) untuk potongan bermula di a"""
    out = ""
    for da, db, v in P.get("duck", []):
        lo, hi = max(da, a) - a, min(db, a + d) - a
        if hi > lo: out += f"volume=enable='between(t,{lo:.3f},{hi:.3f})':volume={v},"
    return out

def piecewise(src, pieces, vf, dst, crf, audio=None):
    """pieces=[(src_start, dur_in_source)] -> concat, speed 1.1"""
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"]; fc = ""
    for i, (a, d) in enumerate(pieces):
        cmd += ["-ss", f"{a:.3f}", "-t", f"{d + 0.1:.3f}", "-i", src]
        fc += f"[{i}:v]{vf},fps={FPS},trim=duration={d:.3f},setpts=PTS-STARTPTS[v{i}];"
        if audio: fc += (f"[{i}:a]atrim=duration={d:.3f},asetpts=PTS-STARTPTS,{duck_expr(a, d)}afade=t=in:d=0.01,"
                         f"afade=t=out:st={max(0, d - 0.012):.3f}:d=0.012[a{i}];")
    n = len(pieces)
    fc += "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0,setpts=PTS/{SPEED}[vo]"
    maps = ["-map", "[vo]"] + ENC + ["-crf", str(crf), dst]
    if audio:
        fc += ";" + "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1,atempo={SPEED},highpass=f=70,"
        fc += "acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=9[ao]"
        maps += ["-map", "[ao]", "-c:a", "pcm_s16le", "-ar", "48000", audio]
    run(cmd + ["-filter_complex", fc] + maps)

GAME_ONLY = "--game-only" in sys.argv          # ubah B-roll sahaja: guna semula face/voice/CTA yang sedia ada
# 1) facecam utama + suara
if not GAME_ONLY: piecewise(SRC, [(a, b - a) for a, b in keep], FACE_CROP, os.path.join(out, "face_raw.mp4"), 14, audio=os.path.join(out, "voice_main.wav"))
if not GAME_ONLY: run([sys.executable, os.path.join(ROOT, "build", "deglare.py"), os.path.join(out, "face_raw.mp4"), os.path.join(out, "face_main.mp4")])
# 2) gameplay: B-roll ikut parts.broll (masa sumber -> masa output)
def rt(src):
    """masa sumber -> masa output; kalau jatuh dalam jurang yang dibuang, snap ke potongan seterusnya (ikut sumber)"""
    acc, best = 0.0, None
    for a, b in keep:
        if a <= src <= b: return (acc + src - a) / SPEED
        if a > src and (best is None or a < best[0]): best = (a, acc)
        acc += b - a
    return best[1] / SPEED if best else acc / SPEED
marks = [(0.0 if a is None else rt(a), bs) for a, bs in P["broll"]] + [(dur_main, None)]
SAME = [a is None or abs(a - bs) < 0.01 for a, bs in P["broll"]]   # True = gameplay ikut sumber sendiri (sync suara)
gp = [(bs, (t1 - t0) * SPEED) for (t0, bs), (t1, _) in zip(marks, marks[1:]) if t1 - t0 > 0.03]
# B-roll yang mengikut sumber sendiri perlu lompat sama macam face (supaya gameplay sync dengan suara)
gp2 = []
for k, ((t0, bs), (t1, _)) in enumerate(zip(marks, marks[1:])):
    if t1 - t0 <= 0.03: continue
    same = SAME[k]
    if same:
        # ambil semula potongan keep yang jatuh dalam tetingkap output ini
        acc = 0.0
        for a, b in keep:
            s0, s1 = acc / SPEED, (acc + b - a) / SPEED; acc += b - a
            lo, hi = max(s0, t0), min(s1, t1)
            if hi - lo > 0.01: gp2.append((a + (lo - s0) * SPEED, (hi - lo) * SPEED))
    else:
        gp2.append((bs, (t1 - t0) * SPEED))
piecewise(SRC, gp2, GAME_CROP, os.path.join(out, "game_main.mp4"), 18)
# 3) CTA: buang latar, potong jeda, laju 1.1
if not GAME_ONLY:
    ck = os.path.join(out, "cta_keyed.mp4")
    run([sys.executable, os.path.join(ROOT, "build", "cta_key.py"), CTA, MODEL, ck, "0", f"{ckeep[-1][1] + 0.2:.2f}"])
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", ck, "-i", CTA]; fc = ""
    for i, (a, b) in enumerate(ckeep):
        fc += f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];"
        fc += f"[1:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, b - a - 0.012):.3f}:d=0.012[a{i}];"
    n = len(ckeep)
    fc += "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0,setpts=PTS/{SPEED},fps={FPS}[vo];"
    fc += "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1,atempo={SPEED},highpass=f=70,"
    fc += "acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=9[ao]"
    run(cmd + ["-filter_complex", fc, "-map", "[vo]"] + ENC + ["-crf", "16", os.path.join(out, "face_cta.mp4"),
               "-map", "[ao]", "-c:a", "pcm_s16le", "-ar", "48000", os.path.join(out, "voice_cta.wav")])
    piecewise(SRC, [(P["cta_broll"], dur_cta * SPEED + 4.0)], GAME_CROP, os.path.join(out, "game_cta.mp4"), 18)
# 4) sambung + pad hujung (kad CTA boleh lebih sikit dari suara)
if not GAME_ONLY: run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", os.path.join(out, "face_main.mp4"), "-i", os.path.join(out, "face_cta.mp4"),
     "-filter_complex", f"[0:v]fps={FPS},setsar=1[a];[1:v]fps={FPS},setsar=1[b];[a][b]concat=n=2:v=1:a=0,tpad=stop_mode=clone:stop_duration=3.5[v]",
     "-map", "[v]"] + ENC + ["-crf", "16", "-movflags", "+faststart", os.path.join(out, "face.mp4")])
run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", os.path.join(out, "game_main.mp4"), "-i", os.path.join(out, "game_cta.mp4"),
     "-filter_complex", f"[1:v]trim=duration={dur_cta + 3.5:.3f}[b];[0:v][b]concat=n=2:v=1:a=0[v]",
     "-map", "[v]"] + ENC + ["-crf", "18", "-movflags", "+faststart", os.path.join(out, "game.mp4")])
if not GAME_ONLY: run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", os.path.join(out, "voice_main.wav"), "-i", os.path.join(out, "voice_cta.wav"),
     "-filter_complex", "[0:a][1:a]concat=n=2:v=0:a=1[a]", "-map", "[a]", "-c:a", "aac", "-b:a", "192k", os.path.join(out, "voice.m4a")])
for f in ("face_raw.mp4", "cta_keyed.mp4"):
    if os.path.exists(os.path.join(out, f)): os.remove(os.path.join(out, f))
dur = round(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(out, "voice.m4a")],
                                 capture_output=True, text=True).stdout), 3)
json.dump({"dur": dur, "dur_main": dur_main, "keep": keep, "ckeep": ckeep, "cuts": cuts, "words": W},
          open(os.path.join(ROOT, "build", f"{PART}_words.json"), "w"), ensure_ascii=False)
print(PART, "done, speech", dur)
