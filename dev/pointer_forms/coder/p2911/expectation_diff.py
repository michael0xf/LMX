"""Print the expected tree of parser-suite fixtures next to a tree the tool prints.

    python -I -B expectation_diff.py EXPECTATIONS_JSON OUT_DIR TREE_FILE... [--]

coder, 4 December 2026. A lead's reading tool for the review of the parser suite: for each fixture whose tree
was saved as OUT_DIR/<name>.p0.txt (the tool's `-- p0 FILE` output) print the fixture's `stdout_exact` from
expectations.json, then the observed tree, then the first differing line. TREE_FILE arguments are the saved outputs.
"""
import json
import sys
from pathlib import Path


def main():
    rest = [a for a in sys.argv[1:] if a != "--"]
    if len(rest) < 2:
        raise SystemExit(__doc__)
    expectations = json.loads(Path(rest[0]).read_text(encoding="utf-8"))
    rows = expectations.get("cases", expectations.get("entries", expectations)) if isinstance(expectations, dict) else expectations
    by_path = {}
    if isinstance(rows, dict):
        items = rows.items()
    else:
        items = ((row.get("path"), row) for row in rows if isinstance(row, dict))
    for path, row in items:
        if isinstance(row, dict):
            by_path[path.replace("\\", "/")] = row
    for name in rest[1:]:
        saved = Path(name)
        stem = saved.name[:-len(".p0.txt")] if saved.name.endswith(".p0.txt") else saved.stem
        key = next((p for p in by_path if Path(p).name == stem), None)
        print("=" * 20, stem, "expected key:", key)
        if key is None:
            print("no expectation entry found")
            continue
        row = by_path[key]
        expected = row.get("stdout_exact") or row.get("stdout") or ""
        observed = saved.read_text(encoding="utf-8", errors="replace")
        observed_tree = "\n".join(l for l in observed.splitlines() if not l.startswith("l2_eternal_driver") and not l.startswith("FAIL"))
        exp_lines = expected.rstrip("\n").splitlines()
        obs_lines = observed_tree.rstrip("\n").splitlines()
        print(f"expected exit {row.get('exit')} | lines expected {len(exp_lines)} observed {len(obs_lines)}")
        shown = 0
        for index in range(max(len(exp_lines), len(obs_lines))):
            e = exp_lines[index] if index < len(exp_lines) else "<none>"
            o = obs_lines[index] if index < len(obs_lines) else "<none>"
            if e != o:
                print(f"  line {index + 1}: expected {e[:150]!r}")
                print(f"  line {index + 1}: observed {o[:150]!r}")
                shown += 1
                if shown >= 6:
                    break
        if not shown:
            print("  IDENTICAL")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
