import base64,time
from playwright.sync_api import sync_playwright
import sys
# usage: python grab_thumbs.py <out_dir> name_newest name_2nd ...  (single ChatGPT thread only)
OUT=sys.argv[1]
FETCH="""async (u)=>{const r=await fetch(u);const b=await r.arrayBuffer();let s='';const a=new Uint8Array(b);for(let i=0;i<a.length;i+=32768)s+=String.fromCharCode.apply(null,a.subarray(i,i+32768));return btoa(s);}"""
COL="""()=>[...document.querySelectorAll('img')].filter(i=>i.alt.startsWith('Generated image')&&i.naturalWidth>=1000).map(i=>[i.src,Math.round(i.getBoundingClientRect().top+window.scrollY)])"""
with sync_playwright() as p:
    b=p.chromium.connect_over_cdp('http://127.0.0.1:9447')
    pg=[x for c in b.contexts for x in c.pages if 'chatgpt.com/c/6b01df10' in x.url][0]
    order=[]
    for step in range(12):
        for src,_ in reversed(pg.evaluate(COL)):
            if src not in order: order.append(src)
        if len(order)>=len(sys.argv)-2: break
        pg.mouse.move(640,400); pg.mouse.wheel(0,-900); time.sleep(2)
    # order: newest first (collected bottom-up)
    print(len(order))
    for name,src in zip(sys.argv[2:],order):
        raw=base64.b64decode(pg.evaluate(FETCH,src))
        ext='.png' if raw[:4]==b'\x89PNG' else ('.webp' if raw[8:12]==b'WEBP' else '.jpg')
        open(OUT+'\\'+name+ext,'wb').write(raw); print(name,len(raw),ext)
