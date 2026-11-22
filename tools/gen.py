import json, re, math, importlib, sys
import spec; importlib.reload(spec)
S = json.load(open('sentences.json'))
script = {s['id']: s for s in json.load(open('script.json'))}
ORDER = ["hook","dog","parrot","eclipse","dexter","egg","monument","bigfoot","hotel","demon","alien","outro"]
PAD = 0.35; FPS = 60
T = {}; t = 0.0
for k in ORDER:
    T[k] = t; t += S[k]['dur'] + PAD
TOTAL = t
shots = []
for k in ORDER:
    if k not in spec.SHOTS: continue
    sp = spec.SHOTS[k]; sents = S[k]['sents']; end = S[k]['dur'] + PAD
    bounds = [0.0] + [max(0.0, s['t0'] - 0.06) for s in sents[1:]] + [end]
    n = 0
    for i in range(len(sents)):
        lst = sp[i]; a, b = bounds[i], bounds[i+1]
        for j, (key, ss) in enumerate(lst):
            ta = a + (b - a) * j / len(lst); tb = a + (b - a) * (j + 1) / len(lst)
            fa = round((T[k] + ta) * FPS); fb = round((T[k] + tb) * FPS)
            z = [1.0, 1.07] if n % 2 == 0 else [1.07, 1.0]
            sh = {"name": f"{ORDER.index(k):02d}{k}_{n:02d}", "sec": k, "src": key, "srcid": spec.SRC[key], "ss": ss,
                  "dur": (fb - fa) / FPS, "abs": fa / FPS, "fx": spec.FX.get(key, {}), "zoom": z}
            sh.update(spec.SHOT_OPTS.get((k, i, j), {}) if hasattr(spec, 'SHOT_OPTS') else {})
            shots.append(sh); n += 1
json.dump({"shots": shots, "T": T, "total": TOTAL, "order": ORDER}, open('edl.json', 'w'), indent=1)

# ---------- ASS overlay ----------
def ts(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"
FIX = {"six": "6"}
def clean_words(k):
    ws = [list(w) for w in S[k]['words']]
    for i, w in enumerate(ws):
        tx = w[2]
        if tx.lower().strip(',.') == 'six' and i > 0 and ws[i-1][2].startswith('GTA'): w[2] = tx.lower().replace('six', '6')
        if tx == 'fireworks,': w[2] = 'fire works,'
        if tx in ('Washington,',): w[2] = 'Washington'
        if tx == 'South,': w[2] = 'South'
        if tx == 'Number,': w[2] = 'Number'
        if tx == 'Key' and i > 0 and ws[i-1][2].startswith('Bobcat'): w[2] = 'Key.'
    return ws
head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Arial Black,62,&H00FFFFFF,&H00FFFFFF,&H5A000000,&H5A000000,0,0,0,0,100,100,0,0,3,16,0,2,80,80,78,1
Style: Card,Arial Black,300,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,-4,0,1,0,10,5,0,0,0,1
Style: Badge,Arial Black,50,&H00FFFFFF,&H00FFFFFF,&H5A000000,&H5A000000,0,0,0,0,100,100,0,0,3,14,0,7,60,60,50,1
Style: Title,Arial Black,58,&H00FFFFFF,&H00FFFFFF,&H5A000000,&H5A000000,0,0,0,0,100,100,1,0,3,18,0,1,110,80,250,1
Style: Kicker,Arial Black,34,&H0000D7FF,&H0000D7FF,&H5A000000,&H5A000000,0,0,0,0,100,100,3,0,3,12,0,1,110,80,340,1
Style: Shape,Arial,20,&H0000D7FF,&H0000D7FF,&H0000D7FF,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: Big,Arial Black,140,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,0,8,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
def add(layer, a, b, style, text): ev.append(f"Dialogue: {layer},{ts(a)},{ts(b)},{style},,0,0,0,,{text}")
YEL = "&H00D7FF&"
# captions: chunks of <=4 words / 24 chars, break at punctuation; active word in yellow
for k in ORDER:
    ws = clean_words(k); base = T[k]
    chunks = []; cur = []
    for w in ws:
        cur.append(w)
        txt = " ".join(x[2] for x in cur)
        if len(cur) >= 4 or len(txt) >= 22 or re.search(r'[.,?!:]$', w[2]): chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    for ci, ch in enumerate(chunks):
        c_end = chunks[ci+1][0][0] if ci + 1 < len(chunks) else ch[-1][1] + 0.3
        c_end = min(c_end, ch[-1][1] + 0.6)
        for wi, w in enumerate(ch):
            a = w[0] if wi > 0 else ch[0][0]
            b = ch[wi+1][0] if wi + 1 < len(ch) else c_end
            parts = []
            for xi, x in enumerate(ch):
                t2 = x[2].upper().rstrip(',')
                parts.append(("{\\c" + YEL + "}" + t2 + "{\\c&HFFFFFF&}") if xi == wi else t2)
            pop = "{\\fscx92\\fscy92\\t(0,90,\\fscx100\\fscy100)}" if wi == 0 else ""
            add(5, base + a, base + b, "Cap", pop + " ".join(parts))
# number cards + badges + titles
for k in ORDER:
    sc = script[k]
    if not sc.get('num'): continue
    base = T[k]; endk = T[k] + S[k]['dur'] + PAD; num = sc['num']
    st = S[k]['words'][0][0]
    a = base + max(0, st - 0.1); b = a + 1.7
    # dim full-frame
    add(1, a, b, "Shape", "{\\an7\\pos(0,0)\\1c&H000000&\\1a&H70&\\fad(120,250)\\p1}m 0 0 l 1920 0 1920 1080 0 1080{\\p0}")
    add(2, a, b, "Card", "{\\pos(960,500)\\fscx40\\fscy40\\t(0,160,\\fscx112\\fscy112)\\t(160,300,\\fscx100\\fscy100)\\fad(0,250)}#" + str(num))
    add(2, a, b, "Shape", "{\\an5\\pos(960,690)\\fscx0\\t(80,380,\\fscx100)\\fad(0,250)\\p1}m 0 0 l 360 0 360 14 0 14{\\p0}")
    add(3, b - 0.15, endk, "Badge", "{\\fad(200,200)\\move(-200,50,60,50,0,250)\\pos(60,50)}#" + str(num))
    ta = b; tb = min(endk - 0.3, b + 4.6)
    add(3, ta, tb, "Kicker", "{\\move(-700,740,110,740,0,300)\\fad(0,300)}SECRET #" + str(num))
    add(3, ta + 0.08, tb, "Title", "{\\move(-900,830,110,830,0,320)\\fad(0,300)}" + sc['title'].upper())
# hook / outro big cards
def word_time(k, word, occ=1):
    c = 0
    for w in S[k]['words']:
        if w[2].lower().strip('.,?!') == word.lower():
            c += 1
            if c == occ: return T[k] + w[0]
    return None
t10 = word_time("hook", "ten")
if t10: add(2, t10 - 0.05, t10 + 2.4, "Big", "{\\pos(960,430)\\fscx50\\fscy50\\t(0,180,\\fscx105\\fscy105)\\t(180,280,\\fscx100\\fscy100)\\fad(0,250)}10 SECRETS")
tq = word_time("outro", "which")
if tq: add(2, tq - 0.05, T['outro'] + S['outro']['dur'] + PAD, "Big", "{\\pos(960,430)\\fad(200,300)}WHICH ONE FIRST?")
# highlight circles: spec.CIRCLES = [(section, word, occurrence, x, y, r)]
def circle_path(r):
    c = 0.5523 * r
    return (f"m 0 {-r} b {c} {-r} {r} {-c} {r} 0 b {r} {c} {c} {r} 0 {r} b {-c} {r} {-r} {c} {-r} 0 b {-r} {-c} {-c} {-r} 0 {-r}")
for (k, word, occ, x, y, r) in getattr(spec, 'CIRCLES', []):
    tw = word_time(k, word, occ)
    if tw is None: print("circle word missing", k, word); continue
    add(4, tw - 0.1, tw + 1.8, "Shape", "{\\an7\\pos(%d,%d)\\1a&HFF&\\3c&H00D7FF&\\bord7\\shad0\\fscx60\\fscy60\\t(0,160,\\fscx108\\fscy108)\\t(160,260,\\fscx100\\fscy100)\\fad(0,300)\\p1}%s{\\p0}" % (x, y, circle_path(r)))
open('overlay.ass', 'w', encoding='utf-8').write(head + "\n".join(ev) + "\n")
json.dump({"T": T, "dur": {k: S[k]['dur'] for k in ORDER}, "total": TOTAL}, open('vo_place.json', 'w'), indent=1)
print("total", round(TOTAL, 2), "shots", len(shots), "events", len(ev))
