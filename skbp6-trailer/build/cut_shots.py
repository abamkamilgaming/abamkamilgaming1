"""Cut every shot of the EDL straight from the original camera files (4K) to
1080x1920 / 60 fps silent clips (CUT_FPS). Landscape sources are centre-cropped to 9:16."""
FPS = int(__import__('os').environ.get('CUT_FPS', '60'))
import subprocess, json, sys, os
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from shots import SRC, HOOK_SHOTS, SHOTS
FOOT, MEZZ, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
def probe(path):
    j = json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
        'stream=width,height:stream_side_data=rotation','-of','json',path],capture_output=True,text=True).stdout)
    st = j['streams'][0]; w, h = st['width'], st['height']
    rot = abs(int(float((st.get('side_data_list') or [{}])[0].get('rotation', 0) or 0)))
    return (h, w) if rot in (90, 270) else (w, h)
def job(row):
    sid, a, b, key, tin, speed, cx, note = row
    path = os.path.join(MEZZ, 'intro_bg_20261026_103101.mp4') if SRC[key] == '@intro_bg' else os.path.join(FOOT, SRC[key])
    out = os.path.join(OUT, sid + '.mp4')
    if os.path.exists(out): return sid, 'cached'
    dur = (b - a) + 0.25
    w, h = probe(path)
    vf = []
    if w > h:
        cw = int(h * 9 / 16) // 2 * 2
        x = int((w - cw) * (0.5 if cx is None else cx))
        vf.append(f'crop={cw}:{h}:{x}:0')
    vf.append('scale=1080:1920:flags=lanczos')
    if speed != 1.0: vf.append(f'setpts=PTS/{speed}')
    vf += [f'fps={FPS}', 'format=yuv420p']
    cmd = ['ffmpeg','-v','error','-y','-ss',str(tin),'-t',str(dur*speed+0.1),'-i',path,'-vf',','.join(vf),
           '-t',str(dur),'-an','-c:v','libx264','-preset','medium','-crf','18','-g','15','-movflags','+faststart',out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return sid, (r.stderr.strip()[-200:] or 'ok')
with ThreadPoolExecutor(3) as ex:
    for sid, msg in ex.map(job, HOOK_SHOTS + SHOTS):
        print(sid, msg, flush=True)
