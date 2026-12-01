"""Premix song + crowd speech with ducking -> assets/audio/soundtrack.wav
python3 build/mix.py <song.wav> <Footage dir>"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edl
song, foot = sys.argv[1], sys.argv[2]
out = os.path.join(edl.ROOT, "assets", "audio", "soundtrack.wav")
D0, D1 = edl.T_SIAP - 0.25, edl.T_GRP_END - 0.1  # duck window
LOW = 0.17
FO0, FO1 = edl.SONG_DUR - 1.4, edl.SONG_DUR
vol = (f"if(lt(t,{D0}),1,if(lt(t,{D0+0.3}),1-(1-{LOW})*(t-{D0})/0.3,if(lt(t,{D1}),{LOW},"
       f"if(lt(t,{D1+0.5}),{LOW}+(1-{LOW})*(t-{D1})/0.5,if(lt(t,{FO0}),1,max(0,1-(t-{FO0})/{FO1-FO0}))))))")
src = os.path.join(foot, edl.GROUP_SRC)
segs = "".join(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.05}:d=0.05[s{i}];"
               for i, (a, b, _) in enumerate(edl.GROUP_SEGS))
cat = "".join(f"[s{i}]" for i in range(len(edl.GROUP_SEGS))) + f"concat=n={len(edl.GROUP_SEGS)}:v=0:a=1,"
fc = (f"[0:a]aresample=48000,volume='{vol}':eval=frame[m];" + segs + cat +
      f"highpass=f=120,acompressor=threshold=0.1:ratio=4:attack=10:release=200,volume=3.6,"
      f"afade=t=out:st={edl.GROUP_LEN-0.3}:d=0.3,adelay={int(edl.T_SIAP*1000)}:all=1[sp];"
      f"[m][sp]amix=inputs=2:normalize=0:duration=first,atrim=0:{edl.SONG_DUR},loudnorm=I=-14:TP=-1.5:LRA=11[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", song, "-i", src, "-filter_complex", fc, "-map", "[o]",
                "-ar", "48000", "-ac", "2", out], check=True)
print("wrote", out)
