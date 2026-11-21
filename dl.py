import subprocess, sys, concurrent.futures as cf, os
ids = sys.argv[1].split(',')
os.makedirs('src', exist_ok=True)
def run(i):
    cmd = ["yt-dlp", f"https://www.youtube.com/watch?v={i}", "-f", "bv*[height<=1440][height>=1080]+ba/b[height>=1080]",
           "--merge-output-format", "mkv", "-o", "src/%(id)s.%(ext)s", 
           "--no-warnings", "--write-info-json", "--no-playlist"]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='ignore')
    return i, p.returncode, p.stderr[-300:]
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(run, ids): print(r, flush=True)
print("ALLDONE")
