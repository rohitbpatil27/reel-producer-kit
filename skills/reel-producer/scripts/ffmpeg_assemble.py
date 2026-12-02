#!/usr/bin/env python3
"""
Pure-FFmpeg Dual-Engine Fallback Assembler for Reel Producer Kit.
Builds a color-normalized 1080x1920 (30fps or 60fps) video from a portable segments.json plan
without requiring DaVinci Resolve Studio.
"""

import argparse
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path


def _find_ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg  # type: ignore
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        raise RuntimeError("FFmpeg not found on PATH and imageio_ffmpeg is not installed.")


def _supports_fps_mode(ffmpeg_exe):
    try:
        out = subprocess.check_output([ffmpeg_exe, "-h", "full"], text=True, stderr=subprocess.STDOUT)
        return "-fps_mode" in out
    except Exception:
        return True


def _build_clip_filter(clip, fps):
    filters = []
    if clip.get("crop"):
        # Explicit 4K macro crop (e.g. "1440:2560:680:240") before scaling to 1080x1920
        filters.append(f"crop={clip['crop']}")
    elif clip.get("zoom") and float(clip["zoom"]) > 1.01:
        # Preserve native 4K resolution while zooming centered upper-quarter before downsampling
        z = float(clip["zoom"])
        filters.append(
            f"crop=trunc(min(iw\\,ih*9/16)/{z:.3f}/2)*2:"
            f"trunc(min(iw*16/9\\,ih)/{z:.3f}/2)*2:"
            f"(iw-ow)/2:(ih-oh)/4"
        )

    if clip.get("range") == "full":
        filters.append("scale=in_range=full:out_range=tv:w=1080:h=1920:force_original_aspect_ratio=increase:flags=lanczos")
    else:
        filters.append("scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos")

    filters.append("crop=1080:1920")
    if clip.get("vf"):
        filters.append(clip["vf"].strip(","))
    filters.append(f"fps={fps},setsar=1,format=yuv420p")
    return ",".join(filters)


def assemble_from_plan(plan_path, out_path):
    ffmpeg = _find_ffmpeg()
    cfr_args = ["-fps_mode", "cfr"] if _supports_fps_mode(ffmpeg) else ["-vsync", "cfr"]

    with open(plan_path, "r", encoding="utf-8") as f:
        plan = json.load(f)

    base_dir = Path(plan_path).resolve().parent
    fps = int(plan.get("fps", 30))
    clips = plan.get("clips", [])
    if not clips:
        raise ValueError("segments.json contains no clips.")

    tmp_dir = Path(tempfile.mkdtemp(prefix="ff_reel_"))
    segment_files = []

    try:
        # 1. Pre-normalize each clip (color/range/crop/grade/fps -> lossless-ish libx264 CRF 11)
        for idx, clip in enumerate(clips, 1):
            src = Path(clip["path"])
            if not src.is_absolute():
                src = (base_dir / src).resolve()
            if not src.exists():
                raise FileNotFoundError(f"Missing clip #{idx}: {src}")

            dst = tmp_dir / f"seg_{idx:03d}.mp4"
            vf = _build_clip_filter(clip, fps)
            cmd = [ffmpeg, "-y"]
            if "start" in clip:
                cmd += ["-ss", f"{float(clip['start']):.3f}"]
            if "duration" in clip:
                cmd += ["-t", f"{float(clip['duration']):.3f}"]
            cmd += [
                "-i", str(src),
                "-vf", vf,
                "-c:v", "libx264", "-preset", "medium", "-crf", "11",
                "-pix_fmt", "yuv420p",
                "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv",
                *cfr_args,
            ]
            if clip.get("keep_audio"):
                cmd += ["-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2"]
            else:
                cmd += ["-an"]
            cmd.append(str(dst))
            print(f"[*] Preparing segment {idx}/{len(clips)}: {src.name}")
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            segment_files.append(dst)

        # 2. Optional outro PNG card
        if plan.get("outro_card"):
            outro_src = Path(plan["outro_card"])
            if not outro_src.is_absolute():
                outro_src = (base_dir / outro_src).resolve()
            outro_dur = float(plan.get("outro_duration", 2.35))
            outro_dst = tmp_dir / "seg_outro.mp4"
            subprocess.run([
                ffmpeg, "-y", "-loop", "1", "-framerate", str(fps), "-t", f"{outro_dur:.3f}",
                "-i", str(outro_src),
                "-vf", f"scale=1080:1920:force_original_aspect_ratio=decrease:flags=lanczos,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black,fade=t=in:st=0:d=0.35,fps={fps},format=yuv420p",
                "-c:v", "libx264", "-preset", "medium", "-crf", "11",
                "-pix_fmt", "yuv420p", *cfr_args, "-an", str(outro_dst)
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            segment_files.append(outro_dst)

        # 3. Concat video segments
        concat_txt = tmp_dir / "concat.txt"
        concat_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in segment_files), encoding="utf-8")
        joined_mp4 = tmp_dir / "joined.mp4"
        subprocess.run([
            ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-c", "copy", str(joined_mp4)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        # Probe total video duration
        total_dur = float(subprocess.check_output([
            shutil.which("ffprobe") or "ffprobe", "-v", "error",
            "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1",
            str(joined_mp4)
        ], text=True).strip())

        # 4. Optional subtitles burn-in + external music mix + Final Instagram x264 Master
        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        final_vf_parts = ["setsar=1"]
        if plan.get("subtitles_srt"):
            srt_p = Path(plan["subtitles_srt"])
            if not srt_p.is_absolute():
                srt_p = (base_dir / srt_p).resolve()
            escaped = srt_p.as_posix().replace(":", r"\:")
            # Calibrated Instagram UI safe height (MarginV ~ 565 on 1920px canvas -> scaled internal MarginV=90)
            style = "FontName=Arial,FontSize=15,PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,BackColour=&H99000000,BorderStyle=4,Outline=1,Shadow=0,Alignment=2,MarginV=95"
            final_vf_parts.append(f"subtitles='{escaped}':force_style='{style}'")

        music = plan.get("music")
        cmd = [ffmpeg, "-y", "-i", str(joined_mp4)]
        if music and music.get("path"):
            m_src = Path(music["path"])
            if not m_src.is_absolute():
                m_src = (base_dir / m_src).resolve()
            fade_in = float(music.get("fade_in", 0.15))
            fade_out = float(music.get("fade_out", 1.0))
            fade_out_st = max(0.0, total_dur - fade_out)
            cmd += [
                "-i", str(m_src),
                "-map", "0:v:0", "-map", "1:a:0",
                "-t", f"{total_dur:.3f}",
                "-af", f"afade=t=in:st=0:d={fade_in:.2f},afade=t=out:st={fade_out_st:.2f}:d={fade_out:.2f},loudnorm=I=-14.5:TP=-1.0:LRA=7",
            ]
        else:
            cmd += ["-af", "loudnorm=I=-14.5:TP=-1.0:LRA=7"]

        crf = 15 if fps >= 60 else 16
        maxrate = "12M" if fps >= 60 else "10M"
        bufsize = "24M" if fps >= 60 else "20M"
        level = "4.2" if fps >= 60 else "4.1"

        cmd += [
            "-vf", ",".join(final_vf_parts),
            "-c:v", "libx264", "-profile:v", "high", "-level:v", level,
            "-preset", "slow", "-crf", str(crf), "-maxrate", maxrate, "-bufsize", bufsize,
            "-pix_fmt", "yuv420p",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv",
            "-r", str(fps), *cfr_args,
            "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart",
            out_path,
        ]
        print(f"[*] Finalizing 1080x1920 @ {fps}fps master -> {out_path}")
        subprocess.run(cmd, check=True)
        print(f"[+] FFmpeg Assemble Complete: {out_path}")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Pure-FFmpeg Dual-Engine Reel Assembler")
    p.add_argument("--plan", required=True, help="Path to segments.json plan")
    p.add_argument("--out", required=True, help="Output MP4 path")
    args = p.parse_args()
    assemble_from_plan(args.plan, args.out)
