"""Cut the footage dialogue lines, drop the pauses between phrases (8 ms crossfades),
light denoise, loudness-normalise to -16 LUFS."""
import subprocess, sys, os, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__))
from shots import SRC, DIALOGUE
FOOT, OUT = sys.argv[1], sys.argv[2]
SR = 48000
def load(p, a, b):
    raw = subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',p,'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
for did, key, segs, start, text in DIALOGUE:
    parts = [load(os.path.join(FOOT, SRC[key]), a, b) for a, b in segs]
    x = parts[0]; xf = int(0.008*SR)
    for q in parts[1:]:
        ramp = np.linspace(0, 1, xf)
        x = np.concatenate([x[:-xf], x[-xf:]*(1-ramp) + q[:xf]*ramp, q[xf:]])
    tmp = os.path.join(OUT, f'_{did}.wav'); sf.write(tmp, x, SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-af','highpass=f=90,afftdn=nr=10:nf=-40,loudnorm=I=-16:TP=-1.5:LRA=7,afade=t=in:d=0.02,areverse,afade=t=in:d=0.06,areverse',
                    '-ar',str(SR),'-ac','2',os.path.join(OUT, f'{did}.wav')], check=True)
    os.remove(tmp)
    print(did, round(len(x)/SR, 2), 's', text)
