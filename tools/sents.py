import json, re, subprocess
segs = json.load(open('script.json')); out = {}
for s in segs:
    d = json.load(open(f"vo/{s['id']}.json"))[0]
    words = [w for w in d['words'] if w['type']=='word']
    dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"vo/{s['id']}.mp3"],capture_output=True,text=True).stdout)
    sents=[]; cur=[]
    for w in words:
        cur.append(w)
        if re.search(r'[.?!:]$', w['text'].strip()): sents.append(cur); cur=[]
    if cur: sents.append(cur)
    out[s['id']] = {"dur":dur,"sents":[{"t0":x[0]['start'],"t1":x[-1]['end'],"text":" ".join(w['text'] for w in x)} for x in sents],"words":[[w['start'],w['end'],w['text']] for w in words]}
json.dump(out, open('sentences.json','w'), indent=1)
