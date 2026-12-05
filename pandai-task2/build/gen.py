# Generates index.html: Pandai Lensa Challenge Task 2 (Feedback Guru & Murid), 1080x1920.
# Timeline is derived from build/segments.json (cut by build/cut.py, speech at SPEED).
import json, os, html

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEED = 1.10 if os.environ.get("VARIANT") == "30" else 1.06
CLIPS = "clips30" if os.environ.get("VARIANT") == "30" else "clips"
VARIANT = os.environ.get("VARIANT", "")
SUFFIX = f"_{VARIANT}" if VARIANT else ""
OUT = {"45": "index-45s.html", "30": "index-30s.html"}.get(VARIANT, "index.html")
HOOK = os.environ.get("HOOK", "")
HOOK_ALT = bool(HOOK)
if HOOK_ALT:
    SUFFIX += f"_{HOOK.lower()}hook"; OUT = OUT.replace(".html", f"-{HOOK.lower()}hook.html")
segs = json.load(open(f"{P}/build/segments{SUFFIX}.json"))
T = {}
t = 0.0
for s in segs:
    T[s["id"]] = (round(t, 3), s["dur"])
    t += s["dur"]
AROLL_END = round(t, 3)
END_START = round(T["s12_gb"][0] + 3.96 / SPEED + 0.1, 2)   # end card lands after "Jom layari Pandai!"
TOTAL = round(END_START + {"45": 2.0, "30": 1.5}.get(VARIANT, 2.6), 2)
BED, BED_END = {"45": (0.45, 0.95), "30": (0.56, 1.0)}.get(VARIANT, (0.34, 0.85))
ALIAS = {"s04_ust": "s04b_ust"} if VARIANT == "45" else {}
if HOOK_ALT: ALIAS = {**ALIAS, "s01_hook": f"s01_hook{HOOK.lower()}"}
S04B = (0.0, 2.10)   # verified word span of s04b_ust (sped seconds x SPEED)

def at(seg, x, sped=True):
    """absolute time of a moment x (source-verified seconds) inside segment seg"""
    return round(T[seg][0] + (x / SPEED if sped else x), 3)

# ---- people (name + role on screen: contest requirement) ----
PEOPLE = {
    "daris": ("Ahmad Daris Hasif", "Murid · Kelas 5 Cemerlang"),
    "ust":   ("Ustazah Hasroha", "Guru · SK Bunut Payong"),
    "pkp":   ("Pn. Julaiha binti Dollah", "PK Pentadbiran"),
    "pkhem": ("En. Zulkifli bin Razali", "PK HEM"),
    "gb":    ("Pn. Suzila bt Darus", "Guru Besar · SK Bunut Payong"),
}
NAMES = [("n1_gb", "gb"), ("n2_pkp", "pkp"), ("n3_pkhem", "pkhem"), ("n4_ust", "ust"), ("n5_daris", "daris")]
NAME_SPEED = 1.12
LOWER = [("s03_daris", "daris"), ("s04_ust", "ust"), ("s05_pkp", "pkp"), ("s06_pkhem", "pkhem"),
         ("s07_ust", "ust"), ("s08_pkp", "pkp"), ("s09_gb", "gb"), ("s10_ust", "ust")]

# ---- captions: (segment, text, start, end) in verified source seconds; *word* = highlight ----
CAPS = [
    ("s02_intro", "Apa pendapat mereka tentang *Pandai School Tour?*", 0.00, 2.70),
    ("s03_daris", "Saya suka aktiviti yang bermain *game* kali ni", 0.00, 2.40),
    ("s03_daris", "sebab saya suka main *game*", 2.40, 3.52),
    ("s04_ust", "Aktiviti yang paling *best* dalam tour kali ini,", 0.00, 2.30),
    ("s04_ust", "murid boleh mencuba *kuis online.*", 2.42, 4.30),
    ("s05_pkp", "Menyediakan *hadiah* yang paling menarik", 0.00, 1.62),
    ("s05_pkp", "untuk murid-murid sertai game", 1.62, 3.08),
    ("s05_pkp", "di dalam apps *Pandai DELIMa*", 3.08, 5.40),
    ("s06_pkhem", "Penggunaan *DELIMa* yang menggunakan apps *Pandai*", 0.00, 3.0),
    ("s07_ust", "Impaknya, murid *teruja* untuk mencuba.", 0.00, 2.75),
    ("s08_pkp", "Dengan adanya apps *Pandai*,", 0.00, 1.44),
    ("s08_pkp", "murid akan *aktif* di DELIMa", 1.44, 2.84),
    ("s08_pkp", "dan *seronok* untuk belajar.", 2.84, 4.25),
    ("s09_gb", "Semoga dengan hari ini,", 0.00, 1.74),
    ("s09_gb", "murid SK Bunut Payong", 1.74, 3.20),
    ("s09_gb", "akan lebih *pandai-pandai.*", 3.20, 4.90),
    ("s10_ust", "Satu perkataan yang saya boleh bagi...", 0.00, 1.60),
]

# variant: swap aliased segments, drop captions/lower thirds of removed segments
if ALIAS:
    NAMES = [(ALIAS.get(x, x), w) for x, w in NAMES]
    LOWER = [(ALIAS.get(x, x), w) for x, w in LOWER]
    CAPS = [c for c in CAPS if c[0] != "s04_ust"] + [("s04b_ust", "Murid boleh mencuba *kuis online.*", S04B[0], S04B[1])]
if VARIANT == "30":
    LOWER = LOWER + [("s09c_gb", "gb")]
    CAPS = CAPS + [("s09c_gb", "Murid SK Bunut Payong", 0.00, 1.50), ("s09c_gb", "akan lebih *pandai-pandai.*", 1.50, 3.25)]
LOWER = [l for l in LOWER if l[0] in T]
NAMES = [n for n in NAMES if n[0] in T]
CAPS = sorted([c for c in CAPS if c[0] in T], key=lambda c: T[c[0]][0] + c[2])

MANTAP_T = at("s10_ust", 1.62)
SECTIONS = [  # (segment it opens, label, question)
    ("s03_daris", "SOALAN 1", "Aktiviti paling <em>best?</em>"),
    ("s07_ust", "SOALAN 2", "<em>Impak</em> pada murid?"),
    ("s10_ust", "SOALAN 3", "<em>Satu perkataan</em> je?"),
]
if VARIANT == "30":   # no Ustazah "teruja" clip: Question 2 opens on PK Pentadbiran
    SECTIONS[1] = ("s08_pkp",) + SECTIONS[1][1:]

CHANT1 = (at("s11_daris", 0.05), T["s12_gb"][0])
CHANT2 = (T["s12_gb"][0], at("s12_gb", 1.70))
JOM = (at("s12_gb", 1.70), END_START)

# ---------------------------------------------------------------- markup
def caption_html(i, text):
    parts = []
    for k, chunk in enumerate(text.split("*")):
        if not chunk: continue
        cls = "hl" if k % 2 == 1 else ""
        parts.append(f'<span class="{cls}">{html.escape(chunk)}</span>' if cls else html.escape(chunk))
    return "".join(parts)

videos, caps, lowers, chips = [], [], [], []
for s in segs:
    st, du = T[s["id"]]
    videos.append(
        f'      <div class="vwrap" id="w-{s["id"]}"><video id="v-{s["id"]}" class="clip aroll" src="assets/{CLIPS}/{s["id"]}.mp4" '
        f'data-start="{st}" data-duration="{du}" data-track-index="0" playsinline data-has-audio="true"></video></div>')

cap_times = []
for i, (seg, text, a, b) in enumerate(CAPS):
    s0 = at(seg, a) + 0.02
    e0 = min(at(seg, b) + 0.10, T[seg][0] + T[seg][1] - 0.02)
    if i + 1 < len(CAPS):
        nseg, _, na, _ = CAPS[i + 1]
        e0 = min(e0, at(nseg, na) + 0.02)
    s0, e0 = round(s0, 3), round(e0, 3)
    cap_times.append((s0, e0))
    caps.append(f'        <div class="cap clip" id="cap{i}" data-start="{s0}" data-duration="{round(e0 - s0, 3)}" data-track-index="6">'
                f'<div class="cap-in"><span class="cap-txt">{caption_html(i, text)}</span></div></div>')

low_times = []
for i, (seg, who) in enumerate(LOWER):
    st, du = T[seg]
    s0 = round(st + 0.12, 3); d0 = round(min(du - 0.25, 2.2), 3)
    if seg == "s10_ust": d0 = round(at("s10_ust", 1.5) - s0, 3)
    if seg == "s12_gb": d0 = 1.6
    low_times.append((s0, d0))
    name, role = PEOPLE[who]
    lowers.append(
        f'      <div class="lt clip" id="lt{i}" data-start="{s0}" data-duration="{d0}" data-track-index="5">'
        f'<div class="lt-in"><div class="lt-bar"></div><div class="lt-txt"><div class="lt-name">{html.escape(name)}</div>'
        f'<div class="lt-role">{html.escape(role)}</div></div></div></div>')

# name round: one quick card per person
name_cards, name_times = [], []
for i, (seg, who) in enumerate(NAMES):
    st, du = T[seg]
    s0, d0 = round(st + 0.04, 3), round(du - 0.08, 3)
    name_times.append((s0, d0))
    nm, rl = PEOPLE[who]
    name_cards.append(
        f'      <div class="nc clip" id="nc{i}" data-start="{s0}" data-duration="{d0}" data-track-index="5">'
        f'<div class="nc-in"><div class="nc-name">{html.escape(nm)}</div><div class="nc-role">{html.escape(rl)}</div></div></div>')


chip_times = []
for i, (seg, lab, q) in enumerate(SECTIONS):
    s0 = round(T[seg][0], 3); d0 = 2.6
    if seg == "s10_ust": d0 = round(MANTAP_T - 0.15 - s0, 3)
    chip_times.append((s0, d0))
    chips.append(
        f'      <div class="chip clip" id="chip{i}" data-start="{s0}" data-duration="{d0}" data-track-index="4">'
        f'<div class="chip-in"><div class="chip-lab">{lab}<span> / 3</span></div><div class="chip-q">{q}</div></div></div>')

HOOK_END = T["s02_intro"][0]
BARS = 3.95   # the clip's own TV colour-bar VFX starts here: keep it clean
# backup hooks: (colour bars start, punch time, pill, lyric line, punch word)
ALT = {"alt":  (4.10, 3.35, "ENERGI <b>LEVEL MAX</b>", "&#9835; Gosok... gosok... &#9835;", "TEPUK!"),
       "altB": (5.05, 4.49, "REAKSI MURID <b>NO FILTER</b>", "&ldquo;Markah 7/10... nak sekali lagi tak?&rdquo;", "TAK!"),
       "altC": (4.35, 3.48, "KUIZ <b>DETIK CEMAS</b>", "4... 3... 2... 1...", "ALAMAK!")}
HK_PILL = "<i>&#9835;</i> I'M WITH YOU <b>TREND</b>"
HK_LYRIC = "&#9835; It's a damn cold night &#9835;"
TEPUK_T, PUNCH = 3.35, "TEPUK!"
if HOOK_ALT: BARS, TEPUK_T, HK_PILL, HK_LYRIC, PUNCH = ALT[HOOK]
LYRIC_END = TEPUK_T - 0.05 if HOOK_ALT else BARS
INTRO = T["s02_intro"]
IN_D = round(INTRO[1] + 0.0, 3)

# music: bed enters on the intro (the hook keeps the live singing), ducks under every voice
bed_start = HOOK_END
bed_dur = round(TOTAL - bed_start, 3)
def rel(x): return round(x - bed_start, 3)
lane = [{"t": 0, "v": 0.0}, {"t": 0.25, "v": BED}, {"t": rel(JOM[0]), "v": BED},
        {"t": rel(END_START), "v": BED_END}, {"t": rel(TOTAL - 0.6), "v": BED_END}, {"t": rel(TOTAL), "v": 0.0}]
automation = json.dumps({"version": 1, "lanes": [{"target": "volume", "points": lane}]}).replace('"', "&quot;")

SFX = [  # (id, file, time the hit should land, peak offset in file, volume)
    ("sfx-sparkle", "sparkle", HOOK_END + 0.25, 0.03, 0.40),
    ("sfx-wh1", "whoosh", chip_times[0][0] + 0.05, 0.16, 0.45),
    ("sfx-wh2", "whoosh-short", chip_times[1][0] + 0.05, 0.16, 0.45),
    ("sfx-wh3", "whoosh", chip_times[2][0] + 0.05, 0.16, 0.45),
    ("sfx-impact", "impact-bass-1", MANTAP_T, 0.07, 0.75),
    ("sfx-pop1", "pop", CHANT1[0] + 0.05, 0.12, 0.40),
    ("sfx-pop2", "pop", CHANT2[0] + 0.05, 0.12, 0.40),
    ("sfx-end", "impact-bass-2", END_START, 0.13, 0.55),
    # user SFX (Drive "SFX"): "awkward" right after the hosts' "...Pandai School Tour, eh?"; "Fahhh" right after Ustazah's "MANTAP!"
    ("sfx-awkward", "user-awkward-cut", T["s02_intro"][0] + 2.80, 1 / 30, 1.0),
    ("sfx-fahhh", "user-fahhhh-cut", MANTAP_T + 0.69, 1 / 30, 1.0),
    ("sfx-end2", "sparkle", END_START + 0.15, 0.03, 0.35),
]
if HOOK_ALT: SFX.append(("sfx-tepuk", "impact-bass-1", TEPUK_T + 0.05, 0.07, 0.45))
TEPUK_HTML = (f'      <div id="tepuk" class="clip" data-start="{TEPUK_T}" data-duration="{round(BARS - TEPUK_T, 3)}" data-track-index="6"><div id="tepuk-in">{PUNCH}</div></div>\n') if HOOK_ALT else ""
TEPUK_JS = (f'      tl.fromTo("#tepuk-in", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "back.out(3)" }}, {TEPUK_T});\n'
            f'      tl.to("#tepuk", {{ opacity: 0, duration: 0.08 }}, {BARS} - 0.08);\n') if HOOK_ALT else ""
for i, (s0, d0) in enumerate(name_times):
    SFX.append((f"sfx-nc{i}", "whoosh-short" if i % 2 else "whoosh", s0 + 0.05, 0.16, 0.32))
for i, (s0, d0) in enumerate(low_times):
    SFX.append((f"sfx-lt{i}", "click-soft" if i % 2 else "pop", s0 + 0.05, 0.07 if i % 2 else 0.12, 0.18))
import subprocess
def fdur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{P}/assets/sfx/{f}.mp3"],capture_output=True,text=True).stdout)
sfx_html = []
for sid, f, hit, pk, vol in SFX:
    st = round(max(0, hit - pk + 1 / 30), 3)
    sfx_html.append(f'    <audio id="{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{st}" data-duration="{round(min(fdur(f), TOTAL - st), 3)}" data-track-index="9" data-volume="{vol}"></audio>')

# ---------------------------------------------------------------- page
page = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Feedback Pandai School Tour — SK Bunut Payong</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{
        --ground: #06140d;
        --ink: #ffffff;
        --green: #19c37d;
        --green-deep: #0a7a4f;
        --purple: #6a4cff;
        --yellow: #ffd84d;
        --red: #ef4b55;
        --font-display: "Archivo Black", "Montserrat", sans-serif;
        --font-ui: "Montserrat", sans-serif;
      }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--ground); }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--ground); }}

      .vwrap {{ position: absolute; inset: 0; transform-origin: 50% 35%; }}
      .aroll {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #vignette {{ position: absolute; inset: 0; z-index: 20; pointer-events: none;
        background: radial-gradient(ellipse 85% 70% at 50% 42%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.38) 100%),
                    linear-gradient(180deg, rgba(0,0,0,0.30) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 56%, rgba(0,0,0,0.42) 100%); }}
      #flash {{ position: absolute; inset: 0; z-index: 95; background: #fff; opacity: 0; pointer-events: none; }}

      /* ---------- captions: simple, readable, below the faces ---------- */
      #captions {{ position: absolute; left: 0; right: 0; top: 1105px; height: 150px; z-index: 60; }}
      .cap {{ position: absolute; left: 0; right: 0; top: 0; height: 150px; }}
      .cap-in {{ position: absolute; left: 124px; right: 304px; top: 0; text-align: center; }}
      .cap-txt {{ display: inline-block; font-family: var(--font-ui); font-weight: 800; font-size: 46px; line-height: 1.22;
        color: #fff; padding: 10px 22px 12px; border-radius: 20px; background: rgba(8, 14, 12, 0.62);
        box-decoration-break: clone; -webkit-box-decoration-break: clone; }}
      .cap-txt .hl {{ color: var(--yellow); }}
      #lyric {{ position: absolute; left: 124px; right: 304px; top: 1150px; height: 100px; z-index: 60; text-align: center; }}
      .lyric-in {{ display: inline-block; font-family: "Playfair Display", serif; font-style: italic; font-weight: 700; font-size: 44px;
        color: #fff; padding: 10px 24px 14px; border-radius: 20px; background: rgba(8, 14, 12, 0.55); }}

      /* ---------- lower third: name + role (required by the task) ---------- */
      #kenali {{ position: absolute; left: 0; right: 0; top: 250px; height: 140px; z-index: 58; }}
      .kn-in {{ position: absolute; left: 124px; right: 124px; top: 0; text-align: center; }}
      .kn-pill {{ display: inline-block; font-family: var(--font-display); font-size: 46px; color: #fff; background: var(--purple);
        padding: 10px 28px 12px; border-radius: 16px; box-shadow: 0 8px 0 rgba(0,0,0,0.30); }}
      .kn-count {{ display: table; margin: 14px auto 0; font-family: var(--font-ui); font-weight: 800; font-size: 30px; color: #fff;
        background: rgba(8, 14, 12, 0.66); padding: 6px 18px; border-radius: 10px; }}
      .nc {{ position: absolute; left: 0; right: 0; top: 1010px; height: 220px; z-index: 56; }}
      .nc-in {{ position: absolute; left: 124px; right: 300px; top: 0; text-align: center; padding: 20px 18px 22px; border-radius: 24px;
        background: rgba(255,255,255,0.97); box-shadow: 0 14px 34px rgba(0,0,0,0.35); border-bottom: 10px solid var(--green); }}
      .nc-name {{ font-family: var(--font-ui); font-weight: 800; font-size: 46px; line-height: 1.1; color: #0e1a14; }}
      .nc-role {{ display: inline-block; font-family: var(--font-ui); font-weight: 800; font-size: 32px; color: #fff; background: var(--green-deep);
        padding: 6px 18px; border-radius: 10px; margin-top: 12px; }}
      .lt {{ position: absolute; left: 0; right: 0; top: 960px; height: 120px; z-index: 55; }}
      .lt-in {{ position: absolute; left: 124px; top: 0; display: flex; align-items: stretch; border-radius: 16px; overflow: hidden;
        background: rgba(255,255,255,0.96); box-shadow: 0 10px 30px rgba(0,0,0,0.30); }}
      .lt-bar {{ width: 14px; background: linear-gradient(180deg, var(--green), var(--purple)); }}
      .lt-txt {{ padding: 12px 26px 14px 20px; }}
      .lt-name {{ font-family: var(--font-ui); font-weight: 800; font-size: 36px; line-height: 1.1; color: #0e1a14; }}
      .lt-role {{ font-family: var(--font-ui); font-weight: 700; font-size: 29px; line-height: 1.2; color: var(--green-deep); margin-top: 4px; }}

      /* ---------- question chips (task's guided questions) ---------- */
      .chip {{ position: absolute; left: 0; right: 0; top: 250px; height: 230px; z-index: 58; }}
      .chip-in {{ position: absolute; left: 124px; right: 124px; top: -10px; text-align: center; }}
      .chip-lab {{ display: inline-block; font-family: var(--font-ui); font-weight: 800; font-size: 28px; letter-spacing: 0.14em;
        color: #fff; background: var(--red); padding: 8px 20px; border-radius: 10px; }}
      .chip-lab span {{ opacity: 0.75; }}
      .chip-q {{ font-family: var(--font-display); font-size: 54px; white-space: nowrap; line-height: 1.08; color: #fff; margin-top: 14px;
        -webkit-text-stroke: 10px #0b1a12; paint-order: stroke fill; text-shadow: 0 8px 0 rgba(0,0,0,0.55); }}
      .chip-q em {{ font-style: normal; color: var(--yellow); }}

      /* ---------- hook ---------- */
      #hook {{ position: absolute; left: 124px; right: 124px; top: 250px; height: 470px; z-index: 70; text-align: center; }}
      .hk-pill {{ display: inline-flex; align-items: center; gap: 12px; font-family: var(--font-ui); font-weight: 800; font-size: 30px;
        letter-spacing: 0.08em; color: #fff; background: #111; padding: 10px 22px; border-radius: 999px; border: 3px solid #fff; }}
      #tepuk {{ position: absolute; left: 124px; right: 300px; top: 1040px; height: 200px; z-index: 72; text-align: center; }}
      #tepuk-in {{ display: inline-block; font-family: var(--font-ui); font-weight: 900; font-size: 132px; line-height: 1; color: #ffd21f;
        -webkit-text-stroke: 6px #111; paint-order: stroke fill; text-shadow: 0 8px 0 #111, 0 14px 30px rgba(0,0,0,.45); transform-origin: 50% 60%; }}
      .hk-pill i {{ font-style: normal; color: #fff; }}
      .hk-pill b {{ color: #fff; background: #fe2c55; padding: 0 10px; border-radius: 8px; }}
      .hk-l1, .hk-l2 {{ display: block; font-family: var(--font-display); line-height: 1.0; -webkit-text-stroke: 12px #0b1a12; paint-order: stroke fill;
        text-shadow: 0 10px 0 rgba(0,0,0,0.55); }}
      .hk-l1 {{ font-size: 76px; color: #fff; margin-top: 24px; }}
      .hk-l2 {{ font-size: 72px; color: var(--yellow); margin-top: 8px; }}

      /* ---------- intro (reference: pill + big title over the two presenters) ---------- */
      #intro {{ position: absolute; left: 124px; right: 124px; top: 248px; height: 460px; z-index: 70; text-align: center; }}
      .in-pill {{ display: inline-block; font-family: var(--font-ui); font-weight: 800; font-size: 30px; letter-spacing: 0.1em;
        color: #0e1a14; background: #fff; padding: 8px 22px; border-radius: 10px; box-shadow: 0 6px 0 rgba(0,0,0,0.35); }}
      .in-logo {{ display: block; width: 330px; height: 234px; margin: 10px auto 0; object-fit: contain;
        filter: drop-shadow(0 14px 18px rgba(0,0,0,0.45)); }}

      /* ---------- MANTAP stamp ---------- */
      #mantap {{ position: absolute; left: 124px; right: 300px; top: 985px; height: 260px; z-index: 75; text-align: center; }}
      .mt-in {{ position: absolute; left: 0; right: 0; top: 0; transform-origin: 50% 50%; }}
      .mt-word {{ display: inline-block; font-family: var(--font-display); font-size: 124px; line-height: 1; color: var(--yellow);
        -webkit-text-stroke: 16px #0b1a12; paint-order: stroke fill; text-shadow: 0 14px 0 rgba(0,0,0,0.6); }}
      .mt-sub {{ display: block; font-family: var(--font-ui); font-weight: 800; font-size: 40px; letter-spacing: 0.2em; color: #fff;
        margin-top: 10px; text-shadow: 0 4px 12px rgba(0,0,0,0.9); }}

      /* ---------- outro chant ---------- */
      .chant {{ position: absolute; left: 124px; right: 300px; top: 1010px; height: 240px; z-index: 75; text-align: center; }}
      .ch-in {{ position: absolute; left: 0; right: 0; top: 0; transform-origin: 50% 50%; }}
      .ch-a, .ch-b {{ display: block; font-family: var(--font-display); line-height: 1.0; -webkit-text-stroke: 12px #0b1a12; paint-order: stroke fill;
        text-shadow: 0 10px 0 rgba(0,0,0,0.55); }}
      .ch-a {{ font-size: 74px; color: #fff; }}
      .ch-b {{ font-size: 88px; color: var(--yellow); }}
      #chant3 .ch-b {{ color: #5cf2a8; }}

      /* ---------- end card ---------- */
      #endcard {{ position: absolute; inset: 0; z-index: 90; }}
      #ec-bg {{ position: absolute; inset: 0; background:
        radial-gradient(ellipse 70% 45% at 50% 30%, rgba(255,255,255,0.22), rgba(255,255,255,0) 70%),
        linear-gradient(165deg, #20d088 0%, #0e9a62 55%, #076a43 100%); }}
      #ec-logo {{ position: absolute; left: 124px; top: 300px; width: 656px; height: 466px; object-fit: contain;
        filter: drop-shadow(0 18px 24px rgba(0,0,0,0.30)); }}
      #ec-jom {{ position: absolute; left: 124px; right: 300px; top: 820px; text-align: center; font-family: var(--font-display); font-size: 82px; line-height: 1.02; color: #fff;
        -webkit-text-stroke: 12px #08462c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0,0,0,0.3); }}
      #ec-cta {{ position: absolute; left: 124px; right: 300px; top: 1020px; text-align: center; }}
      .ec-pill {{ display: inline-block; font-family: var(--font-ui); font-weight: 800; font-size: 33px; color: #0e1a14; background: var(--yellow); white-space: nowrap;
        padding: 14px 24px; border-radius: 999px; box-shadow: 0 8px 0 rgba(0,0,0,0.25); }}
      #ec-tag {{ position: absolute; left: 124px; right: 300px; top: 1130px; text-align: center; font-family: var(--font-ui); font-weight: 700; font-size: 28px;
        color: rgba(255,255,255,0.95); letter-spacing: 0.04em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- A-roll: cut, de-paused, cleaned (build/cut.py) -->
{chr(10).join(videos)}

      <!-- HOOK: live "I'm With You" moment in the hall -->
      <div id="hook" class="clip" data-start="0" data-duration="{BARS}" data-track-index="3">
        <div class="hk-pill" id="hk-pill">{HK_PILL}</div>
      </div>
      <div id="lyric" class="clip" data-start="0.15" data-duration="{round(LYRIC_END - 0.15, 3)}" data-track-index="6">
        <div class="lyric-in" id="lyric-in">{HK_LYRIC}</div>
      </div>
{TEPUK_HTML}
      <!-- INTRO: presenters + Pandai School Tour logo -->
      <div id="intro" class="clip" data-start="{INTRO[0]}" data-duration="{IN_D}" data-track-index="3">
        <div class="in-pill" id="in-pill">FEEDBACK GURU &amp; MURID</div>
        <img class="in-logo" id="in-logo" src="assets/img/pandai-school-tour.png" alt="Pandai School Tour" />
      </div>

      <!-- Question chips -->
{chr(10).join(chips)}

      <!-- Name round: quick self-introductions -->
{chr(10).join(name_cards)}

      <!-- Name + role lower thirds -->
{chr(10).join(lowers)}

      <!-- Captions -->
      <div id="captions">
{chr(10).join(caps)}
      </div>

      <!-- MANTAP payoff -->
      <div id="mantap" class="clip" data-start="{MANTAP_T}" data-duration="{round(T['s10_ust'][0] + T['s10_ust'][1] - MANTAP_T, 3)}" data-track-index="7">
        <div class="mt-in" id="mt-in"><span class="mt-word">MANTAP!</span><span class="mt-sub">&mdash; USTAZAH HASROHA</span></div>
      </div>

      <!-- Outro chant -->
      <div id="chant1" class="chant clip" data-start="{CHANT1[0]}" data-duration="{round(CHANT1[1] - CHANT1[0], 3)}" data-track-index="7">
        <div class="ch-in" id="ch1"><span class="ch-a">SENANGNYA</span><span class="ch-b">NAK PANDAI!</span></div>
      </div>
      <div id="chant2" class="chant clip" data-start="{CHANT2[0]}" data-duration="{round(CHANT2[1] - CHANT2[0], 3)}" data-track-index="7">
        <div class="ch-in" id="ch2"><span class="ch-a">SENANGNYA</span><span class="ch-b">NAK PANDAI!</span></div>
      </div>
      <div id="chant3" class="chant clip" data-start="{JOM[0]}" data-duration="{round(JOM[1] - JOM[0], 3)}" data-track-index="7">
        <div class="ch-in" id="ch3"><span class="ch-a">JOM LAYARI</span><span class="ch-b">PANDAI!</span></div>
      </div>

      <!-- End card -->
      <div id="endcard" class="clip" data-start="{END_START}" data-duration="{round(TOTAL - END_START, 3)}" data-track-index="8">
        <div id="ec-bg"></div>
        <img id="ec-logo" src="assets/img/pandai-school-tour.png" alt="Pandai School Tour" />
        <div id="ec-jom">Jom layari<br />Pandai!</div>
        <div id="ec-cta"><span class="ec-pill" id="ec-pill">Komen &ldquo;MANTAP&rdquo; kalau setuju!</span></div>
        <div id="ec-tag">SK Bunut Payong &times; Pandai School Tour<br />#PandaiLensaChallenge</div>
      </div>
      <div id="flash"></div>

      <!-- Music: Ivory Check-in (1 min version), enters on the intro, ducked under voices -->
      <audio id="bgm" class="clip" src="assets/audio/bgm-ivory-checkin.mp3" data-start="{bed_start}" data-duration="{bed_dur}" data-track-index="10"
        data-volume="1" data-automation="{automation}"></audio>
      <!-- SFX -->
{chr(10).join(sfx_html)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#flash", {{ opacity: 0 }}, 0);
      const T = {json.dumps({k: v[0] for k, v in T.items()})};
      const D = {json.dumps({k: v[1] for k, v in T.items()})};

      // A-roll: settle-in punch on every cut + slow push
      Object.keys(T).forEach((id, i) => {{
        const w = "#w-" + id, s = T[id], d = D[id];
        tl.fromTo(w, {{ scale: i === 0 ? 1.0 : 1.07 }}, {{ scale: 1.0, duration: 0.32, ease: "expo.out" }}, s);
        tl.to(w, {{ scale: 1.035, duration: Math.max(0.1, d - 0.34), ease: "none" }}, s + 0.32);
      }});

      // HOOK (text on frame 0 — it is the thumbnail)
      tl.fromTo("#hk-pill", {{ y: -20, opacity: 0.0 }}, {{ y: 0, opacity: 1, duration: 0.25, ease: "back.out(2)" }}, 0);
      tl.fromTo("#lyric-in", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, 0.2);
      tl.to(["#hook", "#lyric"], {{ opacity: 0, duration: 0.1 }}, {BARS} - 0.1);
{TEPUK_JS}      tl.fromTo("#flash", {{ opacity: 0.85 }}, {{ opacity: 0, duration: 0.22, ease: "power2.out" }}, {HOOK_END});

      // INTRO
      tl.fromTo("#in-pill", {{ y: -30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {INTRO[0]} + 0.05);
      tl.fromTo("#in-logo", {{ scale: 0.3, rotation: -8, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 1, duration: 0.55, ease: "back.out(1.8)" }}, {INTRO[0]} + 0.12);
      tl.to("#in-logo", {{ y: -10, duration: 0.9, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {INTRO[0]} + 0.7);
      tl.to("#intro", {{ opacity: 0, y: -40, duration: 0.2, ease: "power2.in" }}, {INTRO[0] + IN_D} - 0.2);

      // Question chips: drop in, hold, lift out
      {json.dumps(chip_times)}.forEach(([s, d], i) => {{
        const c = "#chip" + i + " .chip-in";
        tl.fromTo(c, {{ y: -60, opacity: 0, scale: 0.92 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }}, s);
        tl.to(c, {{ y: -50, opacity: 0, duration: 0.25, ease: "power2.in" }}, s + d - 0.27);
      }});
      tl.fromTo("#flash", {{ opacity: 0.35 }}, {{ opacity: 0, duration: 0.18 }}, {chip_times[1][0]});

      // Name round
      {json.dumps(name_times)}.forEach(([s, d], i) => {{
        const c = "#nc" + i + " .nc-in";
        tl.fromTo(c, {{ x: i % 2 ? -160 : 160, opacity: 0, scale: 0.9 }}, {{ x: 0, opacity: 1, scale: 1, duration: 0.32, ease: "back.out(1.8)" }}, s);
        tl.to(c, {{ opacity: 0, duration: 0.1 }}, s + d - 0.1);
      }});

      // Lower thirds: slide from left, hold, slide out
      {json.dumps(low_times)}.forEach(([s, d], i) => {{
        const c = "#lt" + i + " .lt-in";
        tl.fromTo(c, {{ x: -520, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.42, ease: "expo.out" }}, s);
        tl.to(c, {{ x: -40, opacity: 0, duration: 0.22, ease: "power2.in" }}, s + d - 0.24);
      }});

      // Captions: soft rise in, quick out, hard kill
      {json.dumps(cap_times)}.forEach(([s, e], i) => {{
        const g = "#cap" + i + " .cap-in";
        tl.fromTo(g, {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.14, ease: "power2.out" }}, s);
        tl.to(g, {{ opacity: 0, duration: 0.08, ease: "power2.in" }}, e - 0.08);
        tl.set(g, {{ opacity: 0 }}, e);
      }});

      // MANTAP: slam + shake
      tl.fromTo("#mt-in", {{ scale: 2.6, rotation: -14, opacity: 0 }}, {{ scale: 1, rotation: -5, opacity: 1, duration: 0.22, ease: "power4.in" }}, {MANTAP_T} - 0.12);
      tl.fromTo("#w-s10_ust", {{ x: -14, y: 8 }}, {{ x: 0, y: 0, duration: 0.35, ease: "elastic.out(1.2, 0.3)" }}, {MANTAP_T} + 0.1);
      tl.fromTo("#flash", {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.2 }}, {MANTAP_T} + 0.1);
      tl.to("#mt-in", {{ scale: 1.06, duration: 0.5, ease: "sine.inOut" }}, {MANTAP_T} + 0.35);

      // Chant
      ["#ch1", "#ch2", "#ch3"].forEach((c, i) => {{
        const s = [{CHANT1[0]}, {CHANT2[0]}, {JOM[0]}][i];
        tl.fromTo(c, {{ scale: 0.4, opacity: 0, rotation: i % 2 ? 4 : -4 }}, {{ scale: 1, opacity: 1, rotation: i % 2 ? 2 : -2, duration: 0.3, ease: "back.out(2.6)" }}, s);
      }});

      // End card
      tl.fromTo("#ec-bg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {END_START});
      tl.fromTo("#ec-logo", {{ scale: 0.4, opacity: 0, y: 40 }}, {{ scale: 1, opacity: 1, y: 0, duration: 0.5, ease: "back.out(1.7)" }}, {END_START} + 0.05);
      tl.fromTo("#ec-jom", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {END_START} + 0.25);
      tl.fromTo("#ec-pill", {{ scale: 0.5, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2.4)" }}, {END_START} + 0.45);
      tl.to("#ec-pill", {{ scale: 1.06, duration: 0.3, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {END_START} + 0.9);
      tl.fromTo("#ec-tag", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {END_START} + 0.4);

      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(f"{P}/{OUT}", "w").write(page)
print("written", TOTAL, "s; end card at", END_START, "; mantap", MANTAP_T)
