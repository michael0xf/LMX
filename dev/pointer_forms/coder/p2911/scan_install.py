"""Count the calls of the native installer in every effective source of an overlay tree and check them against the
signature the kernel and the recipe declare there.

    python -I -B dev/pointer_forms/coder/p2911/scan_install.py TREE

coder, 4 December 2026. The argument count of a call is read by its parentheses: the call ends at the parenthesis that
closes the one opened after the name. lmx_native_install takes eight arguments and lmx_native_install_spec nine; a
mismatch is printed with file and line and the script exits 1. Calls inside a string literal (the emitters' formats)
are reported separately and not judged.
"""
import sys
from pathlib import Path

tree = Path(sys.argv[1])
# The descriptor takes the graph first: eight parameters, the last one the spec.
NAMES = {"lmx_native_install": 8, "lmx_native_install_spec": 9, "lmx_graph_native_descriptor": 8}
bad = 0
counts = {name: [0, 0] for name in NAMES}
for path in sorted(tree.rglob("*.lm2")):
    rel = path.relative_to(tree).as_posix()
    for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").split("\n"), 1):
        for name in NAMES:
            at = line.find(name + "(")
            while at >= 0:
                inside = line.count('"', 0, at) % 2 == 1
                depth = 0
                end = -1
                args = 1
                for i in range(at + len(name), len(line)):
                    ch = line[i]
                    if ch == "(":
                        depth += 1
                    elif ch == ")":
                        depth -= 1
                        if depth == 0:
                            end = i
                            break
                    elif ch == "," and depth == 1:
                        args += 1
                text = line[at + len(name):end] if end > 0 else line[at + len(name):]
                if text.strip() in ("", ";"):
                    args = 0
                counts[name][1 if inside else 0] += 1
                if not inside and end > 0 and NAMES[name] is not None and args != NAMES[name]:
                    if not line.lstrip().startswith(("fn:", "sub:")):
                        bad += 1
                        print("MISMATCH %s:%d: %s takes %d, called with %d" % (rel, number, name, NAMES[name], args))
                at = line.find(name + "(", at + len(name) + 1)
for name in NAMES:
    print("%-30s in code %3d, inside string literals %3d" % (name, counts[name][0], counts[name][1]))
print("mismatches: %d" % bad)
raise SystemExit(1 if bad else 0)
