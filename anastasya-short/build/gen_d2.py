"""Jana page HyperFrames untuk Danica Video 2 (skit 2 watak, satu fokus setiap masa).
Usage: python3 build/cut2.py /home/user/media/d2 d2 && python3 build/gen_d2.py
Layout: skrin penuh bergilir (muka A/B <-> footage/gambar). Tiada split screen, tiada badge tetap.
Subtitle kecil di bawah; disembunyikan bila text besar / label keluar (STYLE.md 4.5e2)."""
import html, json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PART, MEDIA = "d2", "/home/user/media/d2"
WJ = json.load(open(os.path.join(ROOT, "build", "d2_words.json")))
import sys; sys.path.insert(0, os.path.join(ROOT, "build")); from parts_d2 import D2; SPEED = D2["speed"]
DUR = WJ["dur"]; TAIL = 1.6; TOTAL = round(DUR + TAIL, 3)
OUT = os.path.join(ROOT, "assets", PART)
FIX = {"Ya,": "Weh,", "jam": "", "dan": "", "swipe": "swap", "gunalah": "guna lah", "agar,": "ke,", "cek": "", "omen": "komen!",
       "jangan": "", "lionfang,": "Lionfang?", "Free": "free", "Weapon": "weapon"}
W = []
for txt, s, e, src in WJ["words"]:
    t = FIX.get(txt, txt)
    if t == "" and txt == "jam" and W: W[-1][0] = "primogem"; continue
    if not t: continue
    if t.startswith(("%", ".")) and W: W[-1][0] += t; W[-1][2] = e; continue
    if t.startswith("-") and W: W[-1][0] += t; W[-1][2] = e; continue
    W.append([t, s, e])

def norm(x): return re.sub(r"[^\w%.]", "", x.lower())
def at(word, n=1, end=False):
    """masa mula (atau tamat) perkataan ke-n yang padan"""
    k = 0
    for w in W:
        if norm(w[0]).startswith(norm(word)):
            k += 1
            if k == n: return w[2] if end else w[1]
    raise KeyError(f"{word} #{n}")
def f(x): return f"{x:.3f}".rstrip("0").rstrip(".")
def esc(t): return html.escape(t)

# ---- footage (video ujian sorahoshina, 2560x1440) -> klip 1080x1920 ----------------------------
GP = os.path.join(MEDIA, "gameplay.mp4")
def vclip(name, src_t, d, focus=0.5, zoom=1.0, speed=1.0):
    p = os.path.join(OUT, f"{name}.mp4")
    if not os.path.exists(p):
        h = int(1920 * zoom); w = int(h * 16 / 9) // 2 * 2
        x = int((w - 1080) * focus); y = (h - 1920) // 2
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{src_t}", "-t", f"{d * speed + 0.3}", "-i", GP,
                        "-vf", f"scale={w}:{h},crop=1080:1920:{x}:{y},setpts=(PTS-STARTPTS)/{speed},fps=60", "-an",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", p], check=True)
    return f"assets/{PART}/{name}.mp4"
def still(name, src_t, crop=None, scale=None):
    p = os.path.join(OUT, f"{name}.png")
    if not os.path.exists(p):
        vf = ",".join(x for x in (crop and f"crop={crop}", scale and f"scale={scale}") if x) or "null"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{src_t}", "-i", GP, "-frames:v", "1", "-vf", vf, p], check=True)
    return f"assets/{PART}/{name}.png"
os.makedirs(OUT, exist_ok=True)
RES = still("res", 335, crop="500:290:8:124", scale="1000:-1")            # kotak keputusan ujian (Lionfang / Torrents)
import shutil
for a, b in (("/home/user/media/dweap/Raw Image/1798774441642.jpeg", "event.jpg"),):
    if not os.path.exists(os.path.join(OUT, b)): shutil.copy(a, os.path.join(OUT, b))

# ---- babak visual (skrin penuh, satu pada satu masa) ------------------------------------------
# (mula, tamat, jenis, src, sora?)  jenis: vid | img-cover | res
E = lambda w, n=1: at(w, n, end=True)
VIS = [
    (at("signature", 1 + 1), at("10", 1), "vid", vclip("v_torrents_menu_c", 309.2, 1.6, focus=0.42, zoom=1.0), True),
    (at("blazing"), at("r5"), "vid", vclip("v_lion_menu_c", 306.6, 2.5, focus=0.45, zoom=1.0), True),
    (at("r5"), E("ni.", 1) + 0.15, "img", f"assets/{PART}/event.jpg", False),
    (at("off"), at("kau", 5), "vid", vclip("v_lion_off", 63.0, 3.9, focus=0.5, zoom=1.0), True),
    (at("kau", 5), E("lah.") + 0.2, "vid", vclip("v_lion_boom", 77.6, 3.2, focus=0.45, zoom=1.0), True),
    (at("kalau", 1), at("habis"), "res", RES, True),
    (at("dps"), at("support"), "vid", vclip("v_torrents_dps", 214.5, 4.8, focus=0.5, zoom=1.0), True),
    (at("support"), E("dah", 4) + 0.15, "vid", vclip("v_lion_support", 41.0, 2.0, focus=0.5, zoom=1.0), True),
    (at("claim"), at("18"), "img", f"assets/{PART}/event.jpg", False),
]
# ---- reaksi A (cutaway senyap, suara B terus jalan) supaya dialog nampak real -------------------
def rclip(name, clip, src_t, d):
    p = os.path.join(OUT, f"{name}.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{src_t}", "-t", f"{d + 0.2}", "-i", os.path.join(MEDIA, "keyed", f"{clip}.mp4"),
                    "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", p], check=True)
    return f"assets/{PART}/{name}.mp4"
REACT = []
for name, clip, src_t, a, b in [("r_fikir", 15, 3.4, at("energy"), at("45.9"))]:            # tangan kat dagu, "hmm" (yang lain user suruh tukar balik ke B)
    REACT.append((a, b, rclip(name, clip, src_t, b - a)))
# ---- text besar (satu fokus): (mula, tamat, baris, kelas) -------------------------------------
TXT = [
    # versi bersih: crop menu elak logo YouTube/Twitch + doodle watermark; nama weapon jadi label kita sendiri
    (at("signature", 1 + 1), at("10", 1), ["TORRENTS OF SPRING", "signature 5\u2605"], "lab"),
    (at("blazing"), at("r5"), ["BLAZING LIONFANG", "4\u2605 free"], "lab"),
    (at("10", 1), at("ha"), ["10%"], "big"),
    (at("45.9"), at("kau", 3), ["45.9%", "ENERGY RECHARGE"], "big"),
    (at("5", 1), at("atk"), ["5 SAAT", "OFF-FIELD"], "lab"),
    (at("atk"), at("kau", 5), ["+40% ATK"], "lab"),
    (at("meletup"), E("lah.") + 0.2, ["AOE 560%"], "lab"),
    (at("dps"), at("support"), ["SIGNATURE", "untuk DPS / damage max"], "lab"),
    (at("support"), E("dah", 4) + 0.15, ["LIONFANG", "untuk SUPPORT"], "lab"),
    (at("lebih"), at("buff"), ["ON-FIELD > 10S"], "big"),
    (at("buff"), E("hilang") + 0.25, ["BUFF HILANG"], "big red"),
    (at("18"), at("korang"), ["AMBIL SEBELUM", "18 JAN"], "big rev"),
    (at("signature", 5), at("team", 2), ["TEAM SIGNATURE?"], "big"),
    (at("team", 2), at("komen"), ["TEAM LIONFANG?"], "big"),
    (at("komen"), TOTAL, ["KOMEN \u2193"], "big"),
]
# ---- subtitle kecil (1-3 perkataan), senyap bila text besar aktif --------------------------------
busy = [(a, b) for a, b, *_ in TXT] + [(a, b) for a, b, k, src, _ in VIS if k == "res" or "menu" in src]
def is_busy(t): return any(a - 0.02 <= t < b for a, b in busy)
POV_END = at("kau", 1)
caps, cur = [], []
for j, w in enumerate(W):
    cur.append(w); nxt = W[j + 1] if j + 1 < len(W) else None
    txt = " ".join(x[0] for x in cur)
    across = nxt is not None and any(w[2] - 0.02 <= c <= nxt[1] + 0.02 for c in WJ["cuts"])
    if len(cur) >= 3 or len(txt) >= 14 or w[0][-1] in ",.!?" or nxt is None or nxt[1] - w[2] > 0.25 or across:
        caps.append(cur); cur = []
C = []
for g in caps:
    s, e = g[0][1], g[-1][2] + 0.1
    if s < POV_END or is_busy(s): continue
    nb = [a for a, b in busy if a > s]
    if nb: e = min(e, min(nb) - 0.02)
    if e - s < 0.12: continue
    C.append((s, e, " ".join(x[0] for x in g).strip(",. ")))
for i in range(len(C) - 1):
    C[i] = (C[i][0], min(C[i][1], C[i + 1][0]), C[i][2])
KEYW = {"signature", "lionfang", "danica", "primo", "primogem", "r5", "free", "10%", "45.9%", "40%", "support", "dps", "18", "januari", "159k", "145k", "buff"}
def cap_html(t): return "".join(f'<span class="w{" k" if norm(x).strip("?!.,") in KEYW else ""}">{esc(x.upper())}</span>' for x in t.split())

# ---- muka: siapa bercakap (A/B) ikut potongan --------------------------------------------------
# baris dialog = potongan keep yang berturutan dalam klip sama
seg_start, acc = [], 0.0
for k in WJ["keep"]:
    L = k[2] if len(k) > 2 else k[1] - k[0]
    seg_start.append((acc / SPEED, int(k[0] // 100))); acc += L
lines = []
for t, c in seg_start:
    if not lines or lines[-1][1] != c: lines.append((round(t, 3), c))
WHO = json.load(open(os.path.join(MEDIA, "map.json")))

# ---- SFX ----------------------------------------------------------------------------------------
sfx = [(0.0, "impact-bass-1", 0.45)]
for a, b, k, *_ in VIS: sfx.append((a - 0.04, "whoosh-short", 0.35))
for a, b, _ in REACT: sfx.append((a - 0.03, "whoosh-short", 0.2))
for a, b, ln, cls in TXT: sfx.append((a, "pop", 0.45))
sfx += [(at("10", 1), "vine-boom-meme", 0.5), (at("ha"), "faaah", 0.0), (at("buff"), "glitch-1", 0.4), (at("komen"), "notification", 0.45),
        (at("meletup"), "faaah", 0.55),                                   # AOE 560%
        (T_SIG := at("signature", 3), "ping", 0.6), (at("lionfang", 2), "ping", 0.6)]   # kotak Torrents / Lionfang
sfx = [s for s in sfx if s[2] > 0]
def sdur(n): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                          os.path.join(ROOT, "assets", "sfx", n + ".mp3")], capture_output=True, text=True).stdout)

G_FACE = {"preset": "deep-contrast", "intensity": 0.3, "adjust": {"exposure": 0.04, "contrast": 0.14, "highlights": -0.4, "shadows": 0.12,
          "temperature": 0.03, "vibrance": 0.18}, "details": {"vignette": 0.2}}
G_GAME = {"preset": "deep-contrast", "intensity": 0.35, "adjust": {"contrast": 0.08, "vibrance": 0.2}, "effects": {"bloom": 0.12}}
def attr(o): return html.escape(json.dumps(o, separators=(",", ":")), quote=True)

H = []
for i, (a, b, k, src, sora) in enumerate(VIS):
    if k == "vid":
        H.append(f'      <video id="vis-{i}" class="clip vis" src="{src}" data-start="{f(a)}" data-duration="{f(b - a)}" data-track-index="{20 + i % 2}" '
                 f'muted playsinline data-color-grading="{attr(G_GAME)}"></video>')
    elif k == "img":
        H.append(f'      <div id="vis-{i}" class="clip vis img" data-start="{f(a)}" data-duration="{f(b - a)}" data-track-index="{20 + i % 2}">'
                 f'<img class="bgblur" src="{src}" alt="" /><img class="fg" src="{src}" alt="" /></div>')
    else:
        H.append(f'      <div id="vis-{i}" class="clip vis res" data-start="{f(a)}" data-duration="{f(b - a)}" data-track-index="{20 + i % 2}">'
                 f'<div class="res-card"><img src="{src}" alt="" /><div class="res-hl" id="rh1"></div><div class="res-hl" id="rh2"></div></div>'
                 f'<div class="res-note">Ujian damage oleh @sorahoshina</div></div>')
    if sora:
        H.append(f'      <div class="clip credit" data-start="{f(a)}" data-duration="{f(b - a)}" data-track-index="{24 + i % 2}">'
                 f'<span>Gameplay: @sorahoshina</span></div>')
for i, (a, b, src) in enumerate(REACT):
    H.append(f'      <video id="re-{i}" class="clip vis react" src="{src}" data-start="{f(a)}" data-duration="{f(b - a)}" data-track-index="{22 + i % 2}" '
             f'muted playsinline data-color-grading="{attr(G_FACE)}"></video>')
for i, (a, b, ln, cls) in enumerate(TXT):
    def fs(j, x):
        base = {"big": (150, 62), "lab": (84, 50)}["lab" if "lab" in cls else "big"]
        b = base[1 if "rev" in cls else 0] if j == 0 else base[0 if "rev" in cls else 1]
        return min(b, int(880 / (max(1, len(x)) * 0.74)))
    inner = "".join(f'<span class="l{j}" style="font-size:{fs(j, x)}px">{esc(x)}</span>' for j, x in enumerate(ln))
    H.append(f'      <div id="txt-{i}" class="clip txt {cls}" data-start="{f(a)}" data-duration="{f(b - a)}" data-track-index="{26 + i % 2}">'
             f'<div class="txt-in">{inner}</div></div>')
for i, (a, b, t) in enumerate(C):
    H.append(f'      <div id="cap-{i}" class="clip cap" data-start="{f(a)}" data-duration="{f(max(0.15, b - a))}" data-track-index="{28 + i % 2}">'
             f'<div class="cap-in">{cap_html(t)}</div></div>')
for i, (t, n, v) in enumerate(sorted(sfx)):
    t = max(0.0, t)
    H.append(f'      <audio id="sfx-{i}" class="clip" src="assets/sfx/{n}.mp3" data-start="{f(t)}" data-duration="{f(min(sdur(n), TOTAL - t))}" '
             f'data-volume="{v}" data-track-index="{40 + i % 4}"></audio>')

T = {"total": TOTAL, "dur": DUR, "lines": [{"t": t, "who": WHO[str(c)]["who"]} for t, c in lines], "cuts": WJ["cuts"], "pov_end": POV_END,
     "res": {"sig": at("signature", 3), "lion": at("lionfang", 2)}}

PAGE = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #070910; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #070910; }}
      #facewrap {{ position: absolute; inset: 0; transform-origin: 50% 30%; z-index: 1; }}
      #face {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .vis {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 10; overflow: hidden; }}
      .vis.img {{ background: #070910; }}
      .vis.img .bgblur {{ position: absolute; inset: -60px; width: 1200px; height: 2040px; object-fit: cover; filter: blur(40px) brightness(0.45); }}
      .vis.img .fg {{ position: absolute; left: 0; top: 560px; width: 1080px; height: 608px; object-fit: cover;
        box-shadow: 0 30px 80px rgba(0,0,0,0.6); }}
      .vis.res {{ background: radial-gradient(ellipse at 50% 40%, #2a1850 0%, #0a0714 75%); }}
      .res-card {{ position: absolute; left: 40px; top: 560px; width: 1000px; }}
      .res-card img {{ width: 1000px; display: block; border-radius: 20px; box-shadow: 0 0 60px rgba(160,90,255,0.45); }}
      .res-hl {{ position: absolute; left: -10px; width: 1020px; border: 8px solid #ff2b2b; border-radius: 18px; opacity: 0;
        box-shadow: 0 0 26px rgba(255,43,43,0.85); }}
      #rh1 {{ top: 0; height: 290px; }}
      #rh2 {{ top: 290px; height: 290px; }}
      .res-note {{ position: absolute; left: 60px; right: 160px; top: 1210px; font: 700 30px Montserrat, sans-serif; color: rgba(255,255,255,0.75); text-align: center; line-height: 1.3; }}
      .credit {{ position: absolute; left: 36px; top: 190px; z-index: 60; }}
      .credit span {{ display: inline-block; font: 700 28px Montserrat, sans-serif; color: #fff; padding: 8px 18px; border-radius: 12px;
        background: rgba(0,0,0,0.55); }}
      #pov {{ position: absolute; left: 70px; right: 170px; top: 1120px; z-index: 70; text-align: center; }}
      #pov .p1 {{ display: block; font: 900 58px Montserrat, sans-serif; color: #fff; line-height: 1.1;
        text-shadow: 0 5px 0 #000, 0 0 24px rgba(0,0,0,0.8); -webkit-text-stroke: 3px #000; paint-order: stroke fill; }}
      #pov .p2 {{ display: block; font: 900 58px Montserrat, sans-serif; color: #fff; line-height: 1.1; margin-top: 6px;
        text-shadow: 0 5px 0 #000, 0 0 24px rgba(0,0,0,0.8); -webkit-text-stroke: 3px #000; paint-order: stroke fill; }}
      #pov .p2 b {{ color: #ffd23f; }}
      .txt {{ position: absolute; left: 40px; right: 150px; top: 760px; z-index: 70; text-align: center; }}
      .txt span {{ display: block; font-family: "Archivo Black", Montserrat, sans-serif; color: #fff; line-height: 1.0;
        -webkit-text-stroke: 8px #000; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0,0,0,0.6); }}
      .txt.big .l0 {{ font-size: 150px; color: #ffd23f; }}
      .txt.big .l1 {{ font-size: 62px; margin-top: 14px; }}
      .txt.big.red .l0 {{ color: #ff3b4e; }}
      .txt.big.rev .l0 {{ color: #fff; }} .txt.big.rev .l1 {{ color: #ffd23f; margin-top: 6px; }}
      .txt.lab {{ top: 1180px; }}
      .txt.lab .l0 {{ font-size: 84px; color: #ffd23f; }}
      .txt.lab .l1 {{ font-size: 64px; margin-top: 8px; }}
      .cap {{ position: absolute; left: 40px; right: 150px; top: 1330px; z-index: 65; text-align: center; }}
      .cap-in {{ display: inline-block; }}
      .w {{ font: 800 50px Montserrat, sans-serif; color: #fff; -webkit-text-stroke: 5px #000; paint-order: stroke fill;
        text-shadow: 0 4px 10px rgba(0,0,0,0.7); }}
      .w + .w {{ margin-left: 0.24em; }}
      .w.k {{ color: #ffd23f; }}
      #flash {{ position: absolute; inset: 0; z-index: 95; background: #fff; opacity: 0; pointer-events: none; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{f(TOTAL)}" data-width="1080" data-height="1920">
      <div id="facewrap" data-layout-allow-overflow>
        <video id="face" class="clip" src="assets/{PART}/face.mp4" data-start="0" data-duration="{f(TOTAL)}" data-track-index="1" muted playsinline
          data-color-grading="{attr(G_FACE)}"></video>
      </div>
{chr(10).join(H)}
      <div id="pov" class="clip" data-start="0" data-duration="{f(POV_END)}" data-track-index="30">
        <span class="p1">POV: that one friend</span><span class="p2">nak burn <b>primo</b> untuk weapon <b>Danica</b></span>
      </div>
      <div id="flash"></div>
      <audio id="voice" class="clip" src="assets/{PART}/voice.m4a" data-start="0" data-duration="{f(DUR)}" data-volume="1" data-track-index="2"></audio>
      <audio id="bgm" class="clip" src="assets/music/danica.mp3" data-start="0" data-duration="{f(TOTAL)}" data-volume="0.1"
        data-fade-in="0.3" data-fade-out="1.2" data-track-index="3"></audio>
    </div>
    <script>
      const T = {json.dumps(T)};
      const tl = gsap.timeline({{ paused: true }});
      // muka: punch-in setiap baris dialog; A sikit lebih dekat (kelakar), B tenang
      T.lines.forEach((l, i) => {{
        const z = l.who === "A" ? 1.1 : 1.0;
        tl.set("#facewrap", {{ scale: z }}, l.t);
        tl.to("#facewrap", {{ scale: z + 0.05, duration: 2.5, ease: "none" }}, l.t + 0.01);
      }});
      // reaksi A "Ha? 10% je?": zoom laju
      // babak visual: masuk laju (scale 1.08 -> 1)
      document.querySelectorAll(".vis").forEach((el) => {{
        const s = +el.dataset.start;
        tl.fromTo(el, {{ scale: 1.08 }}, {{ scale: 1.0, duration: 0.35, ease: "power3.out" }}, s);
      }});
      // kotak keputusan: highlight Torrents (baris 2) bila sebut signature, Lionfang (baris 1) bila sebut Lionfang
      tl.fromTo("#rh2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1 }}, T.res.sig);
      tl.to("#rh2", {{ opacity: 0, duration: 0.1 }}, T.res.lion - 0.05);
      tl.fromTo("#rh1", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1 }}, T.res.lion);
      // text besar: pop
      document.querySelectorAll(".txt").forEach((el) => {{
        const s = +el.dataset.start, inner = el.querySelector(".txt-in");
        tl.fromTo(inner, {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "back.out(2.4)" }}, s);
      }});
      // subtitle kecil
      document.querySelectorAll(".cap").forEach((el) => {{
        const s = +el.dataset.start, inner = el.querySelector(".cap-in");
        tl.fromTo(inner, {{ y: 10, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.08 }}, s);
      }});
      // POV: ada dari frame 0 (tiada animasi masuk)
      tl.set("#pov", {{ opacity: 1 }}, 0);
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
pd = os.path.join(ROOT, PART); os.makedirs(pd, exist_ok=True)
open(os.path.join(pd, "index.html"), "w").write(PAGE)
if not os.path.exists(os.path.join(pd, "assets")): os.symlink("../assets", os.path.join(pd, "assets"))
json.dump({"id": f"anastasya-{PART}", "name": f"anastasya-{PART}", "createdAt": "2027-01-01T00:00:00.000Z"}, open(os.path.join(pd, "meta.json"), "w"))
json.dump({"name": f"anastasya-{PART}", "private": True, "type": "module"}, open(os.path.join(pd, "package.json"), "w"), indent=2)
print(f"{PART}: speech {DUR}s total {TOTAL}s vis {len(VIS)} txt {len(TXT)} caps {len(C)} lines {len(lines)}")
for a, b, k, src, s in VIS: print(f"  vis {a:6.2f}-{b:6.2f} {k} {src.split('/')[-1]}")
for a, b, _ in REACT: print(f"  react {a:6.2f}-{b:6.2f}")
for a, b, ln, c in TXT: print(f"  txt {a:6.2f}-{b:6.2f} {' / '.join(ln)}")
