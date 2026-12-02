#!/usr/bin/env python3
"""
Reel Producer Quality Index (RPQI) - Portable Dual-Engine 100-Point Audit Engine.
Supports:
  - Resolve Mode (--mode resolve): inspects live DaVinci Resolve Studio timeline + deliverables
  - File Mode    (--mode file --video out.mp4): inspects rendered MP4 via ffprobe/ffmpeg (no Resolve required)
  - Auto Mode    (--mode auto): runs File Mode if --video is passed, otherwise Resolve Mode
Supports archetypes: clinical_30fps, retail_30fps, editorial_60fps.
"""

import argparse
import glob
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path


def _find_ffmpeg_pair():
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


def _import_resolve():
    if platform.system() == "Windows":
        mod_dir = r"C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules"
    elif platform.system() == "Darwin":
        mod_dir = "/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Modules"
    else:
        mod_dir = "/opt/resolve/Developer/Scripting/Modules"
    if os.path.isdir(mod_dir) and mod_dir not in sys.path:
        sys.path.append(mod_dir)
    try:
        import DaVinciResolveScript as dvr_script  # type: ignore
        return dvr_script
    except ImportError:
        return None


def _downloads_dir():
    return str(Path.home() / "Downloads")


def _find_matching_deliverables(hint_name="", srt_path=None, caption_path=None, thumb_path=None):
    tokens = [
        t.lower() for t in re.split(r"[^a-zA-Z0-9]+", hint_name)
        if len(t) >= 4 and t.lower() not in {"edit", "final", "master", "clean", "reel"}
    ]
    dl_dir = _downloads_dir()
    search_dirs = [dl_dir, os.getcwd(), os.path.join(os.getcwd(), "subtitles")]

    found_srts = [srt_path] if srt_path and os.path.exists(srt_path) else []
    if not found_srts:
        for d in search_dirs:
            if os.path.exists(d):
                for p in glob.glob(os.path.join(d, "*.srt")):
                    bn = os.path.basename(p).lower()
                    if any(tok in bn for tok in tokens) or d != dl_dir:
                        found_srts.append(p)
        found_srts = sorted(set(found_srts))

    found_thumbs = [thumb_path] if thumb_path and os.path.exists(thumb_path) else []
    if not found_thumbs:
        for d in [dl_dir, os.getcwd()]:
            if os.path.exists(d):
                for ext in ("*.jpg", "*.png"):
                    for p in glob.glob(os.path.join(d, ext)):
                        bn = os.path.basename(p).lower()
                        if ("thumb" in bn or "cover" in bn) and (any(tok in bn for tok in tokens) or d == os.getcwd()):
                            found_thumbs.append(p)

    found_captions = [caption_path] if caption_path and os.path.exists(caption_path) else []
    if not found_captions:
        for d in [dl_dir, os.getcwd()]:
            if os.path.exists(d):
                for p in glob.glob(os.path.join(d, "*.txt")):
                    bn = os.path.basename(p).lower()
                    if "caption" in bn and (any(tok in bn for tok in tokens) or d == os.getcwd()):
                        found_captions.append(p)

    return found_srts, sorted(set(found_thumbs)), sorted(set(found_captions))


def _audit_subtitles_and_packaging(score, passes, deductions, critical_failures, st_items,
                                    found_srts, found_thumbs, found_captions,
                                    prohibited_terms, archetype):
    require_subs = (archetype != "editorial_60fps")
    max_line_len = 0
    overflowing_lines = []
    prohibited_hits = []

    if st_items:
        for idx, item in enumerate(st_items, 1):
            raw_text = item.GetName().replace("\u2028", "\n").replace("<br>", "\n")
            for sub_line in raw_text.splitlines():
                clean = re.sub(r"<[^>]+>", "", sub_line).strip()
                if not clean:
                    continue
                max_line_len = max(max_line_len, len(clean))
                if len(clean) > 20:
                    overflowing_lines.append((f"ST1#{idx}", clean, len(clean)))
                for term in prohibited_terms:
                    if term.lower() in clean.lower():
                        prohibited_hits.append((term, clean))

    if found_srts:
        passes.append(f"SRT file(s) found ({len(found_srts)}).")
        test_srt = next((s for s in found_srts if "color" in s.lower() or "caption" in s.lower()), found_srts[0])
        with open(test_srt, "r", encoding="utf-8") as f:
            for line_num, line in enumerate(f, 1):
                clean = re.sub(r"<[^>]+>", "", line).strip()
                if clean.isdigit() or "-->" in clean or not clean:
                    continue
                max_line_len = max(max_line_len, len(clean))
                if len(clean) > 20 and not any(x[1] == clean for x in overflowing_lines):
                    overflowing_lines.append((f"SRT L{line_num}", clean, len(clean)))
                for term in prohibited_terms:
                    if term.lower() in clean.lower() and (term, clean) not in prohibited_hits:
                        prohibited_hits.append((term, clean))
    elif require_subs and not st_items:
        deductions.append((-15, "Subtitles: No synchronized SRT/captions found for dialogue archetype."))
        score -= 15
    elif not require_subs:
        passes.append("Editorial 60fps montage: subtitles cleanly omitted.")

    if overflowing_lines:
        critical_failures.append(f"MOBILE SAFE-WIDTH VIOLATION: {len(overflowing_lines)} lines > 20 chars: {overflowing_lines[:3]}")
        score -= 15
    elif st_items or found_srts:
        passes.append(f"Mobile Safe-Width Confirmed: Max line length is {max_line_len} chars (<= 20).")

    if prohibited_hits:
        critical_failures.append(f"SPOKEN FIDELITY VIOLATION: Prohibited terms found: {prohibited_hits}")
        score -= 15
    elif prohibited_terms and (st_items or found_srts):
        passes.append("Spoken Fidelity Confirmed: Zero prohibited/unmentioned terms in captions.")

    if found_thumbs:
        passes.append(f"Cover Thumbnail verified: {os.path.basename(found_thumbs[0])}")
    else:
        deductions.append((-5, "Packaging: Cover Thumbnail file missing."))
        score -= 5

    if found_captions:
        passes.append(f"Instagram Caption verified: {os.path.basename(found_captions[0])}")
    else:
        deductions.append((-5, "Packaging: Instagram Caption file missing."))
        score -= 5

    return score


def audit_file_mode(video_path, archetype="clinical_30fps", srt_path=None, caption_path=None,
                    thumb_path=None, prohibited_terms=None):
    prohibited_terms = prohibited_terms or []
    ffmpeg, ffprobe = _find_ffmpeg_pair()
    if not ffmpeg or not ffprobe:
        return 0, False, [], ["FFmpeg/FFprobe unavailable for file mode audit."]
    if not os.path.exists(video_path):
        return 0, False, [], [f"Video file not found: {video_path}"]

    score = 100
    deductions, passes, critical_failures = [], [], []
    print("=" * 70)
    print(f"   RPQI FILE AUDIT ({archetype}) : {os.path.basename(video_path)}")
    print("=" * 70)

    probe_json = json.loads(subprocess.check_output([
        ffprobe, "-v", "error", "-show_format", "-show_streams", "-of", "json", video_path
    ], text=True))

    v_stream = next((s for s in probe_json.get("streams", []) if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in probe_json.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = float(probe_json.get("format", {}).get("duration", 0))

    if not v_stream:
        critical_failures.append("No video stream found.")
        return 0, False, deductions, critical_failures

    w, h = int(v_stream.get("width", 0)), int(v_stream.get("height", 0))
    pix_fmt = v_stream.get("pix_fmt", "")
    cs = v_stream.get("color_space", "")
    r_fps_raw = v_stream.get("r_frame_rate", "0/1")
    avg_fps_raw = v_stream.get("avg_frame_rate", "0/1")

    def _parse_fps(frac):
        n, d = frac.split("/") if "/" in frac else (frac, "1")
        return float(n) / max(float(d), 1.0)

    r_fps, avg_fps = _parse_fps(r_fps_raw), _parse_fps(avg_fps_raw)
    target_fps = 60 if archetype == "editorial_60fps" else 30

    if (w, h) != (1080, 1920):
        critical_failures.append(f"Resolution is {w}x{h}; Instagram Reels requires 1080x1920.")
        score -= 15
    else:
        passes.append("Canvas verified: 1080x1920 (9:16).")

    if abs(avg_fps - target_fps) > 1.5 or abs(r_fps - avg_fps) > 1.5:
        deductions.append((-10, f"FPS mismatch: avg={avg_fps:.2f}, r={r_fps:.2f} (target {target_fps}fps CFR)."))
        score -= 10
    else:
        passes.append(f"Frame Rate verified: {avg_fps:.2f} fps CFR (target {target_fps}fps).")

    if pix_fmt != "yuv420p" or cs != "bt709":
        deductions.append((-10, f"Color/pixel format mismatch: pix_fmt={pix_fmt}, color_space={cs} (want yuv420p + bt709)."))
        score -= 10
    else:
        passes.append("Color pipeline verified: yuv420p + Rec.709 (bt709).")

    if not a_stream:
        critical_failures.append("No audio stream found.")
        score -= 25
    else:
        ln_out = subprocess.check_output([
            ffmpeg, "-hide_banner", "-i", video_path, "-vn",
            "-af", "loudnorm=I=-14.5:TP=-1.0:LRA=7:print_format=json", "-f", "null", "-"
        ], stderr=subprocess.STDOUT, text=True)
        m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", ln_out, re.S)
        if m:
            stats = json.loads(m.group(0))
            in_i = float(stats["input_i"])
            in_tp = float(stats["input_tp"])
            if -16.5 <= in_i <= -12.5 and in_tp <= -0.8:
                passes.append(f"Audio loudness verified: {in_i:.1f} LUFS, Peak {in_tp:.1f} dBTP.")
            else:
                deductions.append((-10, f"Audio out of IG sweet spot: {in_i:.1f} LUFS / {in_tp:.1f} dBTP (want -14.5 +-2 LUFS, <= -1 dBTP)."))
                score -= 10

    # Check unwanted long black segments (>=0.45s inside timeline, ignoring clean fade-in/out <0.4s)
    bd_out = subprocess.check_output([
        ffmpeg, "-hide_banner", "-i", video_path, "-vf", "blackdetect=d=0.45:pix_th=0.08", "-an", "-f", "null", "-"
    ], stderr=subprocess.STDOUT, text=True)
    black_hits = re.findall(r"black_start:([0-9.]+)\s+black_end:([0-9.]+)\s+black_duration:([0-9.]+)", bd_out)
    # Ignore outro fade-out tail black if near very end
    mid_blacks = [b for b in black_hits if float(b[1]) < dur - 0.5]
    if mid_blacks:
        critical_failures.append(f"Black gap frames detected inside reel: {mid_blacks}")
        score -= 15
    else:
        passes.append("Zero unwanted mid-reel black frame gaps.")

    stem = Path(video_path).stem
    found_srts, found_thumbs, found_captions = _find_matching_deliverables(
        stem, srt_path=srt_path, caption_path=caption_path, thumb_path=thumb_path
    )
    score = _audit_subtitles_and_packaging(
        score, passes, deductions, critical_failures, None,
        found_srts, found_thumbs, found_captions, prohibited_terms, archetype
    )
    return _print_scorecard(score, passes, deductions, critical_failures)


def audit_resolve_mode(project_name=None, timeline_name=None, archetype="clinical_30fps",
                       srt_path=None, caption_path=None, thumb_path=None,
                       badge_mode="optional", prohibited_terms=None):
    prohibited_terms = prohibited_terms or []
    dvr_script = _import_resolve()
    if not dvr_script:
        print("[CRITICAL] DaVinciResolveScript not found (use --mode file --video <path> instead).")
        return 0, False, [], ["DaVinci Resolve Scripting unavailable"]

    resolve = dvr_script.scriptapp("Resolve")
    if not resolve:
        print("[CRITICAL] DaVinci Resolve is not running!")
        return 0, False, [], ["DaVinci Resolve not running"]

    pm = resolve.GetProjectManager()
    proj = pm.LoadProject(project_name) if project_name else pm.GetCurrentProject()
    tl = proj.GetCurrentTimeline() if proj else None
    if not proj or not tl:
        return 0, False, [], ["No active Resolve project or timeline"]

    if timeline_name:
        for idx in range(1, proj.GetTimelineCount() + 1):
            cand = proj.GetTimelineByIndex(idx)
            if cand and cand.GetName() == timeline_name:
                proj.SetCurrentTimeline(cand)
                tl = cand
                break

    score = 100
    deductions, passes, critical_failures = [], [], []
    print("=" * 70)
    print(f"   RPQI RESOLVE AUDIT ({archetype}) : {proj.GetName()} / {tl.GetName()}")
    print("=" * 70)

    # Media online check
    offline = []
    for t_type in ("video", "audio"):
        for t_idx in range(1, tl.GetTrackCount(t_type) + 1):
            for item in tl.GetItemListInTrack(t_type, t_idx) or []:
                mpi = item.GetMediaPoolItem()
                if mpi:
                    fp = mpi.GetClipProperty("File Path")
                    if fp and not os.path.exists(fp):
                        offline.append((item.GetName(), fp))
    if offline:
        critical_failures.append(f"MEDIA OFFLINE DETECTED: {offline[:3]}")
        score -= 25
    else:
        passes.append("All timeline media verified online.")

    v1_items = tl.GetItemListInTrack("video", 1) or []
    if not v1_items:
        critical_failures.append("Track V1 is empty.")
        score -= 25
    else:
        passes.append(f"V1 contains {len(v1_items)} clips.")
        if archetype in ("clinical_30fps", "retail_30fps") and len(v1_items) > 1:
            zooms = [item.GetProperty("ZoomX") for item in v1_items]
            if any(abs(zooms[i] - zooms[i - 1]) > 0.08 for i in range(1, len(zooms))):
                passes.append("Alternating V1 punch-ins verified.")
            else:
                deductions.append((-5, "V1 lacks alternating punch-in scale (1.17x / 1.32x)."))
                score -= 5

        if tl.GetEndFrame() > v1_items[-1].GetEnd():
            critical_failures.append(f"BLACK TAIL: Timeline ends {tl.GetEndFrame()} > V1 end {v1_items[-1].GetEnd()}.")
            score -= 10
        if any(v1_items[i].GetEnd() != v1_items[i + 1].GetStart() for i in range(len(v1_items) - 1)):
            critical_failures.append("Black gap detected between clips on V1.")
            score -= 10
        else:
            passes.append("Zero black gaps on V1.")

    v2_items = tl.GetItemListInTrack("video", 2) or []
    if v2_items:
        shaky = [(it.GetName(), it.GetProperty("DynamicZoomEase")) for it in v2_items if it.GetProperty("DynamicZoomEase")]
        if shaky:
            critical_failures.append(f"Zero-Shake violated (DynamicZoomEase != 0 on V2): {shaky}")
            score -= 10
        else:
            passes.append("Zero-Shake verified across V2 cutaways.")
    elif archetype == "clinical_30fps":
        deductions.append((-10, "Clinical archetype expects B-roll cutaways on Track V2."))
        score -= 10

    v3_items = tl.GetItemListInTrack("video", 3) or []
    if v3_items:
        non_png = [it.GetName() for it in v3_items if not it.GetName().lower().endswith(".png")]
        if non_png:
            critical_failures.append(f"V3 badges must be native .png stills: {non_png}")
            score -= 10
        else:
            passes.append(f"V3 contains {len(v3_items)} native PNG badges.")
    elif badge_mode == "required" and archetype != "editorial_60fps":
        deductions.append((-10, "Badge mode is 'required' but Track V3 is empty."))
        score -= 10

    a1_items = tl.GetItemListInTrack("audio", 1) or []
    a2_items = tl.GetItemListInTrack("audio", 2) or []
    if not a1_items:
        critical_failures.append("Track A1 is empty.")
        score -= 15
    else:
        passes.append(f"Audio A1 verified ({len(a1_items)} clips).")
    if archetype != "editorial_60fps" and not a2_items:
        deductions.append((-5, "Track A2 music bed missing."))
        score -= 5

    st_items = tl.GetItemListInTrack("subtitle", 1) if tl.GetTrackCount("subtitle") > 0 else []
    found_srts, found_thumbs, found_captions = _find_matching_deliverables(
        f"{proj.GetName()} {tl.GetName()}", srt_path=srt_path, caption_path=caption_path, thumb_path=thumb_path
    )
    score = _audit_subtitles_and_packaging(
        score, passes, deductions, critical_failures, st_items,
        found_srts, found_thumbs, found_captions, prohibited_terms, archetype
    )
    return _print_scorecard(score, passes, deductions, critical_failures)


def _print_scorecard(score, passes, deductions, critical_failures):
    score = max(0, score)
    print("\n" + "=" * 70)
    print(f"TOTAL RPQI SCORE: {score} / 100")
    print("=" * 70)
    for p in passes:
        print(f"  [PASS] {p}")
    for pts, msg in deductions:
        print(f"  [{pts} pts] {msg}")
    for fail in critical_failures:
        print(f"  [CRITICAL FAIL] {fail}")

    is_passing = (score >= 95) and (len(critical_failures) == 0)
    print("-" * 70)
    print("STATUS:", "PASSED (RPQI >= 95)" if is_passing else "FAILED (Re-edit required)")
    print("-" * 70)
    return score, is_passing, deductions, critical_failures


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Reel Producer Quality Index (RPQI) Dual-Engine Auditor")
    p.add_argument("--mode", choices=["auto", "resolve", "file"], default="auto")
    p.add_argument("--archetype", choices=["clinical_30fps", "retail_30fps", "editorial_60fps"], default="clinical_30fps")
    p.add_argument("--video", help="MP4 path for file-mode audit")
    p.add_argument("--project", help="Resolve project name")
    p.add_argument("--timeline", help="Resolve timeline name")
    p.add_argument("--srt", help="SRT subtitle file path")
    p.add_argument("--caption", help="Caption TXT file path")
    p.add_argument("--thumb", help="Cover Thumbnail image path")
    p.add_argument("--badge-mode", choices=["required", "optional", "none"], default="optional")
    p.add_argument("--prohibited", nargs="*", default=[], help="Terms disallowed in subtitles/captions")
    args = p.parse_args()

    mode = args.mode
    if mode == "auto":
        mode = "file" if args.video else "resolve"

    if mode == "file":
        if not args.video:
            p.error("--video is required when --mode file")
        _, ok, _, _ = audit_file_mode(
            args.video, archetype=args.archetype, srt_path=args.srt,
            caption_path=args.caption, thumb_path=args.thumb, prohibited_terms=args.prohibited
        )
    else:
        _, ok, _, _ = audit_resolve_mode(
            project_name=args.project, timeline_name=args.timeline, archetype=args.archetype,
            srt_path=args.srt, caption_path=args.caption, thumb_path=args.thumb,
            badge_mode=args.badge_mode, prohibited_terms=args.prohibited
        )
    sys.exit(0 if ok else 1)
