"""A probe, not a gate: the GROUP of the methods text in which the flat probe's refusal stands, found by halves on prefixes of the text.
The writer walks the text in its order (it refused in the order of the lines in every copy of 20 December), so a prefix of the methods
that ends where a group or a module begins is refused as looked for from the place of that refusal on: the smallest refused prefix ends
right before the group that holds it. About fourteen runs of the native, seconds each (a prefix without a refusal prints its C: longer).

Usage: python l1_prefix_bisect.py <checkout> <round folder (build/l1-probe/<round>)> <the text of the answer that names the refusal> [<first line to cut from>]
The copies are written to build/l1-probe/prefix of the checkout. The statement inside the group is then found by l1_bisect.py.
"""
from __future__ import annotations

from pathlib import Path
import os
import subprocess
import sys

DISTRO = "Ubuntu"
HERE = Path(__file__).resolve().parent


def in_vm(path: Path) -> str:
    text = str(path.resolve())
    return f"/mnt/{text[0].lower()}/{text[3:].replace(chr(92), '/')}"


def refused(checkout: Path, lines: list[str], expected: str) -> tuple[bool, str]:
    folder = checkout / "build/l1-probe/prefix"
    (folder / "methods.l1").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    done = subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "sh", in_vm(HERE.parent / "gate/thread_gate_wsl.sh"), "run",
                           "/tmp/k3-coder-gate/" + os.environ.get("L1_PROBE_BINARY", "flat_unit_probe.bin"), in_vm(checkout), "/tmp/k3-coder-gate/flat_unit_probe.out",
                           "LMX_FLAT_SOURCE=build/l1-probe/prefix/methods.l1", "LMX_FLAT_DECLS=build/l1-probe/prefix/declarations.l1"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")
    text = subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "cat", "/tmp/k3-coder-gate/flat_unit_probe.out"], capture_output=True,
                          text=True, encoding="utf-8", errors="replace").stdout
    said = (done.stdout + done.stderr).strip().split("\n")[-1] if (done.stdout + done.stderr).strip() else ""
    return said == "run exit 11" and expected in text, text[:300]


def main() -> int:
    if len(sys.argv) < 4:
        print(__doc__.split("\n")[0])
        return 2
    checkout = Path(sys.argv[1]).resolve()
    source = checkout / "build/l1-probe" / sys.argv[2]
    expected = sys.argv[3]
    folder = checkout / "build/l1-probe/prefix"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "declarations.l1").write_bytes((source / "declarations.l1").read_bytes())
    lines = (source / "methods.l1").read_text(encoding="utf-8").split("\n")
    # the cuts: where a module or a group of a module begins
    cuts = [number for number, line in enumerate(lines, 1)
            if line.endswith(":") and line[:-1].strip() and (len(line) - len(line.lstrip(" ")) in (0, 4))]
    # a prefix ends right BEFORE the line where a group begins: cuts[i] is the number of lines kept
    cuts = [number - 1 for number in cuts]
    if len(sys.argv) > 4:
        cuts = [number for number in cuts if number >= int(sys.argv[4]) - 1]
    whole, said = refused(checkout, lines, expected)
    if not whole:
        print("the copy itself is not refused as looked for: %s" % said.replace("\n", " | "))
        return 1
    lo, hi, runs = 0, len(cuts) - 1, 1          # the prefix of cuts[hi] lines is refused; the prefix of cuts[lo] lines may be
    good, said = refused(checkout, lines[:cuts[0]], expected)
    runs += 1
    if good:
        print("refused already in the first prefix: %s" % said.replace("\n", " | ")[:200])
        hi = 0
    while hi - lo > 1:
        middle = (lo + hi) // 2
        bad, said = refused(checkout, lines[:cuts[middle]], expected)
        runs += 1
        if bad:
            hi = middle
        else:
            lo = middle
    start, stop = cuts[hi] + 1, cuts[hi + 1] + 1 if hi + 1 < len(cuts) else len(lines)
    print("the refusal is in the group that begins at line %d and ends before %d (%d runs of the native):" % (start, stop, runs))
    for number in range(start, min(stop, start + 14)):
        print("%6d: %s" % (number, lines[number - 1][:200]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
