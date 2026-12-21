"""Generate index.html for the 7.3 anime trailer.  Run from the project root:  python3 build/gen.py"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from edl import SHOTS, VO, TOTAL, GAP

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = "GENSHIN73XYZ"   # placeholder: swap for the dedicated redemption code from the program
E = html.escape


def f(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def vo_span(v):
    d = sum(b - a for a, b in v[2]) + GAP * (len(v[2]) - 1)
    return v[3], v[3] + d


# ---- grading: one premium base, per-shot exposure/highlight trims -------------------------------
HOT = {"h2": -0.45, "h3": -0.2, "t1": -0.15, "c1": -0.35, "c4": -0.5, "m3": -0.45, "m7": -0.5, "m8": -0.5,
       "a2": -0.25, "a5": -0.2, "b5": -0.6, "c5": -0.25, "c6": -0.25, "e1": -0.15, "o1": -0.1}
DIM = {"b5": -0.12, "c4": -0.08, "o2": 0.08, "d1": 0.05, "a1": 0.04, "c2": 0.04}


def grade(sid):
    return {"preset": "deep-contrast", "intensity": 0.5,
            "adjust": {"exposure": round(DIM.get(sid, 0) + (0.0 if sid in HOT else 0.02), 3), "contrast": 0.14,
                       "highlights": HOT.get(sid, -0.22), "whites": -0.12 if sid in HOT else -0.05,
                       "shadows": 0.06, "blacks": -0.1, "vibrance": 0.26, "saturation": 0.04, "temperature": -0.02},
            "details": {"vignette": 0.3}, "effects": {"bloom": 0.28 if sid in HOT else 0.2}}


def attr(g):
    return E(json.dumps(g, separators=(",", ":")), quote=True)


P = []
for i, (sid, src, ss, t0, t1, cx, full) in enumerate(SHOTS):
    P.append(f'      <div class="shotwrap" id="w-{sid}" style="z-index:{10 + i}">\n'
             f'        <video id="v-{sid}" class="clip shot" src="assets/clips/{sid}.mp4" data-start="{f(t0)}" '
             f'data-duration="{f(t1 - t0)}" data-track-index="1" muted playsinline data-color-grading="{attr(grade(sid))}"></video>\n'
             f'      </div>')
shots_html = "\n".join(P); P.clear()

# ---- subtitles (EN line + BM translation) for every voice line after the hook ---------------------
for v in VO[1:]:
    s, e = vo_span(v)
    P.append(f'      <div id="sub-{v[0]}" class="clip sub" data-start="{f(s - 0.05)}" data-duration="{f(e - s + 0.25)}" data-track-index="6">'
             f'<div class="sub-in"><div class="sub-who">{E(v[4])}</div><div class="sub-en">“{E(v[5])}”</div>'
             f'<div class="sub-bm">{E(v[6])}</div></div></div>')
subs_html = "\n".join(P); P.clear()

# ---- act badges (STYLE: dark pill, glowing orange border, numbered circle) --------------------------
ACTS = [(12.6, 25.5, 1, "Pengorbanan Tsaritsa"), (25.5, 34.0, 2, "7 Gnosis · Kontrak Terakhir"),
        (34.0, 44.5, 3, "Lawan Heavenly Principles"), (48.5, 55.6, 4, "Apa Lepas Snezhnaya?")]
for s, e, n, label in ACTS:
    P.append(f'      <div id="act-{n}" class="clip act" data-start="{f(s)}" data-duration="{f(e - s)}" data-track-index="5">'
             f'<div class="act-in"><span class="act-n">{n}</span><span class="act-k">BAB {n}/4</span>'
             f'<span class="act-dot">·</span><span class="act-l">{E(label)}</span></div></div>')
acts_html = "\n".join(P); P.clear()

# ---- character intro cards (anime-opening style: slash panel + name + katakana) ---------------------
CHARS = [("ch-ana", 18.75, 21.15, "ANASTASYA", "CRYO ARCHON · TSARITSA", "アナスタシア", "ice"),
         ("ch-ven", 25.55, 27.35, "VENTI", "ANEMO ARCHON · BARBATOS", "ウェンティ", "anemo"),
         ("ch-zl", 28.45, 30.65, "ZHONGLI", "GEO ARCHON · MORAX", "鍾離", "geo"),
         ("ch-asm", 50.05, 51.55, "ASMODAY", "DEWA YANG PISAHKAN SI KEMBAR", "アスモデウス", "red"),
         ("ch-lum", 53.25, 55.55, "KEMBAR TRAVELER", "DAH JUMPA… TAPI DENGAN SIAPA?", "旅人の片割れ", "gold")]
for cid, s, e, name, role, jp, tone in CHARS:
    P.append(f'      <div id="{cid}" class="clip chr {tone}" data-start="{f(s)}" data-duration="{f(e - s)}" data-track-index="7">'
             f'<div class="chr-slash"></div><div class="chr-txt"><div class="chr-jp">{E(jp)}</div>'
             f'<div class="chr-name">{E(name)}</div><div class="chr-role">{E(role)}</div></div></div>')
chars_html = "\n".join(P); P.clear()

# ---- stickers (channel identity: big tilted words on the key beats) ----------------------------------
STK = [("st-kontrak", 29.6, 31.55, "KONTRAK", "TERAKHIR!", "gold", -5),
       ("st-6thn", 5.0, 6.95, "6 TAHUN", "FORESHADOW", "gold", 4),
       ("st-why", 53.6, 55.55, "KENAPA", "BERSAMA?!", "red", -4)]
for sid, s, e, top, big, cls, rot in STK:
    P.append(f'      <div id="{sid}" class="clip stk" data-start="{f(s)}" data-duration="{f(e - s)}" data-track-index="8" data-rot="{rot}">'
             f'<div class="stk-in"><span class="stk-top">{E(top)}</span><span class="stk-big {cls}">{E(big)}</span></div></div>')
stk_html = "\n".join(P); P.clear()

# ---- SFX ---------------------------------------------------------------------------------------------
SFX_DUR = {"impact-bass-1": 2.12, "impact-bass-2": 2.59, "whoosh": 0.57, "whoosh-short": 0.57, "pop": 0.72,
           "glitch-1": 2.64, "ping": 1.32, "riser": 10.03, "sparkle": 1.8, "chime": 2.5, "notification": 2.46}
SFX = [("impact-bass-1", 0.0, 0.55), ("whoosh", 4.18, 0.4), ("sparkle", 5.0, 0.25),
       ("glitch-1", 10.12, 0.3), ("impact-bass-2", 10.18, 0.6), ("sparkle", 10.6, 0.3),
       ("whoosh-short", 12.55, 0.35), ("ping", 18.75, 0.3),
       ("whoosh-short", 25.45, 0.35), ("ping", 25.6, 0.28), ("ping", 28.5, 0.28), ("impact-bass-2", 29.55, 0.4),
       ("whoosh-short", 33.95, 0.35), ("whoosh", 40.05, 0.3),
       ("impact-bass-1", 44.45, 0.6), ("whoosh-short", 45.35, 0.3), ("whoosh-short", 46.2, 0.3),
       ("whoosh-short", 47.2, 0.3), ("impact-bass-2", 48.45, 0.55), ("ping", 50.1, 0.28),
       ("impact-bass-1", 53.2, 0.4), ("pop", 53.6, 0.4),
       ("chime", 55.6, 0.3), ("pop", 56.2, 0.4), ("pop", 56.8, 0.4), ("ping", 57.4, 0.3), ("notification", 58.6, 0.35)]
for i, (name, s, vol) in enumerate(SFX):
    P.append(f'      <audio id="sfx-{i}" class="clip" src="assets/sfx/{name}.mp3" data-start="{f(s)}" '
             f'data-duration="{f(min(SFX_DUR[name], TOTAL - s))}" data-volume="{vol}" data-track-index="12"></audio>')
sfx_html = "\n".join(P); P.clear()

# flash hits: title drop, act changes, montage cuts, act 4, end card
FLASH = [(4.30, 0.85), (10.20, 1.0), (12.60, 0.35), (25.50, 0.35), (34.0, 0.45), (44.50, 0.8), (44.95, 0.5), (45.40, 0.5),
         (45.80, 0.5), (46.25, 0.5), (46.75, 0.5), (47.25, 0.6), (47.85, 0.6), (48.50, 1.0), (55.60, 0.7)]
T = {"total": TOTAL, "shots": [[s[0], s[3], s[4]] for s in SHOTS], "flash": FLASH,
     "chars": [[c[0], c[1], c[2]] for c in CHARS]}
page = open(os.path.join(ROOT, "build", "template.html")).read()
for k, v in {"{{TOTAL}}": f(TOTAL), "{{SHOTS}}": shots_html, "{{SUBS}}": subs_html, "{{ACTS}}": acts_html,
             "{{CHARS}}": chars_html, "{{STICKERS}}": stk_html, "{{SFX}}": sfx_html, "{{CODE}}": CODE,
             "{{TIMELINE_JSON}}": json.dumps(T)}.items():
    page = page.replace(k, v)
open(os.path.join(ROOT, "index.html"), "w").write(page)
print("ok", TOTAL, "s,", len(SHOTS), "shots,", len(VO), "lines")
