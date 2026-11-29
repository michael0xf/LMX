"""Rules 9, 14, 36 (509351e06, a48921a72): a `const:` area in R0 code (also inside an os branch) becomes a declaration in
DATA, `@: NAME (`, closed by `)`; its child bodies `BODY:` stay colon blocks closed by `end: BODY` (rule 14: a closer of
a removed heading names the body that now holds the code; a dedent of more than one level needs a closer). The checked
forms (check_texts.py): `end: child` inside the declaration parses, `end: NAME` after or inside `(...)` does not.

    const:                              @: NAME (
        NAME:                               formals, fields, return
            formals, fields, return         BODY:
            BODY:                               code
                code                        end: BODY
                                        )

Every line inside an open declaration moves one level left; blank lines inside an open declaration are dropped (a blank
line closes everything to the root). Refusal positions of class C texts are mapped to the new lines and written to
rework/positions.tsv for checking. Parse acceptance is checked by check_texts.py, not here.

Usage: python -I -B to_data_form.py          (rewrites the batch texts in place)
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TARGETS = [ROOT / "batches/01/tests/l2", ROOT / "batches/02/tests/l2", ROOT / "batches/p3/tools/lmx_dev/tests/probes",
           ROOT / "batches/06/selfbuild/tests/os/os_walk_values.lm2"]

CONST_RE = re.compile(r"^(\s*)const:\s*$")
NAME_RE = re.compile(r"^(\s*)([A-Za-z_][A-Za-z_0-9]*):\s*$")


def indent(line):
    return len(line) - len(line.lstrip(" "))


def transform(lines):
    """Return (new_lines, mapping old_index -> new_index)."""
    out = []
    stack = []  # (kind, old_header_indent, new_close_indent, name)
    mapping = {}
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if line.strip() == "":
            if not stack:
                out.append("")
                mapping[i] = len(out) - 1
            else:
                mapping[i] = len(out)  # dropped inside an open declaration
            i += 1
            continue
        o = indent(line)
        while stack and o <= stack[-1][1]:
            kind, h, close_at, name = stack.pop()
            if kind == "area":
                out.append(" " * close_at + ")")
            else:
                out.append(" " * close_at + "end: " + name)
        m = CONST_RE.match(line)
        if m and i + 1 < n and NAME_RE.match(lines[i + 1]) and indent(lines[i + 1]) == o + 4:
            name = NAME_RE.match(lines[i + 1]).group(2)
            out.append(" " * o + f"@: {name} (")
            stack.append(("area", o + 4, o, name))
            mapping[i] = len(out) - 1
            mapping[i + 1] = len(out) - 1
            i += 2
            continue
        nm = NAME_RE.match(line)
        if nm and stack:
            new_i = o - 4
            out.append(" " * new_i + nm.group(2) + ":")
            stack.append(("child", o, new_i, nm.group(2)))
            mapping[i] = len(out) - 1
            i += 1
            continue
        if stack:
            out.append(" " * (o - 4) + line.lstrip(" "))
        else:
            out.append(line)
        mapping[i] = len(out) - 1
        i += 1
    while stack:
        kind, h, close_at, name = stack.pop()
        out.append(" " * close_at + (")" if kind == "area" else "end: " + name))
    return out, mapping


def process(path, record):
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    if not any(CONST_RE.match(l) for l in lines):
        return False
    new_lines, mapping = transform(lines)
    if text.endswith("\n") and not "\n".join(new_lines).endswith("\n"):
        new_lines.append("")
    new_text = "\n".join(new_lines)
    rel = path.relative_to(ROOT).as_posix()
    if any(CONST_RE.match(l) for l in new_lines):
        raise SystemExit(f"const left in {rel}")
    if new_text.count("(") != new_text.count(")"):
        raise SystemExit(f"unbalanced parentheses in {rel}")
    path.write_text(new_text, encoding="utf-8", newline="\n")
    record[rel] = (lines, new_lines, mapping)
    return True


def main():
    record = {}
    changed = []
    for target in TARGETS:
        files = [target] if target.is_file() else sorted(target.rglob("*.lm2"))
        for f in files:
            if process(f, record):
                changed.append(f.relative_to(ROOT).as_posix())
    print("transformed", len(changed))
    old_positions = {
        "batches/01/tests/l2/bits/bit_mixed_refused.lm2": (8, 17),
        "batches/01/tests/l2/bits/bit_reference_refused.lm2": (7, 13),
        "batches/01/tests/l2/os/os_unknown_name_refused.lm2": (9, 29),
        "batches/01/tests/l2/os/os_branch_head_refused.lm2": (9, 5),
        "batches/01/tests/l2/os/os_branch_twice_refused.lm2": (9, 5),
        "batches/01/tests/l2/os/os_implements_refused.lm2": (27, 23),
        "batches/01/tests/l2/os/os_second_block_refused.lm2": (16, 1),
        "batches/p3/tools/lmx_dev/tests/probes/static_refused_name.lm2": (9, 29),
        "batches/p3/tools/lmx_dev/tests/probes/static_refused_type.lm2": (8, 13),
    }
    rows = [["file", "old_line", "old_col", "new_line", "new_col", "old_text", "new_text"]]
    for rel, (old_line, old_col) in old_positions.items():
        if rel not in record:
            print("no record for", rel)
            continue
        old_lines, new_lines, mapping = record[rel]
        old_idx = old_line - 1
        new_idx = mapping[old_idx]
        delta = indent(old_lines[old_idx]) - indent(new_lines[new_idx])
        new_col = old_col - delta
        old_txt = old_lines[old_idx][old_col - 1:old_col + 20].rstrip()
        new_txt = new_lines[new_idx][new_col - 1:new_col + 20].rstrip()
        rows.append([rel, str(old_line), str(old_col), str(new_idx + 1), str(new_col), old_txt, new_txt])
        print(f"{rel}: {old_line}:{old_col} '{old_txt}' -> {new_idx + 1}:{new_col} '{new_txt}'")
    with (HERE / "positions.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerows(rows)


if __name__ == "__main__":
    main()
