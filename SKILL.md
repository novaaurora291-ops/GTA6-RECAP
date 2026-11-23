# GTA 6 Long-Form Recap Video — SOP (SKILL)

Standard Operating Procedure for producing a 5–8 minute "GTA 6 latest secrets / discoveries" countdown recap, rendered 1080p60. Any agent picking this up should follow this file top to bottom.

> Scope note: videos made with this SOP use other creators' gameplay captures. They are produced for the owner's **personal, offline viewing**. Do not upload them anywhere unless every clip is your own capture or licensed/permitted. Never strip a creator's watermark or branding; pick clean sources instead, and keep `sources.csv` credits for every clip.

---

## Multi-agent rules (MANDATORY — several agents work in parallel)

### R1. Topic locking
1. Before anything else, **pull/read the latest `HANDOVER.md`** from `main` (never trust a cached copy).
2. Pick a topic that is not `DONE` or `IN_PROGRESS` in the **Topic Locks** table and whose 10 items don't overlap any used/locked item.
3. **Immediately** add a row to Topic Locks: `IN_PROGRESS [<Agent Name/ID>]`, topic slug, start time (PKT, absolute date), and all 10 items. Commit + push **before** any research downloads, scripting or rendering.
4. Push conflict = someone else edited first. Re-pull, re-check for overlap, then retry. (Via GitHub contents API: send the file's current `sha`; a 409/422 means re-pull.) Never force-push.
5. Only the agent named in a lock may change that row. Update it to `DONE [<Agent>]` with the final folder path when finished, or `RELEASED [<Agent>]` if abandoned.
6. A lock older than 48 h with no update may be treated as stale — note it in HANDOVER.md before taking it over.

### R2. Clean final folder structure
- Each agent works only in its own folder: `D:\GTA6_Recap\<Language>\<topic_slug>\` (see R2a) (lowercase, hyphens, e.g. `gta6-hidden-missions`). Never write into another agent's folder.
- Working files go in subfolders during production (`src\`, `audio\`, `shots\`, `vo\`, `work\`).
- When the video is complete, the final folder must contain **only**:
  - `<topic_slug>_1080p60.mp4` — the final video (1080p, 60 fps)
  - `<topic_slug>_metadata.txt` — only: video titles (main + 2 alternates), description (with timestamps), tags, and thumbnail concepts + thumbnail file names
  - the thumbnail image file(s) referenced in the .txt (`thumb_*.jpg`)
- Everything else (sources, stems, shots, VO, scripts, EDL, `sources.csv`) is moved to `D:\GTA6_Recap\_archive\<topic_slug>\` or deleted. Keep `sources.csv` in the archive so clip credits are never lost.
- Verify with a directory listing before marking the lock `DONE`.

### R2a. Language-wise folders (PERMANENT, owner rule 2026-11-23)
- Every video is saved inside the main folder of its TARGET_LANGUAGE: `D:\GTA6_Recap\<Language>\<topic_slug>\`
  - `D:\GTA6_Recap\English\<topic_slug>\`
  - `D:\GTA6_Recap\Spanish\<topic_slug>\`
  - `D:\GTA6_Recap\Portuguese\<topic_slug>\`
  - Any new language gets its own main folder named in English with a capital first letter (`Hindi`, `French`, `German`, `Arabic`...). Create it if it does not exist.
- The topic folder inside it holds only the final 1080p60 `.mp4`, the metadata `.txt` and the 3 thumbnails (`thumb_*.jpg`), per R2.
- Non-English slugs may keep the iso suffix (e.g. `gta6-crazy-physics-pt`) so file names stay unique across languages.
- Work files still go to `D:\GTA6_Recap\_archive\<topic_slug>\` (archive is not split by language).
- In HANDOVER.md always write the full path including the language folder.

### R3. Auto-pilot / zero-confirmation (PERMANENT, owner rule 2026-11-23)
- Do not stop mid-job to ask the owner about small decisions or confirmations (shot swaps, source choice, voice pick, timings, file names, retries, tool errors, which thumbnail to recommend, cleanup). Make the smart decision yourself, log it with the reason in HANDOVER.md caveats, and carry the job through to the end (final folder + HANDOVER DONE + push).
- On a failure, fix or work around it and continue; only report it in the final message.
- The only stop points: the topic + 10-item OK in NEXT_AGENT_PROMPT step A, and anything that would break a hard rule (copyright/watermark rules, secrets, touching `D:\clipro_v1.3_final` / `D:\ad`, force-push, spending money).

---

## 0. Inputs and outputs
- **Input:** `TARGET_LANGUAGE` (default English, see 0.1), a topic (e.g. "10 craziest GTA 6 secrets"), a style reference video URL, a target length (default 6:00 ± 1:00).
- **Output folder (PC):** `D:\GTA6_Recap\<Language>\<topic_slug>\` (R2a, e.g. `D:\GTA6_Recap\English\gta6-hidden-missions\`) — final contents per R2 (mp4 + metadata .txt + thumbnails). Work files → `D:\GTA6_Recap\_archive\<topic_slug>\`.
- **Never touch** other folders on the PC (`D:\clipro_v1.3_final`, `D:\ad`).

## 0.1 TARGET_LANGUAGE (permanent parameter, default: English)
- Every job has a `TARGET_LANGUAGE` parameter. Default `English`. The owner sets it in the prompt (e.g. Spanish, Portuguese, Hindi, French).
- The whole video is produced natively in TARGET_LANGUAGE (written in it, not word-for-word machine translation): hook + script (`script.json` text), ai33.pro voiceover, on-screen captions / item number cards / location stamps (`overlay.ass`), ChatGPT thumbnail text (the prompt gives the exact words in TARGET_LANGUAGE and asks ChatGPT to spell them exactly, with accents), and the metadata .txt (titles, description, timestamp labels, tags, hashtags).
- Topic proposal message to the owner: topic, title and the 10 items in TARGET_LANGUAGE, each with a short Roman Urdu summary.
- Voice: English keeps Liam (`elevenlabs_TX3LPaxmHKxFdv7VOQHJ`, speed 1.05). Other languages: pick a natural native male voice for that language from the ai33 v3 voice library (prefer an ElevenLabs voice with that accent, multilingual model), test one short section first, then log the chosen voice_id + speed in HANDOVER.md.
- Pace: keep the reference rhythm. Spanish/Portuguese/French run longer than English, so trim words to keep each item 25-40 s; never push speed above 1.10.
- Proper names stay as in the game (Leonida, Vice City, Jason, Lucia, Pay 'n' Spray); everything else is localized. Caption fonts must support the language's characters and accents (Hindi: Nirmala UI / Noto Sans Devanagari).
- Whisper QA uses `--language <iso code>`; captions are timed from the VO word timings in that language.
- Folders/files for non-English jobs: `D:\GTA6_Recap\<Language>\<topic_slug>_<iso>\` (R2a; e.g. `Spanish\..._es`, `Portuguese\..._pt`) with `<topic_slug>_<iso>_1080p60.mp4`, `<topic_slug>_<iso>_metadata.txt`, `thumb_*.jpg`; work files to `D:\GTA6_Recap\_archive\<topic_slug>_<iso>\`. The Topic Locks row names the language.
- Topic dedupe applies across all languages: a topic DONE in one language is only redone in another language when the owner asks for a translated version.

## 1. Reference video analysis (15 min)
1. Pull the transcript of the reference (YouTube captions / analyze tool). Save to `reference/<id>.srt`.
2. Measure: hook length (s), words per minute, items count, average seconds per item, outro length.
3. Write `reference/style.md` with:
   - Hook formula (v1 reference: direct-address command in the first 2 s → stakes → promise → teaser that the best item is last, all ≤ 25 s).
   - Item formula: **claim → why it matters → where/how → payoff line → bridge** to the next item.
   - Pace: fast conversational American explainer, ~190–210 wpm.
   - Visual rhythm: a new shot every 2–4 s, B-roll always matches the line being spoken.

## 2. Topic research and verification
1. Search the newest discoveries (sort by date, only after the game's launch on 2026-11-19).
2. Candidate list of 12–15 items → keep the 10 strongest.
3. **Verify every item against at least 2 independent sources** (guide sites + a real gameplay video). Drop or soften any detail sources disagree on (v1 example: keypad code 2314 vs 3241 → code dropped from VO).
4. Order the countdown so the most shocking/visual item is #1 and the funniest/lightest opens at #10.
5. Record facts + source URLs in `brief.md`.

## 3. Script — zero-fluff hook writing
- Hook (≤ 25 s): open mid-action with a command or a shocking claim. No "hey guys", no channel intro, no "before we start".
- Each item 25–40 s, 80–130 words. One concrete location or action per item (region, building, time of day, trigger).
- Every sentence must earn its place: cut adjectives, filler, repeated facts.
- Bridges between items are ≤ 1 sentence ("But that's nothing compared to what's hiding in Capri…").
- Outro ≤ 15 s: one question to the viewer, nothing else.
- Store as `script.json`: `[{"id":"hook"|"item10".."item1"|"outro","title":..., "text":..., "location":...}]`.

## 4. Voiceover (crisp explainer style)
- Provider: ai33.pro (OpenSpeaker) API, header `xi-api-key`, host `api.ai33.pro`. **The key lives only in the agent's secure vault — never write it to the repo or the PC.**
- Voice: `elevenlabs_TX3LPaxmHKxFdv7VOQHJ` (Liam), speed **1.05**. One request per section (hook, each item, outro) so sections can be re-done independently.
- Request word-level timestamps; save `vo/<section>.mp3` + `vo/<section>.json`.
- QA: listen for mispronounced names (Leonida, Vespucci, Grassrivers). Fix with phonetic spelling in the text and regenerate that section only.

## 5. Gameplay sourcing (1080p/4K real gameplay)
- Platforms: YouTube first (best 4K60 availability), then Twitch VODs/clips and Kick VODs.
- Rules:
  - Uploaded **on/after 2026-11-19**, real retail gameplay only. **No trailers, no GTA 5, no mods, no fan renders, no AI video.**
  - Minimum 1080p; prefer 2160p60. Note res/fps in `sources.csv`.
  - Prefer clean captures (no facecam, no burned-in watermark/logo). If a source has a burned-in watermark, choose another source rather than removing it.
  - 2–3 sources per item so the edit has variety.
- Download with yt-dlp (`-f "bv*[height>=1080]+ba/b"`), keep only the needed ranges (`--download-sections`), store in `src/`.
- Log every clip: `item,url,channel,title,upload_date,source_res_fps,timestamps_used_s,audio` → `sources.csv`.

## 6. Framing cleanup (HUD / facecam / overlays)
- Crop-and-scale (`crop=…,scale=1920:1080:flags=lanczos`) to frame out the game HUD/minimap and any streamer facecam or chat overlay. Keep the crop ≥ 75 % of the frame so quality holds.
- Do not blur, inpaint or delogo creator watermarks (see scope note). Skip that source instead.
- Colour: light, uniform grade only (contrast +5 %, saturation +5 %) so all sources match. Note sources with heavy creator grades (v1: Dexter clip was purple-tinted).

## 7. AI audio separation (game SFX bed)
- Run **demucs** (`htdemucs`, `--two-stems=vocals`) on each source clip's audio; keep `no_vocals.wav` so streamer talk is removed and only game SFX/ambience remains. CPU mode works (PC GPU is an AMD RX 580, no CUDA).
- QA: run Whisper on the cleaned bed; target **0 speech segments**. If speech remains, re-run demucs with `--shifts 2` or drop that clip's audio.
- Music: original background track generated locally (Python synth) or a licensed royalty-free track. Never use copyrighted music.

## 8. Frame-accurate sync (edit)
- Build `edl.json`: one entry per shot `{section, src, in_s, out_s, start_on_timeline_s, zoom, highlight}`.
- Cut on VO word timestamps: a new shot starts on the first word of the sentence it illustrates; shots 2–4 s.
- Convert all sources to a 1920×1080, 60 fps CFR intermediate first (`fps=60` with `minterpolate` only if source is 30 fps; otherwise frame-double). Then concat → `timeline.mkv`.
- Overlays (`overlay.ass`): item number cards ("#7"), location lower-thirds, short captions for key words, highlight circles on the secret.
- Audio mix: VO 0 dB, SFX bed −18 dB (duck −6 dB under VO), music −24 dB. Master to **−14 LUFS integrated, true peak ≤ −1.0 dBTP**.

## 9. Export (1080p60)
```
ffmpeg -i timeline.mkv -i final_audio.wav -vf "ass=overlay.ass" \
  -c:v libx264 -preset slow -crf 17 -profile:v high -pix_fmt yuv420p -r 60 -g 120 \
  -maxrate 24M -bufsize 48M -c:a aac -b:a 320k -ar 48000 -movflags +faststart final.mp4
```
- (No NVENC on the current PC; use libx264. On an NVIDIA machine `h264_nvenc -preset p7 -cq 19` is fine.)
- 4K variant (optional): render the intermediate at 3840×2160 and scale overlays ×2.

## 10. QA checklist before delivery
- [ ] Duration 5:00–8:00, 1920×1080, 60 fps CFR, H.264 High, AAC 48 kHz.
- [ ] Loudness −14 LUFS ±1, TP ≤ −1.
- [ ] 8–12 frame contact sheet: no facecams, no HUD/minimap, no watermarks, captions readable.
- [ ] Whisper on final mix: only the narrator's voice.
- [ ] Every fact in VO matches `brief.md` sources.
- [ ] `sources.csv` complete.

## 11. Thumbnail + title + description
**Thumbnail rules (mandatory, owner 2026-11-22):**
- Thumbnails are made ONLY with ChatGPT in the PC's logged-in Chrome profile `D:\GTA6_Recap\chatgpt_browser` (Chrome CDP `127.0.0.1:9447`; start it with `open_browser.py` if it isn't running). Port 9333 belongs to another app: never touch it.
- Model: select **GPT 6 High** in ChatGPT's model picker before sending any thumbnail prompt. `tools/chatgpt_thumbs.py` tries to select it; if it can't confirm, it logs a warning and still makes the thumbnails (never stop for this).
- ONE chat for every thumbnail of every video: https://chatgpt.com/c/6b01df10-0660-83ec-9328-7a830e48f9f2 . Never open a new chat (no "New chat", no going to the chatgpt.com home page). Each new thumbnail is a new message in that same thread with its own gameplay frame attached.
- Run: `set THUMB_OUT=D:\GTA6_Recap\_archive\<topic_slug>\thumbs` `set THUMB_FRAMES=<folder with frame jpgs>` `set THUMB_JOBS=<jobs.json>` then `python tools\chatgpt_thumbs.py <name1> <name2> ...`. jobs.json = `{"name": ["frame.jpg", "scene + text prompt"]}`. Log goes to `<THUMB_OUT>\log.txt`.
- Copy the picked thumbnails into the final folder as `thumb_*.jpg`.
- Style: 1672×941 from ChatGPT (scale to 1280×720 if needed), one hero subject from real footage, ≤ 5 words, thick-outline condensed font, Vice City pink-orange sunset palette, palm trees, GTA VI style logo corner. Make 4–8 variations, recommend one.
- Title: number + curiosity gap, ≤ 70 chars (v1: "GTA 6's 10 Craziest Secrets Found So Far (#1 Starts With a UFO)").
- Description: 2-line hook, timestamps for every item, 8–10 hashtags, closing question.

## 12. Handover
1. Clean the final folder per R2 and list it.
2. Pull the latest `HANDOVER.md`, set your lock row to `DONE [<Agent>]` with the final folder path, add the 10 items to the used-topics list, note caveats. Push (re-pull on conflict).

## 13. Lessons learned - smooth, perfect videos (MANDATORY, read before every video)
Updated 2026-11-22 (gta6-insane-npc-ai). Every agent adds new lessons here, newest at the bottom.

### 13.1 Smoothness / no lag (owner rule: video must never lag)
- Sources: only real gameplay uploaded on/after 2026-11-19, download >=1080p and >=50fps (yt-dlp -f "bv*[height>=1080][fps>=50]+ba"). Never use 30fps sources in a 60fps timeline - they judder.
- Render the timeline once at a constant 60fps (`-r 60`, libx264 high 4.2, 18M, g=120). Never mix variable frame rate clips without `fps=60` in build_shots.
- No crops/zooms on low-res frames (spec.py: shots per sentence, no crops). Keep shot length >= 1.2s; cutting faster than that looks like stutter.
- Run `python tools/verify_video.py <mp4>` after every render. It writes verify.txt with: fps/duration, timestamp gaps >20ms, freezes >=0.5s (freezedetect), unique frames per second (mpdecimate). PASS = 0 gaps, no unintended freezes, every second >=40 unique frames. If any second fails, swap that shot's source/timestamp in spec.py and re-render only after fixing.
- Watch for source clips that are menus, text slides or paused screens (e.g. article-overlay videos): reject them in notes_sources.md before building the spec.

### 13.2 Audio
- Final mix loudnorm two-pass to -14 LUFS, TP -1.5. Game SFX bed via demucs (no_vocals) on used segments only; music = synth bed (music.py), never copyrighted music.
- VO: ai33 /v3/text-to-speech, Liam, speed 1.05. ai33 queue limit is 10 tasks: submit at most ~8 at once, retry 429 after 20s. Keep word timings (`vo/<id>.json`) for subtitle/shot sync.

### 13.3 Thumbnails (ChatGPT only, section 11)
- tools/chatgpt_thumbs.py must be run with job names as arguments (`python chatgpt_thumbs.py job1 job2 job3`), otherwise it does nothing and logs ALLDONE.
- Its wait loop can miss the generated image (logs "no image" even though ChatGPT made it). Then run `python tools/grab_thumbs.py` - it scrolls the same single thread and saves the newest generated images. Always check the *_fail.jpg screenshot before re-sending a prompt (don't waste generations).
- ensure_model cannot click the model switcher on the current UI; composer shows "High". Log it and continue (owner rule).
- Scale finals with ffmpeg `scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720` -> thumb_*.jpg. Never draw thumbnails with PIL.

### 13.4 PC / MCP gotchas
- PowerShell `$var` inside mcpcall JSON gets eaten: put logic in a .py/.ps1 file (write_file) and run it. Run anything >60s detached (Start-Process -WindowStyle Hidden) and poll a log file.
- write_file fails if the folder doesn't exist: create it first.
- Push files to the PC as one tar.gz via a short-lived download URL + `curl.exe` + `tar -xzf`.

### 13.5 Final delivery
- Final folder is D:\GTA6_Recap\<Language>\<slug>\ (R2a) and holds ONLY: <slug>.mp4 (1080p60), <slug>_metadata.txt, thumb_*.jpg. Move work/, src/, audio/, wav, timeline.mkv, scripts to D:\GTA6_Recap\_archive\<slug>\ before delivery.
- PC has no ffprobe (only ffmpeg in Python312\Scripts). verify_video.py uses ffmpeg only. Static menu/map shots can show 35-39 unique fps in verify - that is UI, not lag; real judder shows as gaps or many seconds under 40 on gameplay shots.

- 2026-11-23 (gta6-fast-money-methods): contact-sheet page 0 can mislead; a source flagged clean (BK1) had facecam throughout - check a full-size frame grid of every chosen source before render. ChatGPT model switcher locator timed out (GPT 6 High NOT VERIFIED, thumbs still made); chatgpt_thumbs logged 'no image' for 2 of 3, grab_thumbs.py recovered all.

- 2026-11-23 (gta6-police-ai-mechanics_es, first Spanish job): (1) gen.py overlay bug: Title/Kicker used `\move(-900,0,0,0,...)` with bottom-left (\an1) styles, which puts the anchor at y=0 so the item title + kicker were OFF-SCREEN (invisible). Fixed: `\move(-900,830,110,830,0,320)` (Title) and `\move(-700,740,110,740,0,300)` (Kicker); now also fixed in shared tools/gen.py (repo + D:\GTA6_Recap\tools, 2026-11-23); videos rendered with the old gen.py before this date may lack the #N item title/kicker; always check one rendered frame ~2 s after each #N card. (2) Spanish VO via ai33 v3: voice `elevenlabs_1p905cdbJ1e1JQxhFTGJ` (Rodrigo Zabú, Latin American, upbeat) at 1.05 = ~176 wpm, natural; Whisper es (small) clean. Write numbers the TTS must say as words ("911" -> "nueve uno uno", it read "911" as "nueve uno once") and map captions back to the digits; write "Lucía" with accent in the TTS text for pronunciation, show "LUCIA" in captions. Build captions from the script text aligned to the TTS word timings (difflib), not from the TTS transcript text. (3) Merge sentences shorter than ~1.4 s into the previous one before building the spec so no shot is under 1.2 s. (4) Avoid glyphs Arial Black lacks in overlay text (e.g. the arrow U+2192); use a middle dot. Accents and inverted marks render fine. (5) HUD crop `crop=[0.14,0.07,0.80,0.80]` frames out the GTA 6 minimap, wanted stars and corner channel badges (a GPS arrow can still peek in); keep the full frame (fx crop None) only where the HUD is the point (stars, minimap, red-blue edge glow). HDR (bt2020/PQ) sources need fx hdr. (6) yt-dlp: two 4K uploads stalled at 0 bytes on f299 (1080p60 avc1) with -N 4 - kill and retry with `bv*[height=1080][fps>=50][vcodec^=vp]+ba`. (7) To review frames from the sandbox, base64 the jpg on the PC in chunks via start_process and decode locally; build a per-shot middle-frame contact sheet (work/shotsheet.py) after build_shots and fix dark/overexposed/overlay shots before the final render. (8) In PowerShell scripts never reuse a variable name differing only by case ($f vs $F) - they are the same variable.

- 2026-11-23 (gta6-secret-weapons, English): (1) Check `upload_date` in every source's info.json before building the spec: IDs taken from guide sites bypass the yt-dlp `--dateafter` search filter (a Robbin Rams video turned out to be 2026-11-18 and had to be swapped out after the first build). (2) Creator stickers/emoji/arrows can appear for only 2-3 s inside an otherwise clean guide video (Aloo pc conspiracist clip); the 30-frame source grid can miss them, the per-shot middle-frame sheet (shotsheet.py) caught one - always run it before the final render. (3) Static UI shots (a computer login screen, weapon-wheel/stat cards) make verify_video report seconds under 40 unique fps; replace them with moving gameplay rather than accepting CHECK. (4) The 'Number N.' opener is often only 1.1-1.3 s, so the shot under it is shorter than 1.2 s; sents.py now also merges a short FIRST sentence into the next one (in the archive work copy). (5) Start-Process -RedirectStandardOutput with a relative path resolves against the current PowerShell location, not -WorkingDirectory: always pass absolute log paths. (6) chatgpt_thumbs.py logged 'no image' for all 3 jobs again (each wait costs ~6.5 min) although ChatGPT made every image; grab_thumbs.py <out> newest..oldest recovered all three. (8) verify_video can flag a different borderline second (e.g. 39 unique fps) after an unrelated re-render; static store/menu source segments (mpdecimate on 1-2 s of the source shows it) need swapping even with the 1.0-1.06 zoom. (7) The Hark analyze_video transcript tool rate-limits (429) after a few calls; yt-dlp --write-auto-subs on the PC is slow in parallel. Pull transcripts only for the 4-6 videos whose facts the VO depends on.

- 2026-11-23 (gta6-map-mysteries-es): (1) ai33 via curl: `-F text=...` silently truncates the text at the first ';' (curl reads it as a field attribute) - send text with `--form-string`, and compare every VO duration with its word count (~176 wpm). `with_transcript=true` on /v3/text-to-speech returns `metadata.json_url` with word timings. (2) When copying the previous job's scripts into a new archive, copy FIRST, then upload your new scripts, and grep every copied script for the old slug/path (search.py, shotsheet.py, qa.py have hard-coded chdir/output paths). (3) Several agents share the single ChatGPT thread: chatgpt_thumbs.py can save ANOTHER agent's newest image under your job name, or log 'no image' while yours lands later. Always grab ~8 newest with grab_thumbs.py, preview them side by side and pick yours by the exact on-image text before scaling to thumb_*.jpg. (4) After QA, replace single shots without redoing the whole SFX bed: delete those shots and re-demucs only them (work/sfxfix.py <shot names>), then build_shots + assemble. (5) verify_video low seconds: static book pages, maps, held photos and dense green fog read 29-39 unique fps; low-motion underwater/photo-on-wall shots read 23-26 - swap those for moving shots. Sources with a burned-in channel name across the frame (e.g. RUSH PLAY) are rejected.

- 2026-11-23 (gta6-insane-car-details, English): (1) SHARED PC: NEVER kill processes by name (no `taskkill /IM yt-dlp.exe`, no `Stop-Process -Name`) - other agents run the same tools at the same time. Kill only PIDs you started yourself (record the PID from Start-Process -PassThru; to stop a job, walk its child tree by ParentProcessId from your own PID). An earlier name-kill of all yt-dlp processes may have interrupted another agent's download. (2) Never run two downloaders on the same output files (two yt-dlp jobs writing the same src\X.mp4 / .part corrupt each other); one job per file, wait or kill only your own PID before retrying. (3) chatgpt_thumbs.py can 'save' a stale image: when a job logs 'saved' only ~10 s after 'sent' with the same byte size as the previous job, it grabbed the old image - rename it *_stale and recover the real one later. grab_thumbs.py may not see the newest images because the thread is scrolled up; scroll every scrollable element to the bottom first (archive copy work\grab_b.py), then grab. The single chat is shared by all agents (other topics' images sit between yours): open every grabbed image before using it. (4) verify_video: a shot whose ss+dur runs past the source end freezes on the last frame (G7 41 s in a 43 s clip); static UI shots under 40 unique fps can be fixed without losing the UI by widening the Ken Burns zoom to 1.0-1.15 (>=2 px per frame of scale change).

- 2026-11-23 (gta6-fast-money-es, translated version of a DONE English job): (1) Reuse without copying GBs: `New-Item -ItemType HardLink` the old job's src\*.mp4 into your own archive src\ (same D: volume, instant, the old archive stays untouched; only read them). (2) Auto-map the old edl.json onto the new language's sentences by time fraction (each old shot goes to the new sentence covering its midpoint; empty sentences borrow the previous shot +4 s; drop shots so none is under 1.4 s) - a full 101-shot Spanish edit in one pass, then fix only what the shot sheet/verify flag. (3) PowerShell variable names are case-insensitive: `foreach($f in ...)` overwrites `$F` (the final-folder path) - use distinct names like $FINAL. (4) Captions with digits from a words-only TTS script: collapse Spanish number-word runs to digits after alignment (`dos mil quinientos dolares` -> `$2,500`; convert 'uno' only after 'numero'/'capitulo'), so the TTS text never needs digits.

- 2026-11-23 (gta6-wtf-funny-moments, Hark takeover): (1) build_segs skips any existing shot file, including 0-byte leftovers of an interrupted run; the concat demuxer then silently stops at the broken file (render was 2:31 instead of 5:50 and verify still PASSED). Before assemble, check every shots/*.mkv is >0 bytes and the timeline duration equals edl total. (2) Shot files come out ~0.05 s shorter than their EDL dur; write `duration <dur>` after each `file` line in concat.txt so cuts, VO and #N cards stay on EDL time (otherwise ~2.6 s drift by the outro and -shortest cuts the outro VO). (3) loudnorm TP=-1.5 on the wav ends at about -0.2 dBTP after AAC 320k; use TP=-3 in the final loudnorm (gives -1.8 dBTP, -14.5 LUFS). (4) The ChatGPT thread DOM only keeps the last ~3 generated images, so chatgpt_thumbs' image counter stays at 3 and logs 'no image' although the image was made; right after it, fetch the last generated <img> elements in DOM order and confirm by their exact text (other agents post in the same chat) before saving. (5) If an archive subfolder becomes ACL-locked (Access denied; takeown is blocked), rebuild the mix from mix.wav by subtracting the old timeline's game audio (volume=-1) and adding the new one instead of regenerating VO.

- 2026-11-23 (gta6-insane-npc-ai-es): (1) start_process with a timeout KILLS the script when the timeout hits (fin.ps1 died silently mid-ebur128) - launch every final/cleanup step detached via work\launch.ps1 too. (2) Auto-mapped shots inherit the old job's flaws: creator arrows (W1 105/109) and blurry/static menus survived from the English edit - always run the per-shot sheet on the new edit, and grab 3-4 full frames across the verify-flagged seconds before swapping (a 'new' timestamp RB5 1208 was another static menu). (3) Menu/UI sources (W3) must be fx crop None, the standard HUD crop cuts the menu text.
