"""
HyperFrames 0.9.97 GSAP Kinetic Overlay Renderer for Reach Agency Reels.

Replaces flat static PNG overlays with GSAP-animated transparent ProRes 4444 (.mov)
motion graphics (staggered multi-property entrances, gold shimmer sweeps, crisp exits),
and optionally composites directly onto a base MP4/MOV with subtle film grain.
"""

import argparse
import json
import os
import subprocess
from pathlib import Path

FFMPEG_BIN = r"C:\Users\rohit\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
if os.path.exists(FFMPEG_BIN):
    os.environ["PATH"] = FFMPEG_BIN + ";" + os.environ.get("PATH", "")


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px;
    height: 1920px;
    background: transparent !important;
    overflow: hidden;
    font-family: 'Montserrat', 'Segoe UI', 'Arial', sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  .scene {{
    position: absolute;
    inset: 0;
    opacity: 0;
    pointer-events: none;
  }}
  /* Opening Hook */
  .hook-wrap {{
    position: absolute; inset: 0;
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    background: radial-gradient(circle at center, rgba(16,14,12,0.54) 0%, rgba(16,14,12,0.16) 72%);
    text-align: center; padding: 0 70px;
  }}
  .hook-kicker {{
    font-size: 22px; font-weight: 700; letter-spacing: 6px;
    color: #F3D48A; margin-bottom: 18px;
    text-shadow: 0 3px 16px rgba(0,0,0,0.95);
  }}
  .hook-title {{
    font-family: 'Georgia', 'Playfair Display', serif;
    font-size: 76px; font-weight: 700; line-height: 1.06; letter-spacing: 2px;
    color: #FFFFFF; text-shadow: 0 6px 28px rgba(0,0,0,0.95);
  }}
  .hook-rule {{
    width: 160px; height: 3px; background: #F3D48A; margin: 24px 0;
    transform-origin: center center;
  }}
  .hook-sub {{
    font-size: 23px; font-weight: 700; letter-spacing: 4px;
    color: #FAF6F0; text-shadow: 0 3px 14px rgba(0,0,0,0.95);
  }}
  /* Lower-Chest Atelier Tag (clears face & ST1 subtitles) */
  .tag-wrap {{
    position: absolute;
    top: 1210px;
    left: 0; right: 0;
    display: flex; justify-content: center;
  }}
  .tag {{
    position: relative;
    overflow: hidden;
    background: rgba(18, 16, 14, 0.90);
    border: 1.5px solid rgba(197, 155, 72, 0.80);
    border-radius: 5px;
    padding: 16px 34px;
    text-align: center;
    box-shadow: 0 14px 34px rgba(0, 0, 0, 0.48);
    max-width: 920px;
  }}
  .tag-shimmer {{
    position: absolute; top: 0; left: 0; width: 60%; height: 100%;
    transform: translateX(-700px);
    background: linear-gradient(105deg, transparent 0%, rgba(243,212,138,0.24) 50%, transparent 100%);
  }}
  .tag-kicker {{
    font-size: 18px; font-weight: 700; letter-spacing: 4px;
    color: #C59B48; text-transform: uppercase; margin-bottom: 6px;
  }}
  .tag-main {{
    font-size: 31px; font-weight: 800; letter-spacing: 1px;
    color: #FAF6F0; line-height: 1.2;
  }}
  /* Heritage Endcard */
  .end-wrap {{
    position: absolute; inset: 0;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    background: rgba(14, 12, 10, 0.66); text-align: center; padding: 0 70px;
  }}
  .end-brand {{
    font-family: 'Georgia', 'Playfair Display', serif;
    font-size: 62px; font-weight: 700; letter-spacing: 4px; color: #FAF6F0;
  }}
  .end-estd {{
    font-size: 21px; font-weight: 700; letter-spacing: 4px; color: #C59B48; margin-top: 12px;
  }}
  .end-rule {{ width: 140px; height: 2px; background: #C59B48; margin: 26px 0; transform-origin: center center; }}
  .end-loc {{ font-size: 26px; font-weight: 600; line-height: 1.45; letter-spacing: 2px; color: #FAF6F0; }}
  .end-tel {{ font-size: 24px; font-weight: 700; letter-spacing: 3px; color: #C59B48; margin-top: 18px; }}
</style>
</head>
<body>
<div id="stage" data-composition-id="motion-overlays" data-fps="30" data-width="1080" data-height="1920" data-duration="{duration:.3f}">
{scenes_html}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
  const tl = gsap.timeline({{ paused: true }});
{js_animations}
  window.__timelines = window.__timelines || {{}};
  window.__timelines["motion-overlays"] = tl;
</script>
</body>
</html>
"""


def build_composition_html(events: list, total_dur: float) -> str:
    scenes_html = []
    js_lines = []
    for i, ev in enumerate(events):
        sid = f"scene_{i}"
        kind = ev["kind"]
        st = float(ev["start"])
        dur = float(ev["duration"])
        exit_t = max(st + dur - 0.30, st + 0.35)

        if kind == "hook":
            scenes_html.append(f"""
  <div id="{sid}" class="scene">
    <div class="hook-wrap">
      <div class="hook-kicker">{ev['kicker']}</div>
      <div class="hook-title">{ev['title']}</div>
      <div class="hook-rule"></div>
      <div class="hook-sub">{ev['sub']}</div>
    </div>
  </div>""")
            js_lines.append(f"""
  tl.set("#{sid}", {{ opacity: 1 }}, {st:.3f});
  tl.from("#{sid} .hook-kicker", {{ opacity: 0, y: 24, duration: 0.32, ease: "power3.out" }}, {st:.3f});
  tl.from("#{sid} .hook-title", {{ opacity: 0, y: 36, scale: 0.94, duration: 0.42, ease: "expo.out" }}, {st + 0.08:.3f});
  tl.from("#{sid} .hook-rule", {{ scaleX: 0, duration: 0.35, ease: "power3.out" }}, {st + 0.18:.3f});
  tl.from("#{sid} .hook-sub", {{ opacity: 0, y: 18, duration: 0.30, ease: "power3.out" }}, {st + 0.24:.3f});
  tl.to("#{sid}", {{ opacity: 0, y: -18, duration: 0.26, ease: "power2.in" }}, {exit_t:.3f});""")

        elif kind == "tag":
            scenes_html.append(f"""
  <div id="{sid}" class="scene">
    <div class="tag-wrap">
      <div class="tag">
        <div class="tag-shimmer"></div>
        <div class="tag-kicker">{ev['kicker']}</div>
        <div class="tag-main">{ev['title']}</div>
      </div>
    </div>
  </div>""")
            js_lines.append(f"""
  tl.set("#{sid}", {{ opacity: 1 }}, {st:.3f});
  tl.from("#{sid} .tag", {{ opacity: 0, y: 28, scale: 0.93, duration: 0.34, ease: "back.out(1.4)" }}, {st:.3f});
  tl.from("#{sid} .tag-kicker", {{ opacity: 0, y: 10, duration: 0.25, ease: "power3.out" }}, {st + 0.07:.3f});
  tl.from("#{sid} .tag-main", {{ opacity: 0, y: 12, duration: 0.28, ease: "power3.out" }}, {st + 0.13:.3f});
  tl.fromTo("#{sid} .tag-shimmer", {{ x: -700 }}, {{ x: 1400, duration: 0.65, ease: "power2.inOut" }}, {st + 0.25:.3f});
  tl.to("#{sid} .tag", {{ opacity: 0, y: -16, scale: 0.97, duration: 0.24, ease: "power2.in" }}, {exit_t:.3f});""")

        elif kind == "endcard":
            scenes_html.append(f"""
  <div id="{sid}" class="scene">
    <div class="end-wrap">
      <div class="end-brand">{ev['title']}</div>
      <div class="end-estd">{ev['kicker']}</div>
      <div class="end-rule"></div>
      <div class="end-loc">{ev['loc']}</div>
      <div class="end-tel">{ev['tel']}</div>
    </div>
  </div>""")
            js_lines.append(f"""
  tl.set("#{sid}", {{ opacity: 1 }}, {st:.3f});
  tl.from("#{sid} .end-brand", {{ opacity: 0, y: 26, scale: 0.95, duration: 0.38, ease: "expo.out" }}, {st:.3f});
  tl.from("#{sid} .end-estd", {{ opacity: 0, y: 14, duration: 0.28, ease: "power3.out" }}, {st + 0.10:.3f});
  tl.from("#{sid} .end-rule", {{ scaleX: 0, duration: 0.30, ease: "power3.out" }}, {st + 0.18:.3f});
  tl.from("#{sid} .end-loc, #{sid} .end-tel", {{ opacity: 0, y: 14, stagger: 0.08, duration: 0.28, ease: "power3.out" }}, {st + 0.24:.3f});""")

    return HTML_TEMPLATE.format(
        duration=total_dur,
        scenes_html="\n".join(scenes_html),
        js_animations="\n".join(js_lines),
    )


def render_motion_mov(spec_json: Path, out_mov: Path, work_dir: Path):
    spec = json.loads(spec_json.read_text(encoding="utf-8-sig"))
    total_dur = float(spec["duration"])
    work_dir.mkdir(parents=True, exist_ok=True)
    html = build_composition_html(spec["events"], total_dur)
    (work_dir / "index.html").write_text(html, encoding="utf-8")

    cmd = [
        "npx.cmd" if os.name == "nt" else "npx",
        "--yes", "hyperframes", "render", str(work_dir),
        "--format", "mov",
        "--quality", "delivery",
        "--fps", "30",
        "-o", str(out_mov),
    ]
    print("RUN:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    print(f"Rendered transparent ProRes 4444 motion overlay -> {out_mov}")


def composite_onto_video(base_video: Path, overlay_mov: Path, out_mp4: Path, add_grain: bool = True):
    vf = "[0:v][1:v]overlay=0:0:shortest=1"
    if add_grain:
        vf += ",noise=alls=3:allf=t+u"
    vf += ",format=yuv420p[v]"

    cmd = [
        "ffmpeg", "-y",
        "-i", str(base_video),
        "-i", str(overlay_mov),
        "-filter_complex", vf,
        "-map", "[v]", "-map", "0:a?",
        "-c:v", "libx264", "-preset", "slow", "-crf", "16",
        "-maxrate", "10M", "-bufsize", "20M",
        "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-c:a", "copy", "-movflags", "+faststart",
        str(out_mp4),
    ]
    subprocess.run(cmd, check=True)
    print(f"Composited pro motion-graphics reel -> {out_mp4}")


def main():
    ap = argparse.ArgumentParser(description="Render HyperFrames GSAP transparent motion overlays.")
    ap.add_argument("--spec", required=True, help="Path to JSON overlay spec")
    ap.add_argument("--out-mov", required=True, help="Output transparent ProRes 4444 .mov path")
    ap.add_argument("--work-dir", default="_hf_motion_proj", help="Temp HyperFrames project dir")
    ap.add_argument("--composite-in", help="Optional base MP4/MOV to composite overlays onto")
    ap.add_argument("--composite-out", help="Output MP4 path when --composite-in is given")
    ap.add_argument("--no-grain", action="store_true", help="Disable subtle 35mm film grain")
    args = ap.parse_args()

    out_mov = Path(args.out_mov)
    render_motion_mov(Path(args.spec), out_mov, Path(args.work_dir))
    if args.composite_in and args.composite_out:
        composite_onto_video(Path(args.composite_in), out_mov, Path(args.composite_out), add_grain=not args.no_grain)


if __name__ == "__main__":
    main()
