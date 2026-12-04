"""Compare the fixture texts of wide-set rows as two runs read them: two roots that each hold `tests/graph`.

    python -I -B fixture_diff.py LEFT_ROOT RIGHT_ROOT OUT.tsv LIST.tsv ...

coder, 4 December 2026. A lead's reading tool, found on 4 December: the wide set reads each row's program and its
`.expected` from one fixture root (the stage it was built with, or the checkout's `selfbuild`). A verdict difference
between two runs that read different texts says nothing about the kernel: it is compared only for a row whose two
texts are equal.

Each LIST is a wide-set TSV with the columns `name kind source pin entry`; `source` is read under each root.
OUT.tsv gets `part name kind source left_sha right_sha expected relation`. relation is `same` (the program and,
where both hold it, the expectation are equal), `expected-differs` (the program is equal, the expectation is not),
`differ` (the program is not), `left-only` or `right-only`. The summary goes to stdout.
"""
import hashlib
import sys
from pathlib import Path


def digest(path):
    if not path.is_file():
        return "-"
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def main():
    rest = sys.argv[1:]
    if len(rest) < 4:
        raise SystemExit(__doc__)
    left, right, out = Path(rest[0]), Path(rest[1]), Path(rest[2])
    counts = {}
    lines = []
    for number, name in enumerate(rest[3:], 1):
        for line in Path(name).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            fields = line.split("\t")
            if len(fields) < 3 or not fields[2].endswith((".lm3", ".lm2", ".lmx")):
                continue
            row, kind, source = fields[0], fields[1], fields[2]
            a, b = digest(left / source), digest(right / source)
            expectation = source.rsplit(".", 1)[0] + ".expected"
            e = "no"
            if (left / expectation).is_file() or (right / expectation).is_file():
                e = "same" if digest(left / expectation) == digest(right / expectation) else "differs"
            if a == "-":
                relation = "left-only"
            elif b == "-":
                relation = "right-only"
            elif a != b:
                relation = "differ"
            elif e == "differs":
                relation = "expected-differs"
            else:
                relation = "same"
            counts[relation] = counts.get(relation, 0) + 1
            lines.append("\t".join([str(number), row, kind, source, a, b, e, relation]))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"rows {len(lines)}: " + ", ".join(f"{k} {counts[k]}" for k in
          ("same", "expected-differs", "differ", "left-only", "right-only") if k in counts))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
