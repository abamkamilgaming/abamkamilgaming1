"""EN Video 1: "3 reasons why you should skip Tsaritsa and pull for Danica" (talking head, English).
Hook gaya video MLBB lama ("4 berita baik", 922.8K): muka penuh skrin, punch-in macam berjalan ke kamera,
teks 3 baris tengah skrin (putih / kuning / ungu). Badan video gaya ChawnDo: muka atas, gameplay bawah,
subtitle pendek dengan kata kunci biru, kad watak pop-in, SFX whoosh/pop.
Klip: 1 hook, 2 hold, 3 reason 1, 4 reason 2, 5 reason 3, 6 CTA."""
OFFSS = {c: c * 100.0 for c in (1, 2, 3, 4, 5, 6)}
def gs(c, t): return round(OFFSS[c] + t, 3)

FACE_TOP = -90           # facecam (portrait 1080x1920) dalam panel atas 780px


def _extra(rt, f, esc, T, HOOK, CTA, TOTAL):
    def card(img, mark="", cls=""):
        m = {"x": '<div class="vs-mk x">&#10005;</div>', "ok": '<div class="vs-mk ok">&#10003;</div>'}.get(mark, "")
        return f'<div class="vs-card {cls}"><img src="assets/img/{img}.png" alt="" />{m}</div>'
    blocks = [  # (id, t0, t1, inner)
        ("vsh", 0.0, HOOK,                         # hook: watak Genshin nampak dari frame 0 (familiarity)
         card("sk_card_tsaritsa", "x", "hl") + card("sk_card_danica", "ok", "hr")),
        ("vsa", rt(gs(2, 0.95)), rt(gs(3, 0.0)),
         card("sk_card_tsaritsa", "x", "l") + '<div class="vs-mid">VS</div>' + card("sk_card_danica", "ok", "r")
         + '<div class="vs-lab l">LATER</div><div class="vs-lab r">PULL</div>'),
        ("vsr", rt(gs(5, 6.65)), rt(gs(5, 12.95)),
         card("sk_card_tsaritsa", "", "c") + '<div class="vs-stamp">RERUN LATER</div>'),
        ("vsc", rt(gs(6, 2.4)), rt(gs(6, 4.95)),
         card("sk_card_tsaritsa", "", "l") + '<div class="vs-mid q">?</div>' + card("sk_card_danica", "", "r")),
    ]
    bg = f'      <video id="hookbg" class="clip" src="assets/s1/face.mp4" data-start="0" data-duration="{f(HOOK)}" data-track-index="19" muted playsinline></video>\n'
    h = bg + "\n".join(f'      <div id="{i}" class="clip vs" data-start="{f(a)}" data-duration="{f(b - a)}" data-track-index="18">{x}</div>'
                  for i, a, b, x in blocks)
    css = f"""
      /* facecam portrait penuh; panel atas tunjuk kepala + dada */
      #face {{ top: {FACE_TOP}px; height: 1920px; }}
      .w.p {{ color: #b06cff; }}
      #facewrap {{ transform-origin: 50% 32%; }}
      /* subtitle gaya ChawnDo: kata kunci biru */
      .w.g {{ color: #3db8ff; }}
      /* hook gaya video MLBB lama: 3 baris tengah skrin atas muka penuh */
      #hook.big {{ top: 1010px; height: 520px; left: 30px; right: 150px; }}   /* elak button kanan TikTok */
      #hookbg {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 8;
        filter: blur(34px) brightness(0.55) saturate(1.1); transform: scale(1.15); }}
      #hook.big::before {{ display: none; }}
      #hook.big #hk1 {{ font-size: 84px; color: #fff; -webkit-text-stroke: 9px #000; text-shadow: 0 8px 0 #000; }}
      #hook.big #hk2 {{ font-size: 104px; color: #ffd23f; -webkit-text-stroke: 10px #000; text-shadow: 0 9px 0 #000; }}
      #hook.big #hk3 {{ font-size: 96px; color: #b06cff; background: none; padding: 0; box-shadow: none; border-radius: 0;
        -webkit-text-stroke: 10px #000; text-shadow: 0 9px 0 #000; transform: none; }}
      /* kad watak (gaya ChawnDo) dalam panel gameplay */
      .vs {{ position: absolute; left: 0; right: 0; top: 860px; height: 760px; z-index: 70; }}
      .vs-card {{ position: absolute; top: 40px; width: 400px; height: 482px; border-radius: 28px; overflow: hidden;
        border: 8px solid #fff; box-shadow: 0 18px 40px rgba(0,0,0,0.6); background: #111; }}
      .vs-card img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
      .vs-card.l {{ left: 70px; transform: rotate(-6deg); }}
      .vs-card.r {{ left: 610px; transform: rotate(6deg); }}
      .vs-card.c {{ left: 340px; transform: rotate(-3deg); }}
      #vsh {{ top: 560px; z-index: 76; }}
      .vs-card.hl {{ left: 28px; top: 0; width: 230px; height: 278px; transform: rotate(-6deg); border-width: 6px; }}
      .vs-card.hr {{ left: 790px; top: 0; width: 230px; height: 278px; transform: rotate(6deg); border-width: 6px; }}
      #vsh .vs-mk.x {{ background: rgba(0,0,0,0.12); }} #vsh .vs-mk {{ font-size: 170px; }} #vsh .vs-mk.ok {{ font-size: 150px; }}
      .vs-mk {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font-family: var(--font-display);
        font-size: 300px; -webkit-text-stroke: 10px #000; paint-order: stroke fill; }}
      .vs-mk.x {{ color: #ff2b2b; background: rgba(0,0,0,0.35); }}
      .vs-mk.ok {{ color: #34e36b; font-size: 260px; align-items: flex-end; justify-content: flex-end; padding: 0 18px 0 0; }}
      .vs-mid {{ position: absolute; z-index: 3; left: 440px; width: 200px; top: 210px; text-align: center; font-family: var(--font-display); font-size: 110px;
        color: #ffd23f; -webkit-text-stroke: 8px #000; paint-order: stroke fill; text-shadow: 0 8px 0 #000; }}
      .vs-mid.q {{ font-size: 200px; top: 150px; color: #fff; }}
      .vs-lab {{ position: absolute; top: 560px; width: 400px; text-align: center; font-family: var(--font-display); font-size: 84px;
        -webkit-text-stroke: 8px #000; paint-order: stroke fill; text-shadow: 0 7px 0 #000; }}
      .vs-lab.l {{ left: 70px; color: #ff4d4d; }} .vs-lab.r {{ left: 610px; color: #34e36b; }}
      .vs-stamp {{ position: absolute; left: 0; right: 0; top: 560px; text-align: center; font-family: var(--font-display); font-size: 104px;
        color: #3db8ff; -webkit-text-stroke: 9px #000; paint-order: stroke fill; text-shadow: 0 8px 0 #000; }}
"""
    js = f"""
      // ---- hook muka penuh + punch-in "jalan ke kamera" (gaya video MLBB lama) ----
      tl.set("#facebox", {{ height: 1920 }}, 0);
      tl.set("#face", {{ top: 0 }}, 0);
      tl.set(["#gamebox", "#seam"], {{ opacity: 0 }}, 0);
      tl.set("#hk3", {{ opacity: 1 }}, 0);
      tl.fromTo("#facewrap", {{ scale: 0.8 }}, {{ scale: 0.88, duration: 0.7, ease: "power3.out" }}, 0.001);
      tl.to("#facewrap", {{ scale: 0.91, duration: Math.max(0.3, T.hook - 0.75), ease: "none" }}, 0.71);
      tl.set("#facebox", {{ height: 780 }}, T.hook);
      tl.set("#face", {{ top: {FACE_TOP} }}, T.hook);
      tl.set("#facewrap", {{ scale: 1.0 }}, T.hook);
      tl.set(["#gamebox", "#seam"], {{ opacity: 1 }}, T.hook);
      // ---- kad watak ----
      // kad hook: dah ada pada frame 0, cuma goyang sikit (tiada animasi masuk)
      tl.fromTo("#vsh .vs-card.hl", {{ rotation: -6 }}, {{ rotation: -9, duration: 0.5, yoyo: true, repeat: 7, ease: "sine.inOut" }}, 0);
      tl.fromTo("#vsh .vs-card.hr", {{ rotation: 6 }}, {{ rotation: 9, duration: 0.5, yoyo: true, repeat: 7, ease: "sine.inOut" }}, 0);
      tl.to("#vsh", {{ opacity: 0, duration: 0.12 }}, T.hook - 0.15);
      document.querySelectorAll(".vs:not(#vsh)").forEach((el) => {{
        const s = +el.dataset.start, d = +el.dataset.duration;
        const L = el.querySelector(".vs-card.l"), R = el.querySelector(".vs-card.r"), C = el.querySelector(".vs-card.c");
        if (L) tl.fromTo(L, {{ x: -520, rotation: -20 }}, {{ x: 0, rotation: -6, duration: 0.32, ease: "back.out(1.6)" }}, s);
        if (R) tl.fromTo(R, {{ x: 520, rotation: 20 }}, {{ x: 0, rotation: 6, duration: 0.32, ease: "back.out(1.6)" }}, s + 0.08);
        if (C) tl.fromTo(C, {{ y: 500, scale: 0.6 }}, {{ y: 0, scale: 1, duration: 0.35, ease: "back.out(1.7)" }}, s);
        el.querySelectorAll(".vs-mid").forEach((m) => tl.fromTo(m, {{ scale: 0 }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)" }}, s + 0.3));
        el.querySelectorAll(".vs-mk.x").forEach((m) => tl.fromTo(m, {{ scale: 2.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: "power3.in" }}, s + 0.6));
        el.querySelectorAll(".vs-mk.ok").forEach((m) => tl.fromTo(m, {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(3)" }}, s + 0.95));
        el.querySelectorAll(".vs-lab").forEach((m, k) => tl.fromTo(m, {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.2 }}, s + 0.6 + 0.35 * k));
        el.querySelectorAll(".vs-stamp").forEach((m) => tl.fromTo(m, {{ scale: 2.2, opacity: 0, rotation: -8 }}, {{ scale: 1, opacity: 1, rotation: -4, duration: 0.22, ease: "power3.in" }}, {rt(gs(5, 11.6))}));
        tl.to(el, {{ opacity: 0, duration: 0.15 }}, s + d - 0.15);
      }});
"""
    return h, css, js


S1 = dict(
    num=1,
    offs=OFFSS,
    speed=1.15,                                    # padat: sasaran ~54s
    smooth=0.6,
    segs=[[gs(1, 1.56), gs(1, 6.1)],                 # hook: terus "3 reasons…" (buang "Here's": tiada mukadimah)
          [gs(2, 0.95), gs(2, 5.3)],                 # hold: "But only if one of these sounds like you."
          [gs(3, 0.0), gs(3, 14.4)],                 # reason 1 (buang "And her shield is surprisingly good man…")
          [gs(4, 1.0), gs(4, 20.4)],                 # reason 2
          [gs(5, 1.6), gs(5, 19.3)],                 # reason 3
          [gs(6, 0.95), gs(6, 10.4)]],               # CTA
    drop=[[gs(5, 16.15), gs(5, 18.62)]],             # "for the next patch to pull for her": tarikh rerun belum disahkan
    fix={"Saritsa": "Tsaritsa", "Saritza": "Tsaritsa", "Syriza": "Tsaritsa", "Danika": "Danica", "Nika?": "Danica?", "Nika": "Danica",
         "eletro.": "Electro.", "eletro": "Electro", "cryo": "Cryo", "resistor": "resistance", "Archon": "Archon", "the": "the", "other": "Stellar"},   # caption: "Most Stellar teams" (user minta)
    fix_src={},
    hook=("3 REASONS TO", "SKIP TSARITSA", "& PULL DANICA"),
    hook_big=True,
    hk3_at=None,
    hook_dur=4.1,
    holds=[(gs(4, 13.55), 0.5)],                     # lepas "That's huge man": nuke slow-mo
    badge=("DANICA", "OR TSARITSA?"),
    nocap=[(gs(1, 0.0), gs(1, 6.2))],   # hook teks sahaja; "but only if…" kekal bersubtitle (user minta)
    cta_sub="<b>Next</b>: Danica build<br />follow so you don't miss it",
    tags=[],
    bubbles=[],
    statcards=[],
    stickers=[(gs(3, 0.0), 1.9, "REASON #1", "c-cyan", "NO HEALER?"),
              (gs(3, 13.6), 1.3, "SHIELD!", "c-cyan", ""),
              (gs(4, 1.0), 1.9, "REASON #2", "c-cyan", "CRYO / ELECTRO DPS"),
              (gs(4, 18.7), 1.6, "MORE ATK|FOR THE TEAM", "c-gold", ""),
              (gs(5, 1.7), 1.9, "REASON #3", "c-cyan", "SUPER EASY"),
              (gs(6, 5.0), 1.9, "COMMENT|BELOW", "c-gold", "")],
    scenes=[],
    cta_card_at=gs(6, 7.05),
    tail=1.4,
    memes=[(gs(4, 12.84), "zoom", 0.8), (gs(5, 18.7), "zoom", 0.7)],
    vfx=[],
    sfx=[(gs(2, 0.95), "whoosh", 0.4), (gs(2, 1.55), "glitch-1", 0.35), (gs(2, 1.9), "chime", 0.35),
         (gs(3, 0.0), "pop", 0.45), (gs(3, 13.6), "sparkle", 0.4),
         (gs(4, 1.0), "pop", 0.45), (gs(4, 12.84), "impact-bass-1", 0.45), (gs(4, 12.84), "vine-boom-meme", 0.5),
         (gs(4, 18.7), "pop", 0.4), (gs(5, 1.7), "pop", 0.45), (gs(5, 6.65), "whoosh", 0.4), (gs(5, 11.6), "pop", 0.5),
         (gs(5, 18.7), "ping", 0.4), (gs(6, 2.4), "whoosh", 0.4), (gs(6, 5.0), "pop", 0.4)],
    broll=[(None, 119.6),                            # (tertutup hook) / latar kad VS
           (gs(3, 0.0), 122.8),                      # "your team has no healer": team bertarung
           (gs(3, 6.4), 11.0, 0.5),                  # "Danica gives you a shield": special swap
           (gs(3, 9.0), 9.95, 0.35),                 # portrait menyala (petak)
           (gs(3, 12.2), 11.0, 0.4),                 # swap masuk: shield
           (gs(4, 0.0), 16.8),                       # "main DPS Cryo or Electro": burst Tsaritsa
           (gs(4, 6.4), 6.2),                        # tap skill sekali: anchor
           (gs(4, 8.28), 538.5),                     # teks talent: RES 30%
           (gs(4, 12.84), 24.05, 0.3),               # "That's huge": nuke 194,433
           (gs(4, 14.38), 128.0),                    # burst Danica
           (gs(4, 18.7), 122.5),                     # nombor besar: ATK naik
           (gs(5, 0.0), 124.0),                      # "super easy": smack dari luar
           (gs(5, 6.65), 17.0),                      # (latar kad Tsaritsa rerun)
           (gs(5, 13.0), 26.0),
           (gs(6, 0.0), 586.0)],                     # CTA: Danica open world
    game=[(None, "cover", 0.5), (gs(4, 8.28), "cover", 0.2), (gs(4, 12.84), "cover", 0.5)],
    hl=[(gs(3, 9.0), ("until", gs(3, 12.2)), 1690, 400, 40, "PORTRAIT LIGHTS UP", 1.8, (150, 40)),
        (gs(4, 8.28), ("until", gs(4, 12.84)), 370, 322, 45, "RES SHRED -30%", 1.05, (290, 48)),
        (gs(4, 12.84), ("until", gs(4, 14.38)), 860, 300, 0, "", 1.0)],
    g_game={"preset": "deep-contrast", "intensity": 0.22,
            "adjust": {"exposure": -0.06, "contrast": 0.06, "highlights": -0.45, "whites": -0.3, "shadows": 0.06,
                       "vibrance": -0.05, "saturation": -0.16}},
    avatar="abamkamil_v3",
    music=("danica", 0, 0.12),
    gold=["danica", "danica?", "tsaritsa", "healer", "healer.", "sustain", "sustain.", "shield", "shield.", "portrait", "cryo", "electro",
          "electro.", "30%", "30%.", "huge", "burst", "attack", "easy", "archon", "archon.", "rerun", "rerun.", "comments", "comments.", "follow", "build"],
    purple=["stellar"],
    extra=_extra,
)
