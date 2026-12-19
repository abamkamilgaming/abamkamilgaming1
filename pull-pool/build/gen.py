"""Generate pull-pool/index.html (HyperFrames) from build/words.json + the overlay spec below.
Event times are SOURCE seconds in the stream recording; rt() maps them onto the cut (last occurrence wins,
so the cold-open hook re-using the reveal clip never steals events). Usage: python3 build/gen.py"""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "build"))
from edit import VARIANT, SUFFIX
WJ = json.load(open(os.path.join(ROOT, "build", f"words{SUFFIX}.json")))
PIECES, DUR = WJ["pieces"], WJ["dur"]
CTA_LEN = 2.8

def rt(src):
    best, acc = None, 0.0
    for a, b, s, _ in PIECES:
        if a - 1e-3 <= src <= b + 1e-3: best = acc + (min(max(src, a), b) - a) / s
        acc += (b - a) / s
    if best is None:  # in a removed gap: snap to the next kept moment
        acc = 0.0
        for a, b, s, _ in PIECES:
            if a > src: return round(acc, 3)
            acc += (b - a) / s
        return round(acc, 3)
    return round(best, 3)

HOOK = round((PIECES[0][1] - PIECES[0][0]) / PIECES[0][2], 3)   # whole cold-open clip
CTA = round(DUR - 0.2, 3)
TOTAL = round(CTA + CTA_LEN, 3)
LOOP = VARIANT.startswith("s15")          # no CTA card: last frame cuts straight back to the scream
if LOOP: CTA = TOTAL = DUR
GOLD_T = rt(2647.75)            # meteor turns gold in the last pull
REVEAL_T = rt(2681.35)          # skip -> two gold cards

def f(x): return f"{x:.3f}".rstrip("0").rstrip(".")
def attr(o): return html.escape(json.dumps(o, separators=(",", ":")), quote=True)
def esc(t): return html.escape(t)

# ---------------------------------------------------------------- captions
FIX = {"sarissa": "Tsaritsa", "sariksa": "Tsaritsa", "nikah": "Danica", "nika": "Danica", "simpat": "C4",
       "poolkan": "pullkan", "the": "", "staffull": "", "stafful": "Astaghfirullah", "allah": "", "woooooohhhhh": "WOOOH!",
       "laaa": "LAAA!", "si": "", "lima": "C5", ".18": "", "18": ""}
FIX_AT = {2392.65: "sempat", 3001.62: "pull", 2169.13: "2:18", 2171.67: "2:18", 2690.06: "", 1387.07: "Ini",
          2998.32: "Pool,"}
if VARIANT == "s15p": FIX_AT[3003.36] = "R2!"
GOLD = {"tsaritsa", "danica", "c2r1", "c0r1", "c3", "r2", "c4", "c5", "c6", "c5r2", "pool", "pool,", "double", "early", "skip",
        "2:18", "keras", "gold", "indah", "c5!", "astaghfirullah", "laaa!"}
words = []
for w, s, e, src in WJ["words"]:
    key = round(src, 2)
    if key in FIX_AT: w = FIX_AT[key]
    else:
        lw = w.lower().strip(",.!?")
        if lw in FIX: w = FIX[lw]
    if not w: continue
    words.append([w, s, e])
mute = [(0, HOOK), (CTA - 0.05, TOTAL)]
def muted(t): return any(a - 0.01 <= t < b for a, b in mute)
groups, cur = [], []
for j, w in enumerate(words):
    cur.append(w)
    nxt = words[j + 1] if j + 1 < len(words) else None
    txt = " ".join(x[0] for x in cur)
    brk = len(cur) >= 3 or len(txt) >= 12 or w[0][-1] in ",.!?" or nxt is None or nxt[1] - w[2] > 0.2
    if nxt and len(cur) == 1 and len(w[0]) <= 3 and w[0][-1] not in ",.!?" and nxt[1] - w[2] < 0.2: brk = False
    if brk: groups.append(cur); cur = []
caps = [{"w": [x[0] for x in g], "s": g[0][1], "e": g[-1][2]} for g in groups if not muted(g[0][1])]
for a, b in zip(caps, caps[1:]):
    a["e"] = round(min(max(a["e"] + 0.12, a["s"] + 0.3), b["s"]), 3)
if caps: caps[-1]["e"] = round(min(caps[-1]["e"] + 0.3, CTA), 3)
def clean(w): return re.sub(r"[^\w:!,]", "", w.lower())
P = []
for i, c in enumerate(caps):
    spans = "".join(f'<span class="w{" g" if clean(w) in GOLD or clean(w).strip(",!") in GOLD else ""}">{esc(w.strip(",.").upper())}</span>' for w in c["w"])
    P.append(f'        <div id="cap-{i}" class="clip cap" data-start="{f(c["s"])}" data-duration="{f(max(0.1, c["e"] - c["s"]))}">'
             f'<div class="cap-in">{spans}</div></div>')
cap_html = "\n".join(P)

# ---------------------------------------------------------------- overlays (source times)
BUBBLES = [  # (src, secs, text, chip)
    (1392.5, 3.4, "Bang, tolong pullkan akaun saya!", "REQUEST"),
]
STICKERS = [  # (src, secs, "L1|L2", class, sub)
    (1333.1, 2.4, "DANICA \u2713", "c-green", "MENANG EARLY!", 1530, 104),
    (1698.3, 2.1, "C6??", "c-gold", "YAKIN BETUL"),
    (2154.1, 1.0, "SUMPAH|KERAS!", "c-red", ""),
    (2169.1, 3.5, "2:18|PAGI", "c-cyan", "MATA DAH BERAT"),
    (2643.5, 2.6, "LAST|PULL", "c-white", "BISMILLAH..."),
    (2647.75, 1.8, "GOLD!!!", "c-gold", ""),
    (2669.5, 2.6, "TSARITSA!", "c-cyan", "C4 DAH MASUK"),
    (2681.4, 2.4, "DOUBLE!!", "c-gold", "2x TSARITSA"),
    (2684.4, 2.2, "C5!!!", "c-gold", ""),
    (2689.2, 1.8, "ASTAGHFIRULLAH", "c-white", ""),
    (2719.5, 1.9, "SKIP =|DOUBLE", "c-gold", ""),
    (2837.4, 3.6, "TARGET C4|DAPAT C5", "c-gold", "ALLAH BAGI LEBIH"),
    (2864.9, 3.4, "PRO TIP:|TEKAN SKIP", "c-cyan", "100% WORK (KOT)"),
]
MEMES = [(2683.1, "zoom", 1.2), (2154.2, "shake", 0.3), (2689.2, "zoomslow", 1.8), (2864.9, "zoom", 1.0), (2169.1, "zoomslow", 1.4),
         (1698.3, "zoom", 0.9)]
SFX = [  # (src, file, vol)
    (1392.5, "pop", 0.55),
    (1333.1, "yay", 0.35),
    (1698.3, "vine-boom", 0.5),
    (2154.1, "faaah", 0.45),
    (2169.1, "sad", 0.3),
    (2385.8, "whoosh-short", 0.4),
    (2580.5, "whoosh-short", 0.4),
    (2643.5, "riser", 0.55),
    (2647.75, "impact-bass-1", 0.7),
    (2647.75, "sparkle", 0.6),
    (2681.4, "impact-bass-2", 0.7),
    (2681.4, "sparkle", 0.55),
    (2689.2, "illuminati", 0.0),
    (2719.5, "ping", 0.45),
    (2837.4, "cute-wow", 0.45),
    (2864.9, "illuminati", 0.35),
    (2998.4, "whoosh", 0.4),
]
# scenes: (src_a, src_b, kind, spec)  items: (src, ...) appear on the spoken word
SCENES = [
    (820.2, 827.6, "cards", dict(kicker="TARGET POOL", kav="pool.png",
        cards=[(820.4, "tsaritsa.jpg", "TSARITSA", "C2R1", False), (822.4, "danica.jpg", "DANICA", "C0R1", False)],
        pill=(825.0, "Lebih? Habiskan kat banner Tsaritsa"))),
    (2385.7, 2393.4, "stat", dict(kicker="PREDICTION ABAM", big="C4", big_at=2390.0, unit="SAHAJA",
        chips=[(2392.6, "C6? TAK SEMPAT")])),
    (2580.4, 2588.2, "stat", dict(kicker="SETAKAT NI", img="tsaritsa.jpg", big="C3 R2", big_at=2585.0, unit="TSARITSA",
        chips=[(2586.2, "TINGGAL LAST PULL")])),
    (2998.4, 3006.0, "cards", dict(kicker="HASIL AKAUN POOL", kav="pool.png",
        cards=[(2998.9, "tsaritsa.jpg", "TSARITSA", "C5R2", True), (2999.5, "danica.jpg", "DANICA", "C0R1", False)],
        pill=(3000.3, "Terima kasih Pool!"))),
]
GAME = [(0, "fit", 400 if VARIANT != "b" else 330), (HOOK, "fit", 130), (rt(1331.0), "fit", 130), (rt(1698.2), "fit", 130),
        (rt(2669.4), "cover", 0.42), (rt(2679.6), "fit", 130)]

if LOOP:
    BUBBLES = [(2582.25, 2.3, "Bang, tolong pullkan akaun saya!", "REQUEST")]
    STICKERS = [
        (2585.0, 1.9, "C3 R2", "c-cyan", "TINGGAL LAST PULL"),
        (2647.25, 0.48, "LAST PULL", "c-white", ""),
        (2647.75, 1.7, "GOLD!!!", "c-gold", ""),
        (2649.75, 0.6, "TSARITSA!", "c-cyan", ""),
        (2681.4, 1.5, "DOUBLE!!", "c-gold", "2x TSARITSA"),
        (2684.4, 1.9, "C5!!!", "c-gold", ""),
        (2719.5, 1.85, "SKIP =|DOUBLE", "c-gold", ""),
    ]
    MEMES = [(2683.1, "zoom", 1.2), (2719.5, "zoom", 0.9)]
    SFX = [(2582.25, "pop", 0.55), (2585.0, "whoosh-short", 0.4), (2647.2, "riser", 0.5), (2647.75, "impact-bass-1", 0.7),
           (2647.75, "sparkle", 0.6), (2681.4, "impact-bass-2", 0.7), (2681.4, "sparkle", 0.55), (2719.5, "ping", 0.45)]
    SCENES = []
    GAME = [(0, "fit", 330), (HOOK, "fit", 130)]
if VARIANT == "s15p":
    BUBBLES = []
    STICKERS = [   # clean: only the two big beats
        (2647.75, 1.6, "GOLD!!!", "c-gold", ""),
        (2684.4, 1.9, "C5!!!", "c-gold", ""),
    ]
    MEMES = [(2683.1, "zoom", 1.2), (2840.64, "zoom", 0.8)]
    SFX = [(2647.2, "riser", 0.5), (2647.75, "impact-bass-1", 0.7), (2647.75, "sparkle", 0.6), (2681.15, "impact-bass-2", 0.7),
           (2681.15, "sparkle", 0.55), (2837.45, "whoosh", 0.4), (2840.64, "cute-wow", 0.45), (3003.4, "ping", 0.45)]
    SCENES = [(2839.6, 3004.0, "stat", dict(kicker="HASIL AKAUN POOL", kav="pool.png", img="tsaritsa.jpg", big="C5 R2", big_at=2840.3,
                unit="TSARITSA"))]

# ---------------------------------------------------------------- placement
ZONE = (925, 1600)
PLACED = []
def place(t0, t1, h, pref=None):
    lo, hi = ZONE
    for y in ([pref] if pref else []) + list(range(lo + 110, hi - h + 1, 10)):
        if y + h > hi: continue
        if all(not (a < t1 and t0 < b and y < y2 + 14 and y1 < y + h + 14) for a, b, y1, y2 in PLACED):
            PLACED.append((t0, t1, y, y + h)); return y
    return None

# scenes first: they own the panel; stickers during a scene sit lower
SCENEWIN, P = [], []
def at_attr(v): return f'data-at="{f(v)}"'
for i, (a, b, kind, sp) in enumerate(SCENES):
    t0 = max(rt(a), HOOK + 0.05); t1 = min(rt(b) + 0.4, CTA - 0.05)
    SCENEWIN.append((t0, t1))
    def at(x, k=0):
        v = t0 + 0.15 + 0.12 * k if x is None else max(rt(x), t0 + 0.15 + 0.12 * k)
        return at_attr(min(v, t1 - 0.6))
    body = []
    kav = f'<img class="sc-kav" src="assets/img/{sp["kav"]}" alt="" />' if sp.get("kav") else ""
    body.append(f'<div class="sc-kicker" {at(None)}>{kav}{esc(sp["kicker"])}</div>')
    if kind == "cards":
        cards = "".join(f'<div class="sc-card{" gold" if g else ""}" {at(x, k + 1)}><img src="assets/img/{img}" alt="" />'
                        f'<div class="cap2"><div class="n">{esc(n)}</div><div class="c">{esc(c)}</div></div></div>'
                        for k, (x, img, n, c, g) in enumerate(sp["cards"]))
        body.append(f'<div class="sc-cards">{cards}</div>')
    elif kind == "stat":
        img = (f'<img class="sc-img sc-side" style="border-radius:28px;object-fit:cover;object-position:50% 8%;border:4px solid #ffd23f" '
               f'src="assets/img/{sp["img"]}" alt="" {at(None, 1)} />') if sp.get("img") else ""
        body.append(f'<div class="sc-statrow">{img}<div {at(sp.get("big_at"), 2)}><div class="sc-big" style="font-size:{240 if len(sp["big"]) < 4 else 190}px">'
                    f'{esc(sp["big"])}</div><div class="sc-unit">{esc(sp["unit"])}</div></div></div>')
        if sp.get("chips"):
            body.append('<div class="sc-chips">' + "".join(f'<div class="sc-chip" {at(x, 3 + k)}>{esc(t)}</div>' for k, (x, t) in enumerate(sp["chips"])) + '</div>')
    pill = ""
    if sp.get("pill"):
        x, t = sp["pill"]; pill = f'<div class="sc-pill" {at(x, 6)}><span>{esc(t)}</span></div>'
    streaks = "".join(f'<div class="sc-streak" style="top:{y}px;opacity:{o}"></div>' for y, o in ((150, .7), (330, .45), (610, .6), (780, .4)))
    P.append(f'      <div id="sc-{i}" class="clip scene" data-start="{f(t0)}" data-duration="{f(t1 - t0)}" data-track-index="16">'
             f'<div class="sc-bg"><div class="sc-beam"></div>{streaks}</div>'
             f'<div class="sc-body">{"".join(body)}</div>{pill}</div>')
scene_html = "\n".join(P)
def in_scene(t0, t1): return any(a < t1 and t0 < b for a, b in SCENEWIN)

P = []
for i, (src, d, text, chip) in enumerate(BUBBLES):
    t = rt(src); lines = max(1, -(-len(text) // 27)); h = 70 + lines * 56 + 40
    top = place(t, t + d, h) or 1300
    P.append(f'      <div id="bub-{i}" class="clip bub" style="top:{top}px" data-start="{f(t)}" data-duration="{f(d)}" data-track-index="6">'
             f'<div class="bub-in"><div class="bub-av" style="border-color:#ffd23f"><img src="assets/img/pool.png" alt="" /></div><div class="bub-card">'
             f'<div class="bub-name"><b>Pool</b><span class="bub-chip">{esc(chip)}</span></div>'
             f'<div class="bub-txt">{esc(text)}</div></div></div></div>')
bub_html = "\n".join(P)

P = []
for i, (src, d, big, cls, sub, *ov) in enumerate(STICKERS):
    t = rt(src); d = min(d, CTA - 0.05 - t)
    parts_ = big.split("|")
    size = ov[1] if len(ov) > 1 else min(150, int(820 / (max(len(x) for x in parts_) * 0.74)))
    h = int(len(parts_) * size + (84 if sub else 0) + 20)
    if ov: top = ov[0]; PLACED.append((t, t + d, top, top + h))
    else: top = place(t, t + d, h)
    if top is None:
        size = int(size * 0.8); h = int(len(parts_) * size + (84 if sub else 0) + 20); top = place(t, t + d, h)
    if top is None: print("WARN sticker no room", big); top = ZONE[1] - h
    inner = "".join(f'<span class="big {cls}" style="font-size:{size}px">{esc(x)}</span>' for x in parts_)
    if sub: inner += f'<span class="sub">{esc(sub)}</span>'
    P.append(f'      <div id="stk-{i}" class="clip stk" style="top:{top}px" data-start="{f(t)}" data-duration="{f(d)}" data-track-index="7">'
             f'<div class="stk-in">{inner}</div></div>')
stk_html = "\n".join(P)

# ---------------------------------------------------------------- sfx + music
_dur = {}
def sdur(n):
    if n not in _dur:
        _dur[n] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                        os.path.join(ROOT, "assets", "sfx", n + ".mp3")], capture_output=True, text=True).stdout)
    return _dur[n]
sfx = [(0.0, "impact-bass-1", 0.6), (0.3, "sparkle", 0.5), (HOOK - 0.1, "whoosh", 0.45)]
sfx += [(rt(s), n, v) for s, n, v in SFX if v > 0]
if not LOOP: sfx += [(CTA, "whoosh", 0.4), (CTA + 1.5, "notification", 0.45)]
P = []
for i, (t, n, v) in enumerate(sorted(sfx)):
    t = max(0.0, t - (0.9 if n == "riser" else 0))
    P.append(f'      <audio id="sfx-{i}" class="clip" src="assets/sfx/{n}.mp3" data-start="{f(t)}" '
             f'data-duration="{f(min(sdur(n), TOTAL - t))}" data-volume="{v}" data-track-index="{20 + i % 4}"></audio>')
sfx_html = "\n".join(P)
CHORUS = 46.95   # Last Surprise: chorus slam right after "you'll never see it coming"
M0 = ("lp1000.mp3", 0, 0.16) if VARIANT == "s15p" else ("last-surprise.mp3", CHORUS, 0.2)
music_html = "\n".join([
    f'      <audio id="bgm0" class="clip" src="assets/music/{M0[0]}" data-start="0" data-duration="{f(HOOK)}" data-media-start="{M0[1]}" '
    f'data-volume="{M0[2]}" data-fade-out="0.35" data-track-index="11"></audio>',
    f'      <audio id="bgm1" class="clip" src="assets/music/lp1000.mp3" data-start="{f(HOOK - 0.2)}" data-duration="{f(GOLD_T - HOOK + 0.2)}" '
    f'data-media-start="{f(HOOK - 0.2) if VARIANT == "s15p" else 0}" data-volume="0.16" data-fade-in="{0.05 if VARIANT == "s15p" else 0.4}" data-fade-out="0.12" data-track-index="17"></audio>',
    f'      <audio id="bgm2" class="clip" src="assets/music/last-surprise.mp3" data-start="{f(GOLD_T)}" data-duration="{f(TOTAL - GOLD_T)}" '
    f'data-media-start="{CHORUS}" data-volume="0.24" data-fade-out="{0.5 if LOOP else 1.4}" data-track-index="18"></audio>'])

# ---------------------------------------------------------------- tracker, sparks, grades
TRK = {"start": max(rt(2580.4), HOOK) + 0.2, "steps": [{"t": rt(2649.75), "gold": True}, {"t": REVEAL_T, "gold": True}]}
trk_vals = '<span>C3</span><span class="gold">C4</span><span class="gold">C5</span>'
sparks = "\n".join(f'      <div class="spark" style="left:{533 + (i * 37) % 30 - 15}px;top:{1230 + (i * 23) % 40 - 20}px"></div>' for i in range(28))
sparks += "\n" + "\n".join('      <div class="ray"></div>' for _ in range(5))
G_FACE = {"preset": "deep-contrast", "intensity": 0.32,
          "adjust": {"exposure": 0.04, "contrast": 0.16, "highlights": -0.45, "whites": -0.2, "shadows": 0.12, "blacks": -0.06,
                     "temperature": 0.04, "tint": 0.01, "vibrance": 0.18, "saturation": 0.02},
          "details": {"vignette": 0.22}}
G_GAME = {"preset": "deep-contrast", "intensity": 0.35,
          "adjust": {"exposure": 0.02, "contrast": 0.08, "highlights": -0.1, "shadows": 0.08, "vibrance": 0.25},
          "effects": {"bloom": 0.18}}
memes = [{"t": rt(s), "kind": k, "d": d} for s, k, d in MEMES]
if PIECES[0][0] <= 2683.08 <= PIECES[0][1]: memes.append({"t": round(2683.08 - PIECES[0][0], 3), "kind": "zoom", "d": 1.0})
game = [{"t": t, "mode": m, ("y" if m == "fit" else "focus"): v} for t, m, v in GAME]
T = {"dur": DUR, "total": TOTAL, "hook": HOOK, "cta": CTA, "cuts": [c for c in WJ["cuts"]], "memes": memes, "game": game,
     "trk": TRK, "golds": [{"t": GOLD_T, "d": 1.6}, {"t": REVEAL_T, "d": 3.4 if LOOP else 4.5}]}

HK = ("PREDICTION AKU:", "C4 JE", "") if VARIANT == "s15p" else \
     (("LAST PULL AKAUN VIEWER", "APA AKU DAPAT?!", "Target C4 je...") if VARIANT in ("b", "s15")
      else ("LAST PULL AKAUN VIEWER", "DOUBLE GOLD!", "TSARITSA C3 \u2192 C5"))
CENSOR_HTML = ""
if VARIANT in ("b", "s15"):   # hide the result during the cold open: blurred panel + big ??? stamp
    T["censor"] = HOOK
    CENSOR_HTML = (f'      <div id="qm" class="clip stk" style="top:1330px" data-start="0.12" data-duration="{f(HOOK - 0.17)}" data-track-index="5">'
                   f'<div class="stk-in"><span class="big c-gold" style="font-size:190px">???</span><span class="sub">NANTI AKU TUNJUK</span></div></div>')
if LOOP and VARIANT != "s15p":   # small follow chip on the facecam instead of the CTA card
    CENSOR_HTML += (f'\n      <div id="fchip" class="clip" style="position:absolute;right:34px;top:46px;z-index:70" data-start="{f(DUR - 2.0)}" '
                    f'data-duration="2" data-track-index="9"><div style="display:flex;align-items:center;gap:12px;padding:8px 22px 8px 8px;'
                    f'border-radius:999px;background:rgba(10,12,22,0.78);border:3px solid #ffd23f;font-family:var(--font-cap);font-weight:900;'
                    f'font-size:30px;color:#fff"><img src="assets/img/abamkamil.jpg" alt="" style="width:56px;height:56px;border-radius:50%;object-fit:cover" />'
                    f'AbamKamil Gaming <span style="background:#fe2c55;border-radius:999px;padding:4px 16px">+ FOLLOW</span></div></div>')
page = open(os.path.join(ROOT, "build", "template.html")).read()
if LOOP:
    page = page.replace("</style>", "#cta{display:none!important}" + ("#trk{display:none!important}#hk3:empty{display:none}" if VARIANT == "s15p" else "") + "</style>", 1)
if VARIANT:
    page = page.replace("assets/cut/", f"assets/cut{SUFFIX}/")
for k, v in {"{{TOTAL}}": f(TOTAL), "{{DUR}}": f(DUR), "{{G_FACE}}": attr(G_FACE), "{{G_GAME}}": attr(G_GAME), "{{VFX}}": "",
             "{{HOOK_DUR}}": f(HOOK), "{{HK1}}": HK[0], "{{HK2}}": HK[1], "{{HK3}}": HK[2],
             "{{TAGS}}": CENSOR_HTML, "{{SCENES}}": scene_html, "{{BUBBLES}}": bub_html, "{{STICKERS}}": stk_html, "{{CAPTIONS}}": cap_html,
             "{{CTA_START}}": f(CTA - 0.1 if LOOP else CTA), "{{CTA_DUR}}": f(0.1 if LOOP else TOTAL - CTA), "{{MUSIC}}": music_html, "{{SFX}}": sfx_html,
             "{{TRK_START}}": f(TRK["start"]), "{{TRK_DUR}}": f(rt(2998.4) - TRK["start"]), "{{TRK_VALS}}": trk_vals, "{{SPARKS}}": sparks,
             "{{TIMELINE_JSON}}": json.dumps(T)}.items():
    page = page.replace(k, v)
OUT = ROOT if not VARIANT else os.path.join(ROOT, "hookb" if VARIANT == "b" else f"v{VARIANT}")
os.makedirs(OUT, exist_ok=True)
if VARIANT:   # link only what the page uses (never the 3 GB source recording)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    for d in (f"cut{SUFFIX}", "img", "music", "sfx"):
        if not os.path.lexists(os.path.join(OUT, "assets", d)): os.symlink(f"../../assets/{d}", os.path.join(OUT, "assets", d))
open(os.path.join(OUT, "index.html"), "w").write(page)
json.dump({"id": "pull-pool", "name": "pull-pool", "createdAt": "2026-12-19T00:00:00.000Z"}, open(os.path.join(OUT, "meta.json"), "w"))
json.dump({"name": "pull-pool", "private": True, "type": "module"}, open(os.path.join(OUT, "package.json"), "w"), indent=2)
print(f"speech {DUR}s total {TOTAL}s captions {len(caps)} gold@{GOLD_T} reveal@{REVEAL_T}")
