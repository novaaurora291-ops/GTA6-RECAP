# demucs vocal removal for every downloaded source; idempotent
import glob, os, subprocess, sys
os.makedirs('audio', exist_ok=True)
while True:
    todo = [p for p in glob.glob('src/*.mkv') if not p.endswith('_v.mkv') and not os.path.exists(f"audio/{os.path.basename(p)[:-4]}_sfx.wav")]
    if not todo:
        if os.path.exists('downloads_done.flag'): break
        import time; time.sleep(30); continue
    for p in todo:
        vid = os.path.basename(p)[:-4]
        wav = f"audio/{vid}.wav"
        subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-vn","-ac","2","-ar","44100",wav])
        r = subprocess.run([sys.executable,"-m","demucs","--two-stems=vocals","-n","htdemucs","-d","cpu","-j","4","-o","sep",wav], capture_output=True, text=True)
        nv = f"sep/htdemucs/{vid}/no_vocals.wav"
        if os.path.exists(nv):
            os.replace(nv, f"audio/{vid}_sfx.wav"); os.replace(f"sep/htdemucs/{vid}/vocals.wav", f"audio/{vid}_vocals.wav")
            print("OK", vid, flush=True)
        else:
            print("FAIL", vid, r.stderr[-800:], flush=True); open(f"audio/{vid}_sfx.wav.failed","w").write(r.stderr[-2000:])
            open(f"audio/{vid}_sfx.wav","wb").close()
        try: os.remove(wav)
        except Exception: pass
