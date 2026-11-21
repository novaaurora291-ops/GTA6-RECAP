import sys, base64
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp('http://127.0.0.1:9447')
    pages = [pg for c in b.contexts for pg in c.pages]
    pg = [x for x in pages if 'chatgpt' in x.url][0]
    print(pg.url, pg.title())
    pg.screenshot(path='D:/GTA6_Recap/thumb/cg.jpg', type='jpeg', quality=50)
    print('B64:' + base64.b64encode(open('D:/GTA6_Recap/thumb/cg.jpg','rb').read()).decode())
