"""Cut 9:16 clips and build the audio mix for the 7.3 anime trailer.

usage: python3 build/cut.py <src_dir> [--only id,id] [--audio-only] [--video-only]
  <src_dir> holds: trailer73.mp4, cutscenes.mkv, and the demucs stems
                   htdemucs/trailer_hq/{vocals,no_vocals}.wav
Outputs: assets/clips/<id>.mp4 (1080x1920, 60 fps, silent), assets/audio/mix.wav
"""
import os, subprocess, sys, json
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from edl import SHOTS, VO, BED, GAP, TOTAL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.abspath(sys.argv[1])
ARGS = sys.argv[2:]
ONLY = ARGS[ARGS.index("--only") + 1].split(",") if "--only" in ARGS else None
FILES = {"T": os.path.join(SRC, "trailer73.mp4"), "C": os.path.join(SRC, "cutscenes.mkv")}
DIMS = {"T": (1920, 1080), "C": (2560, 1440)}
TAIL = 0.30  # extra frames past the cut so the runtime never runs out of video
OUT = os.path.join(ROOT, "assets", "clips")
AUD = os.path.join(ROOT, "assets", "audio")
WORK = os.path.join(SRC, "work"); os.makedirs(WORK, exist_ok=True)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(" ".join(cmd) + "\n" + r.stderr[-800:])


def shot(s):
    sid, src, ss, t0, t1, cx, full = s
    W, H = DIMS[src]
    ch = H if full else int(H * 0.92) // 2 * 2          # drop burned subtitles on cutscenes
    cw = int(ch * 9 / 16) // 2 * 2
    x = int(max(0, min(W - cw, cx * W - cw / 2)))
    dur = t1 - t0 + TAIL
    vf = (f"crop={cw}:{ch}:{x}:0,scale=1080:1920:flags=lanczos,fps=60,"
          # base lighting: lift the crushed shadows a touch, keep highlights from clipping
          f"curves=all='0/0.02 0.25/0.24 0.75/0.77 1/0.97',format=yuv420p")
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", FILES[src],
         "-vf", vf, "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-g", "30",
         "-movflags", "+faststart", os.path.join(OUT, f"{sid}.mp4")])
    return sid


def cutscene_vocals():
    """Separate the voice from the cutscene score for the C lines (hook keeps the raw mix)."""
    need = [v for v in VO if v[1] == "C"]
    todo = []
    for v in need:
        a, b = v[2][0][0] - 0.5, v[2][-1][1] + 0.5
        wav = os.path.join(WORK, f"{v[0]}.wav")
        stem = os.path.join(WORK, "htdemucs", v[0], "vocals.wav")
        if not os.path.exists(stem):
            run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", FILES["C"],
                 "-vn", "-ac", "2", "-ar", "44100", wav])
            todo.append(wav)
    if todo:
        run([sys.executable, "-m", "demucs", "-n", "htdemucs", "--two-stems=vocals", "-d", "cpu", "-o", WORK] + todo)
    return {v[0]: (os.path.join(WORK, "htdemucs", v[0], "vocals.wav"), v[2][0][0] - 0.5) for v in need}


def audio():
    cv = cutscene_vocals()
    stems = os.path.join(SRC, "htdemucs", "trailer_hq")
    inputs, filters, labels, timeline = [], [], [], []
    for vid, src, ranges, start, who, en, bm in VO:
        t = start
        for j, (a, b) in enumerate(ranges):
            if src == "T":
                f, off = os.path.join(stems, "vocals.wav"), 0.0
            elif src == "C":
                f, off = cv[vid]
            else:  # Craw: raw cutscene mix (score + voice) for the hook
                f, off = os.path.join(WORK, f"{vid}_raw.wav"), a - 0.5
                run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{off:.3f}", "-t", f"{b - a + 1:.3f}", "-i", FILES["C"],
                     "-vn", "-ac", "2", "-ar", "48000", f])
            i = len(inputs) // 2; inputs += ["-i", f]
            d = b - a
            lab = f"v{i}"
            filters.append(f"[{i}:a]atrim={a - off:.3f}:{b - off:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                           f"afade=t=in:d=0.03,afade=t=out:st={d - 0.06:.3f}:d=0.06,adelay={int(t * 1000)}|{int(t * 1000)}[{lab}]")
            labels.append(f"[{lab}]"); timeline.append((vid, round(t, 3), round(t + d, 3)))
            t += d + GAP
    filters.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0,apad=whole_dur={TOTAL}[vo]")
    # music bed: crossfaded chunks of the instrumental stem
    blabs = []
    for k, (a, t0, t1) in enumerate(BED):
        i = len(inputs) // 2; inputs += ["-i", os.path.join(stems, "no_vocals.wav")]
        x = 0.12 if k else 0.0
        d = t1 - t0 + x
        fo = 1.2 if k == len(BED) - 1 else 0.12
        filters.append(f"[{i}:a]atrim={a - x:.3f}:{a - x + d:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                       f"afade=t=in:d={max(x, 0.25 if k == 0 else 0.02):.3f},afade=t=out:st={d - fo:.3f}:d={fo},"
                       f"adelay={int((t0 - x) * 1000)}|{int((t0 - x) * 1000)}[b{k}]")
        blabs.append(f"[b{k}]")
    filters.append(f"{''.join(blabs)}amix=inputs={len(blabs)}:normalize=0,apad=whole_dur={TOTAL},volume=0.85[bed]")
    filters.append("[vo]asplit[vo1][vo2]")
    filters.append("[bed][vo1]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=350:makeup=1[duck]")
    filters.append(f"[duck][vo2]amix=inputs=2:normalize=0,atrim=0:{TOTAL},loudnorm=I=-14:TP=-1.5:LRA=11[out]")
    run(["ffmpeg", "-nostdin", "-v", "error", "-y"] + inputs +
        ["-filter_complex", ";".join(filters), "-map", "[out]", "-ar", "48000", "-ac", "2", os.path.join(AUD, "mix.wav")])
    json.dump(timeline, open(os.path.join(AUD, "vo_timeline.json"), "w"), indent=1)
    print("audio ok", len(timeline), "phrases")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); os.makedirs(AUD, exist_ok=True)
    if "--audio-only" not in ARGS:
        with ThreadPoolExecutor(4) as ex:
            for sid in ex.map(shot, [s for s in SHOTS if not ONLY or s[0] in ONLY]):
                print("clip", sid)
    if "--video-only" not in ARGS:
        audio()
