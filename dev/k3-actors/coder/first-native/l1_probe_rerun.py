"""A probe, not a gate: the native of the flat probe (tests/flat_unit_probe.lm2), built once by thread_gate.py, run again on WSL on another
copy of the two texts of the unit — seconds, no translation — and what it answered: its exit, the rule and the place of a refusal, or the
size of the C it printed. The copies stand in the folder build/l1-probe/<round> of the checkout (methods.l1, declarations.l1), made from
the kept unit by split_unit.py and changed by hand or by a script (a stand-in for each form the writers refuse), so that one native gives
the list of what the L1 writers refuse in the real unit and not one rule per run.

Usage: python l1_probe_rerun.py <checkout> <round> [<name of the binary in /tmp/k3-coder-gate, flat_unit_probe.bin>]
The binary is the one thread_gate.py built for the case (it names a case's binary by its name); a copy under another name keeps a
tree's writer while a newer tree is built. The output is kept beside it as flat_unit_probe.out and copied to the round's folder.
"""
from __future__ import annotations

from pathlib import Path
import subprocess
import sys

DISTRO = "Ubuntu"
HERE = Path(__file__).resolve().parent


def in_vm(path: Path) -> str:
    text = str(path.resolve())
    return f"/mnt/{text[0].lower()}/{text[3:].replace(chr(92), '/')}"


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__.split("\n")[0])
        return 2
    checkout, round_name = Path(sys.argv[1]).resolve(), sys.argv[2]
    for name in ("methods.l1", "declarations.l1"):
        if not (checkout / "build/l1-probe" / round_name / name).is_file():
            print("no %s in build/l1-probe/%s" % (name, round_name))
            return 2
    binary = sys.argv[3] if len(sys.argv) > 3 else "flat_unit_probe.bin"
    done = subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "sh", in_vm(HERE.parent / "gate/thread_gate_wsl.sh"), "run",
                           "/tmp/k3-coder-gate/" + binary, in_vm(checkout), "/tmp/k3-coder-gate/flat_unit_probe.out",
                           "LMX_FLAT_SOURCE=build/l1-probe/%s/methods.l1" % round_name, "LMX_FLAT_DECLS=build/l1-probe/%s/declarations.l1" % round_name],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")
    text = subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "cat", "/tmp/k3-coder-gate/flat_unit_probe.out"], capture_output=True,
                          text=True, encoding="utf-8", errors="replace").stdout
    (checkout / "build/l1-probe" / round_name / "probe.out").write_text(text, encoding="utf-8", newline="\n")
    lines = text.split("\n")
    print("%s: %s; the output has %d lines, %d bytes" % (round_name, (done.stdout + done.stderr).strip().split("\n")[-1], len(lines), len(text)))
    if len(lines) <= 12:
        for line in lines:
            print("   ", line[:400])
    else:
        for line in lines[:3] + ["..."] + lines[-6:]:
            print("   ", line[:400])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
