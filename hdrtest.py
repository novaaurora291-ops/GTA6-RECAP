import subprocess
from PIL import Image
V = {
 "a_cur": "zscale=t=linear:npl=180,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=brightness=0.03:contrast=1.06:saturation=1.1",
 "b_npl100": "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=gamma=1.1:saturation=1.15",
 "c_mobius": "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=1.1",
}
ims=[]
for src,t in (("WpzDxNdsPTk",99),("WpzDxNdsPTk",371),("p9kcqdMQBp4",56)):
    for k,vf in V.items():
        o=f"tmp_h_{src}_{t}_{k}.jpg"
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"src/{src}.mkv","-frames:v","1","-vf",vf+",scale=640:360",o]); ims.append(o)
sh=Image.new("RGB",(1920,1080))
for i,o in enumerate(ims): sh.paste(Image.open(o),((i%3)*640,(i//3)*360))
sh.save("sheets/hdr.jpg",quality=75)
