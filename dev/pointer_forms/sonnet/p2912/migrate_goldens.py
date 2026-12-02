"""Rewrite the declaration lines of the goldens (.expected) of the MIGRATED rows of the graph set by the same rule as the rows (migrate_pointer_form.py): a typed pointer prints `@T: name [value]`,
and inside a statement `(@T name value)` (Opus, 2 December: the print is canonical from the record, the golden's lines follow the text; nothing else in a golden changes). The golden of a row whose text
did not move stays (the .lm2 rows of the set are L2 sources).

    python migrate_goldens.py OUT_DIR LIST_MD
"""
import re
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
SRC = ROOT / "selfbuild/tests/graph"
OVERLAY = ROOT / "dev/pointer_forms/sonnet/s5/tests/graph"
ROWS = ("char schar short long llong float double flong signed uchar ushort unsigned uint ulong ullong size_t Boolean bool _Bool "
        "u8 uint8 u16 u32 u64 i8 int8 i16 i32 i64 f32 f64 int").split()
TYPE = r"(?:(?:" + "|".join(ROWS) + r")|c\.[A-Za-z_][A-Za-z_0-9]*|\[[^\]\s]*\][A-Za-z_@\[][^\s;()]*|@+(?:" + "|".join(ROWS) + r"))"
OLD = re.compile(r"@:([ \t]+)([A-Za-z_][A-Za-z_0-9]*)[ \t]+(" + TYPE + r")(?=[ \t;)]|$)")
EXPR = re.compile(r"[(]@ ([A-Za-z_][A-Za-z_0-9]*) (" + TYPE + r")(?=[ )])")
HEADING = "\n## The goldens (`.expected`)"


def main():
    out_dir = Path(sys.argv[1])
    list_md = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    for p in sorted(SRC.glob("*.expected")):
        if not (OVERLAY / (p.stem + ".lm3")).exists():
            continue
        lines = p.read_bytes().decode("utf-8").split("\n")
        changed = False
        for i, line in enumerate(lines):
            if line.lstrip().startswith("#"):
                continue
            new = OLD.sub(lambda m: "@%s:%s%s" % (m.group(3), m.group(1), m.group(2)), line)
            new = EXPR.sub(lambda m: "(@%s %s" % (m.group(2), m.group(1)), new)
            if new != line:
                entries.append((p.name, i + 1, line.strip(), new.strip()))
                lines[i] = new
                changed = True
        if changed:
            (out_dir / p.name).write_bytes("\n".join(lines).encode("utf-8"))
    rows = sorted({e[0] for e in entries})
    existing = list_md.read_text(encoding="utf-8")
    cut = existing.find(HEADING)
    if cut >= 0:
        existing = existing[:cut]
    with list_md.open("w", encoding="utf-8", newline="\n") as f:
        f.write(existing.rstrip("\n") + "\n")
        f.write(HEADING + ": the declaration lines follow the text (Opus, 2 December)\n\n")
        f.write("The print is canonical from the record: a typed pointer prints `@T: name [value]`, and inside a statement `(@T name value)`. Same rule, by `migrate_goldens.py`; nothing else in a golden changes. ")
        f.write("Only the goldens of the migrated rows move. Overlay `dev/pointer_forms/sonnet/s5/tests/graph/*.expected`.\n\n")
        f.write("%d goldens, %d lines.\n\n| golden | line | old | new |\n| --- | --- | --- | --- |\n" % (len(rows), len(entries)))
        for name, no, old, new in entries:
            f.write("| `%s` | %d | `%s` | `%s` |\n" % (name, no, old.replace("|", "\\|"), new.replace("|", "\\|")))
    print("goldens", len(rows), "lines", len(entries))


main()
