# Reel Producer Kit (`reel-producer-kit`)

**Edit vertical Instagram Reels and YouTube Shorts (`1080x1920`, 30fps & 60fps) with studio-grade color uniformity, crisp 4K-to-1080p Lanczos clarity, mobile safe-zone captions, broadcast loudness (`-14.5 LUFS`), and automated 100-point QA — right from your AI coding assistant.**

Designed so any editor, agency teammate, or creator can point an AI agent at raw camera footage + a simple client profile and get the exact same high-retention production output across **Windows, macOS, and Linux**.

---

## Dual-Engine Architecture (Works With or Without DaVinci Resolve Studio)

| Engine | Best For | How It Works |
| :--- | :--- | :--- |
| **Engine 1 — DaVinci Resolve Studio** | Editors who want a live, tweakable multi-track project (`V1/V2/V3/ST1/A1/A2/A3`) | Connects via Resolve Python Scripting, builds beat/retake-trimmed timelines, injects native `ST1` Track Styles (`Size=25, X=540, Y=386`) cleanly via `.drt` XML without crashing IPC, runs Fairlight Voice Isolation (`75%`), and renders two-stage `ProRes 422 HQ -> slow x264`. |
| **Engine 2 — Free Pure-FFmpeg Mode** | Anyone without DaVinci Resolve Studio (including headless servers/Mac/Linux) | Reads a portable `segments.json` edit plan (`ffmpeg_assemble.py`), fixes PC/TV color range mismatches (`yuvj420p -> bt709`), matches cross-room skin tones, punches 4K macro crops cleanly, burns Instagram-safe subtitles, normalizes audio to `-14.5 LUFS`, and runs 100-pt technical + visual QA. |

---

## Three Proven Client Archetypes Built In

Configure any client or brand via `templates/client_profile.yaml` and pick an archetype ([style_archetypes.md](skills/reel-producer/references/style_archetypes.md)):

| Archetype | Niche Examples | Output Specs | What Makes It Work |
| :--- | :--- | :---: | :--- |
| **`clinical_30fps`** | Doctors, clinics, coaches, educators | `1080x1920 @ 30fps` `High@L4.1` | Retake/stammer/synonym pruning (`<=0.10s` voice onset), `1.17x/1.32x` alternating punch-ins, zero-shake B-roll L/J-cuts, `<=18 char/line` HTML-highlighted captions at `Y=1270px` (`ST1 Y=386`), audible `-25 LUFS` music pocket. |
| **`retail_30fps`** | Suiting, tailoring, menswear, jewelry, stores | `1080x1920 @ 30fps` `High@L4.1` | Daylight-neutral skin tone parity (zero orange cast), vibrant product racks, swatch-matched outfit lookbooks (`Shirt+Pant -> Blazer+Pant`), sleek rectangular atelier tags (`hook_only`), single-line captions, borderless `HOW TO STYLE` covers. |
| **`editorial_60fps`** | Bridal makeup artists, salons, luxury fashion | `1080x1920 @ 60fps` `High@L4.2` | Native `60 fps` smoothness pinned to soundtrack beat drops, PC->TV range fix + multi-location skin uniformity (prep/hallway/courtyard matched to hero lighting), 4K Lanczos eye/jewelry macros, zero corner logo clutter, borderless portrait covers. |

---

## Prerequisites (3 Minutes)

1. **Python 3.10+**
2. **FFmpeg + FFprobe** on system `PATH`:
   - **Windows:** `winget install Gyan.FFmpeg`
   - **macOS:** `brew install ffmpeg`
   - **Ubuntu/Debian:** `sudo apt install ffmpeg`
3. **Pillow (`PIL`)** *(for Instagram UI safe-zone preview overlays)*:
   ```bash
   pip install -r requirements.txt
   ```
4. **Optional — DaVinci Resolve Studio** *(for Engine 1 timeline generation)*:
   - In DaVinci Resolve Studio, enable **`Preferences -> System -> General -> External scripting using: Local`** and open your project (`1080x1920`).
   - *(DaVinci Resolve Free blocks external scripting API — if you use Free or prefer automated CLI rendering, `preflight_check.py` automatically selects **Free Pure-FFmpeg Mode**.)*
5. **Optional — Google Chrome / Microsoft Edge:** Used cleanly in `--headless=new` mode when rendering complex regional/Indic scripts (`Kannada`, `Hindi`, `Telugu`, `Tamil`) into transparent `.png` badges without broken ligatures.

---

## Installation

### Option 1: One-Command Installer (Antigravity, Claude Code, or Project-Local)

**Windows (PowerShell):**
```powershell
git clone https://github.com/rohitbpatil27/reel-producer-kit.git
cd reel-producer-kit
.\install.ps1                        # Installs Antigravity Plugin + checks environment
# Or choose target: -Target claude-global | antigravity-skills | project
```

**macOS / Linux:**
```bash
git clone https://github.com/rohitbpatil27/reel-producer-kit.git
cd reel-producer-kit
chmod +x install.sh && ./install.sh  # Targets: antigravity-plugin | antigravity-skills | claude-global | project
```

### Option 2: Claude Code Plugin CLI
```text
/plugin marketplace add rohitbpatil27/reel-producer-kit
/plugin install reel-producer-kit
```

### Option 3: Direct ZIP Download
Download [`dist/reel-producer-kit-v1.0.0.zip`](dist/reel-producer-kit-v1.0.0.zip) directly from GitHub, unzip `skills/reel-producer` and `skills/ig-bilingual-seo` into your agent's skills directory (`~/.gemini/config/skills/` or `~/.claude/skills/`), and run:
```bash
python skills/reel-producer/scripts/preflight_check.py
```

*(Pairs seamlessly with [`Jakeschincariol/instagram-agent-skill`](https://github.com/Jakeschincariol/instagram-agent-skill) for viral outlier research, `/ig-human` anti-AI linting, and `/ig-caption` feed fold verification.)*

---

## Repository Contents

```text
reel-producer-kit/
├── plugin.json                              # Antigravity Plugin manifest
├── .claude-plugin/                          # Claude Code Plugin & Marketplace manifests
├── assets/logo.svg                          # Vector plugin icon
├── dist/reel-producer-kit-v1.0.0.zip        # Ready-to-download portable bundle
├── install.ps1 / install.sh                 # One-command Windows & macOS/Linux installers
├── requirements.txt                         # Optional Pillow dependency
├── templates/
│   └── client_profile.yaml                  # Blank client onboarding & brand configuration
├── examples/
│   ├── clinical_30fps_segments.json         # Sample 30fps talking-head FFmpeg plan
│   ├── editorial_60fps_segments.json        # Sample 60fps color-matched montage FFmpeg plan
│   └── sample_prompts.md                    # Exact prompts to trigger each editing workflow
└── skills/
    ├── reel-producer/
    │   ├── SKILL.md                         # Master production standard & step-by-step playbook
    │   ├── references/
    │   │   ├── style_archetypes.md          # Clinical, Retail Lookbook, and 60fps Editorial guides
    │   │   ├── benchmarks_playbook.md       # Cross-industry loudness, pacing & cover rules
    │   │   └── ffmpeg_fallback_guide.md     # Pure-FFmpeg workflow without Resolve Studio
    │   └── scripts/
    │       ├── preflight_check.py           # Detects Resolve Studio vs FFmpeg fallback + tools
    │       ├── ffmpeg_assemble.py           # Pure-FFmpeg multi-clip assembly, color & audio engine
    │       ├── export_ig_master.py          # Two-stage Resolve / standalone 30fps & 60fps IG encoder
    │       ├── st1_style_drt.py             # Safe Resolve ST1 XML Track Style patcher
    │       ├── preview_ig_safe_zone.py      # Renders Instagram UI overlay check mockup
    │       └── audit_and_rate_reel.py       # Dual-mode 100-point RPQI pre-delivery gate
    ├── ig-bilingual-seo/
    │   └── SKILL.md                         # Bilingual English + regional caption & SEO guide
    └── ig-carousel-producer/
        ├── SKILL.md                         # 1080x1080 & 1080x1350 carousel & photo restoration standard
        └── scripts/
            └── restore_event_photos.py      # EXIF orient, white-balance & sharpen raw event photos
```

---

## Quick Usage Workflow

1. **Copy client profile into your project:**
   ```bash
   cp templates/client_profile.yaml my-shoot/client_profile.yaml
   ```
2. **Tell your AI agent to follow `reel-producer`** (see [examples/sample_prompts.md](examples/sample_prompts.md) for copy-paste prompts).
3. **Verify before posting:**
   - **Technical + Packaging Score (`>= 95`):**
     ```bash
     python skills/reel-producer/scripts/audit_and_rate_reel.py --mode file --archetype editorial_60fps --video Final.mp4 --thumb Cover.jpg --caption Caption.txt
     ```
   - **Instagram UI Safe-Zone Overlay:**
     ```bash
     python skills/reel-producer/scripts/preview_ig_safe_zone.py --frame Cover.jpg --out safezone_check.jpg --handle yourhandle
     ```

---

## License

MIT License — free to use, adapt, share, and deploy for personal or client production workflows. See [LICENSE](LICENSE).
