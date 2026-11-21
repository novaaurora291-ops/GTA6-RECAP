import subprocess, sys, json, av
from PIL import Image, ImageDraw, ImageFont
f = sys.argv[1]; ts = [float(x) for x in sys.argv[2].split(',')]
c = av.open(f); v = c.streams.video[0]; a = c.streams.audio[0]
info = dict(duration=float(c.duration/1e6), w=v.codec_context.width, h=v.codec_context.height, fps=float(v.average_rate), vcodec=v.codec_context.name, profile=v.codec_context.profile, vbit=v.bit_rate, acodec=a.codec_context.name, abit=a.bit_rate, sr=a.codec_context.sample_rate, ch=a.codec_context.channels, size=c.size if hasattr(c,'size') else None, total_bitrate=c.bit_rate)
print(json.dumps(info))
c.close()
font = ImageFont.truetype("arialbd.ttf", 26); ims = []
for i, t in enumerate(ts):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f,"-frames:v","1","-vf","scale=960:540",f"tmp_k{i}.jpg"])
    im = Image.open(f"tmp_k{i}.jpg"); d = ImageDraw.Draw(im); d.rectangle([0,0,110,30], fill="black"); d.text((4,2), f"{t:.1f}s", fill="yellow", font=font); ims.append(im)
cols = 2; sh = Image.new("RGB", (960*cols, 540*((len(ims)+cols-1)//cols)))
for i, im in enumerate(ims): sh.paste(im, ((i%cols)*960, (i//cols)*540))
sh.save(sys.argv[3], quality=70)
