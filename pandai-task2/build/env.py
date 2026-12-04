# Print low-energy (pause) runs inside each clip, speech-band RMS, 20ms hop
import sys, wave, json, subprocess, numpy as np
P="/home/user/abamkamilgaming1/pandai-task2/"
def env(n):
    raw=subprocess.run(["ffmpeg","-v","error","-i",P+f"src/{n}.wav","-af","highpass=f=250,lowpass=f=3500","-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
    a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    h=320; fr=len(a)//h
    db=np.array([20*np.log10(np.sqrt(np.mean(a[i*h:(i+1)*h]**2))+1e-9) for i in range(fr)])
    return db
if __name__=="__main__":
    for n in sys.argv[1:]:
        db=env(n); lo=np.percentile(db,10); hi=np.percentile(db,90); th=lo+0.35*(hi-lo)
        quiet=db<th; runs=[];s=None
        for i,q in enumerate(list(quiet)+[False]):
            if q and s is None: s=i
            if not q and s is not None:
                if i-s>=8: runs.append((round(s*0.02,2),round(i*0.02,2)))
                s=None
        print(n,f"floor={lo:.0f} peak={hi:.0f} thr={th:.0f}",runs)
