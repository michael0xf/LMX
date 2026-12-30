"""Emit an optional 8x16 VGA fallback from a local DejaVu Sans Mono font.

The caller may regenerate font.h with Python 3, Pillow and fontTools.
Native ASCII and the DOS box-drawing range always retain the BIOS design.
"""
from pathlib import Path
import sys
from PIL import ImageFont
from fontTools.ttLib import TTFont

def row(values):
    return ", ".join(f"0x{v:02x}" for v in values)

def generate(path):
    font = ImageFont.truetype(path, 13)
    cmap = TTFont(path).getBestCmap()
    print("/* LMX DOS 8x16 supplement. Generated with font.py. See FONT.TXT. */")
    for page in ("cp437","cp866"):
        print(f"static const unsigned short {page}[128]={{")
        codes = list(map(ord,bytes(range(128,256)).decode(page)))
        for i in range(0,128,8):
            print("    "+row(codes[i:i+8])+",")
        print("};")
    print("static const struct { unsigned short code; unsigned char glyph[16]; } fallback[256]={")
    extra = "αβγΩΣμ·↑→↓…←×°−№—↩▶⌫●ρ√◀▭ƒ⇪⇄⇧↵↕↔✓■≈★σ⌕⇟⇞φ«»ωπ"
    slots = list(range(1,32))+list(range(242,256))
    assert len(set(extra))==len(slots) and extra[37]=="⌕"
    pairs = [(i,bytes([i]).decode("cp866")) for i in [*range(128,176),*range(224,242)]]
    pairs.extend(zip(slots,dict.fromkeys(extra)))
    for i,c in pairs:
        assert ord(c) in cmap,c
        mask,offset=font.getmask2(c,mode="1")
        width,height=mask.size
        data=[0]*16
        for y in range(height):
            for x in range(width):
                if mask[y*width+x]:
                    yy = y + offset[1]
                    xx = x + offset[0]
                    if 0<=yy<16 and 0<=xx<8:
                        data[yy]|=128>>xx
        assert any(data), c
        print(f"    [{i}]={{0x{ord(c):04x}, {{{row(data)}}}}}, /* {c} */")
    print("};")

if __name__ == "__main__":
    generate(sys.argv[1])
