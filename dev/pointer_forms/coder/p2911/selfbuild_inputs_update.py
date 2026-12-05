"""Refresh the lines of selfbuild/inputs.sha256 for the named files of selfbuild/.

    python -I -B selfbuild_inputs_update.py --check
    python -I -B selfbuild_inputs_update.py RELATIVE_PATH...

RELATIVE_PATH is written as in the list (relative to selfbuild/): src/l2src/l1_backend_text.lm2, tools/build.lm2.
A file that is not in the list is refused here (a new file is entered by the step that makes it); the hash of a
file that is not named is not touched. The list is rewritten byte for byte except the hash words that changed.

coder, 5 December 2026. Why: every build verifies the list against the directory first (lw_build.sh:
`TOOL 0 entry 0 -- verify inputs.sha256 STAGE`), so a change of a listed source goes to git together with its
line -- as the author's commit 6d4e63bfc did for eight files. The hash is of the file's bytes as git holds them
(the sources are `text=auto eol=lf` and LF in the working tree). --check names every row whose file is missing
or differs, and is what the tool's own `verify` command looks at.
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
LIST = ROOT / "selfbuild/inputs.sha256"
HOME = ROOT / "selfbuild"


def rows():
    return LIST.read_bytes().split(b"\n")


def check():
    bad = 0
    for n, row in enumerate(rows()):
        if not row.strip():
            continue
        word, _, rel = row.partition(b"  ")
        path = HOME / rel.decode("utf-8")
        if not path.is_file():
            print("MISSING  line %d  %s" % (n + 1, rel.decode("utf-8")))
            bad += 1
            continue
        now = hashlib.sha256(path.read_bytes()).hexdigest().encode()
        if now != word:
            print("DIFFERS  line %d  %s  listed %s  file %s" % (n + 1, rel.decode("utf-8"), word[:16].decode(), now[:16].decode()))
            bad += 1
    print("%s: %d rows differ or are missing" % (LIST.as_posix(), bad))
    return 1 if bad else 0


def update(names):
    lines = rows()
    for name in names:
        rel = name.encode("utf-8")
        at = [i for i, row in enumerate(lines) if row.strip() and row.partition(b"  ")[2] == rel]
        if len(at) != 1:
            print("REFUSED: %s is named %d times in the list (a new file is entered by the step that makes it)" % (name, len(at)))
            return 2
        path = HOME / name
        if not path.is_file():
            print("REFUSED: selfbuild/%s is not a file" % name)
            return 2
        old = lines[at[0]].partition(b"  ")[0]
        new = hashlib.sha256(path.read_bytes()).hexdigest().encode()
        if old == new:
            print("same     %s  %s" % (name, new[:16].decode()))
            continue
        lines[at[0]] = new + b"  " + rel
        print("changed  %s  %s -> %s  (line %d)" % (name, old[:16].decode(), new[:16].decode(), at[0] + 1))
    LIST.write_bytes(b"\n".join(lines))
    return 0


def main():
    args = sys.argv[1:]
    if args[:1] == ["--check"]:
        return check()
    if not args:
        print(__doc__)
        return 2
    return update(args)


if __name__ == "__main__":
    raise SystemExit(main())
