"""Generate index.html for Lambaian Kasih from the EDL.  python3 build/gen.py"""
import html, json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edl
ROOT = edl.ROOT
EV = json.load(open(os.path.join(ROOT, "build", "everyone.json")))
TOTAL = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                              os.path.join(ROOT, "assets", "audio", "soundtrack.wav")], capture_output=True, text=True).stdout)
TOTAL = round(TOTAL, 2)
SHOTS = edl.timeline()
END_START = edl.T_END

def f(x): return f"{x:.3f}".rstrip("0").rstrip(".")
def attr(g): return html.escape(json.dumps(g, separators=(",", ":")), quote=True)

# --- colour grade: HF "Film Memory" seed + highlight recovery for harsh daylight ------------------
BASE = {"preset": "vintage-wash", "intensity": 0.55,
        "adjust": {"exposure": -0.04, "contrast": 0.08, "highlights": -0.32, "whites": -0.12, "shadows": 0.08,
                   "temperature": 0.05, "vibrance": 0.06},
        "details": {"vignette": 0.14, "grain": 0.1, "grainSize": 0.2, "grainRoughness": 0.6}}
TWEAK = {   # per-shot lighting (exposure / highlights)
    "everyone": {"exposure": -0.1, "highlights": -0.42, "whites": -0.2},
    "group": {"exposure": 0.02, "highlights": -0.4, "shadows": 0.14},
    "hook": {"exposure": -0.04, "highlights": -0.36},
}
def grade(sid):
    g = json.loads(json.dumps(BASE)); g["adjust"].update(TWEAK.get(sid, {})); return g

P = []
for i, s in enumerate(SHOTS):
    tail = 0.0
    P.append(f'      <div class="shotwrap" id="w-{s["id"]}" style="z-index:{10 + i}">\n'
             f'        <video id="v-{s["id"]}" class="clip shot" src="assets/clips/{s["id"]}.mp4" data-start="{f(s["start"])}" '
             f'data-duration="{f(s["dur"] + tail)}" data-track-index="1" muted playsinline '
             f'data-color-grading="{attr(grade(s["id"]))}"></video>\n      </div>')
shots_html = "\n".join(P); P.clear()

# --- lyrics (exact words from the reference video; timing from the song transcript) -------------
LYR = [  # (start, end, [(word, offset)], gold words)
    (2.2, 7.75, [("Ada", 0), ("senang,", .36), ("ada", 2.18), ("sedih", 2.96), ("bersama", 3.76)], {"bersama"}),
    (7.85, 14.3, [("Terukir", .09), ("di", 2.59), ("dinding", 3.03), ("hati", 3.75), ("selamanya", 4.65)], {"hati"}),
    (14.45, 20.7, [("Teman", .09), ("sejati", 1.63), ("tak", 2.83), ("pernah", 3.57), ("bertanya", 4.43)], {"sejati"}),
    (20.8, 28.1, [("Menghulurkan", .08), ("tangan", 3.46), ("tanpa", 4.96), ("diminta", 6.28)], {"tangan"}),
    # verse 1 as actually sung in "Teman Sejati - Nidji" (transcribed twice)
    (28.2, 34.55, [("Apa", .08), ("lagi", 1.6), ("yang", 2.45), ("lebih", 2.88), ("bermakna", 3.73)], {"bermakna"}),
    (34.65, 42.15, [("Persahabatan", .1), ("begitu", 2.5), ("berharga", 3.73)], {"berharga"}),
    (42.3, 48.35, [("Percaya,", .1), ("bersama", 1.46), ("semua", 4.16), ("bisa", 5.6)], {"bersama"}),
    (48.45, 54.9, [("Percaya,", .13), ("bersama", 2.11), ("semua", 3.75), ("bisa", 5.51)], {"bisa"}),
    # verse 2 over the leaving montage
    (72.75, 77.65, [("Ada", .09), ("senang,", 1.49), ("ada", 2.89), ("sedih", 3.73), ("bersama", 4.63)], {"bersama"}),
]
END_LYR = (79.45, 86.2, [("Terukir", .05), ("menjadi", 2.4), ("memori", 3.45), ("indah.", 4.7)], {"memori", "indah."})
T_THANKS = 84.55
for i, (s, e, words, gold) in enumerate(LYR + [END_LYR]):
    spans = "".join(f'<span class="lw{" g" if w.strip(",.") in gold else ""}" data-at="{o}">{html.escape(w)}</span>' for w, o in words)
    P.append(f'      <div id="lyr-{i}" class="clip lyr{" endlyr" if i == len(LYR) else ""}" data-start="{f(s)}" data-duration="{f(e - s)}" data-track-index="6">'
             f'<div class="lyr-in">{spans}</div></div>')
lyr_html = "\n".join(P); P.clear()

QUOTES, _t = [], edl.T_SIAP
for k, (a, b, txt) in enumerate(edl.GROUP_SEGS):
    QUOTES.append((_t, _t + (b - a), txt, "big" if k else "", "PERMATA HATI TAHUN 6" if k else ""))
    _t += b - a
for i, (s, e, txt, cls, who) in enumerate(QUOTES):
    w = f'<div class="qt-who">— {who}</div>' if who else ""
    P.append(f'      <div id="qt-{i}" class="clip qt" data-start="{f(s)}" data-duration="{f(e - s)}" data-track-index="7">'
             f'<div class="qt-in"><div class="qt-txt {cls}">{html.escape(txt)}</div>{w}</div></div>')
qt_html = "\n".join(P); P.clear()

LEAKS = [("leak-a", 1.55, 2.2), ("leak-b", END_START - 0.5, 1.8)]
for cid, s, d in LEAKS:
    P.append(f'      <div id="{cid}" class="clip leak" data-layout-allow-overflow data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" '
             f'data-start="{f(s)}" data-duration="{f(d)}" data-width="1080" data-height="1920" data-track-index="9"></div>')
leak_html = "\n".join(P); P.clear()

SFX_DUR = {"impact-bass-1": 2.12, "whoosh": 0.57, "whoosh-short": 0.57, "riser": 10.03, "sparkle": 1.8, "chime": 2.5}
SFX = [("whoosh", 2.25, 0.22, 0), ("sparkle", 2.45, 0.28, 0), ("riser", edl.T_EV0 - 1.6, 0.26, 1.4),
       ("impact-bass-1", edl.T_EV0 - 0.02, 0.32, 0), ("whoosh-short", edl.T_EV1 - 0.1, 0.22, 0),
       ("chime", END_START + 0.05, 0.3, 0), ("sparkle", T_THANKS, 0.2, 0)]
for i, (n, s, v, ms) in enumerate(SFX):
    d = min(SFX_DUR[n] - ms, TOTAL - s)
    P.append(f'      <audio id="sfx-{i}" class="clip" src="assets/sfx/{n}.mp3" data-start="{f(s)}" data-duration="{f(d)}" '
             + (f'data-media-start="{ms}" ' if ms else "") + f'data-volume="{v}" data-track-index="12"></audio>')
sfx_html = "\n".join(P); P.clear()

ev_shot = next(s for s in SHOTS if s["id"] == "everyone")
bars = [t for t in edl.BEATS if EV["t0"] - 0.01 <= t <= EV["t1"]][::4]
T = {"total": TOTAL, "shots": SHOTS, "end_start": END_START, "thanks": T_THANKS, "hook_end": edl.T_STORY0, "hook_sub": 0.85,
     "title": [edl.T_STORY0, 6.6], "ev": {"t0": EV["t0"], "t1": EV["t1"], "slots": EV["slots"], "bars": bars},
     "flashes": [[edl.T_STORY0, 0.25, 0.5], [edl.T_EV0, 0.55, 0.35], [edl.T_EV1, 0.3, 0.4], [END_START, 0.45, 0.6]] + [[edl.T_SIAP + sum(b - a for a, b, _ in edl.GROUP_SEGS[:k]), 0.22, 0.3] for k in (1, 2)]}

page = open(os.path.join(ROOT, "build", "template.html")).read()
for k, v in {"{{TOTAL}}": f(TOTAL), "{{SHOTS}}": shots_html, "{{LYRICS}}": lyr_html, "{{QUOTES}}": qt_html,
             "{{LEAKS}}": leak_html, "{{SFX}}": sfx_html, "{{HOOK_DUR}}": f(edl.T_STORY0),
             "{{TITLE_START}}": f(edl.T_STORY0), "{{TITLE_DUR}}": f(6.6 - edl.T_STORY0),
             "{{EV_START}}": f(ev_shot["start"]), "{{EV_DUR}}": f(ev_shot["dur"]),
             "{{END_START}}": f(END_START), "{{END_DUR}}": f(TOTAL - END_START),
             "{{END_BG_START}}": f(END_START), "{{END_BG_DUR}}": f(TOTAL - END_START),
             "{{TIMELINE_JSON}}": json.dumps(T)}.items():
    page = page.replace(k, v)
open(os.path.join(ROOT, "index.html"), "w").write(page)
print("total", TOTAL, "shots", len(SHOTS), "lyrics", len(LYR))
