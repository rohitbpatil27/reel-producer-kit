---
name: reel-producer
description: Portable dual-engine vertical video production standard (DaVinci Resolve Studio + Free FFmpeg fallback) for 9:16 Instagram Reels and YouTube Shorts (30fps & 60fps). Covers retake/stammer pruning, cross-lighting color calibration, 4K->1080p macro cutaways, Instagram safe-zone subtitles, DirectWrite regional badges, -14.5 LUFS audio mixing, and 100-point automated QA.
---

# Reel Producer Standard

This skill guides an AI agent through editing, color-matching, packaging, and quality-auditing vertical `1080x1920` (`9:16`) Reels and Shorts for any client or creator.

## 0. First Run: Check Engine & Load Client Profile

Before running edits on any workstation:
1. Run `python <skill_dir>/scripts/preflight_check.py` to detect:
   - OS (`Windows` / `macOS` / `Linux`), `ffmpeg` + `ffprobe`, `Pillow`, system UI fonts, headless Chrome/Edge (for complex regional scripts like Kannada/Hindi/Tamil/Telugu/Arabic), and **DaVinci Resolve Studio Scripting API**.
   - **Dual-Engine Rule:** If DaVinci Resolve Studio Scripting connects, build an editable multi-track Resolve timeline (`Engine 1`). If Resolve Free or headless Linux/Mac without Resolve Studio is used, execute cleanly through `scripts/ffmpeg_assemble.py` (`Engine 2` — see [references/ffmpeg_fallback_guide.md](references/ffmpeg_fallback_guide.md)).
2. Check the working project for `client_profile.yaml` (copy from `templates/client_profile.yaml` when onboarding a new client) and choose one of the three archetypes in [references/style_archetypes.md](references/style_archetypes.md):
   - `clinical_30fps` (doctors, experts, education, coaches)
   - `retail_30fps` (tailoring, menswear, jewelry, lookbooks, showrooms)
   - `editorial_60fps` (bridal makeup artists, salons, luxury fashion/events)

---

## 1. Canvas & Meta Instagram Reels Safe-Zone Geometry (`1080 x 1920`)

Never place headlines, subtitles, or faces where mobile app UI covers them:

| UI Zone | Safe Margin | Pixel Coordinates | What Occupies It on Instagram |
| :--- | :--- | :--- | :--- |
| **Top App Bar** | `0 – 269 px` (`14%`) | `Y = 0 .. 269` | Reels title, Search, Camera icons |
| **Upper Graphics Zone** | `270 – 420 px` | `Y = 270 .. 420` | Optional chapter/hook badges (clear of top UI & speaker crown) |
| **1:1 Profile Grid Safe Box** | `420 – 1500 px` | `Y = 420 .. 1500` | Square profile grid crop center for Cover Thumbnails (keep eyes & titles inside) |
| **Subtitle Sweet Spot** | `1190 – 1390 px` | Center `Y ~ 1270` (`Resolve ST1 Y = 386`) | Clears chin/chest AND stays safely above `@username` & bottom action bar |
| **Bottom Caption/Handle** | `1430 – 1920 px` (`25–35%`) | `Y = 1430 .. 1920` (conservative `1248`) | Profile avatar, `@handle`, caption text, audio ticker, progress bar |
| **Right Action Column** | `227 x 768 px` | `X = 853 .. 1080`, `Y = 1152 .. 1920` | Like, Comment, Share, Save, Audio pill |

Verify every layout visually using `scripts/preview_ig_safe_zone.py --frame <sample.jpg> --out <check.jpg> --handle <client_handle>`.

---

## 2. Master Encoding Targets (`30 fps` vs `60 fps` Ingestion Standard)

Never upload raw `4K` files directly to Instagram — Meta's server encoder softens 4K aggressively and shifts skin tones if Rec.709 color metadata is omitted.

| Setting | `clinical_30fps` / `retail_30fps` | `editorial_60fps` |
| :--- | :--- | :--- |
| **Resolution** | `1080 x 1920` (`SAR 1:1`, Lanczos downsample from 4K) | `1080 x 1920` (`SAR 1:1`, Lanczos downsample from 4K) |
| **Frame Rate** | `30.0 fps CFR` (`-r 30`) | `60.0 fps CFR` (`-r 60`, keep native 60fps phone shoots intact) |
| **Codec / Profile** | `libx264` `High@L4.1`, `-preset slow`, `-crf 16`, `-maxrate 10M` | `libx264` `High@L4.2`, `-preset slow`, `-crf 15`, `-maxrate 12M` |
| **Pixel / Color** | `yuv420p`, `bt709` primaries/trc/colorspace, `tv` range | `yuv420p`, `bt709` primaries/trc/colorspace, `tv` range |
| **Audio** | `AAC-LC Stereo`, `48 kHz`, `256 kbps`, `-14.5 LUFS`, `<= -1.0 dBTP` (`loudnorm=TP=-1.5`) | `AAC-LC Stereo`, `48 kHz`, `256 kbps`, `-14.5 LUFS`, `<= -1.0 dBTP` (`loudnorm=TP=-1.5`) |

Run `scripts/export_ig_master.py --fps <30|60> --out <Downloads/Client_FINAL.mp4>` (or pass `--input <precut.mp4>` in FFmpeg mode).

---

## 3. Color Uniformity & Camera Gotchas (Mandatory Checks)

1. **PC Full-Range vs. TV-Range Clip Mismatch (`yuvj420p` vs `yuv420p`):**
   - Many iPhone close-up/prep clips or mixed screen recordings encode in **full range (`yuvj420p`)**, while primary camera clips use **TV range (`yuv420p`)**. Mixing them causes severe black crushing or brightness pops across cuts.
   - Normalize every `yuvj420p` input cleanly during ingest/pre-grade with FFmpeg: `scale=in_range=full:out_range=tv:w=1080:h=1920:flags=lanczos`.
2. **Cross-Location Skin Tone Parity:**
   - Measure luma/chroma differences across rooms (e.g., cool grey white-wall bounce vs. warm tungsten interior vs. amber/orange outdoor courtyard).
   - Pick the **best skin-true interior clip as the reference anchor**, build a matching **6-tile contact sheet across all clips**, and balance midtones/highlights/saturation (`colorbalance` + `eq`) until skin tone, eye makeup, and fabric hues transition seamlessly without brightness jumps.
3. **Fake `120 tbr` Phone Files:**
   - Phone B-roll clips sometimes report `120/1 fps` container tags while actually holding only `~30 fps` unique frames. Always probe actual frame counts (`ffprobe -count_frames`) before applying `setpts` slow-motion, or `3x` slow-down will cause visibly stepped duplicate frames.
4. **Pure Lanczos 4K Macro Crops:**
   - When shooting vertical `2160x3840` (4K portrait), extract crystal-clear tight macro cutaways (`1440x2560` cropped directly around eyes, jewelry, or fabric selvedge -> downsampled `1080x1920` via `Lanczos`) for razor-sharp cut contrast instead of digitally zooming a 1080p source.
5. **Showroom Harsh LED Neutral-Daylight CDL (`SetCDL`):**
   - When indoor showroom overhead LEDs cast warm/amber spotlight glare on the speaker's face and light-colored shirts, apply `Slope: "0.91 0.97 1.06"`, `Offset: "-0.01 -0.01 0.00"`, `Power: "1.04 1.01 0.98"`, `Saturation: "0.90"` across all speaker `V1` clips.

---

## 4. Pacing, Editing & Audio Craft

1. **Zero-Delay Hook Onset (`<= 0.10s`):** Trim initial camera settle / deep breath down to `0–2 frames` so motion or clear speech lands on frame 1.
2. **Retake, Stammer, High-Pitch Ending & Completeness Discipline (Talking Heads):**
   - Inspect sentence joins at high resolution and actually audition short trimmed WAV slices around tricky cuts or foreign/technical pronunciation fixes. For Kannada/regional transcription, use `gemini-3.8-flash` (avoid `gemini-3.5-flash-lite`, which skips Indic words).
   - Cut false starts AND redundant two-take restatements where the speaker repeats the exact same point twice. Keep gaps between clauses `<= 0.25s`.
   - **High-Pitch Ending & Smoothness EQ:** For speakers new to camera who end sentences at a sharp/high pitch, apply warm high-mid EQ (`equalizer=f=3600:width_type=q:width=1.0:g=-2.8,highshelf=f=6500:g=-2.0`) and `20–25ms` audio micro-fades (`afade`) at take boundaries.
   - **Post-Edit Completeness Audit:** After micro-trimming internal stammers, run a `gemini-3.8-flash` completeness audit on the assembled mix to catch and restore any clipped word onsets (`0.10–0.25s`) before final export.
   - Use **Alternating Camera Punch-Ins** (`1.170x` wide vs `1.320x` chest/eye emphasis) on Track `V1`, or bridge body shifts with `4.0–4.7s` `V2` B-roll/HyperFrames starting `20–30 frames` before the cut. When the presenter demonstrates fabrics/products on a counter in the lower third, use `1.07x` wide or `1.17x` with `Tilt = +140` to keep both presenter and counter in frame, and zoom macro fabric hooks/B-roll to `1.44x–1.50x`.
3. **Zero-Shake B-Roll, Stabilization & Smooth Transitions:**
   - Run 2-pass FFmpeg `vidstabdetect` (`shakiness=8:accuracy=15`) + `vidstabtransform` (`smoothing=22:zoom=4:optzoom=1:interpol=bicubic`, using `cwd` + relative `.trf` filename on Windows) on handheld/gimbal clips so every shot is tripod-steady.
   - For voiceover-only / fast-cut reels (`30–35s` target for high 3s hold + completion), chain `0.25s` smooth `xfade` transitions (`fade`, `smoothleft`, `dissolve`) between stabilized + AI clips, and align brand visuals (e.g., *Raymond*, *Siyaram*) to exact spoken word timestamps.
   - Animate static AI/product images only with 2x-supersampled subpixel affine ease-out (`1.00x -> 1.07x`) and keep DaVinci `DynamicZoomEase = 0` (never use integer `zoompan`). For menswear/retail fabric reels, pair `[Real Counter Fabric Roll (2.6–3.0s) -> Swatch-Matched AI Lookbook (3.0–3.5s)]` into one composite `V2` clip.
   - Never freeze a screenshot of the speaker on `V2` while their voice keeps talking.
4. **Audio Mixing (`-14.5 LUFS` Mobile Punch):**
   - Apply Voice Isolation (`35%` on clean lavalier/voiceover takes to preserve natural vocal timbre without robotic artifacts; up to `75%` only for noisy rooms) on speech `A1`. Verify ending takes so the main presenter's real voice is preserved.
   - Keep music `A2` **10–13 dB below dialogue** (`~ -17.5 LUFS` raw stem before `-14.5 LUFS` mix normalization so music settles around `-24 to -26 dB` rather than becoming inaudible `-32 LUFS` mush), carved at `2.4 kHz` (`-3 dB`) with `highpass=f=90`.
   - On `editorial_60fps` music montages, trim video cuts directly to measured musical onset/slam beats (verified via waveform transient peaks) and fade out cleanly over a dedicated closing studio card.

---

## 5. Subtitles, Badges & Regional Typography

1. **Subtitle Safe-Width Law:**
   - Either use **clean single-line chunks (`<= 19 chars`, `2–4 words`)** for fast retail/pacing OR compact **2-line chunks (`<= 18 chars/line`, hard ceiling `20 chars`)** for clinical explanations.
   - **DaVinci Native `ST1` Track Styling (`Size=25, X=540, Y=386, --bg`):** Never call `SetProperty` on Resolve `ST1` items (crashes Resolve IPC). Patch exported `.drt` XML safely via `scripts/st1_style_drt.py` and re-import. Add `tl.AddTrack("subtitle")` BEFORE appending `.srt`.
   - When spoken audio is in a regional language (Kannada, Hindi, Tamil, Telugu, etc.), render `ST1` subtitles in crisp conversational English (with strategic color tags: Gold `#FFD700`, Cyan `#00E5FF`, Coral `#FF4B4B`) unless single-language local is requested.
2. **Kinetic Motion Overlays (`HyperFrames 0.9.97` + GSAP) & Regional Typography (`Chrome DirectWrite`):**
   - Prefer `scripts/render_motion_overlays.py --spec motion_spec.json --out-mov motion_overlays.mov` to render **GSAP-animated transparent ProRes 4444 (`.mov` alpha) overlays** (staggered multi-property `expo.out`/`back.out` entrances, gold shimmer sweeps, crisp exits, optional subtle 35mm film grain) instead of flat static PNGs.
   - Pillow breaks complex Indic conjuncts (*ottaksharas* / *matras*). Render non-Latin text using Headless Chrome/Edge / HyperFrames DirectWrite over transparent backgrounds (`ProRes 4444 .mov` or native `.png` stills — never QuickTime PNG MOVs).
3. **Anti-Cookie-Cutter & Counter-Tag Placement Rule:**
   - Match badge aesthetics (or omit badges cleanly with `badge_mode = none`) per client archetype in [references/style_archetypes.md](references/style_archetypes.md). Luxury beauty/bridal showcases keep `100%` unobstructed borderless beauty frames during shots and reserve branding for the clean closing outro card.
   - For **Atelier / menswear counter tags** over talking-head shots, place tags in the **lower-middle counter/waist zone (`Y ≈ 1075–1290 px`, `Tilt = -850` to `-1065` from a `top: 225px` base)** so they sit cleanly below the speaker's face and above `ST1` subtitles (`Y = 386`), and keep `ST1` cues focused on key hooks, bases, benefits, and CTA lines rather than duplicating B-roll tag lists.

---

## 6. Cover Thumbnails, Bilingual SEO Captions & Mandatory QA Gate

1. **Cover Thumbnails (`1080x1920`, `1:1` & `3:4` Grid Safe):**
   - Follow niche benchmarks ([references/benchmarks_playbook.md](references/benchmarks_playbook.md)): avoid clunky rectangular banner boxes, noisy stickers, tiny corner logos, and dull dark fabric-only covers. Prefer vibrant 3-panel editorial lookbook triptychs (with unobstructed faces and `Y = 1020..1400` lower-center typography inside `Y = 420..1500`).
2. **Bilingual / Niche SEO Captions:**
   - Use `ig-bilingual-seo` (or `ig-caption` + `ig-human` if installed): lead Line 1 (`<= 125 chars`) with a concrete keyword + hook, crisp English + regional paragraph if bilingual (avoiding zero-width non-joiners `\u200c`/`\u200b` in Indic text, using contractions & varied sentence lengths for `detect.py >= 70 PASS`), **one clear CTA**, and `<= 3` targeted niche hashtags (zero `#fyp`/`#viral` walls).
3. **Mandatory Self-Audit Before Delivery (`RPQI >= 95`):**
   - Run `scripts/audit_and_rate_reel.py` (`--mode resolve` or `--mode file --video <final.mp4> --archetype <archetype>`).
   - Extract and visually inspect a **cut-boundary contact sheet** + **`preview_ig_safe_zone.py`** mockup, and **listen** to the final rendered audio track (`mp3` extract) before delivering to the client.
   - *Resolve Export Cleanup Rule:* Always call `tl.ClearMarkInOut()` and restore `SelectAllFrames=True` after partial test-frame renders.
   - *Resolve Scripting & FFmpeg 9.1+ Hygiene:*
     - Set `proj.SetSetting("timelineFrameRate", "30")` and `1080x1920` **before** importing audio or creating a timeline (prevents 24fps audio duration scaling).
     - Use non-sequential filenames (`ov_a_hook.png`, `ov_b_crowd.png`) when importing overlays so Resolve's Image Sequence detector never groups them, or render exact-duration ProRes 4444 alpha `.mov` overlays (`prores_ks -profile:v 4444 -pix_fmt yuva444p10le`, never QuickTime PNG `-c:v png`) for frame-exact `V2`/`V3` placement.
     - Use `-fps_mode cfr` on FFmpeg 9.1+ (`-vsync` was removed), `TP=-1.5` in single-pass `loudnorm` so AAC inter-sample peaks stay `<= -1.0 dBTP`, and `stderr=subprocess.DEVNULL` when piping raw frames into FFmpeg from Python.
     - **Subtitle `Stroke = 0` + Background Box Delivery (`Burn into video` Rule):** Keep `ST1` enabled in Resolve with **Background Box ON (`--bg`) and `Stroke = 0`** (`Size = 25–26, X = 540, Y = 386–400`). Always export directly from Resolve with explicit format/codec and burned-in subtitles: via script, call `proj.SetCurrentRenderFormatAndCodec('mp4', 'H264')` and set `'ExportSubtitle': True, 'SubtitleFormat': 'BurnIn'` (or in Resolve Deliver UI: **Format: MP4, Codec: H.264, Subtitle Settings -> Export Subtitle -> Burn into video**). **Never** fall back to burning an older disk `.srt` file via FFmpeg when live `ST1` has been edited/trimmed in Resolve (FFmpeg `libass` causes oversized fonts and A/V subtitle drift). Only use FFmpeg `.ass` (`BorderStyle=4, Outline=0, Shadow=0, MarginV=386`) when building a pure FFmpeg pipeline with no Resolve `ST1` track.
     - **No Premature Exports:** Never run `export_ig_master.py` during iterative timeline reviews until the user explicitly confirms `"final"`.
     - **Product B-Roll & AI Video Hygiene:** When labeling skincare bottles, generate labels from scratch in `image-generator` or use `mix-blend-mode: multiply` silkscreen ink (never opaque white patches or naive HTML/SVG diagram cards). For `720x1280` `24fps` AI videos, extract only applicable segments, place video-only (`mediaType: 1`), crop bottom-right watermarks (`ZoomX/Y = 1.38`, `Pan = 30`, `Tilt = -35`), and use retention SFX every `3–5s` (`pop_ui_soft.wav`, `click.mp3`, `water-drip.mp3`, or synthesized `laser_toning_pulse.wav`) instead of generic whooshes.
     - **VFR Phone Conform & Visual Eye-Contact Scan:** Always check `avg_frame_rate` vs `r_frame_rate` on raw smartphone footage; if VFR, conform to strict `30.0 fps` CFR (`raw_cfr.mp4`) before assembly to prevent A/V lip-sync drift. Visually scan take tails to trim out post-sentence look-downs/smiles.
     - **Skin-vs-Wood Separation CDL:** When warm LEDs + wooden paneling make skin and background look flat/matte/same-color, apply `SetCDL` (`Slope: "0.96 0.99 1.05"`, `Offset: "-0.015 -0.015 -0.012"`, `Power: "1.03 1.02 1.00"`, `Saturation: "1.04"`).
     - **Kannada-First Hook Card & Cover Thumbnails:** Use a warm cream `0–5s` hook card (`MITRA CLINIC` tracked header + bold Kannada hook). For cover thumbnails, **never AI-generate or alter a real doctor's face** (features drift) — composite an **official untouched real portrait photo** inside a gold-rimmed badge onto a **no-person** studio backdrop with topic props and local landmark (e.g., Gol Gumbaz for Vijayapura). Use cached **`Noto Sans Kannada` (`700/900`, `letter-spacing: 0`, `line-height: 1.18–1.20`)** instead of `Nirmala UI` to eliminate awkward inter-line Kannada gaps, and verify both `9:16` and `1:1` (`crop=1080:1080:0:420`) center safe zones.
     - **Headless-Chrome Regional Badge Race-Condition Guard:** Never overwrite a single `badge.html` inside a loop when invoking `chrome.exe --headless=new --screenshot` (produces identical MD5s across all PNGs). Render each badge from its own HTML file with an isolated `--user-data-dir` via synchronous Python `subprocess.run(..., check=True)`, assert unique MD5 hashes, inspect a contact sheet, and purge stale MediaPool badge clips before re-importing.
     - **Resolve `ST1` Placement & Contiguous `V1` Verification:** Never append `.srt` onto an already-populated timeline (Resolve ignores `recordFrame: 108000` and dumps subtitles at `tl.GetEndFrame()`). Always call `tl.AddTrack("subtitle")` and append `.srt` **first** on an empty timeline, name the styled `.drt` cleanly + call `tl.SetName(...)` after import, verify `st1[0].GetStart() == 108000`, and verify zero 1-frame `V1` gaps (`v1[i].GetEnd() == v1[i+1].GetStart()`).
     - **Gemini/Veo Watermark Pre-Crop (`720x1280 @ 24fps`):** Pre-crop AI B-roll clips cleanly to `crop=iw*0.80:ih*0.80:iw*0.05:0,scale=1080:1920:flags=lanczos,fps=30 -an` (removes bottom-right sparkle logo and strips AI audio) and visually inspect 1 cropped frame per clip before placing on `V2`.
     - **Non-AI Editorial Infographic Standard (`4:5`, `1080x1350`):** For clinic recap/milestone graphics, use native `4:5` (`1080x1350`) feed sizing, warm editorial ivory (`#F7F5F0`), charcoal ink, restrained brass/gold accent, hairline rules, and value-first patient outcomes (returning %, conditions cleared) — avoid dark-glass glowing bento dashboards and vanity charts.
     - **Dual-Speaker Voiceover Audit:** Always extract and listen to trimmed `.mp3` slices of opening and ending takes before final delivery to ensure director/prompt voices never leak into the narrator's `A1` track.
     - **Color, Scrim & AI Contrast B-Roll:** Use `BRIGHT_START_GRADE` (`brightness=0.06`, `contrast=1.06`) on dark opening hooks with a light `.hook-wrap` scrim (`rgba(16,14,12,0.26)` -> `0.04`), tame oversaturated red velvet/fabrics (`saturation=0.82`, `colorbalance=rs=-0.05:rh=-0.05:bs=0.02`), and animate AI B-roll stills with **64-bit float sub-pixel `LANCZOS` resampling** (`2x` upscale + `0.45px` `GaussianBlur` anti-moiré pre-filter + `box=(x0,y0,x1,y1)` piped to `ffmpeg rawvideo`) — **NEVER use FFmpeg `zoompan` on fine textures or with `-loop 1`** (integer rounding causes shimmer/jitter; `-loop 1` stalls on frame 0).
     - **Mutually Exclusive Badges & Subtitles:** Never stack HyperFrames badges/hook/endcard and subtitles simultaneously—show badges for `2.8–3.2s` with zero subtitles, then display subtitles after the badge exits.
     - **Impromptu Multi-Take Editing:** Strip director prompts/retakes via `silencedetect` while preserving **full unclipped sentence tails**, cut `V1`/`A1` frame-exactly with alternating `1.000x` / `1.150x` (`0ms` lip-sync drift), and layer `V2` macro product/fabric cutaways.
- **MANDATORY POST-EDIT `/10` REEL SCORECARD & RE-EDIT GATE:**
  Before delivering any edited Reel, score it out of `10` across all 7 dimensions and **re-edit immediately if any category scores `< 8.0/10`**:
  1. **Hook & 3-Second Attention (`/10`)** — Visual pattern-interrupt + stakes in `0.0–3.0s`.
  2. **Story, Flow & Pacing (`/10`)** — Zero duplicate takes, tight problem → proof → CTA arc.
  3. **Audio & Speech Cleanliness (`/10`)** — Zero stammers/dead-air `>0.4s`, zero *kirik* SFX, `-14 ± 2 LUFS`.
  4. **Visuals & B-Roll Sync (`/10`)** — Real close-up proof + jitter-free 64-bit float `LANCZOS` cutaways synced to speech.
  5. **Badges, Typography & Safe Zones (`/10`)** — Single focal point (no competing badge/subtitle overlap), `BRAND_GUIDE.md` restraint, IG safe-zone clearance.
  6. **CTA & DM-Share Potential (`/10`)** — Clear single action + relatable share trigger.
  7. **Technical Reels Compliance (`/10`)** — `1080x1920`, `30fps` CFR, `bt709`, `<= 10 Mbps` cap, `check.py --platform reels` (`failed: 0`).
- **2025/2026 Instagram Reels Guidelines (Mosseri & Meta Specs):** Prioritize Watch Time / 3s Skip Rate (`1.5–3s` visual cuts) and **Sends per Reach (DM Shares)**; keep top **14%** (`269 px`), bottom **22%–35%** (`420–672 px`), and right **8%** (`80 px`) clear (`MarginL=80, MarginR=80, MarginV=420` on ASS burns); cap H.264 upload at `-maxrate 10M -bufsize 20M` (`bt709`, `30fps` CFR) to prevent IG re-compression blur; zero third-party watermarks.
