# Cut + clean every shot in edl.json -> shots/<name>.mkv (1920x1080@60, x264 crf13, pcm 48k stereo SFX)
import json, os, subprocess, sys, concurrent.futures as cf
edl = json.load(open('edl.json', encoding='utf-8'))
os.makedirs('shots', exist_ok=True)
force = '--force' in sys.argv
HDR = "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
def one(s):
    out = f"shots/{s['name']}.mkv"
    if os.path.exists(out) and not force: return s['name'], 'skip'
    fx = s.get('fx', {}); d = s['dur']
    vf = []
    if fx.get('hdr'): vf.append(HDR)
    if fx.get('crop'):
        x, y, w, h = fx['crop']; vf.append(f"crop=iw*{w}:ih*{h}:iw*{x}:ih*{y}")
    if fx.get('eq'): vf.append(fx['eq'])
    z0, z1 = s.get('zoom', [1.0, 1.06])
    # gentle Ken Burns push-in (per-frame scale, fixed 1920x1080 crop)
    vf.append("fps=60")
    vf.append(f"scale=w='trunc(1920*({z0}+({z1}-{z0})*t/{d})/2)*2':h=-2:eval=frame:flags=bicubic")
    vf.append(f"crop=1920:1080:(iw-ow)*{s.get('fx_x',0.5)}:(ih-oh)*{s.get('fx_y',0.5)}")
    vf.append("setsar=1,format=yuv420p")
    sfx = f"audio/{s['srcid']}_sfx.wav"
    mute = s.get('mute') or not os.path.exists(sfx) or os.path.getsize(sfx) < 1000
    cmd = ["ffmpeg","-v","error","-y","-ss",f"{s['ss']:.3f}","-t",f"{d+0.5:.3f}","-i",f"src/{s['srcid']}.mkv"]
    if mute: cmd += ["-f","lavfi","-t",f"{d:.3f}","-i","anullsrc=r=48000:cl=stereo"]
    else: cmd += ["-ss",f"{s['ss']:.3f}","-t",f"{d+0.5:.3f}","-i",sfx]
    cmd += ["-map","0:v:0","-map","1:a:0","-vf",",".join(vf),"-af","aresample=48000,afade=t=in:d=0.08,apad","-t",f"{d:.4f}",
            "-c:v","libx264","-preset","veryfast","-crf","13","-g","60","-threads","6","-c:a","pcm_s16le","-ar","48000","-ac","2",out]
    p = subprocess.run(cmd, capture_output=True, text=True)
    return s['name'], ('ok' if p.returncode == 0 else 'ERR ' + p.stderr[-400:])
with cf.ThreadPoolExecutor(int(os.environ.get('NJ', '8'))) as ex:
    for r in ex.map(one, edl['shots']): print(*r, flush=True)
print("SHOTSDONE")
