"""Check both output trees. Optionally use DLLs extracted from a real NT 4 VM."""
from pathlib import Path
import os
import re
import sqlite3
import subprocess
import sys

if len(sys.argv) not in (2, 3):
    sys.exit("usage: check.py OUTPUT [NT4_SYSTEM_DLL_DIRECTORY]")

out = Path(sys.argv[1]).resolve()
executables = []
for device, kind, calls in (
        ("console", 3, {"ReadConsoleInputW", "WriteConsoleOutputW"}),
        ("gdi", 2, {"CreateWindowExW", "ExtTextOutW", "PeekMessageW", "BitBlt", "StretchDIBits",
                    "CreateDIBSection", "PolyBezierTo", "FillPath", "TextOutW"})):
    folder = out / device
    exe = folder / "lmx.exe"
    executables.append(exe)
    dump = subprocess.check_output([os.getenv("OBJDUMP", "objdump"), "-p", exe],
                                   text=True, errors="replace", env=dict(os.environ, LC_ALL="C"))
    if re.search(r"\s_strtou?i64$", dump, re.M):
        sys.exit(f"{device}: imports a 64-bit conversion unavailable in the NT4 CRT")
    fields = dict(re.findall(r"^(\w+)\s+([0-9a-f]+)\b", dump, re.M))
    for name, value in {"Magic": "010b", "Subsystem": f"{kind:08x}",
                        "MajorOSystemVersion": "4", "MinorOSystemVersion": "0",
                        "MajorSubsystemVersion": "4", "MinorSubsystemVersion": "0",
                        "SizeOfStackReserve": "00800000"}.items():
        if fields.get(name) != value:
            sys.exit(f"{device}: unexpected {name} {fields.get(name)}")
    libs = {v.lower() for v in re.findall(r"DLL Name: (\S+)", dump)}
    supported = {"kernel32.dll", "user32.dll", "advapi32.dll", "ws2_32.dll", "msvcrt.dll"}
    if kind == 2:
        supported.add("gdi32.dll")
    if "file format pei-i386" not in dump or libs - supported:
        sys.exit(f"{device}: check PE32 architecture and DLLs {libs}")
    terminal = {"ReadConsoleOutputW", "WriteConsoleInputW", "CreateFileMappingW"}
    for name in calls | terminal | {"CreateThread", "TlsAlloc", "SetEvent", "WaitForSingleObject"}:
        if not re.search(r"\s" + name + r"$", dump, re.M):
            sys.exit(f"{device}: missing {name}")
    for name, source in [("lmx.lmx", out / "work/product/lmx.lmx"),
                         ("lmx.sqlite", out / "lmx.sqlite")]:
        if not source.stat().st_size or source.read_bytes() != (folder / name).read_bytes():
            sys.exit(f"{device}: mismatched {name}")
    print(f"{device}: PE32 i686, NT 4.0 headers, subsystem {kind}, matching graph and database")
db = sqlite3.connect((out / "lmx.sqlite").as_uri() + "?mode=ro", uri=True)
if db.execute("pragma integrity_check").fetchall() != [("ok",)]:
    sys.exit("Damaged SQLite database")
db.close()
if len(sys.argv) == 3:
    subprocess.run([sys.executable, Path(__file__).resolve().parents[1] / "check-exports.py",
                    sys.argv[2], *executables], check=True)
