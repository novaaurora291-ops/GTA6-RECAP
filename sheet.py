# usage: python sheet.py ID step [start end]  -> sheets/ID_k.jpg (grid 5x4 of frames every step seconds)
import subprocess, sys, os, glob, json, shutil
from PIL import Image, ImageDraw, ImageFont
vid = sys.argv[1]; step = float(sys.argv[2])
src = glob.glob(f"src/{vid}.mkv")[0]
info = json.load(open(f"src/{vid}.info.json", encoding='utf-8'))
dur = info['duration']
s0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0
s1 = float(sys.argv[4]) if len(sys.argv) > 4 else dur
tmp = f"tmp_{vid}"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
subprocess.run(["ffmpeg","-v","error","-ss",str(s0),"-to",str(s1),"-i",src,"-vf",f"fps=1/{step},scale=384:-2","-q:v","4",f"{tmp}/%05d.jpg"])
fr = sorted(glob.glob(f"{tmp}/*.jpg"))
os.makedirs("sheets", exist_ok=True)
font = ImageFont.truetype("arialbd.ttf", 22)
per = 20
for k in range(0, len(fr), per):
    ims = fr[k:k+per]
    w, h = Image.open(ims[0]).size
    sheet = Image.new("RGB", (w*5, h*((len(ims)+4)//5)), "black")
    for j, p in enumerate(ims):
        im = Image.open(p); d = ImageDraw.Draw(im)
        t = s0 + (k+j)*step
        d.rectangle([0,0,90,26], fill="black"); d.text((3,1), f"{t:.0f}s", fill="yellow", font=font)
        sheet.paste(im, ((j%5)*w, (j//5)*h))
    sheet.save(f"sheets/{vid}_{k//per}.jpg", quality=70)
    print(f"sheets/{vid}_{k//per}.jpg")
shutil.rmtree(tmp)
