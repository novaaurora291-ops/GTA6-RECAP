import subprocess, json, sys, concurrent.futures as cf
qs = json.load(open(sys.argv[1], encoding='utf-8'))
out = sys.argv[2]
def run(item):
    key, q = item
    cmd = ["yt-dlp", f"ytsearch15:{q}", "--dateafter", "20261119", "-j", "--skip-download", "--no-warnings", "--ignore-errors", "--extractor-args", "youtube:player_client=default"]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='ignore', timeout=900)
    res = []
    for line in p.stdout.splitlines():
        try: d = json.loads(line)
        except: continue
        hs = [f.get('height') or 0 for f in d.get('formats', []) if f.get('vcodec') not in (None,'none')]
        res.append(dict(id=d['id'], title=d.get('title'), channel=d.get('channel'), date=d.get('upload_date'), dur=d.get('duration'), maxh=max(hs) if hs else 0, fps=max([f.get('fps') or 0 for f in d.get('formats',[])] or [0]), views=d.get('view_count'), chapters=[(c['start_time'],c['title']) for c in (d.get('chapters') or [])]))
    return key, res, p.stderr[-500:]
results = {}
with cf.ThreadPoolExecutor(12) as ex:
    for key, res, err in ex.map(run, qs.items()):
        results[key] = {"res": res, "err": err}
json.dump(results, open(out, 'w', encoding='utf-8'), indent=1)
print("done", {k: len(v["res"]) for k, v in results.items()})
