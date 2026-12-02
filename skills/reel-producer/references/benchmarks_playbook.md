# Cross-Industry Vertical Short-Form Benchmarks

Observed structural benchmarks across high-performing Instagram Reels and YouTube Shorts accounts (Dermatology/Medical, Education, Menswear Retail, and Luxury Bridal/Beauty). Use live benchmark inspection whenever onboarding an unfamiliar niche.

---

## 1. Creators & Talking-Head Benchmarks

| Archetype Benchmark | Duration | Audio Loudness | Cut Rhythm | Caption Placement & Visual Hook |
| :--- | :---: | :---: | :--- | :--- |
| **Dermatology Educators (India)** | `70–95s` | `-15.0 to -23.8 LUFS` (`-14.5` mobile sweet spot) | `~3.0–3.4s/shot` with progressive bullet checkmarks & chest-level cutouts | `Y ~ 62%–68%` (`1200–1310 px`); clean bold white + accent pill highlight |
| **Rapid Clinical Reacts (Global)** | `30–55s` | `-12.3 to -14.5 LUFS` | Instant `0.0s` top-half clinical hook + split reaction below | Red pill header banner (`Y ~ 50%`) anchored directly above spoken commentary |
| **High-Retention Podcast / Ed** | `60–170s` | `-14.5 to -18.7 LUFS` (`onset <= 0.07s`) | Hard cuts (`~2.7s/shot`) or live top-board state switches (`Skip / Read / Study`) | Clean sans white + italic accent emphasis at `Y ~ 55%–70%` |

---

## 2. Menswear, Suiting & Retail Lookbook Benchmarks

| Benchmark Signal | High-Performing Practice | Low-Performing Anti-Pattern |
| :--- | :--- | :--- |
| **Cover Thumbnails** | Borderless dead-center pure white serif (`2–5 words`) + tracked gold eyebrow over macro wool/fabric drape, OR text-free atmospheric portrait (`Blackberrys`/`Raymond` style) | Opaque rectangular promo banners, bulleted posters, or bright corner logo badges overlapping clothing |
| **Hook & Pacing** | `0.8–1.2s` crisp macro weave hook cutting into styled expert showcase and clear garment transitions | Static `2s` cameraman tripod holds or black-and-white/drab background racks |
| **Outfit Continuity** | Swatch-matched swaps showing both casual (`Shirt + Pant`) and formal (`Blazer + Pant`) wear | Unmatched stock models wearing different textures/colors than counter swatches |

---

## 3. International Luxury Bridal MUA & Beauty Benchmarks

Observed across top global and South Asian bridal artists (`@makeupbymario`, `@hungvanngo`, `@namratasoni`, `@puneetbsaini`, `@shradhaluthra`, `@samairasandhu`):

1. **Zero-Clutter Framing:** Top bridal reels avoid sticky text banners, emoji captions, and floating corner logo squiggles over beauty frames — letting eye shimmer, skin finish, silk texture, and jewelry carry 100% of the visual focus.
2. **Smooth 60 fps Poise Over Gimmicks:** Slow turns, downward/upward eye reveals, and macro brush-work pinned gently to musical swells vastly outperform jarring zoom-whips or spin transitions.
3. **Pure Skin & Lighting Match:** Indoor prep, hallway portraits, and outdoor daylight reveals share one consistent skin temperature and luminosity — zero washed-out blue walls or orange outdoor skin shifts.
4. **Borderless Portrait Covers:** Pure `9:16` editorial smile or candid three-quarter gaze with zero overlay text, framed cleanly inside the `1:1` and `3:4` profile grid.

---

## 4. Five Non-Negotiable Rules Across All Benchmarks

1. **Hook Onset `<= 0.10s`:** Cut pre-speech intake/camera settle down to `0–2 frames`.
2. **Mobile Loudness `-14.5 LUFS / -1.0 dBTP`:** Prevents Instagram from sounding quieter than surrounding Reels while dodging AAC limiter distortion.
3. **Caption Ceiling `Y <= 1380 px`:** Clear modern tall phone `@username`, audio pill, and `More` truncation zone (`Y=1430..1920`).
4. **Max 18–19 Characters per Caption Line:** Zero wrapped 3-line walls or text touching the `X > 853` right-side Like/Comment stack.
5. **Dual Check Always:** Run technical `ffprobe`/`check.py` metrics **and** visually inspect a cut-boundary contact sheet before shipping.
