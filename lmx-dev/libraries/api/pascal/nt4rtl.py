"""Prepare a private copy of the FPC 3.2.2 Win32 RTL for Windows NT 4.0."""
from pathlib import Path
import sys

if len(sys.argv) != 2:
    sys.exit("usage: nt4rtl.py PATH_TO_FPC_SOURCE_COPY")
source = Path(sys.argv[1]) / "rtl/win/systhrd.inc"
text = source.read_bytes()
lines = [s for s in text.splitlines() if s.startswith(b"function WinOpenThread(")]
resolve = b"WinSetThreadDescription:=TSetThreadDescription(WinGetProcAddress(KernelHandle, 'SetThreadDescription'));"
if (len(lines) != 1 or not lines[0].endswith(b"external KernelDLL name 'OpenThread';")
        or text.count(resolve) != 1 or text.count(b"WinOpenThread(") != 2):
    sys.exit("Use an unmodified copy of the FPC 3.2.2 Win32 RTL")
decl = lines[0]
sig = decl.split(b" external")[0].replace(b"function WinOpenThread", b"function")
text = text.replace(decl, b"type TWinOpenThread = " + sig + b"\nvar WinOpenThread: TWinOpenThread;")
# The thread-description path is only entered for an assigned callback.
# Resolve its prerequisite first. Older systems keep using the existing fallback.
text = text.replace(resolve, b"WinOpenThread:=TWinOpenThread(WinGetProcAddress(KernelHandle, 'OpenThread'));\n"
                    b"    if Assigned(WinOpenThread) then\n      " + resolve)
source.write_bytes(text)
