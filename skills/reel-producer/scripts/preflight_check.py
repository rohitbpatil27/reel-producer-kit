#!/usr/bin/env python3
"""
Portable environment preflight checker for Reel Producer Kit.
Checks Python, FFmpeg/FFprobe, Pillow, UI fonts, headless Chrome/Edge,
and whether DaVinci Resolve Studio Scripting is available.
"""

import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


def resolve_ffmpeg_binaries():
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if not ffmpeg:
        try:
            import imageio_ffmpeg  # type: ignore
            ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
        except Exception:
            ffmpeg = None
    if not ffprobe and ffmpeg:
        cand = Path(ffmpeg).with_name("ffprobe" + Path(ffmpeg).suffix)
        if cand.exists():
            ffprobe = str(cand)
    return ffmpeg, ffprobe


def detect_resolve_studio():
    candidates = []
    if platform.system() == "Windows":
        candidates.append(r"C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules")
    elif platform.system() == "Darwin":
        candidates.append("/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Modules")
    else:
        candidates.append("/opt/resolve/Developer/Scripting/Modules")

    for c in candidates:
        if os.path.isdir(c) and c not in sys.path:
            sys.path.append(c)

    try:
        import DaVinciResolveScript as dvr_script  # type: ignore
        resolve = dvr_script.scriptapp("Resolve")
        if resolve:
            pm = resolve.GetProjectManager()
            proj = pm.GetCurrentProject() if pm else None
            return {
                "installed": True,
                "running": True,
                "active_project": proj.GetName() if proj else None,
            }
        return {"installed": True, "running": False, "active_project": None}
    except Exception:
        return {"installed": False, "running": False, "active_project": None}


def detect_chrome():
    names = ["google-chrome", "chromium", "chromium-browser", "chrome", "msedge"]
    for n in names:
        hit = shutil.which(n)
        if hit:
            return hit
    win_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    mac_paths = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for p in (win_paths if platform.system() == "Windows" else mac_paths if platform.system() == "Darwin" else []):
        if os.path.exists(p):
            return p
    return None


def main():
    ffmpeg, ffprobe = resolve_ffmpeg_binaries()
    ffmpeg_ver = None
    if ffmpeg:
        try:
            out = subprocess.check_output([ffmpeg, "-version"], text=True, stderr=subprocess.STDOUT)
            ffmpeg_ver = out.splitlines()[0].strip()
        except Exception:
            pass

    try:
        import PIL  # type: ignore
        pillow_ok = True
    except ImportError:
        pillow_ok = False

    resolve_info = detect_resolve_studio()
    chrome_path = detect_chrome()
    recommended_engine = "davinci_resolve_studio" if resolve_info["running"] else "ffmpeg_fallback"

    report = {
        "os": f"{platform.system()} {platform.release()}",
        "python": sys.version.split()[0],
        "ffmpeg": ffmpeg,
        "ffmpeg_version": ffmpeg_ver,
        "ffprobe": ffprobe,
        "pillow_installed": pillow_ok,
        "headless_browser": chrome_path,
        "davinci_resolve_studio": resolve_info,
        "active_engine": recommended_engine,
        "downloads_dir": str(Path.home() / "Downloads"),
    }
    print(json.dumps(report, indent=2))

    if not ffmpeg:
        print("\n[!] ERROR: ffmpeg not found on PATH (and imageio_ffmpeg unavailable). Install FFmpeg first.", file=sys.stderr)
        sys.exit(1)
    if recommended_engine == "ffmpeg_fallback":
        print("\n[i] DaVinci Resolve Studio is not running/connected -> Pure-FFmpeg Engine is ready to use.")
    else:
        print(f"\n[i] DaVinci Resolve Studio connected (Project: {resolve_info['active_project']}) -> Dual Engine ready.")


if __name__ == "__main__":
    main()
