# Reach Agency Client Visual & Badge Brand Presets

**Anti-Cookie-Cutter Mandate:** Never reuse the same badge container, silhouette, or white pill card across different Reach Agency clients. Each client has its own distinct top-graphic identity and badge cadence.

---

## 1. Decision Rule: Is a Badge Even Needed?

Use Track V3 top badges **only when they add clarity** (regional-to-English language bridge, multi-step checklist milestones, or urgent telemetry numbers like `72 HRS` / `90%`):
- **Use `badge_mode = none`** on clean English talking-head reels where A-roll + B-roll + burned/native `ST1` subtitles carry the story cleanly without visual clutter (e.g., standard Mitra Clinic dermatologist explainers).
- **Use `badge_mode = hook_only`** when only a `2.5s–3.5s` opening visual anchor adds retention.
- **Use `badge_mode = chapter`** on regional-language medical/retail reels (e.g., Kannada speaking -> English `ST1` subtitles) to anchor key medical steps cleanly.

Pass `--badge-mode optional` or `--badge-mode none` to `scripts/audit_and_rate_reel.py` when building clean no-badge edits.

---

## 2. Client Brand Presets

### A. Mitra Clinic (`mitraclinic` — Dr. Sanmitra Aiholli, Dermatology & Lasers)
- **Default Cadence:** `badge_mode = none` on English talking-head reels; `hook_only` or light minimal pills on Kannada / Myth-vs-Fact reels.
- **Signature Container ("Clinical Sage Frosted Pill"):**
  - Soft translucent bright frosted card (`rgba(255, 255, 255, 0.94)` + subtle `1px solid rgba(13, 148, 136, 0.35)` border, `border-radius: 999px` or `20px`).
  - Micro sage/teal `#0D9488` status dot + crisp dark-slate title (`#0F172A`), minimal height (`<= 115px`), no heavy bright red box outlines unless strictly a recall/alert hook.
- **Tone:** Calm, dermatological science, clean daylight feel.

### B. Dr. Shashank Kari (`dr_shashank_kari` — Mandakini Memorial Clinic & Foot Care, Vascular Surgeon)
- **Default Cadence:** `badge_mode = chapter` on Kannada vascular reels (`~4–5s` per clinical beat).
- **Signature Container ("Minimal Centered Surgical Line"):**
  - Keep it **clean, single-line, and center-aligned** when Dr. Shashank already explains in Kannada (no kicker pills, no glowing dots, no secondary subtitle lines inside the badge).
  - Sleek dark surgical glass pill/card (`rgba(10, 25, 47, 0.88)`), subtle `1.5px` accent rim (`14px` rounded corners), **one bold centered `#FFFFFF` Kannada line (`38px`)** — never white rounded Mitra-Clinic boxes.
  - Matches his dark-navy consultation studio and HyperFrames medical HUD animations cleanly.
- **Placement:** `top: 470px` inside `1080x1920` transparent PNG + Resolve `Tilt = 258.0` (`Y ~ 180..275 px`, generous clearance above head and cleanly below top `8%` IG UI).

### C. Kapil Collection (`kapilcollection` — Legacy Suiting, Shirting & Menswear, Est. 1985, Vijayapura)
- **Default Cadence:** `badge_mode = optional` (`1.0s` opening Suitsupply macro weave hook + `AVOID` / `LOOK 01` / `LOOK 02` upper Atelier tags pinned cleanly at `top: 165px` above presenter hair, plus `ESTD. 1985` location card at end).
- **Signature Container ("Heritage Atelier Tailoring Label"):**
  - Zero rounded medical pills and zero neon glows.
  - Sharp rectangular woven-tag card (`border-radius: 3px`) in matte espresso `#1C1917` with a fine **`1px–1.5px` champagne-gold (`#C59B48`) border** and subtle serif/sans editorial typography (`Georgia`/`Playfair Display` + tracked uppercase `Montserrat`/`Segoe UI`).
- **Dual-Wear Lookbook & Colorful Showroom Standard:**
  - Never add warm/orange CDL boost on indoor showroom presenter shots — keep daylight-neutral skin-tone balance (`Slope: "0.96 0.99 1.04"`, `Power: "1.02 1.01 0.99"`, `Saturation: "0.94"`).
  - For "1985 Original Mill Fabric" segments, avoid drab black/grey monochrome roll stacks; showcase **vibrant colorful shirting shelves** cropped cleanly from showroom footage before transitioning into moving storefront exterior zoom-outs (playing native `30 fps` active motion segments without duplicating `30 fps` clips labeled `120 tbr`).
  - For each suiting + shirting fabric combo presented at the counter, capture swatch references of the exact counter fabrics and cut from **Macro Wool Selvedge -> Macro Cotton Selvedge -> Indian Male Model in Shirt + Pant (no jacket) -> Same Model in Suit Jacket/Blazer + Pant** matching exact colors and textures.
- **Cover Thumbnail Standard:**
  - Use **Suitsupply macro weave aesthetic**: full-bleed `ROZARIO BY Raymond` wool texture + **borderless dead-center** tracked gold eyebrow (`HOW TO STYLE`) over bold white serif headline (`THE ROYAL RECEPTION SUIT`), cleanly positioned left of the selvedge inside the `1:1` grid center (no clunky boxes/promo flyers/face clutter).
