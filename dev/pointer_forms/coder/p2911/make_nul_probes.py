"""Write the two probe files that hold a NUL byte inside an exact identifier.

    python -I -B make_nul_probes.py [PROBES_DIR]

coder, 4 December 2026. The probes of the norm's «NUL inside the token» rule (grammar §5 :127; the inventory of helper
NAMES-KEYS-A and -H) cannot be tracked: git reads a file with a NUL as binary, and tools/check_docs.py refuses a tracked
file that git reads as binary unless it is named `-text`. The files are made here, byte for byte as the inventories
describe them, into PROBES_DIR (default dev/pointer_forms/helper/p2911/probes/names/cases):

    na_nul.lmx       `` `a<NUL>b` `` and a newline -- P0: error 30 «NUL byte in exact quoted identifier» at 1:3
    nh_01_nul.lm3    `` int: `a<NUL>b` 1 `` and a newline
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
FILES = {
    "na_nul.lmx": b"`a\x00b`\n",
    "nh_01_nul.lm3": b"int: `a\x00b` 1\n",
}


def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dev/pointer_forms/helper/p2911/probes/names/cases"
    folder.mkdir(parents=True, exist_ok=True)
    for name, data in FILES.items():
        (folder / name).write_bytes(data)
        print(f"{name}: {len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
