# usage: python verify_video.py <video.mp4>  -> writes <video>_verify.txt
# Uses ffmpeg only (no ffprobe needed). PASS = constant 60fps, 0 timestamp gaps, no freeze >=0.5s, every second >=40 unique frames.
import subprocess, re, sys, os, shutil, collections
V = sys.argv[1]
FF = shutil.which('ffmpeg') or r'C:\Users\PC LINK\AppData\Local\Programs\Python\Python312\Scripts\ffmpeg.exe'
out = open(os.path.splitext(V)[0] + '_verify.txt', 'w', encoding='utf-8')
def P(*a): out.write(' '.join(map(str, a)) + '\n'); out.flush()
def run(vf):
    return subprocess.run([FF, '-hide_banner', '-i', V, '-map', '0:v', '-vf', vf, '-f', 'null', '-'], capture_output=True, text=True, encoding='utf-8', errors='ignore').stderr
info = subprocess.run([FF, '-hide_banner', '-i', V], capture_output=True, text=True, encoding='utf-8', errors='ignore').stderr
P('\n'.join(l.strip() for l in info.splitlines() if 'Duration' in l or 'Stream' in l))
ts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', run('showinfo'))]
d = [ts[i+1]-ts[i] for i in range(len(ts)-1)]
gaps = [(round(ts[i], 3), round(d[i], 4)) for i in range(len(d)) if d[i] > 0.02]
P('frames', len(ts), 'avg_fps', round((len(ts)-1)/(ts[-1]-ts[0]), 3) if len(ts) > 1 else 0, 'gaps>20ms', len(gaps), gaps[:20])
fz = re.findall(r'freeze_start: ([\d.]+).*?freeze_duration: ([\d.]+)', run('freezedetect=n=0.001:d=0.5'), re.S)
P('freezes', len(fz), fz[:40])
kept = [float(x) for x in re.findall(r'pts_time:([\d.]+)', run('mpdecimate=hi=64*4:lo=64*2:frac=0.33,showinfo'))]
c = collections.Counter(int(t) for t in kept)
low = [(s, c.get(s, 0)) for s in range(int(ts[-1])) if c.get(s, 0) < 40]
P('unique frames', len(kept), 'of', len(ts))
P('seconds with <40 unique fps', len(low), low[:80])
P('RESULT', 'PASS' if not gaps and not fz and not low else 'CHECK')
P('DONE')
