import json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
ts = json.load(open('circ_times.json')); f = ImageFont.truetype("arialbd.ttf", 28)
ims = []
for i,(k,w,t) in enumerate(ts):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",sys.argv[1],"-frames:v","1","-vf","scale=640:360",f"tmp_c{i}.jpg"])
    im = Image.open(f"tmp_c{i}.jpg"); d = ImageDraw.Draw(im)
    for gx in range(0,640,64): d.line([(gx,0),(gx,360)], fill=(0,255,0), width=1)
    for gy in range(0,360,36): d.line([(0,gy),(640,gy)], fill=(0,255,0), width=1)
    d.rectangle([0,0,300,32], fill="black"); d.text((4,2), f"{i} {k}:{w}", fill="yellow", font=f); ims.append(im)
sheet = Image.new("RGB",(640*3, 360*((len(ims)+2)//3)))
for i,im in enumerate(ims): sheet.paste(im, ((i%3)*640,(i//3)*360))
sheet.save(sys.argv[2], quality=72)
