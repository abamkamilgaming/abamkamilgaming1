"""Edit decision list for Lambaian Kasih (song-timed, 1080x1920).
Times are song seconds. Beat grid from librosa (build/beats.json)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BEATS = json.load(open(os.path.join(ROOT, "build", "beats.json")))
SONG_DUR = 87.0          # full "Teman Sejati - Nidji" recording, aligned (+0.583 s) to the old start; ends after "memori indah"

def b(i):  # beat time
    return BEATS[i]

# (id, source file relative to Footage/, in-point s, note)
STORY = [
    ("s01", "Intro/20261201_131643.mp4", 0.3, "dewan wide"),
    ("s02", "Intro/20261201_130710.mp4", 4.0, "juadah"),
    ("s03", "Intro/20261201_130829.mp4", 5.0, "budak lambai"),
    ("s04", "Intro/20261201_131323.mp4", 6.8, "budak perempuan senyum"),
    ("s05", "Intro/20261201_130915.mp4", 2.5, "aktiviti meja"),
    ("s06", "Intro/20261201_132126.mp4", 4.5, "tetamu lambai"),
    ("s07", "Intro/20261201_133631.mp4", 0.5, "makan bersama dekat"),
    ("s08", "Intro/20261201_133631.mp4", 31.0, "kawan makan"),
    ("s09", "Intro/20261201_130829.mp4", 12.0, "meja budak lelaki"),
    ("s10", "Intro/20261201_132502.mp4", 6.0, "cikgu + murid di mic"),
    ("s11", "Intro/20261201_133752.mp4", 4.5, "cikgu hidang makanan"),
    ("s12", "Intro/20261201_133752.mp4", 13.5, "hidang"),
    ("s13", "Intro/20261201_133835.mp4", 4.5, "cikgu makan"),
    ("s14", "Intro/20261201_135231.mp4", 30.0, "kek"),
    ("s15", "Content/20261201_141220.mp4", 8.5, "bingkai gambar"),
    ("s16", "Content/20261201_141220.mp4", 17.8, "serah beg hadiah"),
]
HOOK = ("hook", "Intro/20261201_131323.mp4", 12.6, "meja panjang penuh murid (neutral, bukan murid tertentu)")
LEAVE = ("leave", "Outro _ End scene/20261201_143615.mp4", 22.4, "murid tunjuk bingkai hadiah")
# after the chant: everyone leaving with their gifts, the hall empties
AFTER = [
    ("a1", "Outro _ End scene/20261201_143615.mp4", 0.0, "keluar bawa hadiah"),
    ("a2", "Outro _ End scene/20261201_143615.mp4", 5.0, "murid berjalan keluar"),
    ("a3", "Outro _ End scene/20261201_143615.mp4", 9.3, "senyum"),
    ("a4", "Outro _ End scene/20261201_143615.mp4", 16.0, "dewan bersurai"),
    ("a5", "Outro _ End scene/20261201_143615.mp4", 36.6, "murid berjalan"),
    ("a6", "Outro _ End scene/20261201_143615.mp4", 39.4, "murid berjalan"),
    ("a7", "Outro _ End scene/20261201_143615.mp4", 43.2, "cikgu berjalan"),
    ("a8", "Outro _ End scene/20261201_143615.mp4", 30.0, "dewan kosong"),
]
# group photo (everyone in one frame): pauses between the three shouts trimmed
GROUP_SRC = "Outro _ End scene/20261201_143516.mp4"
GROUP_SEGS = [(0.0, 1.25, "“Ok, siap?”"), (2.65, 5.55, "“Selamat tinggal SKBP!”"), (6.25, 10.0, "“Terima kasih, cikgu!”")]

# timeline
def nb(t):
    return min(BEATS, key=lambda x: abs(x - t))
_s0 = BEATS.index(nb(2.39))
T_STORY0 = BEATS[_s0]                # 2.39
story_cuts = [BEATS[_s0 + 4 * k] for k in range(len(STORY) + 1)]   # every 4 beats

T_EV0 = story_cuts[-1]              # ~28.31
T_EV1 = nb(55.2)
T_SIAP = nb(57.0)
GROUP_LEN = round(sum(b - a for a, b, _ in GROUP_SEGS), 3)
T_GRP_END = round(T_SIAP + GROUP_LEN, 3)   # ~64.97
_i0 = BEATS.index(nb(T_GRP_END))
after_cuts = [T_GRP_END] + [BEATS[_i0 + 4 * (k + 1)] for k in range(len(AFTER))]
T_END = round(after_cuts[-1], 3)          # end card (~78.5)

def timeline():
    shots = [dict(id=HOOK[0], src=HOOK[1], inp=HOOK[2], start=0.0, dur=T_STORY0)]
    for k, (sid, src, inp, _) in enumerate(STORY):
        shots.append(dict(id=sid, src=src, inp=inp, start=story_cuts[k], dur=story_cuts[k + 1] - story_cuts[k]))
    shots.append(dict(id="everyone", src=None, inp=0, start=T_EV0, dur=T_EV1 - T_EV0))
    shots.append(dict(id=LEAVE[0], src=LEAVE[1], inp=LEAVE[2], start=T_EV1, dur=T_SIAP - T_EV1))
    shots.append(dict(id="group", src=None, inp=0, start=T_SIAP, dur=GROUP_LEN))
    for k, (sid, src, inp, _) in enumerate(AFTER):
        shots.append(dict(id=sid, src=src, inp=inp, start=after_cuts[k], dur=after_cuts[k + 1] - after_cuts[k]))
    for s in shots:
        s["start"] = round(s["start"], 3); s["dur"] = round(s["dur"], 3)
    return shots

def everyone_cuts(peaks):
    """beat-locked cuts between T_EV0 and T_EV1; split some beats in half so every student fits"""
    i0 = min(range(len(BEATS)), key=lambda i: abs(BEATS[i] - T_EV0))
    i1 = min(range(len(BEATS)), key=lambda i: abs(BEATS[i] - T_EV1))
    beats = BEATS[i0:i1 + 1]
    nbt = len(beats) - 1
    n = len(peaks)
    slots = []
    if n <= nbt:   # give some students two beats, spread evenly
        bounds = [round(k * nbt / n) for k in range(n + 1)]
        slots = [(beats[bounds[k]], beats[bounds[k + 1]]) for k in range(n)]
    else:
        extra = n - nbt
        split = set(round(4 + j * (nbt - 8) / max(1, extra)) for j in range(extra))
        for j in range(nbt):
            a_, c_ = beats[j], beats[j + 1]
            if j in split:
                m = (a_ + c_) / 2; slots += [(a_, m), (m, c_)]
            else:
                slots.append((a_, c_))
    return slots[:len(peaks)], beats[0], beats[-1]

if __name__ == "__main__":
    for s in timeline(): print(s)
