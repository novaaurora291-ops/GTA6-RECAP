import subprocess
subprocess.run(['powershell','-NoProfile','-Command',"Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -like '*cg_thumbs*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"])
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp('http://127.0.0.1:9447')
    pg = [x for c in b.contexts for x in c.pages if 'chatgpt' in x.url][0]
    print(pg.url)
    for i in pg.query_selector_all('img'):
        bb = i.bounding_box()
        print((i.get_attribute('src') or '')[:160], i.get_attribute('alt'), bb and (int(bb['width']), int(bb['height'])))
