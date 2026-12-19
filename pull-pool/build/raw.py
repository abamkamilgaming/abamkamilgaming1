"""Tuonto-style raw short: facecam on top, gameplay below, one plain white caption at the seam, original audio only.
Usage: python3 build/raw.py "caption" out.mp4   (needs assets/cut-raw from VARIANT=raw build/cut.py)"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cap, out = sys.argv[1], sys.argv[2]
C = os.path.join(ROOT, "assets", "cut-raw")
GH = 784                      # game 1.4x (1512x784), centre crop keeps the whole result row
FH = 1920 - GH
font = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 60)
w = int(font.getlength(cap)) + 64; h = 96
img = Image.new("RGBA", (w, h)); ImageDraw.Draw(img).rounded_rectangle((0, 0, w - 1, h - 1), 18, fill="white")
ImageDraw.Draw(img).text((w / 2, h / 2 + 2), cap, font=font, fill="black", anchor="mm")
png = os.path.join(C, "cap.png"); img.save(png)
fc = (f"[0:v]scale=-2:{FH},crop=1080:{FH}[f];[1:v]scale=1512:{GH},crop=1080:{GH}[g];[f][g]vstack[s];"
      f"[s][2:v]overlay=(W-w)/2:{FH - h // 2 - 70}[v]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{C}/face.mp4", "-i", f"{C}/game.mp4", "-i", png, "-i", f"{C}/voice.m4a",
                "-filter_complex", fc, "-map", "[v]", "-map", "3:a", "-shortest", "-r", "60", "-c:v", "libx264", "-preset", "slow",
                "-b:v", "8M", "-maxrate", "10M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", out], check=True)
