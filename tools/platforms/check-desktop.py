#!/usr/bin/env python3
"""Audit the final desktop ZIPs, including shared libraries inside the kits.

Read imports without executing any payload. Device plugins and runtime dlopen
calls still need feature tests. Use readelf and objdump on Linux build hosts.
"""
import os
from pathlib import Path, PurePosixPath
import re
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

WINDOWS = set("""advapi32 bcrypt crypt32 dnsapi dwrite gdi32 imm32 iphlpapi
    kernel32 msvcrt ole32 secur32 setupapi shell32 user32 version winmm ws2_32""".split())
GLIBC = {"libm.so.6", "libc.so.6", "ld-linux-x86-64.so.2"}
MUSL = {"libc.so", "libc.musl-x86_64.so.1"}


def mach(data):
    """Parse LC_LOAD_DYLIB, weak, re-export and upward loads, including fat files."""
    if data[:4] == b"\xca\xfe\xba\xbe":
        for i in range(struct.unpack_from(">I", data, 4)[0]):
            off, size = struct.unpack_from(">II", data, 16 + 20*i)
            if off < 8 or off + size > len(data) or data[off:off+4] != b"\xcf\xfa\xed\xfe":
                raise ValueError("Expected 64-bit Mach-O slice")
            yield from mach(data[off:off+size])
        return
    at = 32
    for _ in range(struct.unpack_from("<I", data, 16)[0]):
        command, size = struct.unpack_from("<II", data, at)
        if size < 8 or at + size > len(data):
            raise ValueError("Invalid Mach-O load command")
        if command & 0x7fffffff in (12, 24, 31, 35):
            start = struct.unpack_from("<I", data, at+8)[0]
            if not 24 <= start < size:
                raise ValueError("Invalid Mach-O install name")
            yield data[at+start:at+size].split(b"\0", 1)[0].decode()
        at += size


def imports(file, pe):
    cmd = ["objdump", "-p"] if pe else ["readelf", "-d"]
    output = subprocess.check_output([*cmd, file], text=True, errors="replace",
                                     env=dict(os.environ, LC_ALL="C"))
    return re.findall(r"DLL Name:\s+(\S+)" if pe else r"\(NEEDED\).*\[([^\]]+)\]", output)


def check(path):
    count = 0
    missing = []
    with ZipFile(path) as archive, TemporaryDirectory() as work:
        members = set(archive.namelist())
        for item in archive.infolist():
            with archive.open(item) as source:
                magic = source.read(4)
            pe = magic.startswith(b"MZ")
            elf = magic == b"\x7fELF"
            parent = PurePosixPath(item.filename).parent
            if pe or elf:
                file = Path(work, "program")
                file.write_bytes(archive.read(item))
                needs = imports(file, pe)
            elif magic in (b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe"):
                needs = mach(archive.read(item))
            else:
                continue
            count += 1
            for name in needs:
                local = (parent / name.removeprefix("@loader_path/")).as_posix()
                if pe:
                    lib = name.lower()
                    if (lib.removesuffix(".dll") in WINDOWS or lib.startswith("api-ms-win-crt-")
                            or any(f.lower() == local.lower() for f in members)):
                        continue
                elif elf:
                    if local in members or (name in MUSL and str(parent/"ld-musl-x86_64.so.1") in members):
                        continue
                    if (path.name.startswith("LMX-Embedded-") or parent.name == "abi") and name in GLIBC:
                        continue
                elif (name.startswith(("/usr/lib/", "/System/Library/"))
                      or (name.startswith("@loader_path/") and local in members)):
                    continue
                missing.append(f"{item.filename} requires {name}")
    if missing or not count:
        raise SystemExit(f"{path.name}: " + ("\n".join(missing) or "no desktop binaries"))
    print(f"{path.name}: checked {count} executable images and their declared imports")


if __name__ == "__main__":
    if not sys.argv[1:]:
        sys.exit("usage: check-desktop.py ZIP ...")
    for filename in sys.argv[1:]:
        check(Path(filename))
