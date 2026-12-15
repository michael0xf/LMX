"""Measurement for the round-2 corrections of check_lmx_sources (Python 3.14, read-only)."""
import sys
from pathlib import Path, PureWindowsPath

print("python", sys.version.split()[0])
roots = [
    r"\\localhost\lmx_no_share_z\x.lmx",
    r"\\localhost\lmx_no_share_z\\y.lmx",
    "//localhost/s/x.lmx",
    "\\\\\\x.lmx",
    "\\\\x.lmx",
    "\\\\\\\\x.lmx",
    r"\\localhost",
    "\\\\localhost\\\\",
    r"\\localhost\share",
    r"\\localhost\share\\",
    r"\\localhost\\share\\x",
    r"\\srv\sh\\\x",
    r"\\?\C:\x.lmx",
    r"\\.\x",
    r"\x.lmx",
    r"\\\\x",
    "/x/y.lmx",
    "//x",
    r"C:\\a\\b",
    "C:x",
]
for s in roots:
    p = Path(s)
    print(repr(s).ljust(40), "str=" + repr(str(p)).ljust(44), "drive=" + repr(p.drive), "root=" + repr(p.root))

print("--- suffix (Path.suffix, 3.14)")
for n in ["..lm2", "...lm2", "..a.lm3", "a..lmx", ".b.lmx", ".lmx", "..lmx", "a.", "..a", "..lm2.lmx", "x.LMX", "a.lm2"]:
    print(repr(n).ljust(14), repr(PureWindowsPath(n).suffix))

print("--- lower and order")
print(repr("\u0130".lower()), [hex(ord(c)) for c in "\u0130".lower()])
print("i.lmx vs İ.lmx equal:", Path("t/i.lmx") == Path("t/\u0130.lmx"))
print("sorted:", [str(x) for x in sorted([Path("t/\u0130.lmx"), Path("t/i.lmx")])])
print("dedupe:", [str(x) for x in dict.fromkeys([Path("t/\u0130.lmx"), Path("t/i.lmx")])])
