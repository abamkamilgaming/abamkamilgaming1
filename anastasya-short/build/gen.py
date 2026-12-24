"""Jana page HyperFrames untuk Video 1 (reaksi Tsaritsa). Diadaptasi dari tips-series/build/gen.py.
Usage: python3 build/gen.py v1      -> v1/index.html  (assets symlinked from ../assets)
All event times in build/parts.py are SOURCE seconds (in tips.mp4); they are remapped
onto the tightened cut through build/<part>_words.json (written by build/cut.py)."""
import html, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parts import PARTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PART = sys.argv[1]
S = PARTS[PART]
WJ = json.load(open(os.path.join(ROOT, "build", f"{PART}_words.json")))
KEEP, DUR, SPEED = WJ["keep"], WJ["dur"], S.get("speed", 1.1)
CTA_LEN = 2.8

def rt(src):
    """source second -> output second. Potongan tak ikut turutan sumber; masa dalam jurang snap ke potongan seterusnya.
    src boleh jadi "cta:<saat>" = masa dalam rakaman CTA."""
    if isinstance(src, str) and src.startswith("cta:"):
        t, acc = float(src[4:]), 0.0
        for a, b in WJ["ckeep"]:
            if t <= b: return round(WJ["dur_main"] + (acc + max(0.0, t - a)) / SPEED, 3)
            acc += b - a
        return round(DUR, 3)
    acc, best = 0.0, None
    for k in KEEP:
        a, b = k[:2]; L = k[2] if len(k) > 2 else b - a
        if len(k) == 2 and a <= src <= b: return round((acc + src - a) / SPEED, 3)
        if a > src and (best is None or a < best[0]): best = (a, acc)
        acc += L
    return round((best[1] if best else acc) / SPEED, 3)

CTA = rt(S["cta_card_at"])                 # kad FOLLOW muncul bila sebut "Part 2..."
TOTAL = round(DUR + S.get("tail", 1.3), 3)
HOOK = S.get("hook_dur", 2.4)

def f(x): return f"{x:.3f}".rstrip("0").rstrip(".")
def attr(o): return html.escape(json.dumps(o, separators=(",", ":")), quote=True)
def esc(t): return html.escape(t)

# --- captions -----------------------------------------------------------------
FIX = S.get("fix", {})
GOLD = set(S.get("gold", [])) | {"genshin", "follow", "build"}
CFIX = S.get("cta_fix", {})
PURPLE = set(S.get("purple", []))         # kata kunci warna ungu (cth. elemen Stellar)
words = []
for item in WJ["words"]:
    w, s, e = item[:3]
    w = (CFIX if len(item) > 4 else FIX).get(w, w)
    if len(item) <= 4:                       # pembetulan ikut masa sumber (perkataan sama, maksud lain)
        for k, v in S.get("fix_src", {}).items():
            if abs(item[3] - k) < 0.06: w = v
    if not w: continue
    if w.startswith("+") and words:          # sambung tanpa sengkang (cth. power +ful)
        words[-1][0] += w[1:]; words[-1][2] = e; continue
    if w.startswith("-") and words:
        words[-1][0] += w; words[-1][2] = e; continue
    words.append([w, s, e])
mute = [(rt(a), rt(b)) for a, b in S.get("nocap", [])] + [(CTA - 0.05, TOTAL)]   # hook TAK mute: suara = hook
def muted(t): return any(a - 0.01 <= t < b for a, b in mute)
groups, cur = [], []
for j, w in enumerate(words):
    cur.append(w)
    nxt = words[j + 1] if j + 1 < len(words) else None
    txt = " ".join(x[0] for x in cur)
    across_cut = nxt is not None and any(w[2] - 0.02 <= c <= nxt[1] + 0.02 for c in WJ["cuts"])
    brk = len(cur) >= 3 or len(txt) >= 12 or w[0][-1] in ",.!?" or nxt is None or nxt[1] - w[2] > 0.2 or across_cut
    if nxt and len(cur) == 1 and len(w[0]) <= 3 and w[0][-1] not in ",.!?" and nxt[1] - w[2] < 0.2 and not across_cut: brk = False
    if brk: groups.append(cur); cur = []
caps = []
for g in groups:
    if muted(g[0][1]): continue
    caps.append({"w": [x[0] for x in g], "s": g[0][1], "e": g[-1][2]})
for a, b in zip(caps, caps[1:]):
    a["e"] = round(min(max(a["e"] + 0.12, a["s"] + 0.3), b["s"]), 3)
if caps: caps[-1]["e"] = round(min(caps[-1]["e"] + 0.3, CTA), 3)
def clean(w): return re.sub(r"[^\w]", "", w.lower())
P = []
for i, c in enumerate(caps):
    spans = "".join(f'<span class="w{" p" if clean(w) in PURPLE else " g" if clean(w) in GOLD else ""}">{esc(w.strip(",.").upper())}</span>' for w in c["w"])
    P.append(f'        <div id="cap-{i}" class="clip cap" data-start="{f(c["s"])}" data-duration="{f(max(0.1, c["e"] - c["s"]))}">'
             f'<div class="cap-in">{spans}</div></div>')
cap_html = "\n".join(P)

# --- tags / bubbles / stickers ---------------------------------------------------
# Semua grafik dalam panel gameplay (y >= 780) supaya tiada teks atas muka.
# A small allocator stacks overlapping items vertically within ZONE.
ZONE = (868, 1600)
PLACED = [(0.0, HOOK, 820, 950)]          # hook kecil (2 baris) di atas kepala watak
def place(t0, t1, h, pref=None):
    lo, hi = ZONE
    cands = ([pref] if pref else []) + list(range(lo, hi - h + 1, 10))
    for y in cands:
        if y + h > hi: continue
        if all(not (a < t1 and t0 < b and y < y2 + 14 and y1 < y + h + 14) for a, b, y1, y2 in PLACED):
            PLACED.append((t0, t1, y, y + h)); return y
    return None

# The opening question bubble (shown right after the hook) gets the top slot first;
# tags that would collide with it wait until it has gone.
OPEN_END = 0.0
_b0 = (S.get("bubbles") or [None])[0]
if _b0 is not None and (_b0[0] is None or rt(_b0[0]) < HOOK + 0.05):
    _t0 = 0.0 if _b0[0] is None else rt(_b0[0])
    OPEN_END = max(_t0 + _b0[1], HOOK + 2.6)

# simpan ruang untuk inset VFX (cth. klip reference Iron Man) supaya sticker tak tindih
for _src, _n, _cls, _d in S.get("vfx", []):
    if _cls == "inset": PLACED.append((rt(_src), rt(_src) + _d, 880, 1180))
if OPEN_END:
    PLACED.append((HOOK + 0.05, OPEN_END, ZONE[0], ZONE[0] + 70 + max(1, -(-len(_b0[3]) // 27)) * 56 + 40))
import re as _re
TIPS_TOTAL = 20
def tag_inner(num, lb):
    if num.isdigit():
        return f'<span class="tg-dot">{esc(num)}</span><span class="tg-l">{esc(lb)}</span>'
    return (f'<span class="tg-dot">\u2605</span><span class="tg-k">{esc(num)}</span>'
            f'<span class="tg-sep">\u00b7</span><span class="tg-l">{esc(lb)}</span>')

P = []
TAGWIN = []
for i, (src, d, num, lb) in enumerate(S.get("tags", [])):
    t = max(rt(src), HOOK + 0.05)
    if t < OPEN_END: t = OPEN_END + 0.05
    TAGWIN.append((t, t + d))
    top = place(t, t + d, 150, ZONE[0]) or ZONE[0]
    P.append(f'      <div id="tag-{i}" class="clip tag" style="top:{top}px" data-start="{f(t)}" data-duration="{f(d)}" data-track-index="5">'
             f'<div class="tag-in">{tag_inner(num, lb)}</div></div>')
tag_html = "\n".join(P)

P = []
for i, b in enumerate(S.get("bubbles", [])):
    src, d, name, text = b[:4]
    t = 0.0 if src is None else rt(src)
    if t < HOOK + 0.05:
        end = max(t + d, HOOK + 2.6); t = HOOK + 0.05; d = end - t
    d = min(d, CTA - 0.05 - t)
    if d < 0.8: continue
    lines = max(1, -(-len(text) // 27))
    h = 70 + lines * 56 + 40
    if i == 0 and OPEN_END: top = ZONE[0]
    else: top = place(t, t + d, h)
    if top is None:
        print("WARN bubble no room", i, text); top = 1300
    av = ('<img src="assets/img/naufal-avatar.png" alt="" />' if name == "naufal ed" else esc(name[0].upper()))
    P.append(f'      <div id="bub-{i}" class="clip bub" style="top:{top}px" data-start="{f(t)}" data-duration="{f(d)}" data-track-index="6">'
             f'<div class="bub-in"><div class="bub-av">{av}</div><div class="bub-card">'
             f'<div class="bub-name"><b>{esc(name)}</b><span class="bub-chip">TANYA</span></div>'
             f'<div class="bub-txt">{esc(text)}</div></div></div></div>')
bub_html = "\n".join(P)

P = []
for i, st in enumerate(S.get("stickers", [])):
    src, d, big, cls = st[:4]
    sub = st[4] if len(st) > 4 else ""
    t = rt(src)
    if t < HOOK + 0.05: d -= HOOK + 0.05 - t; t = HOOK + 0.05
    if not (isinstance(src, str) and src.startswith("cta:")): d = min(d, CTA - 0.05 - t)
    if d < 0.6: continue
    parts_ = big.split("|")
    size = min(150, int(820 / (max(1, max(len(x) for x in parts_)) * 0.74)))
    h = int(len(parts_) * size * 1.0 + (84 if sub else 0) + 20)
    top = place(t, t + d, h)
    if top is None:
        size = int(size * 0.8); h = int(len(parts_) * size + (84 if sub else 0) + 20)
        top = place(t, t + d, h)
    if top is None:
        print("WARN sticker no room", i, big); top = ZONE[1] - h
    inner = "".join(f'<span class="big {cls}" style="font-size:{size}px">{esc(x)}</span>' for x in parts_)
    if sub: inner += f'<span class="sub">{esc(sub)}</span>'
    P.append(f'      <div id="stk-{i}" class="clip stk" style="top:{top}px" data-start="{f(t)}" data-duration="{f(d)}" data-track-index="7">'
             f'<div class="stk-in">{inner}</div></div>')
stk_html = "\n".join(P)

# --- explainer scenes ----------------------------------------------------------------
# scenes=[(src_start, src_end, kind, spec)], items carry their own source times (None = scene start)
GEM = {"blue": "radial-gradient(circle at 35% 30%, #c8f4ff, #2ab8ff 60%, #0a5fb0)",
       "purple": "radial-gradient(circle at 35% 30%, #f1d8ff, #a45cff 60%, #4b1a9a)",
       "orange": "radial-gradient(circle at 35% 30%, #fff0c8, #ffa53a 60%, #c2410c)",
       "pink": "radial-gradient(circle at 35% 30%, #ffe0ef, #ff4f9a 60%, #9d0f4f)",
       "teal": "radial-gradient(circle at 35% 30%, #d8fff4, #2ee6b8 60%, #0a8a6a)",
       "gold": "radial-gradient(circle at 35% 30%, #fff8d0, #ffd23f 60%, #b88a00)"}
def icon(c):
    if c.startswith("jpg:"): return f'<img src="assets/img/{c[4:]}.jpg" alt="" />'
    if c.startswith("img:"): return f'<img class="sc-img" src="assets/img/{c[4:]}.png" alt="" />'
    return f'<div class="sc-gem"><i style="background:{GEM[c]}"></i></div>'
SCENEWIN = []
P = []
for i, (a, b, kind, sp) in enumerate(S.get("scenes", [])):
    t0 = rt(a) if sp.get("at0") else max(rt(a), HOOK + 0.05); t1 = min(rt(b), CTA - 0.05)
    if sp.get("after_open") and t0 < OPEN_END: t0 = OPEN_END + 0.05
    if t1 - t0 < 1.0: continue
    _ats = [rt(x[0]) for x in sp.get("items", []) if x[0] is not None]
    for col in sp.get("cols", []):
        _ats += [rt(x) for x in (col[2], col[3]) if x is not None] + [rt(sb[0]) for sb in col[4] if sb[0] is not None] + [rt(sp[k]) for k in ("big_at", "text_at", "x_at") if sp.get(k)]
    if sp.get("pill"): _ats.append(rt(sp["pill"][0]))
    if _ats: t1 = min(max(t1, max(_ats) + sp.get("hold", 1.6)), CTA - 0.05)
    SCENEWIN.append((t0, t1))
    def at(x, k=0):
        lead, step = sp.get("lead", 0.15), sp.get("stagger", 0.12)
        v = t0 + lead + step * k if x is None else max(rt(x), t0 + lead + step * k)
        return f'data-at="{f(min(v, t1 - 0.6))}"'
    body = []
    if sp.get("kicker"):
        kimg = f'<img class="sc-kimg" src="assets/img/{sp["kimg"]}.png" alt="" />' if sp.get("kimg") else ""
        body.append(f'<div class="sc-kicker" {at(None)}>{kimg}{esc(sp["kicker"])}</div>')
    if sp.get("title"): body.append(f'<div class="sc-title" {at(sp.get("title_at"), 1)}>{esc(sp["title"])}</div>')
    if kind == "icons":
        row = "".join(f'<div class="sc-ico" {at(x, k + 2)}><div class="sc-ring">{icon(c)}</div>'
                      f'<div class="sc-lab">{esc(lab)}</div>' + (f'<div class="sc-sub">{esc(sub)}</div>' if sub else "") + '</div>'
                      for k, (x, c, lab, sub) in enumerate(sp["items"]))
        body.append(f'<div class="sc-row">{row}</div>')
    elif kind == "grid":
        # cols=[(img, label, head_at, x_at, [(at, img, label), ...])]
        cols = []
        for k, (c, lab, hat, xat, subs) in enumerate(sp["cols"]):
            gx = f'<div class="sc-gx" {at(xat, k)}>&#10005;</div>' if xat is not None else ""
            col = (f'<div class="sc-ico" {at(hat, k + 2)}><div class="sc-ring sm">{icon(c)}{gx}</div>'
                   f'<div class="sc-lab">{esc(lab)}</div></div>')
            for j, (sat, sc, sl) in enumerate(subs):
                col += (f'<div class="sc-arr" {at(sat, k + 3 + j)}>&#8595;</div><div class="sc-ico" {at(sat, k + 3 + j)}>'
                        f'<div class="sc-ring xs">{icon(sc)}</div><div class="sc-sub" style="color:#fff;font-size:28px;margin-top:0">{esc(sl)}</div></div>')
            cols.append(f'<div class="sc-col">{col}</div>')
        body.append(f'<div class="sc-grid">{"".join(cols)}</div>')
    elif kind == "swap":
        # out=(img, label, at) ; subs=[(at, img, label, note)]
        oc, ol, oat = sp["out"]
        h = (f'<div class="sc-ico" {at(oat, 2)}><div class="sc-ring sm out">{icon(oc)}<div class="sc-gx">&#10005;</div></div>'
             f'<div class="sc-lab" style="font-size:34px">{esc(ol)}</div></div>')
        for j, (sat, sc, sl, note) in enumerate(sp["subs"]):
            h += (f'<div class="sc-arr" {at(sat, 3 + j)}>&#10140;</div><div class="sc-ico" {at(sat, 3 + j)}><div class="sc-ring sm">{icon(sc)}</div>'
                  f'<div class="sc-lab" style="font-size:34px">{esc(sl)}</div>' + (f'<div class="sc-sub">{esc(note)}</div>' if note else "") + '</div>')
        body.append(f'<div class="sc-swap">{h}</div>')
    elif kind == "build":
        cards = "".join(f'<div class="sc-card" {at(x, k + 2)}>{icon(c)}<b>{esc(t_)}</b><span>{esc(sub)}</span></div>'
                        for k, (x, c, t_, sub) in enumerate(sp["cards"]))
        body.append(f'<div class="sc-cards">{cards}</div>')
    elif kind == "stat":
        img = f'<img class="sc-img sc-side" src="assets/img/{sp["img"]}.png" alt="" {at(None, 1)} />' if sp.get("img") else ""
        body.append(f'<div class="sc-statrow">{img}<div {at(sp.get("big_at"), 2)}><div class="sc-big">{esc(sp["big"])}</div>'
                    f'<div class="sc-unit">{esc(sp["unit"])}</div></div></div>')
        if sp.get("chips"):
            body.append('<div class="sc-chips">' + "".join(f'<div class="sc-chip" {at(x, 3 + k)}>{esc(txt)}</div>'
                                                         for k, (x, txt) in enumerate(sp["chips"])) + '</div>')
    elif kind == "list":
        lis = "".join(f'<div class="sc-li" {at(x, k + 2)}><div class="sc-mk {mk}">{ {"ok": "&#10003;", "no": "&#10005;", "wait": "&#8987;"}[mk] }</div>'
                      f'<div><b>{esc(main)}</b>' + (f'<span>{esc(sub)}</span>' if sub else "") + '</div></div>'
                      for k, (x, mk, main, sub) in enumerate(sp["items"]))
        body.append(f'<div class="sc-list">{lis}</div>')
    elif kind == "warn":
        if sp.get("img"):
            body.append(f'<div class="sc-warnimg" {at(sp.get("x_at"), 1)}><img class="sc-img" src="assets/img/{sp["img"]}.png" alt="" />'
                        f'<div class="sc-x sm">&#10005;</div></div>')
        else:
            body.append(f'<div class="sc-x" {at(sp.get("x_at"), 1)}>&#10005;</div>')
        if sp.get("text"): body.append(f'<div class="sc-title" style="font-size:60px" {at(sp.get("text_at"), 2)}>{esc(sp["text"])}</div>')
    pill = ""
    if sp.get("pill"):
        x, txt = sp["pill"]
        pill = f'<div class="sc-pill" {at(x, 6)}><span>{esc(txt)}</span></div>'
    streaks = "".join(f'<div class="sc-streak" style="top:{y}px;opacity:{o}"></div>' for y, o in ((150, .7), (330, .45), (610, .6), (780, .4)))
    cls_ = ("clip scene half" if sp.get("half") else "clip scene") + (" blur" if sp.get("blurbg") else "")
    bstyle = f' style="top:{sp["top"]}px"' if sp.get("top") else ""
    P.append(f'      <div id="sc-{i}" class="{cls_}" data-start="{f(t0)}" data-duration="{f(t1 - t0)}" data-track-index="16">'
             f'<div class="sc-bg"><div class="sc-beam"></div>{streaks}</div>'
             f'<div class="sc-body"{bstyle}>{"".join(body)}</div>{pill}</div>')
scene_html = "\n".join(P)

# --- vfx ------------------------------------------------------------------------------
VFX_FILES = {"ironman": ("ironman.mp4", 1.6, False), "few-moments": ("few-moments.mp4", 2.1, True), "galaxy-brain": ("galaxy-brain.mp4", 6, False),
             "stand-by": ("stand-by.mp4", 3, True), "ff": ("ff.webm", 4, False), "loading": ("loading.webm", 6.2, False)}
P = []
for i, (src, name, cls, d) in enumerate(S.get("vfx", [])):
    fn, maxd, aud = VFX_FILES[name]
    t = rt(src); d = min(d, maxd)
    a = 'data-has-audio="true" data-volume="0.6"' if aud else "muted"
    P.append(f'      <video id="vfx-{i}" class="clip vfx {cls}" src="assets/vfx/{fn}" data-start="{f(t)}" data-duration="{f(d)}" '
             f'data-track-index="3" {a} playsinline></video>')
vfx_html = "\n".join(P)

# --- sfx --------------------------------------------------------------------------------
_dur = {}
def sdur(n):
    if n not in _dur:
        _dur[n] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                        os.path.join(ROOT, "assets", "sfx", n + ".mp3")], capture_output=True, text=True).stdout)
    return _dur[n]
sfx = [(0.0, "impact-bass-1", 0.5), (0.0, "whoosh", 0.35)]
for a, b in TAGWIN: sfx.append((a - 0.05, "whoosh-short", 0.4))
for b in S.get("bubbles", []): sfx.append((0.0 if b[0] is None else rt(b[0]), "pop", 0.5))
for src, name, vol in S.get("sfx", []): sfx.append((rt(src), name, vol))
for src, d, sx, sy, r, *_ in S.get("hl", []):
    if r > 0:
        for k in range(3): sfx.append((rt(src) + 0.08 + 0.4 * k, "blink", 0.55))
sfx.append((CTA, "whoosh", 0.4)); sfx.append((CTA + 1.5, "notification", 0.45))
P = []
for i, (t, n, v) in enumerate(sorted(sfx)):
    t = max(0.0, t)
    P.append(f'      <audio id="sfx-{i}" class="clip" src="assets/sfx/{n}.mp3" data-start="{f(t)}" '
             f'data-duration="{f(min(sdur(n), TOTAL - t))}" data-volume="{v}" data-track-index="{12 + i % 4}"></audio>')
sfx_html = "\n".join(P)

# --- grades (HyperFrames media treatment) ----------------------------------------------------
G_FACE = {"preset": "deep-contrast", "intensity": 0.32,
          "adjust": {"exposure": 0.05, "contrast": 0.16, "highlights": -0.45, "whites": -0.2, "shadows": 0.12, "blacks": -0.06,
                     "temperature": 0.05, "tint": 0.01, "vibrance": 0.16, "saturation": 0.02},
          "details": {"vignette": 0.22}}
G_GAME = {"preset": "deep-contrast", "intensity": 0.4,
          "adjust": {"exposure": 0.03, "contrast": 0.1, "highlights": -0.12, "shadows": 0.1, "vibrance": 0.25, "temperature": 0.02},
          "effects": {"bloom": 0.15}}

G_GAME = S.get("g_game", G_GAME)
# highlight: gameplay jadi full screen, bulatan merah berkelip 3 kali + anak panah + label (rujukan video lama AbamKamil)
# hl=[(src, durasi, x, y, jejari, label)] -> x, y, jejari dalam piksel frame gameplay asal 1920x1080
GAMEL = sorted(((0 if a is None else rt(a)), m, fo) for a, m, fo in S.get("game", [(None, "cover", 0.5)]))
def game_at(t):
    cur = GAMEL[0]
    for g_ in GAMEL:
        if g_[0] <= t + 1e-6: cur = g_
    return ({"left": 0, "top": 266, "width": 1080, "height": 608} if cur[1] == "fit"
            else {"left": round(-947 * cur[2], 1), "top": 0, "width": 2027, "height": 1140})
HLS, P = [], []
# hl=[(src, durasi, x, y, jejari, label[, zoom])]: jejari 0 = full screen sahaja (tiada bulatan / blink)
for i, e in enumerate(S.get("hl", [])):
    src, d, sx, sy, r, lab = e[:6]; zm = e[6] if len(e) > 6 else 1.0
    bx = e[7] if len(e) > 7 else None                          # (separuh lebar, separuh tinggi) = petak, bukan bulatan
    t = rt(src); FS = 1920 / 1080 * zm; W, H = 1920 * FS, 1080 * FS
    if isinstance(d, tuple): d = round(rt(d[1]) - t, 3)      # ("until", src) = habis tepat bila ayat seterusnya mula
    nxt = [rt(a) for a, *_ in S.get("broll", []) if a is not None and rt(a) > t + 0.02]
    if nxt and t + d > min(nxt): d = round(min(nxt) - t, 3)   # highlight habis sebelum footage bertukar
    if r > 0 and d < 1.2: print(f"AMARAN: highlight {i} cuma {d:.2f}s (blink 3 kali perlukan 1.2s)")
    left = min(0.0, max(1080 - W, 540 - sx * FS)); top = min(0.0, max(1920 - H, 960 - sy * FS))
    sc = 1 + 0.06 * t / DUR                                   # #gamewrap zoom perlahan (origin tengah)
    cx = 540 + (left + sx * FS - 540) * sc; cy = 960 + (top + sy * FS - 960) * sc; rr = r * FS * sc
    HLS.append({"t": t, "d": d, "box": {"left": round(left, 1), "top": round(top, 1), "width": round(W, 1), "height": round(H, 1)},
                "rest": game_at(t + d), "ring": r > 0})
    if bx:
        bw, bh = bx[0] * FS * sc, bx[1] * FS * sc; rr = bh
        shape = f'<div class="hl-ring hl-box" style="left:{cx - bw:.0f}px;top:{cy - bh:.0f}px;width:{2 * bw:.0f}px;height:{2 * bh:.0f}px"></div>'
    else:
        shape = f'<div class="hl-ring" style="left:{cx - rr:.0f}px;top:{cy - rr:.0f}px;width:{2 * rr:.0f}px;height:{2 * rr:.0f}px"></div>'
    for a, *_ in S.get("broll", []):
        if a is not None and t + 0.02 < rt(a) < t + d - 0.02:
            print(f"AMARAN: potongan B-roll {rt(a):.2f}s masuk dalam highlight {i} ({t:.2f}-{t + d:.2f}s)")
    inner = "" if r <= 0 else (
        shape +
        (f'<div class="hl-arrow" style="left:{cx - 60:.0f}px;top:{cy - rr - 136:.0f}px">&#11015;</div>' if not lab else   # tiada label: anak panah dari atas (tak tutup muka watak)
         f'<div class="hl-arrow" style="left:{cx - 60:.0f}px;top:{cy + rr + 6:.0f}px">&#11014;</div>') +
        f'<div class="hl-lab" style="top:{min(1480, max(1140, cy + rr + 150)):.0f}px">{esc(lab)}</div>')
    P.append(f'      <div id="hl-{i}" class="clip hl" data-start="{f(t)}" data-duration="{f(d)}" data-track-index="17">{inner}</div>')
hl_html = "\n".join(P)
memes = [{"t": rt(src), "kind": k, "d": d} for src, k, d in S.get("memes", [])]
game = [{"t": 0 if src is None else rt(src), "mode": m, "focus": fo} for src, m, fo in S.get("game", [(None, "cover", 0.5)])]
# framing biasa tak boleh ganggu highlight full screen (highlight set framing sendiri, dan pulihkan bila habis)
game = [g for g in game if not any(h["t"] + 0.02 < g["t"] < h["t"] + h["d"] - 0.02 for h in HLS)]
T = {"dur": DUR, "total": TOTAL, "hook": HOOK, "cta": CTA, "cuts": WJ["cuts"], "memes": memes, "game": game, "hl": HLS, "hk3_at": rt(S["hk3_at"]) if S.get("hk3_at") is not None else None}
hk = S["hook"]
T["cta_face"] = WJ["dur_main"]
page = open(os.path.join(ROOT, "build", "template.html")).read()
if "scard_top" in S:   # pindah kad stat (cth ke panel gameplay supaya subtitle boleh keluar serentak)
    page = page.replace(".scard { position: absolute; left: 0; right: 0; top: 600px;", f".scard {{ position: absolute; left: 0; right: 0; top: {S['scard_top']}px;", 1)
if "face_top" in S:   # naik/turunkan framing facecam per part
    page = page.replace("#face { position: absolute; left: 0; top: -70px;", f"#face {{ position: absolute; left: 0; top: {S['face_top']}px;", 1)
# stat card: duduk atas dada (bawah dagu) dalam panel muka, tak tutup muka & tak tutup gameplay
scard_html = ""
for k, sc in enumerate(S.get("statcards", [])):
    a, b, lab, val = sc[:4]
    t0 = rt(a); t1 = rt(b[1]) if isinstance(b, tuple) else rt(b)
    pop = rt(sc[4]) if len(sc) > 4 else t0
    scard_html += (f'      <div id="scd-{k}" class="clip scard" data-start="{f(t0)}" data-duration="{f(t1 - t0)}" data-pop="{f(pop)}" data-track-index="9">'
                   f'<div class="sc-in"><span class="sc-lab">{esc(lab)}</span><span class="sc-val">{esc(val)}</span></div></div>\n')
# extra: fungsi per part -> (html, css, js) untuk grafik khas (cth. kad watak gaya ChawnDo, hook muka penuh)
if S.get("extra"):
    _xh, _xc, _xj = S["extra"](rt=rt, f=f, esc=esc, T=T, HOOK=HOOK, CTA=CTA, TOTAL=TOTAL)
    page = page.replace("{{TAGS}}", _xh + "\n{{TAGS}}", 1).replace("    </style>", _xc + "\n    </style>", 1)
    page = page.replace("      window.__timelines = window.__timelines || {};", _xj + "\n      window.__timelines = window.__timelines || {};", 1)
for k, v in {"{{TOTAL}}": f(TOTAL), "{{DUR}}": f(DUR), "{{PART}}": PART, "{{PNUM}}": str(S["num"]),

             "{{G_FACE}}": attr(G_FACE), "{{G_GAME}}": attr(G_GAME), "{{VFX}}": vfx_html, "{{HOOK_DUR}}": f(HOOK), "{{HOOK_CLS}}": " big" if S.get("hook_big") else "",
             "{{SCARD}}": scard_html,
             "{{HK1}}": esc(hk[0]), "{{HK2}}": esc(hk[1]), "{{HK3}}": esc(hk[2]), "{{TAGS}}": tag_html, "{{HL}}": hl_html, "{{AVATAR}}": S.get("avatar", "abamkamil"), "{{SCENES}}": scene_html, "{{BUBBLES}}": bub_html,
             "{{STICKERS}}": stk_html, "{{CAPTIONS}}": cap_html, "{{CTA_START}}": f(CTA), "{{CTA_DUR}}": f(TOTAL - CTA),
             "{{MUSIC}}": S["music"][0], "{{MUSIC_OFF}}": f(S["music"][1]), "{{MUSIC_VOL}}": str(S["music"][2]),
             "{{SFX}}": sfx_html, "{{BADGE_PT}}": esc(S.get("badge", ("TSARITSA", "FIRST IMPRESSION"))[0]),
             "{{BADGE_LB}}": esc(S.get("badge", ("TSARITSA", "FIRST IMPRESSION"))[1]),
             "{{CTA_SUB}}": S.get("cta_sub", "<b>Part 2</b>: full guide<br />build + team Tsaritsa"), "{{TIMELINE_JSON}}": json.dumps(T)}.items():
    page = page.replace(k, v)

pd = os.path.join(ROOT, PART); os.makedirs(pd, exist_ok=True)
open(os.path.join(pd, "index.html"), "w").write(page)
if not os.path.exists(os.path.join(pd, "assets")): os.symlink("../assets", os.path.join(pd, "assets"))
json.dump({"id": f"anastasya-{PART}", "name": f"anastasya-{PART}", "createdAt": "2026-12-11T00:00:00.000Z"}, open(os.path.join(pd, "meta.json"), "w"))
json.dump({"name": f"anastasya-{PART}", "private": True, "type": "module", "scripts": {
    "dev": "npx --yes hyperframes@0.9.46 preview", "check": "npx --yes hyperframes@0.9.46 check",
    "render": "npx --yes hyperframes@0.9.46 render"}}, open(os.path.join(pd, "package.json"), "w"), indent=2)
print(f"{PART}: speech {DUR}s  total {TOTAL}s  captions {len(caps)}  cuts {len(WJ['cuts'])}")
