---
name: ig-carousel-producer
description: Build zero-crop Instagram carousels (1080x1080 Square & 1080x1350 Portrait) from real event/clinic photos using deterministic HTML + Headless Chrome + PyMuPDF rendering, automated EXIF/lighting/HD photo restoration, and bilingual SEO captions.
---

# Instagram Carousel Producer (`ig-carousel-producer`)

Produces publication-ready Instagram Carousels (`1080x1080` 1:1 Square and `1080x1350` 4:5 Portrait) using **authentic client/event photography**, **HTML/CSS + Headless Chrome + PyMuPDF**, and **verified bilingual captions** (`ig-bilingual-seo` / `ig-human` / `ig-caption`).

---

## 1. Aspect Ratio Law: `1080x1080` vs `1080x1350`

- **Default for zero-tap multi-select uploads (`1080x1080`, 1:1 Square):** Instagram's multi-select carousel picker defaults to `1:1` Square. If a user selects multiple `1080x1350` slides without tapping the expand (`< >`) icon on Slide 1 *first*, Instagram crops every slide to `1:1` and clips top/bottom text.
- **When rendering `1080x1350` (4:5 Portrait):** Keep all Cover (`Slide 1`) headlines, badges, and `@handle` footers inside a **120 px inner margin** on all sides so Instagram's profile grid crop never clips text, and remind the uploader to tap `< >` on Slide 1 before selecting Slides 2–N.
- **Never naively center-crop `1080x1350` to `1080x1080`:** Re-layout the CSS `@page { size: 1080px 1080px; margin: 0; }` with adjusted photo heights (`460–470 px` split, `700–760 px` full-bleed) so faces, charts, and footers fit natively.

---

## 2. Raw Event Photo Restoration (`restore_event_photos.py`)

Conference, hospital, and banquet photos often have EXIF orientation flags (`orient=6` rotated 90°), dim indoor exposure, and harsh yellow/fluorescent casts. Before placing raw photos into HTML:

```bash
python <skill_dir>/scripts/restore_event_photos.py --in "<raw_photos_dir>" --out "<project>/hd_photos"
```

What it does deterministically (preserving real faces & banner text with zero AI hallucination):
1. `ImageOps.exif_transpose()` — fixes sideways/rotated mobile & DSLR photos.
2. **40% Gray-World White Balance** — neutralizes harsh indoor yellow/green lighting casts while preserving natural skin warmth.
3. **Brightness (`1.06x`), Contrast (`1.12x`), Color (`1.08x`), `UnsharpMask(1.4, 130%)`** — delivers crisp HD clarity on stage/podium shots.

---

## 3. Slide Architecture (6 to 8 Slides)

1. **Slide 1 — COVER:** `<= 6 words` bold headline + 1-line promise + `@handle` + `1 / N ->`.
2. **Slide 2 — THE STAKE:** Must stand on its own (Instagram re-serves carousels starting from Slide 2). Concrete numbers or visual comparison bars.
3. **Slides 3 to N-2 — ONE IDEA PER SLIDE:** `3–7 word` headline, `<= 25 words` body (`>= 30px` type for `1080x1080`, `>= 32px` for `1080x1350`).
4. **Slide N-1 — RECAP (Screenshot Slide):** Standalone numbered checklist (`1–4` rules) built for saves & WhatsApp forwards.
5. **Slide N — CTA:** Doctor/creator avatar + clinic/brand credentials + **one single keyword ask** (e.g., `COMMENT "FOOT"`).

---

## 4. Deterministic Rendering Pipeline

1. Write `carousel.html` (or `carousel_square.html`) with `@page { size: 1080px 1080px; margin: 0; }` (or `1080px 1350px`) and `-webkit-print-color-adjust: exact;`.
2. Print to PDF via Headless Chrome:
   ```bash
   chrome --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files --print-to-pdf=carousel.pdf carousel.html
   ```
3. Rasterize each PDF page to exact `1080x1080` (or `1080x1350`) PNG using `pymupdf`:
   ```python
   doc = pymupdf.open(pdf_path)
   for i, page in enumerate(doc):
       pix = page.get_pixmap(matrix=pymupdf.Matrix(target_w / page.rect.width, target_h / page.rect.height), alpha=False)
       pix.save(f"slide_{i+1:02d}.png")
   ```
4. **Visual QA:** Inspect rendered PNGs before delivery to verify zero face clipping, zero text overflow, and high contrast.
5. **Caption QA:** Run `CAPTION.txt` through `ig-human` (`>= 70 PASS`) and `ig-caption` (`VERDICT READY`, `<= 3` targeted hashtags, `1` keyword CTA).
