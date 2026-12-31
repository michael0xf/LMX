"""Attach the unmodified CWSDPMI r7 loader to both DJGPP COFF programs."""
from hashlib import sha256
from io import BytesIO
import os
from pathlib import Path
import struct
import sys
from urllib.request import urlopen
from zipfile import ZipFile

base = "https://www.delorie.com/pub/djgpp/current/v2misc/"
digest = "deacda0488e1cdd7c4a9f32fab45662b34c0ed6b2d7d4d13bc07041b62004a8c"


def distribution(out):
    # For offline builders keep the official archives together, or specify
    # CWSDPMI_ZIP explicitly. A supplied file must match the release exactly.
    djdev = Path(os.environ.get("DJDEV_ZIP", out / "deps/djdev205.zip"))
    archive = djdev.with_name("csdpmi7b.zip")
    if "CWSDPMI_ZIP" in os.environ:
        data = Path(os.environ["CWSDPMI_ZIP"]).read_bytes()
    elif archive.is_file():
        data = archive.read_bytes()
    else:
        with urlopen(base + archive.name, timeout=30) as response:
            data = response.read(1024 * 1024)
    if sha256(data).hexdigest() != digest:
        sys.exit("Expected the unmodified CWSDPMI r7 archive " + base + archive.name)
    with ZipFile(BytesIO(data)) as z:
        return z.read("bin/CWSDSTUB.EXE"), z.read("bin/cwsdpmi.doc")


def mz_size(data):
    if data[:2] != b"MZ" or len(data) < 512:
        sys.exit("Expected a DJGPP MZ loader")
    tail, pages = struct.unpack_from("<HH", data, 2)
    return (pages - 1) * 512 + (tail or 512)


def standalone(path, loader):
    exe = path.read_bytes()
    offset = mz_size(exe)
    if not 0 < offset < len(exe) or exe[offset:offset + 2] != b"L\x01":
        sys.exit(f"Missing i386 COFF payload in {path}")
    # The documented EXE2COFF + COPY /B procedure. Do not edit the stub
    # or the COFF payload, which also contains the application resources.
    path.write_bytes(loader + exe[offset:])


if __name__ == "__main__":
    out = Path(sys.argv[1])
    stub, notice = distribution(out)
    if mz_size(stub) != len(stub):
        sys.exit("Unexpected data after CWSDSTUB.EXE")
    for variant in ("terminal", "graphics"):
        standalone(out / variant / "LMX.EXE", stub)
    rights = ("Both LMX.EXE files include the unmodified CWSDSTUB.EXE from CWSDPMI r7.\n"
              "You have the right to receive CWSDPMI source code and binary updates.\n"
              f"Source: {base}csdpmi7s.zip\nBinary: {base}csdpmi7b.zip\n\n")
    (out / "CWSDPMI.txt").write_bytes(rights.encode("ascii") + notice.replace(b"\r\n", b"\n"))
