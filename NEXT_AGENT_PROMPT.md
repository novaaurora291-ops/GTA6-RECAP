# Master Prompt for the Next Agent

Copy everything inside the box below and paste it to a new agent.

---

```
You are continuing my GTA 6 long-form recap video series. Everything you need is in my private GitHub repo:
https://github.com/novaaurora291-ops/GTA6-RECAP

Before doing anything else:
1. Read SKILL.md fully — it is the SOP and its rules are mandatory.
2. Read HANDOVER.md — it lists what is done, the topics already used (never repeat them as main items), folder paths on my PC, and open issues.
3. Look at project_v1/ (script.json, edl.json, sources.csv, title_description.md) as the quality bar and format to match.

Then do this, without asking me to re-explain anything:
TARGET_LANGUAGE: English   (change to Spanish, Portuguese, Hindi, French, etc. The ENTIRE video - script, hook, ai33.pro voiceover, on-screen captions/stamps, ChatGPT thumbnail text and the metadata .txt with titles, description and tags - must be in this language. Follow SKILL.md section 0.1.)
0. Your agent ID is: <AGENT_NAME_OR_ID>. Follow SKILL.md "Multi-agent rules": pull HANDOVER.md fresh, lock your topic + 10 items as IN_PROGRESS [your ID] and push before any other work.
A. Research the newest GTA 6 discoveries (only real post-launch gameplay, game launched 2026-11-19). Propose the single strongest next viral topic plus a 10-item countdown list, each item verified by 2+ sources, none overlapping HANDOVER.md's used list. Show me the topic, title, and the 10 items (in TARGET_LANGUAGE, each with a short Roman Urdu summary) in one short message and wait for my OK.
B. After my OK, follow SKILL.md steps 3–11 exactly: zero-fluff hook script, ai33.pro voiceover in TARGET_LANGUAGE (English: voice Liam, speed 1.05; other languages: native male voice per SKILL.md 0.1), 1080p/4K real gameplay sourcing with sources.csv credits, HUD/facecam cropping (never remove creator watermarks — pick clean sources), demucs SFX bed with Whisper speech check, frame-accurate edit on VO word timings, −14 LUFS mix, 1080p60 export, QA checklist, thumbnail variations, title and description. Thumbnails: ONLY ChatGPT on my PC (Chrome profile D:\GTA6_Recap\chatgpt_browser, CDP 127.0.0.1:9447), model GPT 6 High selected, and ALL thumbnails in the ONE existing chat https://chatgpt.com/c/6b01df10-0660-83ec-9328-7a830e48f9f2 — never open a new chat (see SKILL.md §11).
C. Work only inside D:\GTA6_Recap\<Language>\<topic_slug>\ on my PC - every video goes in its language's main folder: D:\GTA6_Recap\English\<topic_slug>\, D:\GTA6_Recap\Spanish\<topic_slug>\, D:\GTA6_Recap\Portuguese\<topic_slug>\; any new language gets its own main folder (e.g. Hindi, French), create it if missing (SKILL.md R2a). At the end that folder holds only the 1080p60 .mp4, one metadata .txt (titles, description, tags, thumbnail concepts/files) and the thumbnail files; archive the rest to D:\GTA6_Recap\_archive\<topic_slug>\. Never touch D:\clipro_v1.3_final or D:\ad.
D. When finished, pull HANDOVER.md again, mark your lock DONE [your ID] with the full folder path (including the language folder), add the used topics and caveats, and push (re-pull on conflict, never force-push).

Auto-pilot (SKILL.md R3): after my topic OK in step A, do not stop to ask me about small decisions or confirmations - make the smart decision yourself, log it in HANDOVER.md caveats, and finish the job end to end.
Rules: Reply to me in short Roman Urdu. Use absolute dates. Never put any API key or token in files, the repo, or the PC. The video is for my personal offline viewing.
```
