"""Restore and HD-enhance raw conference/event photos for Instagram carousels."""

import argparse
import os
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps


def restore_folder(in_dir: str, out_dir: str, wb_strength: float = 0.4) -> None:
    os.makedirs(out_dir, exist_ok=True)
    exts = (".jpg", ".jpeg", ".png", ".webp")
    files = sorted(f for f in os.listdir(in_dir) if f.lower().endswith(exts))
    if not files:
        print(f"No image files found in {in_dir}")
        return

    for fn in files:
        src = os.path.join(in_dir, fn)
        im = ImageOps.exif_transpose(Image.open(src).convert("RGB"))
        arr = np.array(im, dtype=np.float32)

        # Gentle gray-world white balance blend to reduce indoor color casts
        avg_rgb = arr.mean(axis=(0, 1))
        gray = avg_rgb.mean()
        scale = gray / np.maximum(avg_rgb, 1.0)
        balanced = np.clip(arr * ((1.0 - wb_strength) + wb_strength * scale), 0, 255).astype(np.uint8)

        out_im = Image.fromarray(balanced)
        out_im = ImageEnhance.Contrast(out_im).enhance(1.12)
        out_im = ImageEnhance.Brightness(out_im).enhance(1.06)
        out_im = ImageEnhance.Color(out_im).enhance(1.08)
        out_im = out_im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=130, threshold=3))

        out_path = os.path.join(out_dir, os.path.splitext(fn)[0] + "_HD.jpg")
        out_im.save(out_path, quality=96)
        print(f"Saved {out_path} ({out_im.size[0]}x{out_im.size[1]})")


def main() -> None:
    parser = argparse.ArgumentParser(description="EXIF-orient, white-balance, and sharpen event photos.")
    parser.add_argument("--in", dest="in_dir", required=True, help="Input directory of raw photos")
    parser.add_argument("--out", dest="out_dir", required=True, help="Output directory for HD photos")
    parser.add_argument("--wb", type=float, default=0.4, help="White balance blend strength (0.0-1.0)")
    args = parser.parse_args()
    restore_folder(args.in_dir, args.out_dir, wb_strength=args.wb)


if __name__ == "__main__":
    main()
