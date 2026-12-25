#!/usr/bin/env python3
"""Build the removal components for kernel 214 (helper, 25 December 2026).

Input: finder's sweep (dev/k3-work/finder/UNCALLED-214-REFS-20261225.tsv: verdict per row)
and the file of each row (dev/k3-work/finder/UNCALLED-20261225.tsv: same row numbers).
A NO-REF row becomes a removal only when its label heads exactly one line of its file on
kernel 214; any other row stays, with the reason written in MANIFEST.tsv.

Output: components/<file stem>/apply.py for every file that has a removal, and MANIFEST.tsv.
"""
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]  # the repository root (C:/Nyasha_Planet/LMX)
COMMIT = "94b9d978d"  # kernel 214
OLD = ROOT / "dev/k3-work/finder/UNCALLED-20261225.tsv"
SWEEP = ROOT / "dev/k3-work/finder/UNCALLED-214-REFS-20261225.tsv"
KERNEL_DIRS = ["lmx-dev/kernel-3/kernel", "lmx-dev/kernel-3/tests", "lmx-dev/kernel-3/programs"]

TEMPLATE = '''#!/usr/bin/env python3
"""Component {stem}: remove {count} method(s) that no reference reaches (kernel {commit}, helper 25 December 2026).

Usage: python apply.py <tree root>. Each method is found by its header line; a label that
heads two or more lines, or none, stops the run (see remove_methods.py).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from remove_methods import remove_methods

TARGETS = [
{targets}
]

if __name__ == "__main__":
    for line in remove_methods(sys.argv[1], TARGETS):
        print(line)
'''


def git_show(path):
    done = subprocess.run(["git", "-C", str(ROOT), "show", f"{COMMIT}:{path}"], capture_output=True)
    return done.stdout if done.returncode == 0 else None


def kernel_path(file_name):
    for directory in KERNEL_DIRS:
        candidate = f"{directory}/{file_name}"
        if git_show(candidate) is not None:
            return candidate
    return None


def main():
    old = {}
    for number, line in enumerate(OLD.read_text(encoding="utf-8").splitlines(), start=1):
        if number >= 6:
            old[number] = line.split("\t")  # [1] file, [2] module, [3] group, [4] method

    components = {}
    manifest = []
    for line in SWEEP.read_text(encoding="utf-8").splitlines()[1:]:
        row, module, group, method, verdict, kinds = line.split("\t")[:6]
        row = int(row)
        record = old[row]
        assert record[4] == method and record[2] == module, (row, record[:5], method)
        file_name = record[1]
        if verdict != "NO-REF":
            manifest.append([row, file_name, module, group, method, verdict, "KEEP", f"reference: {kinds}"])
            continue
        rel = kernel_path(file_name)
        if rel is None:
            manifest.append([row, file_name, module, group, method, verdict, "KEEP", "file not found on kernel 214"])
            continue
        text = git_show(rel).decode("utf-8").splitlines(keepends=True)
        pattern = re.compile(r"^\s*" + re.escape(method) + r"\s*:\s*(#.*)?$")
        count = sum(1 for item in text if pattern.match(item.rstrip("\r\n")))
        if count != 1:
            manifest.append([row, file_name, module, group, method, verdict, "KEEP",
                             f"label heads {count} lines on kernel 214: needs a hand decision"])
            continue
        components.setdefault(Path(file_name).stem, []).append((rel, method))
        manifest.append([row, file_name, module, group, method, verdict, "REMOVE",
                         "no reference (finder sweep over kernel 214)"])

    for stem, targets in sorted(components.items()):
        directory = HERE / "components" / stem
        directory.mkdir(parents=True, exist_ok=True)
        body = "\n".join(f'    ("{rel}", "{label}"),' for rel, label in targets)
        text = TEMPLATE.format(stem=stem, count=len(targets), commit=COMMIT, targets=body)
        (directory / "apply.py").write_text(text, encoding="utf-8", newline="\n")

    header = ["row", "file", "module", "group", "method", "verdict", "decision", "reason"]
    lines = ["\t".join(header)] + ["\t".join(str(cell) for cell in record) for record in manifest]
    (HERE / "MANIFEST.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    removed = sum(1 for record in manifest if record[6] == "REMOVE")
    kept = len(manifest) - removed
    print(f"components: {len(components)}  remove: {removed}  keep: {kept}")


if __name__ == "__main__":
    main()
