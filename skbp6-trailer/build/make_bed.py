"""Build the music bed from the reference GTA VI trailer.
Full mix everywhere except where GTA characters speak: there the demucs
no_vocals stem replaces it, so our own footage dialogue / VO can sit on top."""
import subprocess, numpy as np, sys, soundfile as sf
full_p, nv_p, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
SR = 48000
def load(p):
    b = subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2).copy()
full, nv = load(full_p), load(nv_p)
n = min(len(full), len(nv)); full, nv = full[:n], nv[:n]
# dialogue regions in trailer time (s): Jason/Lucia intro, "are we gonna be okay", announcer VO
regions = [(2.45, 13.55), (61.95, 67.45), (78.45, 83.1)]
m = np.zeros(n, np.float32)
fade = int(0.08*SR)
for a, b in regions:
    i, j = int(a*SR), int(b*SR)
    m[i:j] = 1
    m[i-fade:i] = np.linspace(0,1,fade); m[j:j+fade] = np.linspace(1,0,fade)
bed = full*(1-m[:,None]) + nv*m[:,None]*1.05
# duck the bed under the outro voice-over (trailer 78.25-86.0) so the VO reads clearly
duck = np.ones(n, np.float32); g = 10 ** (-9 / 20); r = int(0.3 * SR)
i, j = int(78.25 * SR), int(86.0 * SR)
duck[i:j] = g; duck[i - r:i] = np.linspace(1, g, r); duck[j:j + r] = np.linspace(g, 1, r)
bed = bed * duck[:, None]
# hook: lyric "Like a flower in a hurricane" 29.85-32.85
h0, h1 = int(29.85*SR), int(32.85*SR)
hook = full[h0:h1].copy()
f_in, f_out = int(0.04*SR), int(0.22*SR)
hook[:f_in] *= np.linspace(0,1,f_in)[:,None]; hook[-f_out:] *= np.linspace(1,0,f_out)[:,None]
sf.write(out_dir+'/bed.wav', bed, SR, subtype='PCM_24')
sf.write(out_dir+'/hook.wav', hook, SR, subtype='PCM_24')
print('bed', n/SR, 'peak', np.abs(bed).max())
