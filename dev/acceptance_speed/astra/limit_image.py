"""Run a static Linux ELF with a hard address-space ceiling and check its exit."""

import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys


def image_bytes(data: bytes) -> int:
    """Read ELF program headers. PT_LOAD memsz includes BSS, but omits stack and heap."""
    if data[:4] != b"\x7fELF" or data[4] not in (1, 2) or data[5] not in (1, 2):
        raise ValueError("Expected a Linux ELF executable")
    endian = "<" if data[5] == 1 else ">"
    if data[4] == 2:
        header = struct.unpack_from(endian + "HHIQQQIHHHHHH", data, 16)
        segment = struct.Struct(endian + "IIQQQQQQ")
        memsz = 6
    else:
        header = struct.unpack_from(endian + "HHIIIIIHHHHHH", data, 16)
        segment = struct.Struct(endian + "IIIIIIII")
        memsz = 5
    offset, stride, count = header[4], header[8], header[9]
    if stride < segment.size or offset + stride * count > len(data):
        raise ValueError("Invalid ELF program header table")
    total = 0
    for index in range(count):
        row = segment.unpack_from(data, offset + stride * index)
        if row[0] == 3:
            raise ValueError("This budget profile requires a static executable (PT_INTERP present)")
        if row[0] == 1:
            total += row[memsz]
    if not total:
        raise ValueError("ELF has no loadable image")
    return total


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bytes", type=int, default=1_000_000)
    parser.add_argument("--expect", type=int, required=True)
    parser.add_argument("program", type=Path)
    parser.add_argument("arguments", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if sys.platform != "linux" or args.bytes <= 0:
        parser.error("A Linux host and a positive byte limit are required")
    import resource

    exe = args.program.resolve(strict=True)
    data = exe.read_bytes()
    mapped = image_bytes(data)

    def set_limits() -> None:
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        resource.setrlimit(resource.RLIMIT_AS, (args.bytes, args.bytes))

    result = subprocess.run([str(exe), *args.arguments], preexec_fn=set_limits, timeout=120)
    print(json.dumps({"program": str(exe), "sha256": hashlib.sha256(data).hexdigest(),
                      "fileBytes": len(data), "loadSegmentBytes": mapped, "limitBytes": args.bytes,
                      "expectedExit": args.expect, "exit": result.returncode}))
    return int(result.returncode != args.expect)


if __name__ == "__main__":
    sys.exit(main())
