import whisper, json, subprocess
subprocess.run(["ffmpeg","-v","error","-y","-i","timeline.mkv","-vn","-ac","1","-ar","16000","-af","loudnorm","sfx16.wav"])
m = whisper.load_model("base.en")
r = m.transcribe("sfx16.wav", language="en", condition_on_previous_text=False, no_speech_threshold=0.5)
edl = json.load(open('edl.json', encoding='utf-8'))
hits = []
for s in r['segments']:
    if s['no_speech_prob'] < 0.5 and s['avg_logprob'] > -0.9 and len(s['text'].split()) >= 3:
        shots = [x['name'] for x in edl['shots'] if x['abs'] < s['end'] and x['abs'] + x['dur'] > s['start']]
        hits.append({"start": round(s['start'],2), "end": round(s['end'],2), "text": s['text'], "nsp": round(s['no_speech_prob'],2), "lp": round(s['avg_logprob'],2), "shots": shots})
json.dump(hits, open('bleed.json','w'), indent=1)
print(len(hits), "speech-like segments in SFX bed")
for h in hits: print(h)
