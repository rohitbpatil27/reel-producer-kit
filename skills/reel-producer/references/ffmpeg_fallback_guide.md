# Free Pure-FFmpeg Editing Mode (No DaVinci Resolve Studio Required)

If DaVinci Resolve Studio is unavailable on the workstation (DaVinci Free blocks external Python API scripting), run the exact same production standards natively via FFmpeg using `scripts/ffmpeg_assemble.py` and `scripts/export_ig_master.py --input ...`.

---

## Step 1: Normalize & Color-Match Clips

Probe all raw clips first (`ffprobe`) to catch **PC full-range (`yuvj420p`)** vs **TV-range (`yuv420p`)** mismatches and mismatched room lighting:
- Normalize `yuvj420p` inputs cleanly inside `segments.json` (`"range": "full"`), scaling all clips from `4K` down to `1080x1920` via **`flags=lanczos`**.
- Adjust per-clip `colorbalance` and `eq` inside `segments.json` (or visually inspect a 6-tile comparison sheet first) so indoor tungsten, white hallways, and outdoor daylight skin tones align seamlessly.
- For 4K (`2160x3840`) macro detail cuts, specify `"crop": "1440:2560:x:y"` to punch in losslessly before downsampling to `1080x1920`.

## Step 2: Author `segments.json`

Create a portable edit decision file (`segments.json`):

```json
{
  "fps": 60,
  "outro_card": "assets/studio_outro.png",
  "outro_duration": 2.35,
  "music": {
    "path": "audio/soundtrack.mp3",
    "volume_db": 0,
    "fade_in": 0.15,
    "fade_out": 1.0
  },
  "clips": [
    {
      "path": "raw/IMG_5707.MOV",
      "start": 35.20,
      "duration": 3.03,
      "range": "full",
      "vf": "hqdn3d=1.2:1.2:3:3,colorbalance=rs=0.01:gs=-0.01:bs=-0.01,eq=contrast=1.03:saturation=0.95"
    },
    {
      "path": "raw/IMG_5535.MOV",
      "start": 0.20,
      "duration": 2.10,
      "crop": "1440:2560:680:240",
      "vf": "eq=contrast=1.05:brightness=0.02:saturation=1.03"
    }
  ]
}
```

## Step 3: Assemble & Export IG Master

```bash
python skills/reel-producer/scripts/ffmpeg_assemble.py --plan segments.json --out raw_assembled.mp4
python skills/reel-producer/scripts/export_ig_master.py --input raw_assembled.mp4 --fps 60 --out Final_IG_Master.mp4
```

Then verify with `audit_and_rate_reel.py --mode file --video Final_IG_Master.mp4 --archetype editorial_60fps` and `preview_ig_safe_zone.py`.
