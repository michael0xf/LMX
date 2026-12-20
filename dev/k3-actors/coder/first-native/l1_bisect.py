"""A probe, not a gate: WHICH STATEMENT of one method the flat probe refuses, found by halves. The native of tests/flat_unit_probe.lm2
is run on copies of the methods in which the method's statements stop after a prefix of them (the lines after the prefix are left out:
the open blocks close where the text ends, and a block head left alone at the end is left out too). A prefix is «refused» when the native
answers exit 11; the first refused statement is the last line of the smallest refused prefix. About eight runs of the native, seconds each.

Usage: python l1_bisect.py <checkout> <round folder of a copy (build/l1-probe/<round>: methods.l1, declarations.l1)> <line of the method's head> [<text the answer must hold>]
The copies are written to build/l1-probe/bisect of the checkout. The writer stops at its FIRST refusal, and the first in its order is not
always the first in the text: give the text of the answer that names the refusal looked for (the word after «refused at:»), and a copy
refused for another reason counts as not refused.
"""
from __future__ import annotations

from pathlib import Path
import os
import subprocess
import sys

DISTRO = "Ubuntu"
HERE = Path(__file__).resolve().parent
HEADS = ("if:", "else:", "while:", "else: ")


def in_vm(path: Path) -> str:
    text = str(path.resolve())
    return f"/mnt/{text[0].lower()}/{text[3:].replace(chr(92), '/')}"


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def refused(checkout: Path, lines: list[str], expected: str) -> tuple[bool, str]:
    folder = checkout / "build/l1-probe/bisect"
    (folder / "methods.l1").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    done = subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "sh", in_vm(HERE.parent / "gate/thread_gate_wsl.sh"), "run",
                           "/tmp/k3-coder-gate/" + os.environ.get("L1_PROBE_BINARY", "flat_unit_probe.bin"), in_vm(checkout), "/tmp/k3-coder-gate/flat_unit_probe.out",
                           "LMX_FLAT_SOURCE=build/l1-probe/bisect/methods.l1", "LMX_FLAT_DECLS=build/l1-probe/bisect/declarations.l1"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")
    text = subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "cat", "/tmp/k3-coder-gate/flat_unit_probe.out"], capture_output=True,
                          text=True, encoding="utf-8", errors="replace").stdout
    said = (done.stdout + done.stderr).strip().split("\n")[-1] if (done.stdout + done.stderr).strip() else ""
    return said == "run exit 11" and expected in text, text[:300]


def main() -> int:
    if len(sys.argv) < 4:
        print(__doc__.split("\n")[0])
        return 2
    checkout, head = Path(sys.argv[1]).resolve(), int(sys.argv[3])
    expected = sys.argv[4] if len(sys.argv) > 4 else ""
    source = checkout / "build/l1-probe" / sys.argv[2]
    (checkout / "build/l1-probe/bisect").mkdir(parents=True, exist_ok=True)
    (checkout / "build/l1-probe/bisect/declarations.l1").write_bytes((source / "declarations.l1").read_bytes())
    lines = (source / "methods.l1").read_text(encoding="utf-8").split("\n")
    own = indent_of(lines[head - 1])
    end = head
    while end < len(lines) and (not lines[end].strip() or indent_of(lines[end]) > own):
        end += 1
    # the statements begin after the DATA of the method (its formals and `return:`): the first line deeper than the head
    first = head
    while first < end and indent_of(lines[first]) <= own + 4 and not lines[first].strip().endswith(":"):
        first += 1
    first += 1
    print("the method %s: lines %d to %d; its statements from %d" % (lines[head - 1].strip(), head, end, first))

    def prefix(stop: int) -> list[str]:
        """The methods with the method's lines after `stop` left out; a block head left alone at the end is left out too."""
        keep = stop
        while keep > first and (not lines[keep - 1].strip() or lines[keep - 1].strip().startswith(HEADS)):
            keep -= 1
        return lines[:keep] + lines[end:]

    bad, said = refused(checkout, prefix(end), expected)
    if not bad:
        print("the whole method is not refused as looked for: %s" % said.replace("\n", " | "))
        return 1
    good, said = refused(checkout, prefix(first), expected)
    print("prefix of %d statement lines: %s | %s" % (first - head, "refused" if good else "not refused", said.replace("\n", " | ")[:200]))
    if good:
        print("the refusal is not in this method (its shortest prefix without the name is refused too)")
        return 1
    lo, hi = first, end
    runs = 2
    while hi - lo > 1:
        middle = (lo + hi) // 2
        bad, said = refused(checkout, prefix(middle), expected)
        runs += 1
        if bad:
            hi = middle
        else:
            lo = middle
    print("the first refused prefix ends at line %d (of %d statements' lines); %d runs of the native. The last lines of that prefix:" % (hi, end, runs))
    for number in range(max(first, hi - 6), hi + 1):
        print("%6d: %s" % (number, lines[number - 1][:220]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
