"""A probe, not a gate: WHICH METHOD holds a refusal of the flat probe whose node is NAMED (`refused at: <name>`). The writer stops at
its first refusal in ITS order, which is not the order of the text, and names the node alone; so every method of the copy whose text
spells the word is found, the bodies of a half of them are replaced by `return: 0`, and the halves are walked until one method is left
whose cut makes the refusal as looked for disappear: about log2 runs of the native, seconds each. The statements of that method are then
found by l1_bisect.py (the same word as its fourth argument).

Usage: python l1_cut_methods.py <checkout> <round folder (build/l1-probe/<round>)> <the text of the answer that names the refusal>
The copies are written to build/l1-probe/cut of the checkout. A method whose body is cut prints nothing of itself: a refusal caused
by what ANOTHER method calls in it is not seen here.
"""
from __future__ import annotations

from pathlib import Path
import os
import re
import subprocess
import sys

DISTRO = "Ubuntu"
HERE = Path(__file__).resolve().parent
CONTROL = ("if:", "else:", "while:", "return:")


def in_vm(path: Path) -> str:
    text = str(path.resolve())
    return f"/mnt/{text[0].lower()}/{text[3:].replace(chr(92), '/')}"


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def run(checkout: Path, lines: list[str], expected: str) -> tuple[bool, str]:
    folder = checkout / "build/l1-probe/cut"
    (folder / "methods.l1").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    done = subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "sh", in_vm(HERE.parent / "gate/thread_gate_wsl.sh"), "run",
                           "/tmp/k3-coder-gate/" + os.environ.get("L1_PROBE_BINARY", "flat_unit_probe.bin"), in_vm(checkout), "/tmp/k3-coder-gate/flat_unit_probe.out",
                           "LMX_FLAT_SOURCE=build/l1-probe/cut/methods.l1", "LMX_FLAT_DECLS=build/l1-probe/cut/declarations.l1"],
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
    expected = sys.argv[3]
    source = checkout / "build/l1-probe" / sys.argv[2]
    folder = checkout / "build/l1-probe/cut"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "declarations.l1").write_bytes((source / "declarations.l1").read_bytes())
    lines = (source / "methods.l1").read_text(encoding="utf-8").split("\n")
    word = expected.split("refused at:")[-1].strip()
    pattern = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(word) + r"(?![A-Za-z0-9_])")
    places: dict[int, list[int]] = {}
    head = 0
    for number, line in enumerate(lines, 1):
        stripped = line.strip()
        if line.startswith("        ") and not line.startswith("         ") and stripped.endswith(":") and not stripped.startswith(CONTROL):
            head = number
        if head and pattern.search(line):
            places.setdefault(head, []).append(number)
    whole, said = run(checkout, lines, expected)
    if not whole:
        print("the copy itself is not refused as looked for: %s" % said.replace("\n", " | "))
        return 1

    def cut(selected: list[int]) -> list[str]:
        out = list(lines)
        for method in sorted(selected, reverse=True):
            own = indent_of(out[method - 1])
            end = method
            while end < len(out) and (not out[end].strip() or indent_of(out[end]) > own):
                end += 1
            out[method:end] = [" " * (own + 4) + "return: 0"]
        return out

    found = sorted(places)
    print("%d methods spell the word %s: %s" % (len(found), word, ", ".join("%d %s" % (number, lines[number - 1].strip()) for number in found)), flush=True)
    still, said = run(checkout, cut(found), expected)
    if still:
        print("with all their bodies cut the copy is STILL refused as looked for: the node is not inside a method that spells the word (%s)"
              % said.replace("\n", " | ")[:200])
        return 1
    left, runs = found, 2
    while len(left) > 1:
        half = left[:len(left) // 2]
        still, said = run(checkout, cut(half), expected)
        runs += 1
        left = left[len(left) // 2:] if still else half
    number = left[0]
    own = indent_of(lines[number - 1])
    end = number
    while end < len(lines) and (not lines[end].strip() or indent_of(lines[end]) > own):
        end += 1
    print("the method: line %d, %s (to %d); %d runs of the native. Its lines that spell the word:" % (number, lines[number - 1].strip(), end, runs))
    for place in places[number]:
        print("%6d: %s" % (place, lines[place - 1][:220]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
