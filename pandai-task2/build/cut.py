# Cut A-roll segments from src/ proxies: trim pauses/fillers, clean + level the voice.
# id, source, in, out, [(cut_from, cut_to) internal pauses removed]
import subprocess, json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEED = 1.06  # gentle pace-up on speech (not the singing hook)
NAME_SPEED = 1.12  # quick-fire name round
SEGS = [
  ("s01_hook",  "hook",      0.00, 4.36, []),
  ("s02_intro", "intro",     0.55, 4.22, []),
  ("n1_gb",     "nama_gb",   1.92, 6.80, []),
  ("n2_pkp",    "nama_pkp",  0.55, 3.62, []),
  ("n3_pkhem",  "nama_pkhem",2.00, 4.16, []),
  ("n4_ust",    "nama_ust",  1.28, 3.80, []),
  ("n5_daris",  "nama_daris",0.00, 3.58, []),
  ("s03_daris", "akt_daris", 0.35, 4.05, []),
  ("s04_ust",   "akt_ust",   0.81, 5.60, [(3.30, 3.58)]),
  ("s05_pkp",   "akt_pkp",   1.27, 6.80, []),
  ("s07_ust",   "imp_ust",   0.20, 3.05, []),
  ("s08_pkp",   "imp_pkp",   0.48, 4.80, []),
  ("s09_gb",    "akt_gb",    7.30, 12.25, []),
  ("s10_ust",   "kata_ust",  0.40, 3.50, []),
  ("s11_daris", "out_daris", 0.00, 1.70, []),
  ("s12_gb",    "out_gb",    0.00, 4.40, []),
]
VARIANT = os.environ.get("VARIANT", "")
SUFFIX = f"_{VARIANT}" if VARIANT else ""
HOOK = os.environ.get("HOOK", "")   # "alt": backup hook (no "I'm With You" singing)
if VARIANT == "45":   # tight cut: ~45 s
    REPL = {"s04_ust": ("s04b_ust", "akt_ust", 3.30, 5.60, [])}
    SEGS = [REPL.get(x[0], x) for x in SEGS if x[0] not in ("s05_pkp", "s09_gb")]
    i = [x[0] for x in SEGS].index("s04b_ust") + 1
    SEGS.insert(i, ("s06_pkhem", "akt_pkhem", 1.96, 5.15, []))   # PK HEM: DELIMa + Pandai
CLIPS = "clips"
if VARIANT == "30":   # ~30 s: no name round (names stay as lower-thirds), no "kuis online", speech 1.10x
    SPEED = 1.10; CLIPS = "clips30"
    drop = ("n1_gb", "n2_pkp", "n3_pkhem", "n4_ust", "n5_daris", "s04_ust", "s05_pkp", "s09_gb")
    SEGS = [x for x in SEGS if x[0] not in drop]
    SEGS.insert([x[0] for x in SEGS].index("s03_daris") + 1, ("s06_pkhem", "akt_pkhem", 1.96, 5.15, []))
    # Guru Besar gets an answer too (not only the outro): her impact line replaces Ustazah's "teruja" clip
    SEGS = [x for x in SEGS if x[0] != "s07_ust"]
    SEGS.insert([x[0] for x in SEGS].index("s08_pkp") + 1, ("s09c_gb", "akt_gb", 9.00, 12.25, []))   # "murid SK Bunut Payong akan lebih pandai-pandai"
os.makedirs(f"{P}/assets/{CLIPS}", exist_ok=True)
# backup hooks (no "I'm With You" singing), each = a moment from Drive "Alternatives of 3 second hook" + the original TV colour bars
#   alt  "Gosok... gosok... TEPUK!"   altB "Markah 7/10... nak sekali lagi tak? TAK!"   altC "4, 3, 2, 1... ALAMAK!"
HOOK_DUR = {"alt": 4.366, "altB": 5.333, "altC": 4.633}
if HOOK in HOOK_DUR:
    SEGS = [(f"s01_hook{HOOK.lower()}", f"hook_{HOOK}", 0.00, HOOK_DUR[HOOK], []) if x[0] == "s01_hook" else x for x in SEGS]
    SUFFIX += f"_{HOOK.lower()}hook"

def parts(a, b, cuts):
    out, s = [], a
    for c0, c1 in cuts: out.append((s, c0)); s = c1
    out.append((s, b)); return out
meta = []
for sid, src, a, b, cuts in SEGS:
    ps = parts(a, b, cuts); n = len(ps)
    fc = []
    for i, (x, y) in enumerate(ps):
        fc.append(f"[0:v]trim={x}:{y},setpts=PTS-STARTPTS[v{i}]")
        fc.append(f"[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={y-x-0.03:.3f}:d=0.03[a{i}]")
    cat = "".join(f"[v{i}][a{i}]" for i in range(n))
    voice = "highpass=f=85,afftdn=nr=10:nf=-30,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7" if not src.startswith("hook") else "highpass=f=60,loudnorm=I=-15:TP=-1.5:LRA=9"
    sp = 1.0 if src.startswith("hook") else (NAME_SPEED if sid.startswith("n") else SPEED)
    fc.append(f"{cat}concat=n={n}:v=1:a=1[vc0][ac0];[vc0]setpts=PTS/{sp}[vc];[ac0]atempo={sp},{voice},aresample=48000[ao]")
    out = f"{P}/assets/{CLIPS}/{sid}.mp4"
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",f"{P}/src/{src}.mp4","-filter_complex",";".join(fc),
        "-map","[vc]","-map","[ao]","-c:v","libx264","-preset","medium","-crf","17","-pix_fmt","yuv420p","-r","30",
        "-c:a","aac","-b:a","192k","-movflags","+faststart",out], check=True)
    d = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out],capture_output=True,text=True).stdout)
    meta.append({"id": sid, "src": src, "dur": round(d, 3)})
    print(sid, round(d, 2))
json.dump(meta, open(f"{P}/build/segments{SUFFIX}.json", "w"), indent=1)
print("TOTAL", round(sum(m["dur"] for m in meta), 2))
