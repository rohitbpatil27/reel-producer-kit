#!/usr/bin/env python3
"""
Portable Instagram Reels UI Safe-Zone Overlay Previewer (1080x1920).
Overlays top app bar (269px), bottom handle/caption safe bounds (Y=1248/1430),
and right action column (X=853..1080) over any exported frame.
"""

import argparse
import os
from PIL import Image, ImageDraw, ImageFont


def _load_font(size, bold=False):
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial Bold.ttf" if bold else "/Library/Fonts/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


def render_ig_ui_mockup(frame_path, out_path, handle="yourhandle"):
    handle = handle.lstrip("@")
    im = Image.open(frame_path).convert("RGBA")
    if im.size != (1080, 1920):
        im = im.resize((1080, 1920), Image.Resampling.LANCZOS)

    ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    # 1. Top UI danger bar (0..269px)
    d.rectangle([0, 0, 1080, 269], fill=(220, 38, 38, 45))
    d.line([(0, 269), (1080, 269)], fill=(239, 68, 68, 220), width=3)

    # 2. Bottom UI zone: organic @username/caption (~490px: Y=1430..1920) & Meta 35% conservative line (Y=1248)
    d.line([(0, 1248), (1080, 1248)], fill=(250, 204, 21, 180), width=2)
    d.rectangle([0, 1430, 1080, 1920], fill=(15, 23, 42, 130))
    d.line([(0, 1430), (1080, 1430)], fill=(239, 68, 68, 230), width=3)

    # 3. Right action icon column (227 x 768px lower-right: X=853..1080, Y=1152..1920)
    d.rectangle([853, 1152, 1080, 1920], fill=(220, 38, 38, 55))
    d.rectangle([853, 1152, 1080, 1920], outline=(239, 68, 68, 200), width=2)

    f_bold = _load_font(32, bold=True)
    f_reg = _load_font(27, bold=False)
    f_sm = _load_font(22, bold=True)

    d.ellipse([44, 1465, 112, 1533], fill=(255, 255, 255, 235), outline=(197, 160, 89, 255), width=3)
    d.text((130, 1478), f"@{handle}   •  Follow", fill=(255, 255, 255, 245), font=f_bold)
    d.text((44, 1560), "Sample Reel hook preview before cut...", fill=(241, 245, 249, 230), font=f_reg)
    d.text((44, 1602), "Tap to read full post details ... more", fill=(203, 213, 225, 220), font=f_reg)
    d.rounded_rectangle([44, 1665, 440, 1712], radius=20, fill=(255, 255, 255, 45))
    d.text((64, 1674), f"Original audio - {handle}", fill=(255, 255, 255, 230), font=f_sm)

    d.text((30, 236), "TOP IG HEADER (Y=0..269)", fill=(255, 220, 220, 240), font=f_sm)
    d.text((30, 1218), "META 35% BOTTOM LINE (Y=1248)", fill=(254, 240, 138, 235), font=f_sm)
    d.text((30, 1398), "ORGANIC @USERNAME / CAPTION TOP (Y=1430)", fill=(254, 202, 202, 245), font=f_sm)
    for idx, lbl in enumerate(["Like", "Comment", "Share", "More"]):
        cy = 1230 + idx * 135
        d.ellipse([940, cy, 1004, cy + 64], fill=(255, 255, 255, 190))
        d.text((935, cy + 70), lbl, fill=(255, 255, 255, 220), font=f_sm)

    comp = Image.alpha_composite(im, ov).convert("RGB")
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    comp.save(out_path, "JPEG", quality=92)
    print("Saved IG Safe-Zone UI Mockup check:", out_path)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Render 1080x1920 Instagram Reels UI safe-zone preview")
    p.add_argument("--frame", required=True, help="Input 1080x1920 sample frame image")
    p.add_argument("--out", required=True, help="Output preview JPEG path")
    p.add_argument("--handle", default="yourhandle", help="Creator @handle shown in bottom preview")
    args = p.parse_args()
    render_ig_ui_mockup(args.frame, args.out, args.handle)
