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
KEEP, DUR, SPEED = WJ["keep"], WJ["dur"], 1.1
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
P = []
TAGWIN = []
for i, (src, d, num, lb) in enumerate(S.get("tags", [])):
    t = max(rt(src), HOOK + 0.05)
    TAGWIN.append((t, t + d))
    P.append(f'      <div id="tag-{i}" class="clip tag" data-start="{f(t)}" data-duration="{f(d)}" data-track-index="5">'
             f'<div class="tag-in"><span class="tag-num">{esc(num)}</span><span class="tag-lb">{esc(lb)}</span></div></div>')
tag_html = "\n".join(P)

P = []
for i, b in enumerate(S.get("bubbles", [])):
    src, d, name, text = b[:4]
    t = 0.0 if src is None else rt(src)
    av = ('<img src="assets/img/naufal-avatar.png" alt="" />' if name == "naufal ed" else esc(name[0].upper()))
    top = b[4] if len(b) > 4 else 560
    P.append(f'      <div id="bub-{i}" class="clip bub" style="top:{top}px" data-start="{f(t)}" data-duration="{f(d)}" data-track-index="6">'
             f'<div class="bub-in"><div class="bub-av">{av}</div><div class="bub-card">'
             f'<div class="bub-name"><b>{esc(name)}</b><span class="bub-chip">TANYA</span></div>'
             f'<div class="bub-txt">{esc(text)}</div></div></div></div>')
bub_html = "\n".join(P)

P = []
for i, st in enumerate(S.get("stickers", [])):
    src, d, big, cls = st[:4]
    sub = st[4] if len(st) > 4 else ""
    top = st[5] if len(st) > 5 else 520
    t = rt(src)
    if t < HOOK + 0.05: d -= HOOK + 0.05 - t; t = HOOK + 0.05
    d = min(d, CTA - 0.05 - t)
    if d < 0.6: continue
    if any(a - 0.2 < t + d and t < b for a, b in TAGWIN): top = max(top, 560)
    size = min(160, int(820 / (max(1, max(len(x) for x in big.split("|"))) * 0.74)))
    inner = "".join(f'<span class="big {cls}" style="font-size:{size}px">{esc(x)}</span>' for x in big.split("|"))
    if sub: inner += f'<span class="sub">{esc(sub)}</span>'
    P.append(f'      <div id="stk-{i}" class="clip stk" style="top:{top}px" data-start="{f(t)}" data-duration="{f(d)}" data-track-index="7">'
             f'<div class="stk-in">{inner}</div></div>')
stk_html = "\n".join(P)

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
for k, v in {"{{TOTAL}}": f(TOTAL), "{{DUR}}": f(DUR), "{{PART}}": PART, "{{PNUM}}": str(S["num"]),
             "{{G_FACE}}": attr(G_FACE), "{{G_GAME}}": attr(G_GAME), "{{VFX}}": vfx_html, "{{HOOK_DUR}}": f(HOOK),
             "{{HK1}}": esc(hk[0]), "{{HK2}}": esc(hk[1]), "{{HK3}}": esc(hk[2]), "{{TAGS}}": tag_html, "{{BUBBLES}}": bub_html,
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
