import glob,base64,io,os
from PIL import Image
for f in sorted(glob.glob('D:/GTA6_Recap/thumbnails_chatgpt/v*_*.*')):
    if f.endswith('.txt') or 'fail' in f or 'err' in f: continue
    im=Image.open(f).convert('RGB'); w,h=im.size
    im.save(f.rsplit('.',1)[0]+'.jpg',quality=92)
    s=im.copy(); s.thumbnail((1280,1280)); b=io.BytesIO(); s.save(b,'JPEG',quality=85)
    print('B64:'+os.path.basename(f).rsplit('.',1)[0]+':'+str(w)+'x'+str(h)+':'+base64.b64encode(b.getvalue()).decode())
