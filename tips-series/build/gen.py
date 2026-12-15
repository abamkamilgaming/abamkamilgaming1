"""Generate the HyperFrames page for one part of the Tips Beginner series.
Usage: python3 build/gen.py p1      -> p1/index.html  (assets symlinked from ../assets)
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
    """source second -> output second (a time inside a removed gap snaps to the next kept moment)"""
    acc = 0.0
    for a, b in KEEP:
        if src < a: return round(acc / SPEED, 3)
        if src <= b: return round((acc + src - a) / SPEED, 3)
        acc += b - a
    return round(acc / SPEED, 3)

CTA = round(DUR - S.get("cta_lead", 0.8), 3)
TOTAL = round(CTA + CTA_LEN, 3)
HOOK = S.get("hook_dur", 2.4)

def f(x): return f"{x:.3f}".rstrip("0").rstrip(".")
def attr(o): return html.escape(json.dumps(o, separators=(",", ":")), quote=True)
def esc(t): return html.escape(t)

# --- captions -----------------------------------------------------------------
FIX = S.get("fix", {})
GOLD = set(S.get("gold", [])) | {"genshin", "mora", "resin", "primogem", "primogems", "ar", "tips", "follow", "artifact", "artifacts",
                                 "weapon", "banner", "jangan", "wajib", "penting", "free", "beginner", "exp", "build"}
words = []
for w, s, e, src in WJ["words"]:
    w = FIX.get(w, w)
    if not w: continue
    if w.startswith("-") and words:
        words[-1][0] += w; words[-1][2] = e; continue
    words.append([w, s, e])
mute = [(0, HOOK)] + [(rt(a), rt(b)) for a, b in S.get("nocap", [])] + [(CTA - 0.05, TOTAL)]
def muted(t): return any(a - 0.01 <= t < b for a, b in mute)
groups, cur = [], []
for j, w in enumerate(words):
    cur.append(w)
    nxt = words[j + 1] if j + 1 < len(words) else None
    txt = " ".join(x[0] for x in cur)
    brk = len(cur) >= 3 or len(txt) >= 12 or w[0][-1] in ",.!?" or nxt is None or nxt[1] - w[2] > 0.2
    if nxt and len(cur) == 1 and len(w[0]) <= 3 and w[0][-1] not in ",.!?" and nxt[1] - w[2] < 0.2: brk = False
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
    spans = "".join(f'<span class="w{" g" if clean(w) in GOLD else ""}">{esc(w.strip(",.").upper())}</span>' for w in c["w"])
    P.append(f'        <div id="cap-{i}" class="clip cap" data-start="{f(c["s"])}" data-duration="{f(max(0.1, c["e"] - c["s"]))}">'
             f'<div class="cap-in">{spans}</div></div>')
cap_html = "\n".join(P)

# --- tags / bubbles / stickers ---------------------------------------------------
# Everything sits in the gameplay panel (y >= 1000) so no text covers the face.
# A small allocator stacks overlapping items vertically within ZONE.
ZONE = (1088, 1600)
PLACED = [(0.0, HOOK, ZONE[0], 1500)]          # hook block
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

if OPEN_END:
    PLACED.append((HOOK + 0.05, OPEN_END, ZONE[0], ZONE[0] + 70 + max(1, -(-len(_b0[3]) // 27)) * 56 + 40))
import re as _re
TIPS_TOTAL = 20
def tag_inner(num, lb):
    m = _re.match(r"TIPS #(\d+)", num)
    dot, kick = (m.group(1), f"TIPS {m.group(1)}/{TIPS_TOTAL}") if m else ("\u2605", num)
    return (f'<span class="tg-dot">{esc(dot)}</span><span class="tg-k">{esc(kick)}</span>'
            f'<span class="tg-sep">\u00b7</span><span class="tg-l">{esc(lb.title())}</span>')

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
    d = min(d, CTA - 0.05 - t)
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
       "gold": "radial-gradient(circle at 35% 30%, #fff8d0, #ffd23f 60%, #b88a00)",
       "grey": "radial-gradient(circle at 35% 30%, #f2f2f2, #8a8f99 60%, #3a3d44)",
       "silver": "radial-gradient(circle at 35% 30%, #ffffff, #cfe3ff 55%, #6d84a8)",
       "crystal": "radial-gradient(circle at 35% 30%, #fbf0ff, #c9a0ff 55%, #6a3fb8)"}
def icon(c):
    if c.startswith("img:"):
        path, _, fx = c[4:].partition("|")
        st = {"acq": ' style="filter: grayscale(1) sepia(1) hue-rotate(165deg) saturate(2.6) brightness(1.08) drop-shadow(0 0 18px rgba(120,200,255,0.8))"'}.get(fx, "")
        return f'<img class="sc-img" src="assets/img/{path}.png" alt=""{st} />'
    return f'<div class="sc-gem"><i style="background:{GEM[c]}"></i></div>'
SCENEWIN = []
P = []
for i, (a, b, kind, sp) in enumerate(S.get("scenes", [])):
    t0 = max(rt(a), HOOK + 0.05); t1 = min(rt(b), CTA - 0.05)
    if sp.get("after_open") and t0 < OPEN_END: t0 = OPEN_END + 0.05
    # a sticker already on screen when the scene would start: let it finish first
    for m in re.finditer(r'data-start="([\d.]+)" data-duration="([\d.]+)"', stk_html):
        a_, e_ = float(m.group(1)), float(m.group(1)) + float(m.group(2))
        if a_ <= t0 + 0.3 and e_ > t0: t0 = e_ + 0.05
    if t1 - t0 < 1.0: continue
    _ats = [rt(x[0]) for x in sp.get("items", []) + sp.get("chips", []) if x[0] is not None] + [rt(sp[k]) for k in ("big_at", "text_at", "x_at", "title_at") if sp.get(k)]
    for side in ("left", "right"):
        if sp.get(side): _ats += [rt(v) for v in (sp[side][0], sp[side][5]) if v is not None]
    if sp.get("pill"): _ats.append(rt(sp["pill"][0]))
    if _ats: t1 = min(max(t1, max(_ats) + sp.get("hold", 1.6)), CTA - 0.05)
    SCENEWIN.append((t0, t1))
    def at(x, k=0):
        v = t0 + 0.15 + 0.12 * k if x is None else max(rt(x), t0 + 0.15 + 0.12 * k)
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
    elif kind == "vs":
        cards = []
        for side in ("left", "right"):
            x, ic, name, sub, mk, mk_at = sp[side]
            mark = (f'<div class="sc-vmark {mk}" {at(mk_at, 5)}>{ {"ok": "&#10003;", "no": "&#10005;"}[mk] }</div>' if mk else "")
            cards.append(f'<div class="sc-vcard" {at(x, 2 if side == "left" else 3)}><div class="sc-ring">{icon(ic)}</div>'
                         f'<div class="sc-lab">{esc(name)}</div><div class="sc-sub">{esc(sub)}</div>{mark}</div>')
        body.append(f'<div class="sc-vs">{cards[0]}<div class="sc-vsdot" {at(sp["right"][0], 3)}>VS</div>{cards[1]}</div>')
    elif kind == "flow":
        row = []
        for k, (x, ic, lab, sub) in enumerate(sp["items"]):
            arrow = '<div class="sc-arrow">&#10140;</div>' if k else ""
            row.append(f'<div class="sc-fstep" {at(x, k + 2)}>{arrow}<div class="sc-ico"><div class="sc-ring">{icon(ic)}</div>'
                       f'<div class="sc-lab">{esc(lab)}</div>' + (f'<div class="sc-sub">{esc(sub)}</div>' if sub else "") + '</div></div>')
        body.append(f'<div class="sc-row">{"".join(row)}</div>')
    elif kind == "warn":
        if sp.get("img"):
            body.append(f'<div class="sc-warnimg" {at(sp.get("x_at"), 1)}><img class="sc-img" src="assets/img/{sp["img"]}.png" alt="" />'
                        f'<div class="sc-x sm">&#10005;</div></div>')
        else:
            body.append(f'<div class="sc-x" {at(sp.get("x_at"), 1)}>&#10005;</div>')
        if sp.get("text"): body.append(f'<div class="sc-title" style="font-size:60px" {at(sp.get("text_at"), 2)}>{esc(sp["text"])}</div>')
    if kind != "stat" and sp.get("chips"):
        body.append('<div class="sc-chips">' + "".join(f'<div class="sc-chip" {at(x, 3 + k)}>{esc(txt)}</div>'
                                                     for k, (x, txt) in enumerate(sp["chips"])) + '</div>')
    pill = ""
    if sp.get("pill"):
        x, txt = sp["pill"]
        pill = f'<div class="sc-pill" {at(x, 6)}><span>{esc(txt)}</span></div>'
    streaks = "".join(f'<div class="sc-streak" style="top:{y}px;opacity:{o}"></div>' for y, o in ((150, .7), (330, .45), (610, .6), (780, .4)))
    P.append(f'      <div id="sc-{i}" class="clip scene" data-start="{f(t0)}" data-duration="{f(t1 - t0)}" data-track-index="16">'
             f'<div class="sc-bg"><div class="sc-beam"></div>{streaks}</div>'
             f'<div class="sc-body">{"".join(body)}</div>{pill}</div>')
scene_html = "\n".join(P)
for kind_, html_ in (("sticker", stk_html), ("bubble", bub_html)):
    for m in re.finditer(r'id="(\w+-\d+)"[^>]*data-start="([\d.]+)" data-duration="([\d.]+)"', html_):
        a_, d_ = float(m.group(2)), float(m.group(3))
        for t0_, t1_ in SCENEWIN:
            if a_ < t1_ - 0.1 and t0_ < a_ + d_ - 0.1:
                print(f"NOTE {kind_} {m.group(1)} at {a_:.1f}s overlaps scene {t0_:.1f}-{t1_:.1f}")

# --- vfx ------------------------------------------------------------------------------
VFX_FILES = {"few-moments": ("few-moments.mp4", 2.1, True), "galaxy-brain": ("galaxy-brain.mp4", 6, False),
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

memes = [{"t": rt(src), "kind": k, "d": d} for src, k, d in S.get("memes", [])]
game = [{"t": 0 if src is None else rt(src), "mode": m, "focus": fo} for src, m, fo in S.get("game", [(None, "cover", 0.5)])]
T = {"dur": DUR, "total": TOTAL, "hook": HOOK, "cta": CTA, "cuts": WJ["cuts"], "memes": memes, "game": game}
hk = S["hook"]
page = open(os.path.join(ROOT, "build", "template.html")).read()
for k, v in {"{{TOTAL}}": f(TOTAL), "{{DUR}}": f(DUR), "{{PART}}": PART, "{{PNUM}}": str(S["num"]), "{{BADGE_PT}}": esc(S.get("badge", (f"PART {S['num']}", ""))[0]), "{{BADGE_LB}}": esc(S.get("badge", ("", "TIPS BEGINNER GENSHIN"))[1]), "{{CTA_SUB}}": S.get("cta_sub", "for more <b>tips &amp; trick</b><br />Genshin Impact"),
             "{{G_FACE}}": attr(G_FACE), "{{G_GAME}}": attr(G_GAME), "{{VFX}}": vfx_html, "{{HOOK_DUR}}": f(HOOK),
             "{{HK1}}": esc(hk[0]), "{{HK2}}": esc(hk[1]), "{{HK3}}": esc(hk[2]), "{{TAGS}}": tag_html, "{{SCENES}}": scene_html, "{{BUBBLES}}": bub_html,
             "{{STICKERS}}": stk_html, "{{CAPTIONS}}": cap_html, "{{CTA_START}}": f(CTA), "{{CTA_DUR}}": f(TOTAL - CTA),
             "{{MUSIC}}": S["music"][0], "{{MUSIC_OFF}}": f(S["music"][1]), "{{MUSIC_VOL}}": str(S["music"][2]),
             "{{SFX}}": sfx_html, "{{TIMELINE_JSON}}": json.dumps(T)}.items():
    page = page.replace(k, v)

pd = os.path.join(ROOT, PART); os.makedirs(pd, exist_ok=True)
open(os.path.join(pd, "index.html"), "w").write(page)
if not os.path.exists(os.path.join(pd, "assets")): os.symlink("../assets", os.path.join(pd, "assets"))
json.dump({"id": f"tips-{PART}", "name": f"tips-{PART}", "createdAt": "2026-12-11T00:00:00.000Z"}, open(os.path.join(pd, "meta.json"), "w"))
json.dump({"name": f"tips-{PART}", "private": True, "type": "module", "scripts": {
    "dev": "npx --yes hyperframes@0.9.46 preview", "check": "npx --yes hyperframes@0.9.46 check",
    "render": "npx --yes hyperframes@0.9.46 render"}}, open(os.path.join(pd, "package.json"), "w"), indent=2)
print(f"{PART}: speech {DUR}s  total {TOTAL}s  captions {len(caps)}  cuts {len(WJ['cuts'])}")
