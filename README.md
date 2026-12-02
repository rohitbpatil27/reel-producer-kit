# Reel Producer Kit (`reel-producer-kit`)

**Edit vertical Instagram Reels and YouTube Shorts (`1080x1920`, 30fps & 60fps) with studio-grade color uniformity, crisp 4K-to-1080p downsampling, mobile safe-zone captions, broadcast loudness (`-14.5 LUFS`), and automated 100-point QA — right from your AI coding/agent assistant.**

Works out of the box on **Windows, macOS, and Linux** across **Antigravity, Claude Code, and Cursor** with **Dual-Engine execution**:
- **Engine 1 — DaVinci Resolve Studio:** Builds editable multi-track timelines (`V1/V2/V3/ST1/A1/A2/A3`), configures track-level `ST1` subtitle styling (`Size 25, X=540, Y=386`) without crashing Resolve IPC, runs Fairlight Voice Isolation (`75%`), and renders two-stage `ProRes 422 HQ -> x264`.
- **Engine 2 — Free Pure-FFmpeg Fallback:** Don't own DaVinci Resolve Studio? Run the exact same multi-clip assembly, PC/TV range normalization, cross-lighting color match, 4K macro crops, ASS safe-zone pill captions, beat-synced audio ducking, and `Rec.709` single-pass slow `x264` master export using only free **FFmpeg + Python**.

---

## Three Proven Editing Archetypes Built In

Instead of one generic template, pick the archetype that matches your client or shoot:

| Archetype | Ideal For | Frame Rate | Visual & Editorial Signature |
| :--- | :--- | :---: | :--- |
| **`clinical_30fps`** | Doctors, clinics, coaches, educators | `30 fps CFR` | Ruthless retake/stammer/synonym pruning (`<=0.10s` speech onset), alternating `1.17x / 1.32x` camera punch-ins, `4.0–4.7s` zero-shake B-roll cutaways bridging L/J-cuts, `<=18 char/line` captions at `Y=1270px` (`ST1 Y=386`), `-14.5 LUFS` mix. |
| **`retail_30fps`** | Tailoring, menswear, jewellery, retail showrooms | `30 fps CFR` | Daylight-neutral skin tone (no orange interior cast), vibrant product rack cutaways, paired macro fabric selvedge -> dual-wear outfit lookbooks, slim atelier woven badges (`hook_only`), crisp `1:1` grid-safe serif covers. |
| **`editorial_60fps`** | Bridal makeup artists, fashion, salons, luxury reels | `60 fps CFR` | Native silky `60 fps` poise synced cleanly to music beats, PC-range (`yuvj420p`) -> TV-range (`bt709`) color normalization across mismatched rooms/outdoors, 4K->1080p Lanczos macro detail cuts, zero cluttered corner watermarks, borderless editorial cover. |

---

## Installation

### Option 1: Antigravity IDE / CLI (Plugin or Loose Skill)
Clone into your Antigravity plugins folder (`~/.gemini/config/plugins/reel-producer-kit/`) or enable directly from the workspace. Verify your local environment by running:
```bash
python skills/reel-producer/scripts/preflight_check.py
```

### Option 2: Claude Code Plugin
```bash
/plugin marketplace add <your-github-username>/reel-producer-kit
/plugin install reel-producer-kit
```
Or copy `skills/reel-producer` directly into `~/.claude/skills/reel-producer/` (global) or `./.claude/skills/reel-producer/` (project-local).

### Option 3: Cursor / Windsurf / Any Agent
Copy `skills/reel-producer/` and `skills/ig-bilingual-seo/` into your agent's skills directory, or attach `skills/reel-producer/SKILL.md` to start.

*(Pairs cleanly with [`instagram-agent-skill`](https://github.com/Jakeschincariol/instagram-agent-skill) for hooks, profile audits, and anti-AI-slop linting via `/ig-human` and `/ig-caption`.)*

---

## Quick Start for New Clients

1. **Copy the onboarding template** into your client folder:
   ```bash
   cp templates/client_profile.yaml my-client/client_profile.yaml
   ```
   Fill in `@handle`, archetype (`clinical_30fps`, `retail_30fps`, or `editorial_60fps`), fps (`30` or `60`), languages, and search keywords.
2. **Run environment preflight:**
   ```bash
   python skills/reel-producer/scripts/preflight_check.py
   ```
   Confirms `ffmpeg`/`ffprobe`, `Pillow`, system bold fonts, Chrome headless (for complex Indic/Arabic badge shaping), and whether **DaVinci Resolve Studio** or **Free FFmpeg Mode** is active.
3. **Ask your AI agent to edit using the skill**, for example:
   - *"Read `client_profile.yaml` and edit these raw takes into a 30fps clinical Reel with punch-ins, safe-width subtitles, and zero retakes."*
   - *"Color-match these raw 60fps iPhone `.MOV` files across rooms, cut on beat to this soundtrack, add my outro card, and export a 1080x1920 60fps IG master + borderless cover thumbnail."*
4. **Verify before posting:**
   Every edit runs through `audit_and_rate_reel.py` (100-point RPQI score across video, audio `-14.5 LUFS`, `bt709` color, caption safe margins, and packaging) plus `preview_ig_safe_zone.py` to overlay Instagram's live UI chrome (`top 269px`, `bottom Y=1430px`, `right icons`).

---

## License

MIT License — free to use, adapt, share, and customize for personal or agency client workflows. See [LICENSE](LICENSE).
