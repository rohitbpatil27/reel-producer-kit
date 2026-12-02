#!/usr/bin/env python3
"""
Portable Dual-Engine Instagram Reels Master Exporter (30 fps & 60 fps).
Supports:
  1) DaVinci Resolve Studio live timeline -> ProRes 422 HQ -> Slow single-pass x264 Rec.709
  2) Standalone FFmpeg mode (--input raw.mp4) -> Slow single-pass x264 Rec.709
"""

import argparse
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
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


def _import_resolve():
    if platform.system() == "Windows":
        mod_dir = r"C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules"
    elif platform.system() == "Darwin":
        mod_dir = "/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Modules"
    else:
        mod_dir = "/opt/resolve/Developer/Scripting/Modules"
    if os.path.isdir(mod_dir) and mod_dir not in sys.path:
        sys.path.append(mod_dir)
    import DaVinciResolveScript as dvr_script  # type: ignore
    return dvr_script


def _render_from_resolve(tmp_dir, burn_subtitles):
    dvr_script = _import_resolve()
    resolve = dvr_script.scriptapp("Resolve")
    if not resolve:
        raise RuntimeError("DaVinci Resolve Studio is not running (use --input for standalone FFmpeg mode).")
    pm = resolve.GetProjectManager()
    proj = pm.GetCurrentProject()
    tl = proj.GetCurrentTimeline() if proj else None
    if not proj or not tl:
        raise RuntimeError("No active DaVinci project or timeline open.")

    tl_start = tl.GetStartFrame()
    v1_items = tl.GetItemListInTrack("video", 1) or []
    tl_end = tl.GetEndFrame()
    v1_end = v1_items[-1].GetEnd() if v1_items else tl_end

    render_in = tl_start
    render_out = min(tl_end, v1_end) - 1 if v1_items else tl_end - 1

    tmp_name = "davinci_prores_inter"
    inter_mov = os.path.join(tmp_dir, f"{tmp_name}.mov")

    try:
        proj.DeleteAllRenderJobs()
        if render_out + 1 < tl_end:
            proj.SetRenderSettings({
                "SelectAllFrames": False,
                "MarkIn": render_in,
                "MarkOut": render_out,
                "TargetDir": tmp_dir,
                "CustomName": tmp_name,
                "ExportVideo": True,
                "ExportAudio": True,
                "ExportSubtitle": burn_subtitles,
                "SubtitleFormat": "BurnIn" if burn_subtitles else "None",
            })
        else:
            proj.SetRenderSettings({
                "SelectAllFrames": True,
                "TargetDir": tmp_dir,
                "CustomName": tmp_name,
                "ExportVideo": True,
                "ExportAudio": True,
                "ExportSubtitle": burn_subtitles,
                "SubtitleFormat": "BurnIn" if burn_subtitles else "None",
            })

        if not proj.SetCurrentRenderFormatAndCodec("mov", "ProRes422HQ"):
            proj.SetCurrentRenderFormatAndCodec("mp4", "H264_NVIDIA")
            inter_mov = os.path.join(tmp_dir, f"{tmp_name}.mp4")

        jid = proj.AddRenderJob()
        print(f"[*] Stage 1: Rendering DaVinci Studio Intermediate ({os.path.basename(inter_mov)})...")
        proj.StartRendering(jid)
        while proj.IsRenderingInProgress():
            time.sleep(0.5)
        status = proj.GetRenderJobStatus(jid)
        if status.get("JobStatus") != "Complete":
            raise RuntimeError(f"DaVinci render failed: {status}")
        print(f"[+] Stage 1 Complete in {status.get('TimeTakenToRenderInMs', 0)/1000:.1f}s")
        return inter_mov
    finally:
        tl.ClearMarkInOut()
        proj.SetRenderSettings({
            "SelectAllFrames": True,
            "ExportVideo": True,
            "ExportAudio": True,
            "ExportSubtitle": True,
            "SubtitleFormat": "BurnIn",
        })
        proj.DeleteAllRenderJobs()
        tl.SetCurrentTimecode("01:00:00:00")
        pm.SaveProject()


def export_instagram_master(output_path, input_path=None, fps=30, burn_subtitles=True,
                            crf=None, maxrate=None, audio_bitrate="256k"):
    ffmpeg = _find_ffmpeg()
    fps = int(fps)
    if crf is None:
        crf = 15 if fps >= 60 else 16
    if maxrate is None:
        maxrate = "12M" if fps >= 60 else "10M"
    h264_level = "4.2" if fps >= 60 else "4.1"

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    tmp_dir = None
    src_video = input_path

    try:
        if not src_video:
            tmp_dir = tempfile.mkdtemp(prefix="ig_master_")
            src_video = _render_from_resolve(tmp_dir, burn_subtitles=burn_subtitles)

        bufsize = f"{int(maxrate.rstrip('Mm')) * 2}M" if maxrate.lower().endswith("m") else "20M"
        cfr_args = ["-fps_mode", "cfr"] if _supports_fps_mode(ffmpeg) else ["-vsync", "cfr"]

        print(f"[*] Stage 2: Encoding 1080x1920 @ {fps}fps High@L{h264_level} Rec.709 Master ({output_path})...")
        cmd = [
            ffmpeg, "-y", "-i", src_video,
            "-vf", "scale=1080:1920:flags=lanczos,setsar=1",
            "-af", "loudnorm=I=-14.5:TP=-1.0:LRA=7",
            "-c:v", "libx264",
            "-profile:v", "high",
            "-level:v", h264_level,
            "-preset", "slow",
            "-crf", str(crf),
            "-maxrate", maxrate,
            "-bufsize", bufsize,
            "-pix_fmt", "yuv420p",
            "-colorspace", "bt709",
            "-color_trc", "bt709",
            "-color_primaries", "bt709",
            "-color_range", "tv",
            "-r", str(fps),
            *cfr_args,
            "-c:a", "aac",
            "-b:a", audio_bitrate,
            "-ar", "48000",
            "-ac", "2",
            "-movflags", "+faststart",
            output_path,
        ]
        subprocess.run(cmd, check=True)
        size_mb = os.path.getsize(output_path) / (1024 * 1024)
        print(f"[+] Instagram Master Ready: {output_path} ({size_mb:.2f} MB)")
        return output_path
    finally:
        if tmp_dir:
            shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    default_out = str(Path.home() / "Downloads" / "Reel_FINAL_IG_Master.mp4")
    p = argparse.ArgumentParser(description="Portable Dual-Engine 1080x1920 Instagram Reels Exporter")
    p.add_argument("--input", help="Optional input video path (runs in standalone FFmpeg mode without Resolve)")
    p.add_argument("--out", default=default_out, help=f"Output .mp4 path (default: {default_out})")
    p.add_argument("--fps", type=int, choices=[30, 60], default=30, help="Target CFR frame rate (30 or 60)")
    p.add_argument("--no-subtitles", action="store_true", help="Do not burn in ST1 subtitles in Resolve Stage 1")
    p.add_argument("--crf", type=int, default=None, help="x264 CRF quality (default: 16 at 30fps, 15 at 60fps)")
    p.add_argument("--maxrate", default=None, help="Max bitrate cap (default: 10M at 30fps, 12M at 60fps)")
    args = p.parse_args()
    export_instagram_master(
        args.out,
        input_path=args.input,
        fps=args.fps,
        burn_subtitles=not args.no_subtitles,
        crf=args.crf,
        maxrate=args.maxrate,
    )
