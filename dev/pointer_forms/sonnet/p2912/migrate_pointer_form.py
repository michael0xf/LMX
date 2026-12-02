"""Migrate the old pointer declaration `@: name T [value]` to `@T: name [value]` in the rows of the graph set (plan 29.12 step 5, the pointer declaration form; Opus, 2 December).

    python migrate_pointer_form.py OUT_DIR LIST_MD

T is a TYPE word: a primitive row spelling of the profile (the catalog, SPEC-L1-4 rows), a `c.` table spelling or a prefixed TYPE (`[]..`, `@..`). A program name (`@: p Model`) is NOT touched.
Comment lines (first non-blank character `#`) are NOT touched: the description lines stay. Goldens (.expected) are not touched. Only changed rows are written to OUT_DIR (an overlay of the stage's tests/graph);
LIST_MD gets every rewritten line, old and new. A marker `end: @` that closed a migrated block `@: name T` goes: `@T: name` is a one-line declaration (a4b: `end: @T`, `end: T`, `end: name` do not build)."""
import re
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
SRC = ROOT / "selfbuild/tests/graph"
ROWS = ("char schar short long llong float double flong signed uchar ushort unsigned uint ulong ullong size_t Boolean bool _Bool "
        "u8 uint8 u16 u32 u64 i8 int8 i16 i32 i64 f32 f64 int").split()
TYPE = r"(?:(?:" + "|".join(ROWS) + r")|c\.[A-Za-z_][A-Za-z_0-9]*|\[[^\]\s]*\][A-Za-z_@\[][^\s;()]*|@+(?:" + "|".join(ROWS) + r"))"
OLD = re.compile(r"@:([ \t]+)([A-Za-z_][A-Za-z_0-9]*)[ \t]+(" + TYPE + r")(?=[ \t;)]|$)")
HEAD = re.compile(r"\s*@[^:\s]+:")
MARKER = re.compile(r"\s*end: @\s*")


def migrate_line(line):
    if line.lstrip().startswith("#"):
        return line
    return OLD.sub(lambda m: "@%s:%s%s" % (m.group(3), m.group(1), m.group(2)), line)


def main():
    out_dir = Path(sys.argv[1])
    list_md = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    for p in sorted(SRC.glob("*.lm3")):
        text = p.read_bytes().decode("utf-8")
        lines = text.split("\n")
        changed = False
        for i, line in enumerate(lines):
            if line is None:
                continue
            new = migrate_line(line)
            if new == line:
                continue
            entries.append((p.name, i + 1, line.strip(), new.strip()))
            lines[i] = new
            changed = True
            if HEAD.match(new) and i + 1 < len(lines) and lines[i + 1] is not None and MARKER.fullmatch(lines[i + 1]):
                entries.append((p.name, i + 2, lines[i + 1].strip(), "(the line is removed)"))
                lines[i + 1] = None
        if changed:
            (out_dir / p.name).write_bytes("\n".join(x for x in lines if x is not None).encode("utf-8"))
    rows = sorted({e[0] for e in entries})
    with list_md.open("w", encoding="utf-8", newline="\n") as f:
        f.write("# Migration of the pointer declaration form `@: name T [value]` -> `@T: name [value]` (plan 29.12 step 5)\n\n")
        f.write("Opus's rule (2 December): T is a TYPE word (a primitive row, `c.` types, `[]..`, `@..`); `@: p Model` (a program name) is not touched; description lines and goldens stay. By script\n")
        f.write("(`migrate_pointer_form.py`, copied beside this file); the rewritten rows are the overlay `dev/pointer_forms/sonnet/s5/tests/graph/`.\n\n")
        f.write("%d rows, %d lines.\n\n| row | line | old | new |\n| --- | --- | --- | --- |\n" % (len(rows), len(entries)))
        for name, no, old, new in entries:
            f.write("| `%s` | %d | `%s` | `%s` |\n" % (name, no, old.replace("|", "\\|"), new.replace("|", "\\|")))
    print("rows", len(rows), "lines", len(entries))


main()
