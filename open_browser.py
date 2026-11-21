import subprocess, os, time, json, urllib.request
D = r'D:\GTA6_Recap\chatgpt_browser'
CH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
PORT = 9447
ps = "Get-CimInstance Win32_Process -Filter \"Name='chrome.exe'\" | Where-Object { $_.CommandLine -like '*chatgpt_browser*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
subprocess.run(['powershell','-NoProfile','-Command',ps])
time.sleep(3)
os.makedirs(D, exist_ok=True)
subprocess.Popen([CH,'--user-data-dir='+D,'--remote-debugging-port=%d'%PORT,'--remote-debugging-address=127.0.0.1','--no-first-run','--no-default-browser-check','--new-window','https://chatgpt.com/'], creationflags=0x00000008|0x00000200)
for i in range(20):
    time.sleep(1)
    try:
        tabs = json.loads(urllib.request.urlopen('http://127.0.0.1:%d/json'%PORT).read())
        print([ (t['title'], t['url']) for t in tabs if t['type']=='page'])
        break
    except Exception as e:
        pass
else:
    print('no debug port')
