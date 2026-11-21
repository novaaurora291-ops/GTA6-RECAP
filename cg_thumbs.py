import time, base64, sys, os
from playwright.sync_api import sync_playwright
OUT = 'D:/GTA6_Recap/thumbnails_chatgpt'
os.makedirs(OUT, exist_ok=True)
LOG = open(OUT + '/log.txt', 'a', encoding='utf-8')
def log(*a):
    LOG.write(time.strftime('%H:%M:%S ') + ' '.join(map(str, a)) + '\n'); LOG.flush()
BASE = ("Create a high-CTR YouTube thumbnail, landscape 16:9 (1536x1024 or wider), using the attached real GTA 6 gameplay frame as the base scene. "
        "Keep the game look realistic and sharp, boost contrast and color like top gaming YouTubers (vivid, punchy, slight glow), remove any HUD/minimap. "
        "Huge bold condensed text with thick black outline, max 4-5 words, perfectly spelled, readable on a phone. ")
JOBS = {
 'v1_dog': ('f4.jpg', BASE + "Text: 'GTA 6 SECRETS' (white) and 'NOBODY FOUND' (yellow). Add a red arrow pointing at the dog with goggles on the jet ski, and a small red 'GTA 6' badge in a corner. Shocked-energy mood."),
 'v2_car': ('f100.jpg', BASE + "Text: 'PAUL WALKER'S CAR?!' in yellow and white. Make the green tuned car glow, add a red circle around it, dramatic garage lighting."),
 'v3_monument': ('f8.jpg', BASE + "Text: 'THE NEW MOUNT CHILIAD?' Mysterious mood: dusk sky, subtle glowing symbols around the horse statue monument, a red question mark."),
 'v4_ufo': ('f345.jpg', BASE + "Turn the scene into a night alien encounter: a glowing UFO beam in the sky above the character, green eerie light. Text: '#1 IS INSANE' in yellow with '10 GTA 6 SECRETS' smaller in white."),
 'v5_dog_vc': ('f4.jpg', BASE + "Make it instantly feel like GTA 6 / Vice City, Leonida: Rockstar GTA VI official key-art style, saturated pink-orange-purple Vice City sunset gradient sky, palm tree silhouettes, neon pink and teal glow, Miami-style heat haze, GTA VI loading-screen illustration vibe (semi-painted, high detail). Put a GTA VI style logo (big 'VI' with pink-to-orange-to-purple gradient, like the official GTA 6 logo) in a corner. Keep the dog with goggles on the jet ski as the hero, Vice City beach skyline behind. Text: '10 CRAZY SECRETS' (white) and 'IN GTA 6' (yellow). Red arrow at the dog."),
 'v6_car_vc': ('f100.jpg', BASE + "Make it instantly feel like GTA 6 / Vice City, Leonida: Rockstar GTA VI official key-art style, saturated pink-orange-purple Vice City sunset gradient sky, palm tree silhouettes, neon pink and teal glow, Miami-style heat haze, GTA VI loading-screen illustration vibe (semi-painted, high detail). Put a GTA VI style logo (big 'VI' with pink-to-orange-to-purple gradient, like the official GTA 6 logo) in a corner. Hero: the green tuned car with neon underglow on a Vice City street at night, wet road reflections in pink and teal. Text: 'PAUL WALKER'S CAR?!'"),
 'v7_ufo_vc': ('f345.jpg', BASE + "Make it instantly feel like GTA 6 / Vice City, Leonida: Rockstar GTA VI official key-art style, saturated pink-orange-purple Vice City sunset gradient sky, palm tree silhouettes, neon pink and teal glow, Miami-style heat haze, GTA VI loading-screen illustration vibe (semi-painted, high detail). Put a GTA VI style logo (big 'VI' with pink-to-orange-to-purple gradient, like the official GTA 6 logo) in a corner. Night over Leonida swamps and palms, a UFO with a beam of light over the character, pink-purple night sky with stars. Text: '#1 IS INSANE' (yellow) and 'GTA 6 SECRETS' (white)."),
 'v8_keyart': ('f62.jpg', BASE + "Make it instantly feel like GTA 6 / Vice City, Leonida: Rockstar GTA VI official key-art style, saturated pink-orange-purple Vice City sunset gradient sky, palm tree silhouettes, neon pink and teal glow, Miami-style heat haze, GTA VI loading-screen illustration vibe (semi-painted, high detail). Put a GTA VI style logo (big 'VI' with pink-to-orange-to-purple gradient, like the official GTA 6 logo) in a corner. Rockstar-style collage key art: Vice City beach, palm trees, sunset, a jet ski dog, a UFO in the sky, a glowing horse statue, arranged like a GTA VI cover in panels. Text: 'GTA 6 SECRETS' big, with '#1 STARTS WITH A UFO' smaller."),
}
SEL = 'img[alt^="Generated image"]'
FETCH = """async (u)=>{const r=await fetch(u);const b=await r.arrayBuffer();let s='';const a=new Uint8Array(b);for(let i=0;i<a.length;i+=32768)s+=String.fromCharCode.apply(null,a.subarray(i,i+32768));return btoa(s);}"""
def save(pg, name, src):
    raw = base64.b64decode(pg.evaluate(FETCH, src))
    ext = '.png' if raw[:4] == b'\x89PNG' else ('.webp' if raw[8:12] == b'WEBP' else '.jpg')
    open(OUT + '/' + name + ext, 'wb').write(raw); log(name, 'saved', len(raw), pg.url)
args = sys.argv[1:]
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp('http://127.0.0.1:9447')
    pg = [x for c in b.contexts for x in c.pages if 'chatgpt' in x.url][0]
    if args and args[0] == 'grab':
        save(pg, args[1], pg.locator(SEL).last.get_attribute('src')); args = args[2:]
    for name in args:
        frame, prompt = JOBS[name]
        try:
            pg.goto('https://chatgpt.com/', wait_until='domcontentloaded'); time.sleep(5)
            pg.locator('input[type=file]').first.set_input_files('D:/GTA6_Recap/thumb/' + frame); time.sleep(6)
            box = pg.locator("#prompt-textarea, div[contenteditable='true'], textarea").first
            box.click(); pg.keyboard.insert_text(prompt); time.sleep(4)
            pg.keyboard.press('Enter'); time.sleep(3); log(name, 'sent')
            got = None
            for i in range(80):
                time.sleep(5)
                n = pg.locator(SEL).count(); stop = pg.locator('[data-testid=stop-button]').count()
                if i % 6 == 0: log(name, 'wait', i, n, stop)
                if n and not stop:
                    time.sleep(10); got = pg.locator(SEL).last.get_attribute('src'); break
            if got: save(pg, name, got)
            else:
                pg.screenshot(path=OUT + '/' + name + '_fail.jpg', type='jpeg', quality=50); log(name, 'no image')
        except Exception as e:
            log(name, 'ERR', repr(e)[:300])
log('ALLDONE')
