"""Compare the input manifests (inputs.sha256) of two build stages by name.

    python -I -B manifest_diff.py STAGE_A STAGE_B [--only-tests|--no-tests]

coder, 4 December 2026. A lead's reading tool: which effective sources differ between two stages (a green one and a
red one), so that a difference in verdicts is traced to named files. Each manifest line is `<sha256>  <path>`.
Prints: the counts, the paths only in A, only in B, and the paths whose bytes differ. `--no-tests` leaves out
`tests/` and other non-producer inputs; `--only-tests` prints only them.
"""
import sys
from pathlib import Path


def manifest(stage):
    entries = {}
    for line in (Path(stage) / "inputs.sha256").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if name in entries:
            raise SystemExit(f"duplicate manifest entry in {stage}: {name}")
        entries[name] = digest
    return entries


def main():
    rest = [a for a in sys.argv[1:] if not a.startswith("--")]
    mode = [a for a in sys.argv[1:] if a.startswith("--")]
    if len(rest) != 2:
        raise SystemExit(__doc__)
    a, b = manifest(rest[0]), manifest(rest[1])
    only_a = sorted(a.keys() - b.keys())
    only_b = sorted(b.keys() - a.keys())
    differ = sorted(p for p in a.keys() & b.keys() if a[p] != b[p])

    def is_test(path):
        return path.startswith(("tests/", "selfbuild/tests/", "dev/", "docs/"))

    def keep(path):
        if "--only-tests" in mode:
            return is_test(path)
        if "--no-tests" in mode:
            return not is_test(path)
        return True

    print(f"A = {rest[0]}: {len(a)} inputs")
    print(f"B = {rest[1]}: {len(b)} inputs")
    print(f"only in A: {sum(keep(p) for p in only_a)} (of {len(only_a)})")
    for p in only_a:
        if keep(p):
            print("  A-only", p)
    print(f"only in B: {sum(keep(p) for p in only_b)} (of {len(only_b)})")
    for p in only_b:
        if keep(p):
            print("  B-only", p)
    print(f"bytes differ: {sum(keep(p) for p in differ)} (of {len(differ)})")
    for p in differ:
        if keep(p):
            print(f"  differ  {a[p][:12]} -> {b[p][:12]}  {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
