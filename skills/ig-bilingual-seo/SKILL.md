---
name: ig-bilingual-seo
description: Craft high-converting multilingual/bilingual (English + regional script) Instagram captions, mobile-safe SEO hooks, and matching cover thumbnail text rules that pass feed fold truncation, 1-CTA clarity, and humanization checks without AI slop.
---

# Bilingual & Local SEO Caption Standard

Use when creating captions and cover text for creators/brands serving both **local regional audiences** (Kannada, Hindi, Tamil, Telugu, Marathi, Spanish, etc.) and **national/global English viewers**.

*(Pairs natively with `instagram-agent-skill`'s `ig-caption` and `ig-human` scripts when installed.)*

---

## 1. Choose Single-Post Structure

### Pattern A: Talking-Head / Service Reel (`english` + `regional` in ONE unified post)
Never dump two duplicated full-length paragraphs back-to-back. Merge cleanly into a single scannable post (`<= 650–800 chars`):
1. **Visible Feed Hook (`<= 125 chars` before `... more`):**
   - Put concrete search topic + handle/context in plain natural speech right inside Line 1 (never start with emojis, greetings, or hashtags).
   - If the Reel is spoken in a regional language for an exclusively local audience, lead with the short regional hook (`<= 125 chars`) and place the clear English summary immediately below the fold; for luxury/pan-regional Reels, lead in natural English with search terms up front.
2. **Concise Value Body (`1–2` short paragraphs or bullets):**
   - Include `2–3` exact search phrases real customers type into Instagram Search naturally inside prose (e.g., `South Indian bridal makeup`, `bespoke wedding suit`, `dermatologist hair fall`).
3. **One Regional Connection Block (`2–3 lines`):**
   - Natural conversational local-language summary reinforcing the craft/city anchor (e.g., Bengaluru / Mysuru / Mumbai). Check strings with Unicode sanitization to strip invisible zero-width joiners (`\u200c`, `\u200b`).
4. **One Single Clear Ask (`CTA`):**
   - Exactly **one** action word users can type (`Comment BRIDE`, `Comment SUIT`, or `DM CONSULT`). Never split attention with two competing CTAs.
5. **Targeted Topic Hashtags (`<= 3`, max 5):**
   - Specific niche + geography tags on the bottom line (`#SouthIndianBride #BridalMakeupArtist #BangaloreBridalMakeup`). Zero `#viral` / `#fyp` / `#explorepage` clutter.

---

## 2. Anti-AI-Slop & Humanization Rules

Before showing any caption to the user:
- Strip all em dashes (`—`), curly quotes, invisible format chars, and AI clichés (*"elevate your game"*, *"unleash the magic"*, *"look no further"*, *"stop scrolling"*).
- Vary sentence rhythm (mix one crisp `3–5 word` punch sentence with natural conversational lines).
- Run `ig-human/humanize.py` + `detect.py` (`>= 70 PASS`) and `ig-caption/caption.py` (`VERDICT READY`) whenever available.

---

## 3. Bilingual Cover & On-Screen Badge Rendering Law

When generating PNG overlays or Cover Thumbnails containing Indic/non-Latin scripts (`Kannada`, `Hindi`, `Telugu`, `Tamil`):
- **Never render complex scripts with Python `Pillow`** (corrupts *ottaksharas*, vowel ligatures, and glyphs).
- Render HTML/CSS overlays cleanly using **Headless Chrome / Edge** (`--headless=new --screenshot`) so OS DirectWrite / HarfBuzz text shaping preserves crisp typography.
- Follow benchmark simplicity on Covers: borderless `3–4 word` serif/sans headlines (or 100% text-free editorial portraits for luxury beauty/bridal), kept strictly inside Instagram's `1:1` profile crop (`Y = 420..1500 px`).
