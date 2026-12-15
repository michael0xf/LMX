"""Census of the wide-set rows that are red on two runs: marker then and now, the program's stated intent, the forms it uses.

    python -I -B red_rows_census.py OLD_ROWS NEW_ROWS FIXTURE_DIR [OUT.tsv]

coder, 4 December 2026. A lead's reading tool for the review of a corpus migration. For every row red on both runs
(the verdict's second field holds FAIL) it prints: name, the interpreter marker on the old and the new run, the first
line of the program's description (its stated intent), and the forms the program uses that the interpreter may not
execute (`call(`, `fncall(`, `sys\\compile`, `merge(`, `copy(`) -- so that a pin is never moved to «the statement is
not executed by this slice» while the program's intent is to run.
"""
import sys
from pathlib import Path


def verdicts(root):
    out = {}
    for verdict in Path(root).glob("graph-part*/graph-rows/*.verdict"):
        name = verdict.name[:-len(".verdict")]
        parts = [p.strip() for p in verdict.read_text(encoding="utf-8", errors="replace").split("|")]
        fields = parts[2].split() if len(parts) > 2 else []
        phase = next((f.split(":", 1)[1] for f in fields if f.startswith("interp:")), "")
        red = "FAIL" in parts[1] if len(parts) > 1 else True
        out[name] = (phase, red, parts[0])
    return out


def main():
    rest = sys.argv[1:]
    if len(rest) < 3:
        raise SystemExit(__doc__)
    old, new = verdicts(rest[0]), verdicts(rest[1])
    fixtures = Path(rest[2])
    rows = []
    for name in sorted(old.keys() & new.keys()):
        if not (old[name][1] and new[name][1]):
            continue
        source = None
        for suffix in (".lm3", ".lm2", ".lmx"):
            if (fixtures / (name + suffix)).is_file():
                source = fixtures / (name + suffix)
                break
        head, forms = "-", "-"
        if source:
            lines = [l for l in source.read_text(encoding="utf-8", errors="replace").splitlines() if l.startswith("#")]
            head = (lines[0] if lines else "-")[:150]
            text = source.read_text(encoding="utf-8", errors="replace")
            found = [f for f in ("call(", "fncall(", "sys\\compile", "merge(", "copy(", "length(", "typeof(", "post(") if f in text]
            forms = " ".join(found) or "-"
        rows.append((name, old[name][0] or "-", new[name][0] or "-", old[name][2], new[name][2], forms, head))
    print(f"red on both runs: {len(rows)}")
    for row in rows:
        print("\t".join(row))
    if len(rest) > 3:
        Path(rest[3]).write_text("name\told_marker\tnew_marker\told_exit\tnew_exit\tforms\tintent\n" +
                                "".join("\t".join(r) + "\n" for r in rows), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
