#!/usr/bin/env python3
"""SKBP VI vs GTA VI — trailer comparison, 1080x1920 (9:16) for TikTok.

  python3 build/build.py preview            # PNG frames only (preview-frames/), no video
  python3 build/build.py preview-video     # low-res 540x960 preview MP4 (watermarked)
  python3 build/build.py render [out.mp4]   # full render (only after approval)

Sources (from the Google Drive folder) go in source/skbp.mp4 and source/gta.mp4.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKBP = ROOT / "source" / "skbp.mp4"
GTA = ROOT / "source" / "gta.mp4"

W, H, FPS = 1080, 1920, 60

# --- Sync -------------------------------------------------------------------
# The PS5 logo cuts to the packshot at 3.533 s in SKBP and 0.533 s in GTA,
# so GTA starts 3.000 s into SKBP. Both then end together at 93.08 s.
GTA_START = 3.0
DURATION = 93.083

# --- Layout -----------------------------------------------------------------
SKBP_Y, SKBP_H, SKBP_CROP_Y = 0, 1100, 250      # SKBP is already 1080x1920: keep y 250..1350 (titles sit at 15-50%)
BAR_Y, BAR_H = SKBP_H, 70                       # label bar between the two panels
GTA_Y, GTA_H = BAR_Y + BAR_H, 608               # GTA 16:9 at full width
BG = "0x0b0b10"
SKBP_COL = "0xff5fa2"
GTA_COL = "0xffb347"

FONT_BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FONT_SYM = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# --- Censorship (GTA source time, seconds) ---------------------------------
# Whole shot is blurred, from its first frame to its last.
CENSOR = [
    (35.80, 37.40, "pasangan tak berbaju, adegan intim"),
    (42.77, 46.36, "cium dalam bilik mandi + penari kelab"),
    (50.70, 52.35, "bilik mandi (kaki dalam shower)"),
    (62.50, 63.43, "perempuan pakai bra / crop top"),
    (66.40, 67.93, "pasangan berpeluk, nak bercium"),
    (73.15, 74.10, "close-up perempuan dress pendek"),
]

PREVIEW_TIMES = [0.5, 1.5, 3.2, 29.5, 39.0, 46.5, 66.0, 85.0]


def esc(s):
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def between(ranges, shift):
    return "+".join(f"between(t,{a + shift:.3f},{b + shift:.3f})" for a, b, *_ in ranges)


def filtergraph():
    cz = between(CENSOR, GTA_START)
    g = GTA_START
    f = []
    f.append(f"color=c={BG}:s={W}x{H}:r={FPS}:d={DURATION}[bg]")
    # SKBP: centre-ish crop, full width
    f.append(f"[0:v]fps={FPS},crop={W}:{SKBP_H}:0:{SKBP_CROP_Y},setsar=1[skbp]")
    # GTA: scale, hold first frame until SKBP reaches the PS5 logo, then play
    f.append(
        f"[1:v]scale={W}:{GTA_H}:flags=lanczos,setsar=1,fps={FPS},"
        f"tpad=start_duration={g}:start_mode=clone,"
        # censor: heavy blur over the whole shot
        f"gblur=sigma=60:steps=3:enable='{cz}',"
        f"eq=brightness=-0.08:enable='{cz}',"
        # pause state: dimmed frozen frame with pause icon + note
        f"gblur=sigma=12:enable='lt(t,{g})',eq=brightness=-0.55:saturation=0.3:enable='lt(t,{g})',"
        f"drawbox=x={W//2-34}:y={GTA_H//2-105}:w=22:h=70:c=white@0.95:t=fill:enable='lt(t,{g})',"
        f"drawbox=x={W//2+12}:y={GTA_H//2-105}:w=22:h=70:c=white@0.95:t=fill:enable='lt(t,{g})',"
        f"drawtext=fontfile={FONT_BOLD}:text='{esc('Mula serentak di logo PS5')}':fontsize=40:"
        f"fontcolor=white:x=(w-text_w)/2:y={GTA_H//2+15}:enable='lt(t,{g})',"
        # censor tag (sits on an already-blurred frame, hides nothing)
        f"drawtext=fontfile={FONT_BLACK}:text='DISENSOR':fontsize=46:fontcolor=white:"
        f"box=1:boxcolor=black@0.55:boxborderw=18:x=(w-text_w)/2:y=(h-text_h)/2:enable='{cz}'"
        f"[gta]"
    )
    f.append(f"[bg][skbp]overlay=0:{SKBP_Y}:shortest=0[a]")
    f.append(f"[a][gta]overlay=0:{GTA_Y}:eof_action=pass[b]")
    # label bar: "▲ SKBP VI   VS   GTA VI ▼" centred (clear of TikTok's right-side icons)
    ty = BAR_Y + (BAR_H - 42) // 2 - 2
    f.append(
        f"[b]drawbox=x=0:y={BAR_Y}:w={W}:h={BAR_H}:c=0x141420:t=fill,"
        f"drawbox=x=0:y={BAR_Y}:w={W}:h=4:c={SKBP_COL}:t=fill,"
        f"drawbox=x=0:y={BAR_Y + BAR_H - 4}:w={W}:h=4:c={GTA_COL}:t=fill,"
        f"drawtext=fontfile={FONT_SYM}:text='▲':fontsize=30:fontcolor={SKBP_COL}:x=240:y={ty + 5},"
        f"drawtext=fontfile={FONT_BLACK}:text='SKBP VI':fontsize=42:fontcolor={SKBP_COL}:x=282:y={ty},"
        f"drawtext=fontfile={FONT_BLACK}:text='VS':fontsize=30:fontcolor=white@0.85:x=(w-text_w)/2:y={ty + 5},"
        f"drawtext=fontfile={FONT_BLACK}:text='GTA VI':fontsize=42:fontcolor={GTA_COL}:x=w-282-text_w:y={ty},"
        f"drawtext=fontfile={FONT_SYM}:text='▼':fontsize=30:fontcolor={GTA_COL}:x=w-240-text_w:y={ty + 5}"
        f"[v]"
    )
    return ";".join(f)


def run(cmd):
    print(" ".join(str(c) for c in cmd[:6]), "...", flush=True)
    subprocess.run(cmd, check=True)


def preview():
    out = ROOT / "preview-frames"
    out.mkdir(exist_ok=True)
    for t in PREVIEW_TIMES:
        tag = f"{t:05.1f}".replace(".", "_")
        run([
            "ffmpeg", "-v", "error", "-y", "-i", SKBP, "-i", GTA,
            "-filter_complex", filtergraph(), "-map", "[v]",
            "-ss", str(t), "-frames:v", "1", out / f"t{tag}.png",
        ])


def preview_video(dst):
    g = filtergraph() + (";[v]scale=540:960,fps=30,"
        f"drawtext=fontfile={FONT_BOLD}:text='PREVIEW':fontsize=22:fontcolor=white@0.5:x=w-text_w-14:y=h-40[pv]")
    run([
        "ffmpeg", "-v", "error", "-stats", "-y", "-i", SKBP, "-i", GTA,
        "-filter_complex", g, "-map", "[pv]", "-map", "0:a",
        "-t", str(DURATION), "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", dst,
    ])


def render(dst):
    run([
        "ffmpeg", "-v", "error", "-stats", "-y", "-i", SKBP, "-i", GTA,
        "-filter_complex", filtergraph(),
        "-map", "[v]", "-map", "0:a",                 # SKBP audio only; GTA muted
        "-t", str(DURATION), "-r", str(FPS),
        "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst,
    ])


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if mode == "preview":
        preview()
    elif mode == "preview-video":
        preview_video(sys.argv[2] if len(sys.argv) > 2 else str(ROOT / "preview-frames" / "preview_540p.mp4"))
    elif mode == "render":
        render(sys.argv[2] if len(sys.argv) > 2 else str(ROOT / "SKBP_vs_GTA_VI_9x16.mp4"))
    else:
        sys.exit(__doc__)
