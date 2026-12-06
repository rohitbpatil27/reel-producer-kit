# Kapil Collection — Reach Agency Project Context

> **Auto-loaded Workspace Instructions:** Whenever working in this project in any new thread, load this context and read `BRIEF.md`, `voice.md`, and `swipe.md` before writing scripts or editing videos.

## 1. Client Overview
- **Business:** Kapil Collection / Kapil Collections (Estd. 1985 — 40+ years in Vijayapura)
- **Location:** B.S. Road, Sharoff Bazaar, Vijayapura, Karnataka – 586101
- **Phone:** 9880333885
- **Presenter:** Javeed (`@thebijapur`) or senior store team
- **Core Positioning:** *"A legacy of trust since 1985, with a collection worth rediscovering."* (Old Name. New Style.)
- **3 Core Product Pillars:**
  1. **Suiting & Shirting Fabrics (Ground Floor):** Raymond, Arvind, Siyaram's, CRM, Linen Club, D&J (both sober pastels and designer-style weaves).
  2. **Readymade Formals (First Floor):** Ready-made formal shirts (micro-fused collars, pre-shrunk cottons) and formal trousers (including 4-Way Stretch).
  3. **Festive & Wedding Gifting:** Embossed Pant-Shirt combo boxes (1.20m suiting + 2.25m shirting) for single and bulk wedding/Aasan/corporate gifting.
- **Strict Guardrails (Off-Limits):**
  - Never claim Kapil Collection specializes in **blazers/suits** or **designer ready-made shirts**.
  - Never invent prices, fake discounts, or claims like *"largest in Vijayapura"*.
  - Never claim *"100% pure linen"* unless verified for that specific roll.

## 2. Language & Scripting Standard
- **Dialect:** Natural **North Karnataka (Vijayapura/Bijapur) Kannada** written in **Romanized Kanglish** so the team can read and shoot immediately on set with zero translation.
- **Tone:** Real Bijapur shopkeeper talking to a customer across the counter (*aagteti, aiteti, irteti, nodri, maadri, tagontiri, aagudilla, bhal, cholo*). Mix natural English retail terms (*formal pant, 4-way stretch, collar, Raymond, Linen Club, combo box*).
- **Geo-Anchoring:** Weave in genuine Bijapur context only where relevant (Bijapur *bisilu*/heat for cotton & linen vs polyester, bike commute for 4-way stretch, North Karnataka *maava-atthe* / *aasan* wedding gifting, Sharoff Bazaar).

## 3. Where Files Live
- **Reels (Scripts, Captions, Badges, Footage, Exports):** `videoEditing/reels/<slug>/`
  - `SCRIPT.md` (Teleprompter NK Kannada + Timed Beat Sheet)
  - `CAPTION.txt` (SEO-linted Instagram caption)
  - `headline_badges/` (4 × `1080x1920` transparent PNGs in Crimson `#8B0000`, Gold `#C5A059`, Cream `#FDF8F0`)
  - `Kapil_Collection_<slug>.pdf` (2-page print-ready ReportLab Shoot Guide; also copied to project root)
- **Shared Agency Assets & Tools:** `C:\Projects\04_Clients & Business\Reach Agency\shared_assets\` (and synced to `G:\My Drive\04_Clients & Business\Reach Agency\shared_assets\`)

## 4. Skills & Tools to Use
- **`kapil-collection-reels`** (`C:\Users\rohit\.gemini\config\skills\kapil-collection-reels\SKILL.md`) — Primary scripting & PDF standard for this client.
- **`ig-reel`**, **`ig-caption`**, **`ig-viral`**, **`ig-human`** (`C:\Users\rohit\.gemini\config\skills\`) — Hook scoring (`hookscore.py`), beat timing (`beats.py`), caption linting (`caption.py`), humanizing.
- **`reach_reel_producer`** (`C:\Users\rohit\.gemini\config\skills\reach_reel_producer\SKILL.md`) — 9:16 DaVinci Resolve track layout (`V3` badges at `Y = -280`, `V1` `1.000x`/`1.150x` punch-ins, `A1` `-10 dBFS`, `A2` `-25 dB`, `A3` `-14 dB`).
- **`ffmpeg-skill`** / **`remotion-ffmpeg-skill`** — Video editing, silence removal, captions, HDR-to-SDR normalization (`convert_hdr_sdr.py`).
- **Connectors:** Google Drive (`gdrive`), Gmail (`gmail`), Google Sheets (`gsheets`).
