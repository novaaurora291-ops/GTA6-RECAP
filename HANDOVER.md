# HANDOVER — GTA 6 Recap Production

_Last updated: 2026-11-21 23:30 PKT (UTC+05:00)_

## Status at a glance
| Video | Topic | Status | Final file |
|---|---|---|---|
| v1 | 10 craziest GTA 6 secrets found so far | ✅ Delivered 2026-11-21 | `D:\GTA6_Recap\GTA6_Latest_Secrets_Recap.mp4` |
| v2 | _not started — pick from "Next topic ideas"_ | ⏳ | — |

## v1 details
- Spec: 6:13 (373.44 s), 1920×1080, 60 fps, H.264 High ~18 Mbps, AAC 320k 48 kHz, 854 MB, −14.4 LUFS / TP −1.5.
- Style reference: https://www.youtube.com/watch?v=r3oAEokOT5w (Vexies, "15 Early Game Mistakes NOBODY Warned Me About (GTA 6)").
- VO: ai33.pro, voice Liam (`elevenlabs_TX3LPaxmHKxFdv7VOQHJ`), speed 1.05, one file per section.
- Audio: demucs no_vocals SFX bed (Whisper check: 0 speech segments) + original Python-generated music.
- Title: "GTA 6's 10 Craziest Secrets Found So Far (#1 Starts With a UFO)" — full description in `project_v1/title_description.md`.
- Thumbnails: v0 hand-made (`D:\GTA6_Recap\GTA6_Recap_Thumbnail.jpg`) + 8 ChatGPT variations in `D:\GTA6_Recap\thumbnails_chatgpt\` (v1_dog … v4_ufo plain; v5_dog_vc … v8_keyart Vice City style). Recommended: `v5_dog_vc`.

### Topics already USED in v1 (do not repeat as main items)
1. #10 Cool Dog on a Jet Ski (rescue → Dog Island)
2. #9 Talking Parrot Stash (Three Sheets Liquor, Key Lento)
3. #8 Paul Walker's Eclipse (Vespucci Island garage)
4. #7 Dexter's Apartment (Trinity Apartments, Washington Island)
5. #6 Literal Easter egg (TV tower nest)
6. #5 Monument of Leonidan Supremacy (Manifest Canyon, "new Mount Chiliad?")
7. #4 Skunk Ape + Kirk's questline (Grassrivers / Cottonmouth Lake)
8. #3 Haunted Marbelle Hotel (Silent Hill nod)
9. #2 Demon ritual in Capri
10. #1 Alien questline (UFO near Starlet Motel, Kelly County ~2 AM, "The Truth Is Out There", secret lab)

### Researched but NOT used (good for v2)
- Los Santos map on the GPS of Jason's boat (Michael's boat theory)
- Giant mutant crab in Pelican Valley / Gullet Marsh
- "Race and Chase 7" GTA 7 joke on the radio
- Weird Al on Vice City FM / Snapmatic discoveries
- Monument Morse-code beeping follow-up (if solved)

### Known caveats in v1
- Highlight circles placed at estimated positions.
- One 30 fps source frame-doubled.
- Dexter footage purple-tinted by the creator's own grade.
- Keypad code dropped (sources conflicted: 2314 vs 3241).

## Folder map
### PC (`D:\GTA6_Recap\`)
- `src\` raw source clips · `audio\` demucs stems · `shots\` per-shot 1080p60 intermediates · `vo\` voiceover
- `timeline.mkv`, `final_audio.wav`, `draft1.mp4`, `GTA6_Latest_Secrets_Recap.mp4`
- `check.py` (probe + frame grid; PC has no ffprobe)
- `thumb\` source frames (f4, f8, f62, f100, f175, f300, f315, f330, f345, f358)
- `chatgpt_browser\` fresh Chrome profile (ChatGPT logged in), CDP port **9447** (port 9333 is another app — don't touch), launcher `open_browser.py`
- `cg_thumbs.py` / `cg_run.py` ChatGPT thumbnail automation, output `thumbnails_chatgpt\`
- **Do not touch:** `D:\clipro_v1.3_final`, `D:\ad`

### This repo
- `SKILL.md` — the SOP
- `NEXT_AGENT_PROMPT.md` — paste-ready prompt for the next agent
- `project_v1/` — script.json, edl.json, overlay.ass, sources.csv, title_description.md
- `tools/` — gen.py, spec.py, sents.py (edit/VO helpers from v1), thumb_make.py, chatgpt_thumbs.py

## Environment notes
- PC: Windows, AMD RX 580 (no NVENC → libx264, demucs on CPU), Python + Playwright + PIL installed.
- Secrets (ai33 key, GitHub token) live only in the agent's vault. Never commit keys.

## Open issues / next steps
- [ ] Pick v2 topic (see list above or new post-launch discoveries).
- [ ] Optional: user to choose final thumbnail for v1.
