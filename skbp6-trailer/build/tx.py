import sys, json, subprocess, numpy as np
def load(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.int16).astype(np.float32)/32768
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[1], device="cpu", compute_type="int8")
out = {}
for p in sys.argv[3:]:
    segs, info = m.transcribe(load(p), word_timestamps=True, vad_filter=False, language=None if sys.argv[2]=="auto" else sys.argv[2], condition_on_previous_text=False)
    S=[]
    for s in segs:
        S.append({"start":round(s.start,2),"end":round(s.end,2),"text":s.text.strip(),"nsp":round(s.no_speech_prob,2),"words":[[round(w.start,2),round(w.end,2),w.word,round(w.probability,2)] for w in (s.words or [])]})
    out[p]={"lang":info.language,"segs":S}
    print("==",p,info.language, flush=True)
    for s in S: print(f"  {s['start']:7.2f}-{s['end']:7.2f} nsp={s['nsp']} {s['text']}", flush=True)
json.dump(out, open(sys.argv[2]+"_tx.json" if False else "/tmp/claude-0/s/573365618497/scratchpad/an/tx_"+sys.argv[1]+".json","w"), ensure_ascii=False, indent=1)
