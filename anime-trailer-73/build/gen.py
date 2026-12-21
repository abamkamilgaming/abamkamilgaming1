"""Generate index.html for the FMA-OP-style 7.3 trailer.  Run from the project root:  python3 build/gen.py"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from edl import SHOTS, TOTAL
from opcredits import LYRICS, OPCREDITS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = "GENSHIN73XYZ"   # placeholder: swap for the dedicated redemption code from the program
E = html.escape


def f(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


# grading: premium base + per-shot trims so each shot sits in the FMA shot's colour family
HOT = {"s04": -0.4, "s14": -0.35, "s15": -0.45, "s20": -0.3, "s30": -0.3, "s46": -0.3, "s58": -0.45, "s64": -0.4,
       "s66": -0.3, "s67": -0.35, "s68": -0.2, "s05": -0.3, "s31": -0.3, "s33": -0.3, "s40": -0.25}
WARM = {"s09": 0.12, "s10": 0.15, "s13": 0.22, "s29": 0.12, "s59": 0.1, "s08": 0.1, "s11": 0.06,
        # FMA desert / rooftop-explosion shots are orange: push the matched Genshin shots into that family
        "s60": 0.2, "s61": 0.2, "s62": 0.2, "s63": 0.2, "s47": 0.15}   # the orange family itself is toned in cut.py
TINT = {}


def grade(sid):
    return {"preset": "deep-contrast", "intensity": 0.5,
            "adjust": {"exposure": 0.0 if sid in HOT else 0.02, "contrast": 0.14, "highlights": HOT.get(sid, -0.2),
                       "whites": -0.12 if sid in HOT else -0.05, "shadows": 0.06, "blacks": -0.1, "vibrance": 0.24,
                       "saturation": 0.04, "temperature": WARM.get(sid, -0.02), "tint": TINT.get(sid, 0)},
            "details": {"vignette": 0.3}, "effects": {"bloom": 0.28 if sid in HOT else 0.18}}


def attr(g):
    return E(json.dumps(g, separators=(",", ":")), quote=True)


P = []
for i, s in enumerate(SHOTS):
    sid, src, ss, t0, t1 = s[:5]
    g = "" if src == "-" else f' data-color-grading="{attr(grade(sid))}"'
    P.append(f'      <div class="shotwrap" id="w-{sid}" style="z-index:{10 + i}">\n'
             f'        <video id="v-{sid}" class="clip shot" src="assets/clips/{sid}.mp4" data-start="{f(t0)}" '
             f'data-duration="{f(t1 - t0)}" data-track-index="1" muted playsinline{g}></video>\n      </div>')
shots_html = "\n".join(P); P.clear()

for i, (s, e, txt) in enumerate(LYRICS):
    P.append(f'      <div id="ly-{i}" class="clip lyr" data-start="{f(s)}" data-duration="{f(e - s)}" data-track-index="6">'
             f'<div class="lyr-in">{E(txt)}</div></div>')
for i, (s, e, items) in enumerate(OPCREDITS):
    inner = []
    for kind, x, y, txt, al in items:
        pos = f"left:{x}px" if al == "l" else f"left:{x - 900}px;width:1800px;text-align:center"
        inner.append(f'<div class="oc oc-{kind}" style="{pos};top:{y}px">{E(txt)}</div>')
    P.append(f'      <div id="oc-{i}" class="clip ocb" data-start="{f(s)}" data-duration="{f(e - s)}" data-track-index="7">'
             f'<div class="ocb-in">{"".join(inner)}</div></div>')
cred_html = "\n".join(P); P.clear()

# white flashes on the OP's flash cuts
FLASH = [(21.0, 0.9), (35.4, 0.7), (42.57, 0.4), (46.3, 0.5), (52.83, 0.35), (54.5, 0.5), (56.17, 0.6), (60.47, 0.4),
         (66.33, 0.4), (68.97, 0.6), (69.53, 0.5), (82.37, 0.5), (85.43, 0.5), (86.67, 1.0), (87.1, 0.8)]
T = {"total": TOTAL, "shots": [[s[0], s[3], s[4], s[8]] for s in SHOTS], "flash": FLASH}
page = open(os.path.join(ROOT, "build", "template.html")).read()
for k, v in {"{{TOTAL}}": f(TOTAL), "{{SHOTS}}": shots_html, "{{CREDITS}}": cred_html, "{{CODE}}": CODE,
             "{{TIMELINE_JSON}}": json.dumps(T)}.items():
    page = page.replace(k, v)
open(os.path.join(ROOT, "index.html"), "w").write(page)
print("ok", TOTAL, "s,", len(SHOTS), "shots,", len(LYRICS), "lyrics,", len(OPCREDITS), "credit blocks")
