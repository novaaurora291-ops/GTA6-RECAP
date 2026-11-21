# assemble timeline, mix audio (VO + ducked SFX + ducked music), loudnorm to -14 LUFS, burn overlay, final encode
import json, subprocess, sys, os, re
edl = json.load(open('edl.json', encoding='utf-8')); vp = json.load(open('vo_place.json', encoding='utf-8'))
step = sys.argv[1] if len(sys.argv) > 1 else 'all'
def run(cmd):
    print(' '.join(cmd)[:300], flush=True)
    p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='ignore')
    if p.returncode: print(p.stderr[-2500:], flush=True); sys.exit(1)
    return p.stderr
if step in ('all', 'concat'):
    with open('concat.txt', 'w') as f:
        for s in edl['shots']: f.write(f"file 'shots/{s['name']}.mkv'\n")
    run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","concat.txt","-c","copy","timeline.mkv"])
if step in ('all', 'audio'):
    total = vp['total']; order = edl['order']
    cmd = ["ffmpeg","-v","info","-y","-i","timeline.mkv","-i","music.wav"]
    for k in order: cmd += ["-i", f"vo/{k}.mp3"]
    fc = []
    for i, k in enumerate(order):
        ms = int(round(vp['T'][k] * 1000))
        fc.append(f"[{i+2}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{i}]")
    fc.append("".join(f"[v{i}]" for i in range(len(order))) + f"amix=inputs={len(order)}:normalize=0:duration=longest,apad,atrim=0:{total:.3f},asplit=3[vo][vsc1][vsc2]")
    fc.append(f"[0:a]aresample=48000,volume=0.34,atrim=0:{total:.3f}[sfx0]")
    fc.append("[sfx0][vsc1]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=350:makeup=1[sfx]")
    fc.append(f"[1:a]aresample=48000,volume=0.20,atrim=0:{total:.3f},afade=t=out:st={total-3:.3f}:d=3[mus0]")
    fc.append("[mus0][vsc2]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=500:makeup=1[mus]")
    fc.append("[vo][sfx][mus]amix=inputs=3:normalize=0:duration=first[mix]")
    run(cmd + ["-filter_complex", ";".join(fc), "-map", "[mix]", "-c:a", "pcm_s24le", "-ar", "48000", "mix.wav"])
    err = run(["ffmpeg","-hide_banner","-y","-i","mix.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"])
    j = json.loads(err[err.rindex('{'):err.rindex('}')+1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
          f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    run(["ffmpeg","-v","error","-y","-i","mix.wav","-af",af+",aresample=48000","-c:a","pcm_s24le","final_audio.wav"])
    print("loudness pass1", j, flush=True)
if step in ('all', 'render'):
    out = sys.argv[2] if len(sys.argv) > 2 else 'GTA6_Latest_Secrets_Recap.mp4'
    run(["ffmpeg","-v","error","-y","-i","timeline.mkv","-i","final_audio.wav","-map","0:v","-map","1:a",
         "-vf","ass=overlay.ass:fontsdir='C\\:/Windows/Fonts',format=yuv420p","-r","60",
         "-c:v","libx264","-preset","slow","-profile:v","high","-level","4.2","-b:v","18M","-maxrate","24M","-bufsize","36M","-g","120",
         "-pix_fmt","yuv420p","-c:a","aac","-b:a","320k","-ar","48000","-movflags","+faststart","-shortest", out])
    print("RENDERED", out, flush=True)
