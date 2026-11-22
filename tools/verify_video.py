# usage: python verify_video.py <video.mp4>  -> writes <video>_verify.txt (fps, gaps, freezes, unique fps per second)
import subprocess,json,re,sys
import os
V=sys.argv[1]
out=open(os.path.splitext(V)[0]+'_verify.txt','w',encoding='utf-8')
def P(*a): out.write(' '.join(map(str,a))+'\n'); out.flush()
r=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,duration,sample_rate:format=duration,bit_rate','-of','json',V],capture_output=True,text=True); P(r.stdout)
# pts gaps
r=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts_time','-of','csv=p=0',V],capture_output=True,text=True)
ts=sorted(float(x) for x in r.stdout.split() if x.strip())
gaps=[(round(ts[i],3),round(ts[i+1]-ts[i],4)) for i in range(len(ts)-1) if ts[i+1]-ts[i]>0.02]
P('frames',len(ts),'gaps>20ms',len(gaps),gaps[:20])
# freezes (>=0.5s static) 
r=subprocess.run(['ffmpeg','-hide_banner','-i',V,'-vf','freezedetect=n=0.001:d=0.5','-map','0:v','-f','null','-'],capture_output=True,text=True)
fz=re.findall(r'freeze_start: ([\d.]+).*?freeze_duration: ([\d.]+)',r.stderr,re.S); P('freezes',len(fz),fz[:40])
# duplicate frames (judder) per second via mpdecimate
r=subprocess.run(['ffmpeg','-hide_banner','-i',V,'-vf','mpdecimate=hi=64*4:lo=64*2:frac=0.33,showinfo','-map','0:v','-f','null','-'],capture_output=True,text=True)
kept=[float(x) for x in re.findall(r'pts_time:([\d.]+)',r.stderr)]
P('unique frames',len(kept),'of',len(ts))
import collections
c=collections.Counter(int(t) for t in kept)
low=[(s,c.get(s,0)) for s in range(int(ts[-1])) if c.get(s,0)<40]
P('seconds with <40 unique fps',len(low),low[:60])
P('DONE')
