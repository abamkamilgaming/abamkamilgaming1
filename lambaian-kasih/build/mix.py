"""Premix song + crowd speech with ducking -> assets/audio/soundtrack.wav
python3 build/mix.py <song.wav> <Footage dir>"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edl
song, foot = sys.argv[1], sys.argv[2]
out = os.path.join(edl.ROOT, "assets", "audio", "soundtrack.wav")
D0, D1 = edl.T_SIAP - 0.25, edl.T_END - 0.1      # duck window
LOW = 0.17
FO0, FO1 = 59.6, edl.SONG_DUR
vol = (f"if(lt(t,{D0}),1,if(lt(t,{D0+0.3}),1-(1-{LOW})*(t-{D0})/0.3,if(lt(t,{D1}),{LOW},"
       f"if(lt(t,{D1+0.5}),{LOW}+(1-{LOW})*(t-{D1})/0.5,if(lt(t,{FO0}),1,max(0,1-(t-{FO0})/{FO1-FO0}))))))")
siap = edl.timeline()[-2]; chant = edl.timeline()[-1]
fc = (f"[0:a]aresample=48000,volume='{vol}':eval=frame[m];"
      f"[1:a]atrim={siap['inp']}:{siap['inp']+siap['dur']},asetpts=PTS-STARTPTS,highpass=f=120,afade=t=out:st={siap['dur']-0.08}:d=0.08,"
      f"volume=4.5,adelay={int(siap['start']*1000)}:all=1[a1];"
      f"[2:a]atrim={chant['inp']}:{chant['inp']+chant['dur']},asetpts=PTS-STARTPTS,highpass=f=120,"
      f"acompressor=threshold=0.1:ratio=4:attack=10:release=200,volume=3.6,afade=t=in:d=0.05,"
      f"afade=t=out:st={chant['dur']-0.3}:d=0.3,adelay={int(chant['start']*1000)}:all=1[a2];"
      f"[m][a1][a2]amix=inputs=3:normalize=0:duration=first,atrim=0:{edl.SONG_DUR},"
      f"loudnorm=I=-14:TP=-1.5:LRA=11[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", song, "-i", os.path.join(foot, siap["src"]),
                "-i", os.path.join(foot, chant["src"]), "-filter_complex", fc, "-map", "[o]", "-ar", "48000",
                "-ac", "2", out], check=True)
print("wrote", out)
