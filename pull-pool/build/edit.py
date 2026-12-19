"""Edit decisions for the Pool pulling short. All times are SOURCE seconds in the 50-min recording.
SEGS: (a, b, opts)  opts: tight=False keeps every frame (gacha animation), speed, broll=src second for the game panel.
Story: cold open (double gold reaction) -> Pool's request -> Danica early -> Tsaritsa grind & C4 prediction
       -> C3R2 status -> LAST PULL (gold meteor = Last Surprise chorus) -> double -> C5 -> wrap -> CTA.
"""
import os
DEFAULT_SPEED = 1.1
VARIANT = os.environ.get("VARIANT", "")      # "" = main cut, "b" = hook test: result hidden, opens on the scream,
                                             # "s15" = ~16s loop short (scream -> C3R2 -> gold -> double -> "skip = double")
SUFFIX = f"-{VARIANT}" if VARIANT else ""

SEGS = [
    # A. cold open: skip -> two gold cards -> "WOOOH SI LIMA LAAA"
    (2682.85 if VARIANT == "b" else 2681.0, 2686.4, dict(tight=False, speed=1.0)),
    # B. Pool's account + request
    (1387.0, 1389.25, {}),                     # ini account viewers
    (1391.45, 1395.7, {}),                     # iaitu nama dia Pool, dia minta aku pullkan account dia
    (820.2, 827.6, dict(broll=1240.0)),       # Tsaritsa C2R1 dan Danica C0R1, kalau ada lebih habiskan kat banner Tsaritsa
    # C. Danica comes early
    (1331.0, 1335.9, dict(broll=1280.6)),     # memang early, menang paling early
    # D. the Tsaritsa grind
    (1698.2, 1700.6, {}),                      # C6 Tsaritsa let's freaking go
    (2152.4, 2155.3, {}),                      # weh sumpah keras
    (2169.0, 2173.1, {}),                      # 2.18 dah eh, pagi, 2.18 pagi
    (2385.7, 2393.4, {}),                      # prediction aku: kau akan dapat sampai C4 sahaja, tak sempat C6
    (2580.4, 2588.2, {}),                      # so total dia dapat C3R2
    # F. LAST PULL
    (2643.4, 2650.7, dict(tight=False, speed=1.0)),   # wish -> gold meteor (2647.7) -> silhouette -> splash
    (2669.4, 2675.0, dict(tight=False, speed=1.0)),   # "Look what we have here"
    (2679.6, 2691.2, dict(tight=False, speed=1.0)),   # skip terus eh -> DOUBLE -> WOOOH SI LIMA -> astaghfirullah
    (2719.4, 2721.7, {}),                      # memang kena skip lah double
    # G. aftermath
    (2837.3, 2841.15, {}),                     # aku target C4, Allah bagi C5
    (2854.7, 2856.65, {}),                     # last pull memang indah
    (2863.0, 2868.45, {}),                     # kalau korang nak double, aku recommend tekan skip
    # H. thanks Pool
    (2998.4, 3005.6, {}),                      # terima kasih Pool bagi peluang ... Tsaritsa C5R2, Danica C0R1
]

if VARIANT == "s15":
    SEGS = [
        (2682.0, 2684.02, dict(tight=False, speed=1.0)),   # censored result + WOOOH (cut before "si lima")
        (2582.2, 2587.3, {}),                               # total dia dapat C3 R2
        (2647.2, 2650.4, dict(tight=False, speed=1.0)),     # meteor turns gold -> Tsaritsa splash
        (2679.7, 2682.0, dict(tight=False, speed=1.0)),     # skip terus eh -> double gold
        (2682.9, 2686.35, dict(tight=False, speed=1.0)),    # WOOOH SI LIMA LAAA
        (2719.45, 2721.6, {}),                              # memang kena skip lah double -> loops to the scream
    ]

if VARIANT == "s15p":   # ~15s loop, hook = my "C4 sahaja" prediction -> proven wrong -> C5 R2
    SEGS = [
        (2387.2, 2391.4, dict(tight=False, speed=1.15)),    # prediction aku, kau akan dapat sampai C4 sahaja
        (2647.2, 2650.4, dict(tight=False, speed=1.0)),     # meteor turns gold -> Tsaritsa splash (C4)
        (2681.1, 2682.0, dict(tight=False, speed=1.0)),     # double gold cards
        (2683.0, 2686.3, dict(tight=False, speed=1.0)),     # WOOOH SI LIMA LAAA
        (2837.44, 2841.15, {}),                             # aku target C4, Allah bagi C5
        (3003.3, 3004.0, {}),                               # C5R2 -> loops back to the prediction
    ]

if VARIANT == "raw":    # Tuonto-style: raw 7s clip, one plain caption, no FX/music
    SEGS = [(2679.6, 2686.4, dict(tight=False, speed=1.0))]
