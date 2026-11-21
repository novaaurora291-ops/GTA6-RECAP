import asyncio, json, edge_tts, sys
segs = json.load(open('script.json', encoding='utf-8'))
async def one(s):
    c = edge_tts.Communicate(s['text'], "en-US-AndrewNeural", rate="+10%", boundary="WordBoundary")
    words = []
    with open(f"vo/{s['id']}.mp3", "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append([ch["offset"]/1e7, (ch["offset"]+ch["duration"])/1e7, ch["text"]])
    json.dump(words, open(f"vo/{s['id']}.json", "w", encoding='utf-8'))
    return s['id'], len(words)
async def main():
    import os; os.makedirs('vo', exist_ok=True)
    for s in segs:
        for t in range(3):
            try: print(await one(s)); break
            except Exception as e: print('retry', s['id'], e)
asyncio.run(main())
