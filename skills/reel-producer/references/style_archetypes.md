# Editorial Style Archetypes (Pick or Blend per Client)

Use this reference to configure any new client cleanly via `templates/client_profile.yaml`. Never apply one cookie-cutter visual template across different industries.

---

## Archetype 1: `clinical_30fps` — Healthcare, Dermatologists, Experts & Educators
**Goal:** Maximum watch-through retention, crystal vocal authority, accurate medical visuals, zero slop.

- **Timeline & Mastering:** `1080x1920 @ 30.0 fps CFR`, `High@L4.1`, `CRF 16`, `maxrate 10M`, `-14.5 LUFS`.
- **A-Roll Framing (`V1`):** Alternating statement-boundary punch-ins (`1.170x` Wide / `1.320x` Punch-In).
- **Editorial Discipline:**
  - Ruthless elimination of `"uhh"` fillers, trailing breaths (`>0.25s`), false starts, and synonym restatements.
  - Strictly match doctor/expert persona and authentic gear in B-roll (e.g., cordless handheld dermatoscope, matte studio attire, DSLR lifestyle product photography instead of glossy CGI renders).
  - Never inject unmentioned prescription/drug names into subtitles or captions (**Spoken Fidelity Law**).
- **Subtitles & Badges:**
  - Native `ST1` `.srt` (`Size=25, X=540, Y=386`, `<=18 chars/line`, max 2 lines) with HTML accent emphasis (`#FFD700`, `#00E5FF`, `#FF4B4B`).
  - `badge_mode = none` on clean English talking heads; minimal translucent frosted card (`border-radius: 999px`) or dark glass single-line regional header (`top: 220..365 px`) when translating regional speech.
- **Audio:** Fairlight Voice Isolation `75%`, music ducked `-12 dB` relative to dialogue (`~ -25 dB` final mix) with `2.4 kHz` vocal clarity dip, soft UI/whoosh SFX (`-15 dBFS`) at cutaway enters.

---

## Archetype 2: `retail_30fps` — Menswear, Tailoring, Jewellery & Showroom Lookbooks
**Goal:** Showcase rich authentic colors, garment texture, fit transformation, and store trust.

- **Timeline & Mastering:** `1080x1920 @ 30.0 fps CFR`, `High@L4.1`, `CRF 16`, `maxrate 10M`, `-14.5 LUFS`.
- **Color Truth Law:** Never add warm orange/amber CDL boosts on indoor showroom presenters (which shifts fabric hues). Maintain neutral daylight skin tone and true showroom swatch balance.
- **Lookbook Pacing (`V1`/`V2`):**
  - Trim static cameraman start holds (`0.8–1.0s`); play active pans cleanly at `1.00x` `30 fps` (verify real frame counts on `120 tbr` phone clips!).
  - Replace drab grey/B&W rack footage with vibrant colorful shelf/merchandise cutaways.
  - Pair counter swatches sequentially with realistic styling swaps (**Macro Fabric Selvedge -> Dual-Wear Model Look 1: Shirt & Trouser -> Look 2: Blazer/Suit & Trouser** matching exact real swatch patterns).
- **Typography & Covers:**
  - Sharp rectangular woven-tag label (`#1C1917` matte espresso or `#FAF6F0` cream + hairline gold `#C59B48` rule, zero puffy medical pills), `badge_mode = optional`, fast **1-line subtitles** (`<= 19 chars`) so merchandise fills the center frame.
  - Borderless macro-texture or atmospheric cover thumbnail (`HOW TO STYLE` + 3–4 word serif title, no ugly box banners or red corner logos).

---

## Archetype 3: `editorial_60fps` — Luxury Bridal MUA, Salons, Fashion & Event Showcases
**Goal:** Uninterrupted visual luxury, silky 60 fps fluid motion, seamless multi-room skin continuity, beat-locked glamour.

- **Timeline & Mastering:** `1080x1920 @ **60.0 fps CFR**`, `High@L4.2`, `CRF 15`, `maxrate 12M`, `-14.5 LUFS`.
- **Color & Range Continuity (Critical):**
  - Prep/close-up phone clips shot in PC full range (`yuvj420p`) MUST be mapped cleanly to `bt709` TV range before joining the timeline.
  - Match cool white hallways and warm/orange outdoor courtyard footage strictly to the primary indoor skin-tone reference (inspect all clips side-by-side in a 6-tile uniformity sheet before editing!).
- **Cinematic 4K Macro Craft:**
  - Cut directly between wide/medium poise and native 4K-cropped `1440x2560 -> 1080x1920` eye/jewelry/silk macro close-ups (`Lanczos`).
  - Zero gimmick spin/flash transitions, zero noisy corner logo watermarks overlapping beauty shots, zero awkward arm-blocking prep frames.
  - Pin visual transitions directly onto musical transients / beat drops measured in `WAV` audio; resolve smoothly into a clean dark/minimal studio outro card (`2.0–2.5s` fade-in).
- **Covers & Subtitles:**
  - Usually `subtitle_mode = none` (visual + music storytelling) and **`100%` text-free borderless editorial portrait cover thumbnail** matching international bridal/beauty leaders (subject eyes centered safely inside Instagram's `1:1` and `3:4` profile grid).
