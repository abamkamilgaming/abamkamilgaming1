"""Generate index.html + compositions/*.html for the SK Bunut Payong 6 trailer.
Film time = reference-trailer time + HOOK. Re-run after editing shots.py."""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from shots import HOOK, HOOK_SHOTS, SHOTS, DIALOGUE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1080, 1920
TRAILER_END = 90.08
DUR = round(HOOK + TRAILER_END, 2)
F = lambda t: round(t + HOOK, 3)          # trailer time -> film time

def r(x): return f"{x:.3f}".rstrip('0').rstrip('.')

# ---------------------------------------------------------------- shots
clips, tweens = [], []
z = 1
all_shots = [(sid, a, b, note, True) for sid, a, b, *_r, note in HOOK_SHOTS] + \
            [(sid, F(a), F(b), note, False) for sid, a, b, *_r, note in SHOTS]
for i, (sid, a, b, note, is_hook) in enumerate(all_shots):
    d = b - a
    clips.append(f'''      <!-- {sid}: {note} -->
      <div class="kb" id="kb-{sid}" style="z-index:{z}">
        <video id="v-{sid}" class="clip shot" src="assets/clips/{sid}.mp4" data-start="{r(a)}" data-duration="{r(d)}" data-track-index="1" muted playsinline></video>
      </div>''')
    z += 1
    # slow camera drift on every shot (alternating push-in / pull-out), like the trailer's moving camera
    s0, s1 = (1.0, 1.07) if i % 2 == 0 else (1.08, 1.01)
    y0, y1 = (0, -14) if i % 3 else (-10, 8)
    tweens.append(f'tl.fromTo("#kb-{sid}", {{scale:{s0}, y:{y0}}}, {{scale:{s1}, y:{y1}, duration:{r(d)}, ease:"none"}}, {r(a)});')

# PS5 intro (trailer 0-2.03) and the PLAY end card (trailer 88.03-90.08)
extra_media = f'''      <video id="v-ps-logo" class="clip full" src="assets/clips/ps_logo.mp4" data-start="{r(F(0))}" data-duration="{r(0.53)}" data-track-index="2" muted playsinline style="z-index:{z}"></video>
      <img id="img-ps5-card" class="clip full" src="assets/img/ps5_card.jpg" data-start="{r(F(0.53))}" data-duration="{r(2.03-0.53)}" data-track-index="2" style="z-index:{z+1}" alt="SK Bunut Payong VI - plays best on PS5.5 (own icon)" />
      <video id="v-play-end" class="clip full" src="assets/clips/play_end.mp4" data-start="{r(F(88.03))}" data-duration="{r(TRAILER_END-88.03)}" data-track-index="2" muted playsinline style="z-index:{z+2}"></video>'''
z += 3

# ---------------------------------------------------------------- scene hosts
def host(cid, start, dur, zz, track=3, kind='graphics'):
    return (f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" '
            f'data-start="{r(start)}" data-duration="{r(dur)}" data-track-index="{track}" data-track-kind="{kind}" '
            f'data-width="{W}" data-height="{H}" style="z-index:{zz}"></div>')
hosts = [
    host('hook-text', 0, HOOK, 200),
    host('presents', F(14.53), 20.53 - 14.53, 200),
    host('title-intro', F(22.0), 25.73 - 22.0, 200),
    host('title-end', F(76.03), 86.0 - 76.03, 200),
    host('badge', F(86.0), 88.03 - 86.0, 200),
    host('kelantan', F(88.03), 0.8, 200),
    host('pelik', F(88.03) + 1.5, DUR - (F(88.03) + 1.5), 200),
    host('flashes', 0, DUR, 300, track=4),
    host('subs', 0, DUR, 400, track=5, kind='captions'),
]

# ---------------------------------------------------------------- audio
audio = [
    f'      <audio id="a-hook" class="clip" src="assets/audio/hook.wav" data-start="0" data-duration="{r(HOOK)}" data-track-index="10" data-volume="1"></audio>',
    f'      <audio id="a-bed" class="clip" src="assets/audio/bed.wav" data-start="{r(HOOK)}" data-duration="{r(TRAILER_END)}" data-track-index="11" data-volume="1"></audio>',
]
for did, key, segs, start, text in DIALOGUE:
    dlen = sum(b - a for a, b in segs) - 0.008 * (len(segs) - 1)
    audio.append(f'      <audio id="a-{did}" class="clip" src="assets/audio/{did}.wav" data-start="{r(F(start))}" data-duration="{r(dlen)}" data-track-index="12" data-volume="1.15"></audio>')
VO_START = F(78.4)
audio.append(f'      <audio id="a-vo" class="clip" src="assets/audio/vo.wav" data-start="{r(VO_START)}" data-duration="7.6" data-track-index="12" data-volume="1"></audio>')

index = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>SK Bunut Payong 6 - Trailer</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #000; }}
      .kb {{ position: absolute; inset: 0; transform-origin: 50% 45%; }}
      .shot, .full {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{r(DUR)}" data-width="{W}" data-height="{H}">
{chr(10).join(clips)}
{extra_media}
{chr(10).join(hosts)}
{chr(10).join(audio)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {(chr(10) + '      ').join(tweens)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(os.path.join(ROOT, 'index.html'), 'w').write(index)

# ================================================================ scenes
os.makedirs(os.path.join(ROOT, 'compositions'), exist_ok=True)
def scene(cid, css, body, js, dur):
    return f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-start="0" data-duration="{r(dur)}">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
'''
def write(cid, html): open(os.path.join(ROOT, 'compositions', cid + '.html'), 'w').write(html)

# ---- hook text (0-3 s): the scroll-stopper
write('hook-text', scene('hook-text', '''
    .hk-wrap { position: absolute; left: 90px; right: 90px; top: 330px; text-align: center; }
    .hk-q { font-family: "Archivo Black", sans-serif; font-size: 104px; line-height: 0.98; color: #fff;
            text-transform: uppercase; letter-spacing: -0.01em;
            text-shadow: 0 6px 0 #000, 0 0 40px rgba(0,0,0,.65); }
    .hk-no { font-family: "Archivo Black", sans-serif; font-size: 70px; color: #fff; letter-spacing: .04em;
             text-shadow: 0 5px 0 #000, 0 0 30px rgba(0,0,0,.7); }
    .hk-big { font-family: "Archivo Black", sans-serif; font-size: 132px; line-height: .92; margin-top: 14px;
              background: linear-gradient(180deg, #ffd27a 0%, #ff8a5c 38%, #ff4fa3 70%, #8b5cff 100%);
              -webkit-background-clip: text; background-clip: text; color: transparent;
              filter: drop-shadow(0 6px 0 #1a0b2e) drop-shadow(0 0 26px rgba(255,80,160,.55)); }
''', '''
    <div id="hk-a" class="clip hk-wrap" data-start="0.08" data-duration="1.37">
      <div id="hk-a-in" class="hk-q">GTA 6<br>DAH KELUAR?</div>
    </div>
    <div id="hk-b" class="clip hk-wrap" data-start="1.45" data-duration="1.55">
      <div id="hk-b-no" class="hk-no">BUKAN. INI</div>
      <div id="hk-b-big" class="hk-big">SK BUNUT<br>PAYONG 6</div>
    </div>
''', '''
    tl.fromTo("#hk-a-in", {scale: 1.35, opacity: 0}, {scale: 1, opacity: 1, duration: 0.22, ease: "power4.out"}, 0.08);
    tl.fromTo("#hk-a-in", {y: 0}, {y: -10, duration: 1.1, ease: "none"}, 0.3);
    tl.fromTo("#hk-b-no", {y: 30, opacity: 0}, {y: 0, opacity: 1, duration: 0.18, ease: "power3.out"}, 1.45);
    tl.fromTo("#hk-b-big", {scale: 1.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.26, ease: "expo.out"}, 1.62);
    tl.fromTo("#hk-b-big", {rotation: 0}, {rotation: -2, duration: 1.2, ease: "none"}, 1.9);
''', HOOK))

# ---- "SKBPGAMES PRESENTS" (trailer 14.53-20.53): charcoal card, city fades in under it from 18.33
P0 = 14.53
write('presents', scene('presents', '''
    .pr-bg { position: absolute; inset: 0; background: #26252e; }
    .pr-txt { position: absolute; left: 0; right: 0; top: 860px; text-align: center; color: #f3f1f6;
              font-family: "Montserrat", sans-serif; }
    .pr-1 { font-size: 60px; font-weight: 600; letter-spacing: .42em; padding-left: .42em; }
    .pr-2 { font-size: 30px; font-weight: 600; letter-spacing: .38em; padding-left: .38em; margin-top: 16px; }
''', f'''
    <div id="pr-bg" class="pr-bg"></div>
    <div id="pr-txt" class="pr-txt">
      <div class="pr-1">SKBPGAMES</div>
      <div class="pr-2">PRESENTS</div>
    </div>
''', f'''
    tl.fromTo("#pr-txt", {{opacity: 0}}, {{opacity: 1, duration: 0.5, ease: "power1.out"}}, 0.15);
    tl.fromTo("#pr-bg", {{opacity: 1}}, {{opacity: 0.25, duration: 1.6, ease: "power1.inOut"}}, {r(18.33 - P0)});
    tl.to("#pr-txt", {{opacity: 0, duration: 0.6, ease: "power1.in"}}, {r(19.75 - P0)});
''', 20.53 - P0))

# ---- title at 0:22 (trailer 22.0-25.73): the person's animated title over the school building
write('title-intro', scene('title-intro', '''
    .ti-dim { position: absolute; inset: 0; background: #14131a; }
    .ti-anim { position: absolute; left: 0; top: -150px; width: 1080px; height: 1920px; object-fit: cover; }
''', '''
    <div id="ti-dim" class="ti-dim"></div>
    <video id="ti-anim" class="clip ti-anim" src="assets/anim/title_intro.webm" data-start="0" data-duration="3.73" data-media-start="0.3" muted playsinline></video>
''', f'''
    tl.fromTo("#ti-dim", {{opacity: 0.86}}, {{opacity: 0.0, duration: 0.9, ease: "power2.inOut"}}, {r(24.35 - 22.0)});
''', 3.73))

# ---- end title (trailer 76.03-86.0): animated logo + date over the SKBP neighbourhood, "rated K" badge
E0 = 76.03
k_at = VO_START + 5.42 - F(E0)
write('title-end', scene('title-end', '''
    .te-dim { position: absolute; inset: 0; background: #0f0e14; }
    .te-anim { position: absolute; left: 75px; top: -72px; width: 930px; height: 1653px; object-fit: cover; }
    .te-k { position: absolute; left: 481px; top: 1262px; width: 118px; background: #fff; border: 5px solid #000;
            font-family: "Archivo Black", sans-serif; color: #000; text-align: center; }
    .te-k-top { font-size: 15px; letter-spacing: .06em; border-bottom: 4px solid #000; padding: 3px 0; }
    .te-k-big { font-size: 88px; line-height: 96px; }
    .te-k-bot { font-size: 14px; letter-spacing: .04em; border-top: 4px solid #000; padding: 3px 0; }
''', f'''
    <div id="te-dim" class="te-dim"></div>
    <video id="te-anim" class="clip te-anim" src="assets/anim/title_end.webm" data-start="0" data-duration="9.97" data-media-start="0" muted playsinline></video>
    <div id="te-k" class="clip te-k" data-layout-ignore data-start="{r(k_at)}" data-duration="{r(9.97 - k_at)}">
      <div class="te-k-top" data-layout-ignore>RATED</div>
      <div id="te-k-big" class="te-k-big">K</div>
      <div class="te-k-bot" data-layout-ignore>KELANTAN</div>
    </div>
''', f'''
    tl.fromTo("#te-dim", {{opacity: 1}}, {{opacity: 0.45, duration: 1.8, ease: "power1.inOut"}}, {r(78.0 - E0)});
    tl.fromTo("#te-k-big", {{scale: 1.5, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.22, ease: "power3.out"}}, {r(k_at)});
    tl.to("#te-dim", {{opacity: 1, duration: 0.5, ease: "power1.in"}}, {r(85.5 - E0)});
''', 86.0 - E0))

# ---- studio badge (trailer 86.0-88.03), in place of the publisher mark
write('badge', scene('badge', '''
    .bd-bg { position: absolute; inset: 0; background: #26252e; }
    .bd { position: absolute; left: 430px; top: 850px; width: 220px; height: 220px; border-radius: 40px;
          background: linear-gradient(145deg, #ffb36b, #ff4fa3 55%, #7a4dff); padding: 9px; }
    .bd-in { width: 100%; height: 100%; border-radius: 32px; background: #1b1a22; display: flex;
             align-items: center; justify-content: center; flex-direction: column; color: #fff;
             font-family: "Archivo Black", sans-serif; }
    .bd-1 { font-size: 74px; line-height: 70px; font-style: italic; letter-spacing: -.02em; }
    .bd-2 { font-size: 28px; letter-spacing: .32em; padding-left: .32em; color: #ffd2e6; }
    .bd-glow { position: absolute; left: 380px; top: 800px; width: 320px; height: 320px; border-radius: 80px;
               background: radial-gradient(circle, rgba(255,90,170,.75), rgba(255,90,170,0) 68%); }
''', '''
    <div class="bd-bg"></div>
    <div id="bd-glow" class="bd-glow"></div>
    <div id="bd" class="bd"><div class="bd-in"><div class="bd-1">SKBP</div><div class="bd-2">GAMES</div></div></div>
''', '''
    tl.fromTo("#bd", {opacity: 0, scale: 0.94}, {opacity: 1, scale: 1, duration: 0.35, ease: "power2.out"}, 0.05);
    tl.fromTo("#bd-glow", {opacity: 0}, {opacity: 1, duration: 0.3, ease: "power2.out"}, 0.05);
    tl.to("#bd-glow", {opacity: 0, duration: 0.7, ease: "power1.inOut"}, 0.9);
''', 88.03 - 86.0))

# ---- end card (trailer 88.03): our line replaces "PLAY HAS NO LIMITS" over the clean gradient
write('kelantan', scene('kelantan', '''
    .kl { position: absolute; left: 0; right: 0; top: 838px; text-align: center; color: #fff;
          font-family: "Montserrat", sans-serif; text-shadow: 0 0 24px rgba(120,40,90,.25); }
    .kl-1 { font-size: 132px; font-weight: 700; line-height: 1; letter-spacing: .01em; }
    .kl-2 { font-size: 46px; font-weight: 700; letter-spacing: .03em; margin-top: 10px; }
''', '''
    <div id="kl" class="kl"><div class="kl-1">KELANTAN</div><div class="kl-2">HAS NO LIMITS.</div></div>
''', '''
    tl.fromTo("#kl", {opacity: 0}, {opacity: 1, duration: 0.2, ease: "power1.out"}, 0.0);
    tl.to("#kl", {opacity: 0, duration: 0.22, ease: "power1.in"}, 0.5);
''', 0.8))

# ---- end logo: "PelikStation" replaces the wordmark (erased by build/clean_end.py), wipes in like the original
write('pelik', scene('pelik', '''
    .pk { position: absolute; left: 376px; top: 900px; color: #fff; white-space: nowrap;
          font-family: "Inter", sans-serif; font-weight: 600; font-size: 104px; line-height: 1;
          letter-spacing: -0.035em; text-shadow: 0 0 22px rgba(120,190,255,.55); }
    .pk-ic { position: absolute; left: 150px; top: 874px; height: 160px; width: auto;
             filter: drop-shadow(0 0 18px rgba(120,190,255,.6)); }
''', '''
    <img id="pk-ic" class="pk-ic" src="assets/img/pk_icon.png" alt="" />
    <div id="pk" class="pk">PelikStation</div>
''', '''
    tl.fromTo("#pk-ic", {opacity: 0}, {opacity: 1, duration: 0.1, ease: "power1.out"}, 0.0);
    tl.fromTo("#pk", {clipPath: "inset(0% 100% 0% 0%)"}, {clipPath: "inset(0% 0% 0% 0%)", duration: 0.14, ease: "power1.out"}, 0.03);
''', DUR - (F(88.03) + 1.5)))

# ---- flashes: hook -> PS chime, and the white pop into the end title (trailer 75.7)
flashes = [(HOOK - 0.06, 0.16, 0.9), (F(75.70), 0.33, 1.0), (F(22.0) - 0.04, 0.14, 0.55), (F(48.27) - 0.03, 0.1, 0.45), (F(52.33) - 0.03, 0.12, 0.5)]
fb, fj = [], []
for i, (t, d, op) in enumerate(flashes):
    fb.append(f'    <div id="fl-{i}" class="clip fl" data-start="{r(t)}" data-duration="{r(d)}"></div>')
    fj.append(f'    tl.fromTo("#fl-{i}", {{opacity: {op}}}, {{opacity: 0, duration: {r(d)}, ease: "power2.in"}}, {r(t)});')
write('flashes', scene('flashes', '''
    .fl { position: absolute; inset: 0; background: #fff6fb; }
''', '\n'.join(fb), '\n'.join(fj), DUR))

# ---- subtitles for the footage dialogue + the outro voice
subs_lines = []
cue = {
 'd1': [(0.0, 0.7, 'Guys...'), (0.7, 4.44, 'Kami berada di SK Bunut Payong!')],
 'd2': [(0.0, 2.95, 'Well, well, well.'), (2.95, 5.65, 'Look what we have here.')],
 'd3': [(0.0, 2.46, "Mate, just stop. You're embarrassing yourself."), (2.46, 4.55, 'Do you even hear yourself?')],
}
for did, key, segs, start, text in DIALOGUE:
    for a, b, t in cue[did]:
        subs_lines.append((F(start) + a, b - a, t))
sb, sj = [], []
for i, (t, d, txt) in enumerate(subs_lines):
    sb.append(f'    <div id="sub-{i}" class="clip sub" data-start="{r(t)}" data-duration="{r(d)}"><span>{txt}</span></div>')
    sj.append(f'    tl.fromTo("#sub-{i} span", {{opacity: 0, y: 8}}, {{opacity: 1, y: 0, duration: 0.12, ease: "power2.out"}}, {r(t)});')
write('subs', scene('subs', '''
    .sub { position: absolute; left: 150px; width: 730px; top: 1120px; text-align: center; }
    .sub span { display: inline-block; font-family: "Inter", sans-serif; font-weight: 700; font-size: 42px;
                line-height: 1.2; color: #fff; text-shadow: 0 3px 0 #000, 0 0 18px rgba(0,0,0,.85); }
''', '\n'.join(sb), '\n'.join(sj), DUR))
print('film', DUR, 's,', len(all_shots), 'shots')
