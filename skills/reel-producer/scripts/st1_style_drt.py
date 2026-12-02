#!/usr/bin/env python3
"""
Automate DaVinci Resolve Subtitle Track (ST1) Track Style (Size, Position X, Position Y)
via lossless .drt XML Track FieldsBlob injection (avoids ST1.SetProperty() IPC crash).

Calibrated defaults for 1080x1920 Reels:
  Size = 25, Position X = 540, Position Y = 386
"""

import argparse
import binascii
import re
import struct
import zipfile


def build_st1_track_fields_blob(size: int = 25, pos_x: float = 540.0, pos_y: float = 386.0,
                                canvas_w: float = 1080.0, canvas_h: float = 1920.0,
                                enable_background: bool = False) -> str:
    """Build exact DaVinci Resolve <Sm2TiTrack> <FieldsBlob> hex for Track ST1 Track Style."""
    if size < 1 or size > 63:
        raise ValueError("Use size in [1..63] for single-byte varint encoding.")

    pb = bytearray(binascii.unhexlify(
        "0a3f08880118004a004a004a0808131a040a0208"
        + f"{size * 2:02x}"
        + "4a004a004a004a004a1808111a140a123a10"
    ))
    pb += struct.pack(">d", pos_x / canvas_w)
    pb += struct.pack(">d", pos_y / canvas_h)
    pb += binascii.unhexlify("4a004a004a004a004a00")
    assert len(pb) == 65

    if enable_background:
        pb += binascii.unhexlify(
            "0a4608364a004a004a04081d48004a1e08211a0b0a09117b14ae47e17a843f"
            "220b0a09117b14ae47e17a843f48004a04082248004a004a04081f48004a04082048004a04081e4800"
        )
        assert len(pb) == 137

    raw_hdr = ((len(pb) << 3) | 1).to_bytes(3, "little")
    zstd_frame = b"\x28\xb5\x2f\xfd\x20" + bytes([len(pb)]) + raw_hdr + bytes(pb)
    effect_ba = b"\x81" + zstd_frame
    ba_len = len(effect_ba)

    blob = bytearray()
    blob += binascii.unhexlify(
        "0000000100000003"
        "00000012004e0075006d004c00610079006500720073000000020000000000000000"
        "3e004500780063006c0075006400650054007200610063006b00460072006f006d00"
        "530065007100750065006e0063006500430061006300680069006e0067000000010001"
        "0000001e00450066006600650063007400460069006c00740065007200730042004100"
        "00000c00"
    )
    blob += struct.pack(">I", ba_len + 8)
    blob += struct.pack(">I", 2)
    blob += struct.pack(">I", ba_len)
    blob += effect_ba
    return blob.hex()


def patch_drt_st1_track_style(src_drt: str, dst_drt: str, size: int = 25,
                              pos_x: float = 540.0, pos_y: float = 386.0,
                              enable_background: bool = False) -> None:
    """Patch SubtitleTrackVec[0] <FieldsBlob> in an exported .drt archive."""
    new_blob = build_st1_track_fields_blob(
        size=size, pos_x=pos_x, pos_y=pos_y, enable_background=enable_background
    )
    with zipfile.ZipFile(src_drt, "r") as zin, zipfile.ZipFile(dst_drt, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if "SeqContainer" in item.filename and item.filename.endswith(".xml"):
                txt = data.decode("utf-8")
                pattern = r"(<SubtitleTrackVec>.*?<Sm2TiTrack[^>]*>\s*<FieldsBlob>)[0-9a-fA-F]*(</FieldsBlob>)"
                patched, count = re.subn(pattern, r"\g<1>" + new_blob + r"\g<2>", txt, count=1, flags=re.S)
                if count != 1:
                    raise RuntimeError(f"Expected 1 SubtitleTrackVec track FieldsBlob, found {count}.")
                data = patched.encode("utf-8")
            zout.writestr(item, data)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Patch DaVinci Resolve ST1 Track Style cleanly via .drt XML")
    ap.add_argument("--src", required=True)
    ap.add_argument("--dst", required=True)
    ap.add_argument("--size", type=int, default=25)
    ap.add_argument("--x", type=float, default=540.0)
    ap.add_argument("--y", type=float, default=386.0)
    ap.add_argument("--bg", action="store_true", help="Enable Resolve native ST1 Subtitle Background box")
    args = ap.parse_args()
    patch_drt_st1_track_style(
        args.src, args.dst, size=args.size, pos_x=args.x, pos_y=args.y, enable_background=args.bg
    )
    print(f"Patched ST1 Track Style (Size={args.size}, X={args.x}, Y={args.y}, Bg={args.bg}) -> {args.dst}")
