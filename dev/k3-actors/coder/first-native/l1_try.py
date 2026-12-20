"""A probe, not a gate: ONE experiment on a copy of the methods. The copy is made from a round's copy (whole, or a prefix of it that ends
where told), then the lines named are REPLACED by the text given, and the native of the flat probe runs on it: what it answered is printed.
Seconds. An experiment is to learn which statement is refused and which word of it is the trigger.

Usage: python l1_try.py <checkout> <base round> <new round> <lines of the prefix, 0 for the whole text> <new text of the line> <line> [<line> ...]
The binary is /tmp/k3-coder-gate/flat_unit_probe.bin, or the one the value of the environment L1_PROBE_BINARY names in that folder.
"""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys

DISTRO = "Ubuntu"
HERE = Path(__file__).resolve().parent


def in_vm(path: Path) -> str:
    text = str(path.resolve())
    return f"/mnt/{text[0].lower()}/{text[3:].replace(chr(92), '/')}"


def main() -> int:
    if len(sys.argv) < 7:
        print(__doc__.split("\n")[0])
        return 2
    checkout = Path(sys.argv[1]).resolve()
    base, new, count, text = sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
    numbers = [int(value) for value in sys.argv[6:]]
    source, folder = checkout / "build/l1-probe" / base, checkout / "build/l1-probe" / new
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source / "declarations.l1", folder / "declarations.l1")
    lines = (source / "methods.l1").read_text(encoding="utf-8").split("\n")
    if count:
        lines = lines[:count]
    for number in numbers:
        print("%d: %s" % (number, lines[number - 1].strip()[:160]))
        indent = len(lines[number - 1]) - len(lines[number - 1].lstrip(" "))
        lines[number - 1] = " " * indent + text
    (folder / "methods.l1").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "sh", in_vm(HERE.parent / "gate/thread_gate_wsl.sh"), "run",
                    "/tmp/k3-coder-gate/" + os.environ.get("L1_PROBE_BINARY", "flat_unit_probe.bin"), in_vm(checkout), "/tmp/k3-coder-gate/flat_unit_probe.out",
                    "LMX_FLAT_SOURCE=build/l1-probe/%s/methods.l1" % new, "LMX_FLAT_DECLS=build/l1-probe/%s/declarations.l1" % new],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "cat", "/tmp/k3-coder-gate/flat_unit_probe.out"], capture_output=True,
                         text=True, encoding="utf-8", errors="replace").stdout
    (folder / "probe.out").write_text(out, encoding="utf-8", newline="\n")
    shown = out.split("\n") if len(out) < 600 else ["[%d bytes of C printed: the unit of this copy is written]" % len(out.encode("utf-8"))]
    for line in shown[:6]:
        print("    " + line[:300])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
