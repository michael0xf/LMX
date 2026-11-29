"""Compare PE images excluding the two linker-written fields used by exe-same."""
from pathlib import Path
import sys


def masked_image(path):
    data = bytearray(path.read_bytes())
    if len(data) < 64 or data[:2] != b"MZ":
        raise ValueError(f"{path}: missing DOS header")
    pe = int.from_bytes(data[60:64], "little")
    if pe < 64 or pe + 92 > len(data) or data[pe:pe + 4] != b"PE\0\0":
        raise ValueError(f"{path}: invalid PE header")
    for start in (pe + 8, pe + 88):
        data[start:start + 4] = b"\0" * 4
    return data


def main(paths):
    if len(paths) != 2:
        print("usage: pe_mask_cmp.py LEFT.exe RIGHT.exe", file=sys.stderr)
        return 2
    try:
        first, second = (masked_image(Path(path)) for path in paths)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2
    changed = abs(len(first) - len(second)) + sum(a != b for a, b in zip(first, second))
    print(f"PE-MASKED differing bytes: {changed} (sizes {len(first)} {len(second)})")
    return int(changed != 0)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
