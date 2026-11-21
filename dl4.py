import subprocess, sys, concurrent.futures as cf
jobs = [a.split('@') for a in sys.argv[1].split(',')]
def run(j):
    i = j[0]
    cmd = ["yt-dlp", f"https://www.youtube.com/watch?v={i}", "-f", "bv*[height=1080][fps>30][dynamic_range=SDR]+ba/bv*[height>=1080][height<=1440]+ba",
           "--merge-output-format", "mkv", "-o", "src/%(id)s.%(ext)s", "--no-warnings", "--write-info-json", "--no-playlist",
           "--retries", "30", "--fragment-retries", "30", "--socket-timeout", "60", "-N", "4"]
    if len(j) > 1: cmd += ["--download-sections", f"*{j[1]}"]
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='ignore')
        if p.returncode == 0: break
    return i, p.returncode, p.stderr[-300:]
with cf.ThreadPoolExecutor(3) as ex:
    for r in ex.map(run, jobs): print(r, flush=True)
print("ALLDONE", flush=True)
