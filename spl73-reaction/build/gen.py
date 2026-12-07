"""Generate index.html + compositions/captions.html + compositions/overlays.html
from build/cuts.json (made by cut_media.py). Run: python3 build/gen.py"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUTS = json.load(open(os.path.join(ROOT, "build", "cuts.json")))
T = round(CUTS[-1]["start"] + CUTS[-1]["dur"], 3)


def tl_at(src, seg=None):
    """source second -> film second. seg=None: the trailer cut that holds src (never the hook)."""
    if seg is None:
        seg = next(k for k, c in enumerate(CUTS) if k > 0 and c["in"] - 0.01 <= src < c["out"] + 0.01)
    c = CUTS[seg]
    return round(c["start"] + (src - c["in"]), 2)


# ---------- layout ----------
FACE_H = 760                     # facecam panel (top)
PANEL_H = 1920 - FACE_H          # trailer panel (bottom) = 1160
TRL_W, TRL_H = 1080, 480         # trailer source crop
FILL = round(PANEL_H / TRL_H, 4)  # 2.2745 -> trailer fills the panel (Thejonathon crop)

PAN = {}  # per-cut pan for the filled trailer (px of source, + = look right)

# ---------- reactions (user voice, found from the mic level) -> big pop captions on the seam ----------
# (src_start, src_end, seg, words, style)  seg 0 = hook, None = in the trailer; style: hot=gold, no=red, ok=white
R = [
    (373.80, 374.40, 0, "NO!", "no"), (375.20, 375.90, 0, "NO!!", "no"), (376.60, 377.35, 0, "NOOO!", "no"),
    (173.70, 174.35, None, "TRAILER!", "ok"),
    (221.30, 222.15, None, "WOW!", "hot"),
    (228.85, 231.70, None, "WOOHOOO!", "hot"),
    (247.80, 251.85, None, "YAAAHAHAHA!", "hot"),
    (256.05, 258.55, None, "OH MY GOD!", "hot"),
    (300.90, 301.60, None, "OH!", "ok"),
    (315.15, 315.70, None, "WAIT!", "ok"),
    (373.80, 374.45, None, "NO!", "no"), (375.20, 375.95, None, "NO!!", "no"), (376.60, 379.10, None, "NOOO!!", "no"),
    (379.90, 381.05, None, "ASMODAY!", "hot"), (381.40, 382.40, None, "ASMODAY!!", "hot"),
    (389.95, 390.95, None, "YUHUUU!", "hot"),
    (420.20, 421.40, None, "WOAH!", "hot"), (421.40, 423.15, None, "NOOOO!", "no"),
    (452.00, 453.95, None, "YA TUHAN!", "hot"),
    (462.10, 463.95, None, "WOAAAH!", "hot"),
    (471.00, 473.80, None, "YOOOO!", "hot"),
    (477.20, 477.95, None, "AH!", "ok"), (479.00, 480.05, None, "AH!!", "ok"), (481.10, 482.70, None, "NO WAY!", "no"),
]
HOT_WORDS = set()  # keyword in gold inside an otherwise white line

# ---------- trailer narration (OCR of the trailer's own subtitles) -> small subtitles ----------
S = [(a, b, None, t) for a, b, t in json.load(open(os.path.join(ROOT, "build", "subs.json")))]

# ---------- moments ----------
IMPACTS = [  # (film time, sfx, volume, flash?, shake?)
    (0.30, "impact-bass-1", 0.55, True, True),
    (tl_at(217.00), "impact-bass-2", 0.5, True, True),     # Danica card
    (tl_at(247.00), "impact-bass-1", 0.5, True, True),     # Anastasya card
    (tl_at(325.05), "impact-bass-2", 0.45, True, True),    # the slash
    (tl_at(373.50), "impact-bass-2", 0.55, True, True),    # Asmodeus reveal
    (tl_at(470.05), "impact-bass-1", 0.6, True, True),     # The World She Loves
]
_p = sorted((tl_at(a, s), tl_at(b, s)) for a, b, s, w, st in R if st in ("hot", "no") and b - a > 0.5)
PUNCH = []
for a, b in _p:
    if PUNCH and a - PUNCH[-1][1] < 0.6: PUNCH[-1] = (PUNCH[-1][0], max(b, PUNCH[-1][1]))
    else: PUNCH.append((a, b))


def caption_class(style):
    return {"hot": "hot", "no": "no", "ok": "ok"}[style]


# ============ captions.html ============
cap_html, cap_js = [], []
groups = []
for i, (a, b, s, words, st) in enumerate(R):
    groups.append((tl_at(a, s), tl_at(b, s), words, st, "r"))
for i, (a, b, s, text) in enumerate(S):
    groups.append((tl_at(a, s), tl_at(b, s), text, "sub", "s"))
groups.sort()
ri = si = 0
rstarts = sorted(max(g[0], 0.05) for g in groups if g[4] == "r")
def rdur(a, b):
    nxt = [x for x in rstarts if x > a + 0.01]
    d = b - a + 0.15
    return max(0.3, min(d, nxt[0] - a - 0.03) if nxt else d)
for (a, b, text, st, kind) in groups:
    a = max(a, 0.05)
    if kind == "r":
        gid = f"cap-r{ri}"; ri += 1
        ws = text.split()
        spans = "".join(
            f'<span class="w{" g" if (st == "ok" and w in HOT_WORDS) else ""}">{w}</span>' for w in ws)
        fs = 132 if len(text) <= 9 else 104 if len(text) <= 16 else 84 if len(text) <= 24 else 70
        cap_html.append(
            f'      <div id="{gid}" class="clip rcap {caption_class(st)}" data-start="{a:.2f}" data-duration="{rdur(a, b):.2f}" data-track-index="1">'
            f'<div class="rin" style="font-size:{fs}px">{spans}</div></div>')
        d = rdur(a, b)
        cap_js.append(
            f'tl.fromTo("#{gid} .rin", {{scale: 0.55, opacity: 0, y: 30}}, {{scale: 1, opacity: 1, y: 0, duration: 0.22, ease: "back.out(2.2)"}}, {a:.2f});'
            f'tl.to("#{gid} .rin", {{opacity: 0, scale: 0.92, duration: 0.1, ease: "power2.in"}}, {a + d - 0.1:.2f});')
    else:
        gid = f"cap-s{si}"; si += 1
        cap_html.append(
            f'      <div id="{gid}" class="clip scap" data-start="{a:.2f}" data-duration="{b - a:.2f}" data-track-index="2">'
            f'<div class="sin"><span>{text}</span></div></div>')
        cap_js.append(
            f'tl.fromTo("#{gid} .sin", {{opacity: 0, filter: "blur(6px)"}}, {{opacity: 1, filter: "blur(0px)", duration: 0.16, ease: "power2.out"}}, {a:.2f});'
            f'tl.to("#{gid} .sin", {{opacity: 0, duration: 0.12, ease: "power2.in"}}, {b - 0.12:.2f});')

captions = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; }}
    .rcap {{ position: absolute; left: 0; right: 0; top: 470px; height: 230px; overflow: visible; }}
    .rin {{ position: absolute; left: 70px; right: 70px; top: 0; text-align: center; line-height: 1.02;
      font-family: "Archivo Black", sans-serif; transform-origin: 50% 70%; }}
    .w {{ display: inline-block; margin: 0 0.12em; color: #fff; -webkit-text-stroke: 10px #000; paint-order: stroke fill;
      text-shadow: 0 9px 0 #000, 0 0 34px rgba(0,0,0,0.55); letter-spacing: 0.01em; }}
    .hot .w {{ color: #ffd23f; text-shadow: 0 9px 0 #000, 0 0 40px rgba(255,190,40,0.55); }}
    .no .w {{ color: #ff3b5c; text-shadow: 0 9px 0 #000, 0 0 44px rgba(255,40,80,0.6); }}
    .ok .w.g {{ color: #ffd23f; }}
    .scap {{ position: absolute; left: 110px; right: 160px; top: 782px; height: 150px; overflow: visible; }}
    .sin {{ position: absolute; left: 0; right: 0; top: 0; text-align: center; }}
    .sin span {{ display: inline; font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 38px; line-height: 1.5;
      color: #fff; background: rgba(4, 8, 20, 0.62); padding: 4px 16px; border-radius: 10px;
      -webkit-box-decoration-break: clone; box-decoration-break: clone; text-shadow: 0 2px 6px rgba(0,0,0,0.6); }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{chr(10).join(cap_html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + j for j in cap_js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""
open(os.path.join(ROOT, "compositions", "captions.html"), "w").write(captions)

# ============ overlays.html ============
ASMO = tl_at(373.50)
TSAR = tl_at(187.10)
WSL = tl_at(470.05)
END = CUTS[-1]["start"]
flash_js = []
for (t, _, _, fl, _) in IMPACTS:
    if fl:
        flash_js.append(f'tl.fromTo("#ov-flash", {{opacity: 0.85}}, {{opacity: 0, duration: 0.32, ease: "power2.out"}}, {t:.2f});')

overlays = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; }}
    #ov-flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; mix-blend-mode: screen; }}
    /* hook title — Thejonathon-style line on top of the trailer */
    #ov-hook {{ position: absolute; left: 0; right: 0; top: 800px; height: 260px; }}
    .hk {{ position: absolute; left: 90px; right: 90px; top: 0; text-align: center; font-family: "Montserrat", sans-serif;
      font-weight: 900; font-size: 64px; line-height: 1.12; color: #fff; text-shadow: 0 4px 0 #000, 0 0 26px rgba(0,0,0,0.85);
      -webkit-text-stroke: 3px #000; paint-order: stroke fill; }}
    .hk b {{ color: #ffd23f; }}
    .hk .ln {{ display: block; }}
    /* chips */
    .chip {{ position: absolute; left: 0; right: 0; height: 90px; }}
    .chip-in {{ position: absolute; left: 0; right: 0; top: 0; text-align: center; }}
    .chip-in span {{ display: inline-block; font-family: "Oswald", sans-serif; font-weight: 700; font-size: 40px; letter-spacing: 0.14em;
      color: #071224; background: linear-gradient(90deg, #bdefff, #ffffff 55%, #bdefff); padding: 10px 28px; border-radius: 12px;
      box-shadow: 0 0 34px rgba(140,220,255,0.55), 0 6px 0 rgba(0,0,0,0.6); }}
    .chip-in span.red {{ color: #fff; background: linear-gradient(90deg, #b3001e, #ff3b5c 55%, #b3001e); box-shadow: 0 0 40px rgba(255,40,80,0.6), 0 6px 0 rgba(0,0,0,0.6); }}
    #ov-live {{ top: 1110px; }}
    #ov-live .chip-in span {{ font-size: 30px; padding: 8px 20px; }}
    #ov-tsar {{ top: 1110px; }}
    #ov-asmo {{ top: 1110px; }}
    /* ending — follow AbamKamil Gaming */
    #ov-cta {{ position: absolute; left: 0; right: 0; top: 0; bottom: 0; }}
    #cta-dim {{ position: absolute; left: 0; right: 0; top: 760px; bottom: 0; background: linear-gradient(180deg, rgba(4,6,13,0.35), rgba(4,6,13,0.8)); }}
    .cta-card {{ position: absolute; left: 120px; right: 170px; top: 820px; height: 570px; border-radius: 36px; text-align: center;
      background: linear-gradient(165deg, rgba(20,34,66,0.94), rgba(6,10,24,0.96)); border: 3px solid rgba(189,239,255,0.8);
      box-shadow: 0 0 60px rgba(140,220,255,0.45), 0 18px 0 rgba(0,0,0,0.5); }}
    .cta-k {{ font-family: "Oswald", sans-serif; font-weight: 700; font-size: 34px; letter-spacing: 0.22em; color: #bdefff; margin-top: 42px; }}
    .cta-name {{ font-family: "Archivo Black", sans-serif; font-size: 78px; line-height: 1.02; color: #fff; margin-top: 14px;
      text-shadow: 0 6px 0 #000, 0 0 30px rgba(140,220,255,0.5); }}
    .cta-name b {{ color: #ffd23f; font-weight: inherit; }}
    .cta-sub {{ font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 34px; color: rgba(255,255,255,0.88); margin-top: 16px; }}
    .cta-btn {{ display: inline-block; margin-top: 30px; font-family: "Archivo Black", sans-serif; font-size: 50px; letter-spacing: 0.04em;
      color: #071224; background: #ffd23f; padding: 16px 64px; border-radius: 999px; box-shadow: 0 10px 0 #8a5c00, 0 0 40px rgba(255,210,63,0.55); }}
  </style>
  <div id="root" data-composition-id="overlays" data-width="1080" data-height="1920">
      <div id="ov-hook" class="clip" data-start="0.05" data-duration="3.85" data-track-index="1">
        <div class="hk"><span class="ln">TRAILER GENSHIN <b>PALING GILA</b></span><span class="ln">DALAM SEJARAH BARU KELUAR!</span></div>
      </div>
      <div id="ov-live" class="clip chip" data-start="{CUTS[1]['start'] + 0.5:.2f}" data-duration="1.95" data-track-index="2">
        <div class="chip-in"><span>TRAILER 7.3 &middot; FULL REACTION</span></div>
      </div>
      <div id="ov-tsar" class="clip chip" data-start="{TSAR:.2f}" data-duration="2.60" data-track-index="2">
        <div class="chip-in"><span>TSARITSA ANASTASYA</span></div>
      </div>
      <div id="ov-asmo" class="clip chip" data-start="{ASMO + 0.15:.2f}" data-duration="2.60" data-track-index="2">
        <div class="chip-in"><span class="red">ASMODAY?!</span></div>
      </div>
      <div id="ov-cta" class="clip" data-start="{END:.2f}" data-duration="{T - END:.2f}" data-track-index="3">
        <div id="cta-dim"></div>
        <div class="cta-card">
          <div class="cta-k">JANGAN LUPA</div>
          <div class="cta-name">FOLLOW<br/><b>ABAMKAMIL</b> GAMING</div>
          <div class="cta-sub">untuk reaksi Genshin seterusnya!</div>
          <div class="cta-btn">+ FOLLOW</div>
        </div>
      </div>
      <div id="ov-flash" data-layout-allow-overlap></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.set("#ov-flash", {{opacity: 0}}, 0);
    tl.fromTo("#ov-hook .ln", {{opacity: 0, filter: "blur(8px)", scale: 1.08}}, {{opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.18, stagger: 0.09, ease: "power4.out"}}, 0.05);
    tl.to("#ov-hook .hk", {{opacity: 0, filter: "blur(6px)", duration: 0.15, ease: "power2.in"}}, 3.72);
    tl.fromTo("#ov-live .chip-in", {{opacity: 0, y: -24}}, {{opacity: 1, y: 0, duration: 0.35, ease: "expo.out"}}, {CUTS[1]['start'] + 0.5:.2f});
    tl.to("#ov-live .chip-in", {{opacity: 0, duration: 0.15, ease: "power2.in"}}, {CUTS[1]['start'] + 2.28:.2f});
    tl.fromTo("#ov-tsar .chip-in span", {{opacity: 0, scaleX: 1.35, filter: "blur(6px)"}}, {{opacity: 1, scaleX: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}}, {TSAR:.2f});
    tl.to("#ov-tsar .chip-in", {{opacity: 0, duration: 0.18}}, {TSAR + 2.40:.2f});
    tl.fromTo("#ov-asmo .chip-in span", {{opacity: 0, scale: 1.6}}, {{opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)"}}, {ASMO + 0.15:.2f});
    tl.to("#ov-asmo .chip-in", {{opacity: 0, duration: 0.18}}, {ASMO + 2.55:.2f});
    tl.fromTo("#cta-dim", {{opacity: 0}}, {{opacity: 1, duration: 0.4, ease: "power2.out"}}, {END:.2f});
    tl.fromTo("#ov-cta .cta-card", {{opacity: 0, y: 80, scale: 0.86}}, {{opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.5)"}}, {END + 0.05:.2f});
    tl.fromTo("#ov-cta .cta-name", {{opacity: 0, filter: "blur(8px)"}}, {{opacity: 1, filter: "blur(0px)", duration: 0.2, ease: "power4.out"}}, {END + 0.3:.2f});
    tl.fromTo("#ov-cta .cta-btn", {{scale: 0.6, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2.4)"}}, {END + 0.65:.2f});
    tl.to("#ov-cta .cta-btn", {{scale: 0.92, duration: 0.09, ease: "power2.in"}}, {END + 1.6:.2f});
    tl.to("#ov-cta .cta-btn", {{scale: 1, duration: 0.25, ease: "back.out(3)"}}, {END + 1.69:.2f});
    {chr(10).join('    ' + j for j in flash_js)}
    window.__timelines["overlays"] = tl;
  </script>
</template>
"""
open(os.path.join(ROOT, "compositions", "overlays.html"), "w").write(overlays)

# ============ index.html ============
cam_js = ['tl.set("#trl-push", {scale: 1}, 0);', 'tl.set("#face-cam", {scale: 1}, 0);']
prev = None
for i, c in enumerate(CUTS):
    sc = FILL if c["framing"] == "fill" else 1.0
    x = PAN.get(c["note"], 0) * -sc
    if prev is None:
        cam_js.append(f'tl.set("#trl-cam", {{scale: {sc}, x: {x}}}, 0);')
    elif prev != sc:
        cam_js.append(f'tl.to("#trl-cam", {{scale: {sc}, x: {x}, duration: 0.45, ease: "power3.inOut"}}, {c["start"]:.2f});')
    else:
        cam_js.append(f'tl.set("#trl-cam", {{scale: {sc}, x: {x}}}, {c["start"]:.2f});')
    prev = sc
# slow push inside each filled shot (keeps the CG alive like a camera operator)
for c in CUTS:
    if c["framing"] == "fill" and 2.4 < c["dur"] < 15:
        cam_js.append(f'tl.fromTo("#trl-push", {{scale: 1}}, {{scale: 1.05, duration: {c["dur"] - 0.04:.2f}, ease: "none"}}, {c["start"]:.2f});')
    else:
        cam_js.append(f'tl.set("#trl-push", {{scale: 1}}, {c["start"]:.2f});')
# face punch-ins on every scream
for a, b in PUNCH:
    cam_js.append(f'tl.fromTo("#face-cam", {{scale: 1}}, {{scale: 1.16, duration: 0.14, ease: "expo.out"}}, {a:.2f});')
    cam_js.append(f'tl.to("#face-cam", {{scale: 1, duration: 0.3, ease: "power2.inOut"}}, {max(a + 0.2, b):.2f});')
# shakes on impacts (deterministic keyframes)
for (t, _, _, _, sh) in IMPACTS:
    if sh:
        cam_js.append(
            f'tl.to(["#face-shake", "#trl-shake"], {{keyframes: [{{x: 14, y: -10}}, {{x: -12, y: 8}}, {{x: 9, y: 6}}, {{x: -6, y: -5}}, {{x: 3, y: 2}}, {{x: 0, y: 0}}], duration: 0.36, ease: "none"}}, {t:.2f});')

sfx = []
k = 0
for (t, f, v, _, _) in IMPACTS:
    sfx.append((t - 0.07, f, v))
sfx += [(3.86, "glitch-1", 0.32), (tl_at(247.2), "sparkle", 0.35), (WSL - 3.05, "riser", 0.32),
        (tl_at(325.0) - 0.12, "whoosh", 0.45), (END - 0.05, "whoosh-short", 0.4),
        (CUTS[1]["start"] + 0.5, "pop", 0.4), (ASMO + 0.12, "pop", 0.4), (END + 0.65, "pop", 0.45)]
sfx_html = []
for (t, f, v) in sorted(sfx):
    dur = {"riser": 3.2, "glitch-1": 1.2, "impact-bass-1": 2.1, "impact-bass-2": 2.5, "whoosh": 0.57,
           "whoosh-short": 0.57, "pop": 0.7, "sparkle": 1.8}[f]
    dd = f' data-duration="{dur}"'
    sfx_html.append(f'      <audio id="sfx{k}" class="clip" src="assets/sfx/{f}.mp3" data-start="{max(0, t):.2f}"{dd} data-volume="{v}" data-track-index="{20 + (k % 3)}"></audio>')
    k += 1

index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #04060d; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      #bg {{ position: absolute; inset: 0; z-index: 0; background: radial-gradient(ellipse at 50% 70%, #0d1a33 0%, #04060d 70%); }}
      #face-panel {{ position: absolute; left: 0; top: 0; width: 1080px; height: {FACE_H}px; overflow: hidden; z-index: 3; }}
      #face-shake, #face-cam {{ position: absolute; inset: 0; }}
      #face-cam {{ transform-origin: 50% 46%; }}
      #face {{ position: absolute; left: 0; top: 0; width: 1080px; height: {FACE_H}px; object-fit: cover; }}
      #brand {{ position: absolute; left: 0; top: 624px; width: 196px; height: {FACE_H - 624}px; z-index: 2;
        background: linear-gradient(160deg, #13213d, #070b16); border-top-right-radius: 26px;
        box-shadow: 0 0 0 2px rgba(189,239,255,0.35), 0 0 30px rgba(0,0,0,0.6);
        display: flex; flex-direction: column; justify-content: center; padding-left: 20px; }}
      #brand b {{ font-family: "Archivo Black", sans-serif; font-size: 25px; line-height: 1.1; color: #ffd23f; }}
      #brand i {{ font-style: normal; font-family: "Archivo Black", sans-serif; font-size: 25px; line-height: 1.1; color: #fff; }}
      #trl-panel {{ position: absolute; left: 0; top: {FACE_H}px; width: 1080px; height: {PANEL_H}px; overflow: hidden; z-index: 2; }}
      #trl-bg {{ position: absolute; left: 0; top: 0; width: 1080px; height: {PANEL_H}px; object-fit: cover; }}
      #trl-shake, #trl-push, #trl-cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: {PANEL_H}px; }}
      #trl-cam, #trl-push {{ transform-origin: 50% 50%; }}
      #trl {{ position: absolute; left: 0; top: {(PANEL_H - TRL_H) // 2}px; width: {TRL_W}px; height: {TRL_H}px; }}
      #seam {{ position: absolute; left: 0; top: {FACE_H - 3}px; width: 1080px; height: 6px; z-index: 4;
        background: linear-gradient(90deg, rgba(140,220,255,0) 0%, #bdefff 30%, #ffffff 50%, #bdefff 70%, rgba(140,220,255,0) 100%);
        box-shadow: 0 0 22px rgba(140,220,255,0.75), 0 0 60px rgba(140,220,255,0.35); }}
      #captions, #overlays {{ z-index: 10; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
      <div id="bg"></div>
      <div id="trl-panel">
        <video id="trl-bg" class="clip" src="assets/media/trailer.mp4" data-start="0" data-duration="{T}" data-track-index="2" muted playsinline></video>
        <div id="trl-shake"><div id="trl-push"><div id="trl-cam">
          <video id="trl" class="clip" src="assets/media/trailer.mp4" data-start="0" data-duration="{T}" data-track-index="1" muted playsinline></video>
        </div></div></div>
      </div>
      <div id="face-panel">
        <div id="face-shake"><div id="face-cam">
          <video id="face" class="clip" src="assets/media/face.mp4" data-start="0" data-duration="{T}" data-track-index="0" muted playsinline></video>
        </div></div>
        <div id="brand"><b>ABAMKAMIL</b><i>GAMING</i></div>
      </div>
      <div id="seam"></div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html"
        data-start="0" data-duration="{T}" data-track-index="5" data-track-kind="captions" data-width="1080" data-height="1920"></div>
      <div id="overlays" data-composition-id="overlays" data-composition-src="compositions/overlays.html"
        data-start="0" data-duration="{T}" data-track-index="6" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
      <audio id="mix" class="clip" src="assets/media/mix.wav" data-start="0" data-duration="{T}" data-volume="1" data-track-index="10"></audio>
{chr(10).join(sfx_html)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join('      ' + j for j in cam_js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
_idx = os.path.join(ROOT, "index.html")
open(_idx, "w").write(index)
# colour grade + lighting (build/grades.json) through the canonical media-treatment CLI
import subprocess
for sel, g in json.load(open(os.path.join(ROOT, "build", "grades.json"))).items():
    subprocess.run(["npx", "hyperframes", "media-treatment", "--selector", sel, "--grading", json.dumps(g), "--apply", "--json"],
                   cwd=ROOT, check=True, capture_output=True)
print("total", T, "| reactions", len(R), "| subs", len(S), "| sfx", len(sfx), "| punch", len(PUNCH))
