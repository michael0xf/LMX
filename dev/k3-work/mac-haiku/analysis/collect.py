#!/usr/bin/env python3
# dev/k3-work/mac-haiku/analysis/collect.py (mac-haiku, 23 December 2026): read-only collection for the three questions of mac-sonnet about
# the refusals of the d91c2a732 table: (1) the forms of the spelled argument of sizeof in the 62 "a sizeof of what is no system TYPE" rows;
# (2) the pointers dereferenced in the 14 "a pointer to what the interpreter holds no record of" rows; (3) the program running_answer.
# Nothing is run: no interpreter, no window job. It reads the table, the pinned case list, the case folders the table run prepared, and
# the kernel of generation 3. Output: analysis/collect-d91c2a732.json beside this file.
import json
import pathlib
import re
from collections import Counter

REPO = pathlib.Path(__file__).resolve().parents[4]
SCR = pathlib.Path("/private/tmp/claude-501/s/431164140249/scratchpad")
TABLE = REPO / "dev/k3-work/mac-haiku/acceptance/TABLE-d91c2a732.md"
PIN_TSV = SCR / "pin-d91c2a732/tools/lmx_dev/acceptance_cases.tsv"
CASES = SCR / "table-cases"
KERNEL = SCR / "gen-d91c2a732/sources/kernel"
OUT = pathlib.Path(__file__).resolve().parent / "collect-d91c2a732.json"

SIZEOF_TEXT = "a sizeof of what is no system TYPE and no pointer"
PTR_TEXT = "a pointer to what the interpreter holds no record of"
# the scalar spellings the kernel registers in its spelled tables (types.lm2: spelled_description, spelled_bytes_alignment, spelled_numeric)
SYSTEM_RE = re.compile(r"(u?int(8|16|32|64)_t|size_t|ssize_t|uintptr_t|intptr_t|ptrdiff_t|u?char|u?short|u?int|u?long|u?longlong|"
                       r"ldouble|float|double|wchar_t|bool|unsigned( \w+)?|signed( \w+)?)")


def rows_of_table():
    rows, in_rows = {}, False
    for line in TABLE.read_text(encoding="utf-8").splitlines():
        if line.startswith("## Rows"):
            in_rows = True
            continue
        if not in_rows or not line.startswith("| ") or line.startswith("| case") or line.startswith("| ---"):
            continue
        parts = [p.strip() for p in line.strip().strip("|").split(" | ")]
        if len(parts) < 4:
            continue
        rows[parts[0]] = {"entry": parts[1].strip("`"), "outcome": parts[2], "words": parts[3].strip("`")}
    return rows


def pinned_cases():
    pin = {}
    for line in PIN_TSV.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        f = line.split("\t")
        if len(f) >= 4:
            pin[f[0]] = {"file": f[1], "entry": f[2], "expected": f[3]}
    return pin


STRING_RE = re.compile(r'"(?:\\.|[^"\\])*"')


def code_lines(text):
    # the text with the comment lines blanked and the contents of string literals emptied, so that a sizeof inside a comment or inside
    # the L1 text of a string is not counted; line numbers stay
    out = []
    for ln in text.splitlines():
        out.append("" if ln.lstrip().startswith("#") else STRING_RE.sub('""', ln))
    return "\n".join(out)


def sizeof_spellings(text):
    out = []
    for m in re.finditer(r"sizeof\(", text):
        i, depth, j = m.end(), 1, m.end()
        while j < len(text) and depth:
            depth += {"(": 1, ")": -1}.get(text[j], 0)
            j += 1
        if depth == 0:
            out.append((text[i:j - 1].strip(), text.count("\n", 0, m.start()) + 1))
    return out


def declared_names(text):
    kinds = {"struct": set(), "type": set(), "fnptr": set(), "enum": set()}
    for kind in kinds:
        kinds[kind] = set(re.findall(rf"^\s*{kind}:\s*([A-Za-z_]\w*)", text, re.M))
    return kinds


def classify(spelling, case_decl, kernel_decl, case_vars):
    s = spelling
    if SYSTEM_RE.fullmatch(s):
        return "system TYPE"
    if s.startswith("@") or s.startswith("(@") or s == "@@":
        return "pointer (@ form)"
    if "\\" in s:
        return "path with backslash"
    if "[" in s:
        return "indexed spelling"
    if "(" in s:
        return "call or cast"
    if re.fullmatch(r"[A-Za-z_]\w*", s):
        for kind in ("struct", "type", "fnptr", "enum"):
            if s in case_decl[kind]:
                return f"declared {kind} in the case files"
        for kind in ("struct", "type", "fnptr", "enum"):
            if s in kernel_decl[kind]:
                return f"declared {kind} in the kernel"
        if s in case_vars:
            return "name of a variable of the case (not a type)"
        return "undeclared name"
    return "other"


def pointer_lines(text):
    keep = []
    for n, ln in enumerate(code_lines(text).splitlines(), 1):
        if re.search(r"(?<![\w\\])@[A-Za-z_(]|cast:\s*\(@|:@|c\.[a-z_]|Memory\\|Arena\\|Message\\|\w@\s|\w@\[|\w@$", ln):
            keep.append((n, ln.rstrip()[:200]))
    return keep[:120]


def main():
    rows = rows_of_table()
    pin = pinned_cases()
    kernel_text = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in sorted(KERNEL.glob("*.lm2")))
    kernel_decl = declared_names(kernel_text)
    sized = sorted(c for c, r in rows.items() if SIZEOF_TEXT in r["words"])
    ptr = sorted(c for c, r in rows.items() if PTR_TEXT in r["words"])
    result = {"counts": {"rows": len(rows), "sizeof": len(sized), "pointer": len(ptr)},
              "sizeof": {}, "pointer": {}, "running_answer": {}}
    forms, spellings = Counter(), Counter()
    for case in sized:
        folder = CASES / case / "sources" / "test"
        files = sorted(folder.glob("*.lm2")) if folder.is_dir() else []
        own = pin.get(case, {}).get("file")
        entry = {"entry": rows[case]["entry"], "own_file": own, "files": [f.name for f in files], "sizeof": []}
        for f in files:
            text = code_lines(f.read_text(encoding="utf-8", errors="replace"))
            case_decl = declared_names(text)
            case_vars = set(re.findall(r"^\s*([a-z_]\w*)\s*:\s*[@\w\[]", text, re.M))
            for sp, line in sizeof_spellings(text):
                cls = classify(sp, case_decl, kernel_decl, case_vars)
                entry["sizeof"].append({"spelling": sp, "class": cls, "file": f.name, "line": line, "own": f.name == own})
                forms[cls] += 1
                spellings[sp] += 1
        entry["candidates"] = [s for s in entry["sizeof"] if s["class"] not in ("system TYPE", "pointer (@ form)")]
        result["sizeof"][case] = entry
    result["sizeof_forms"] = dict(forms.most_common())
    result["sizeof_spellings"] = dict(spellings.most_common())
    for case in ptr:
        folder = CASES / case / "sources" / "test"
        files = sorted(folder.glob("*.lm2")) if folder.is_dir() else []
        result["pointer"][case] = {"entry": rows[case]["entry"], "files": [f.name for f in files],
                                   "pointer_lines": {f.name: pointer_lines(f.read_text(encoding="utf-8", errors="replace")) for f in files}}
    ra = CASES / "running_answer" / "sources" / "test" / "running_answer.lm2"
    if ra.is_file():
        text = ra.read_text(encoding="utf-8", errors="replace")
        result["running_answer"] = {"entry": rows["running_answer"]["entry"], "outcome": rows["running_answer"]["outcome"],
                                    "words": rows["running_answer"]["words"], "lines": len(text.splitlines()),
                                    "pinned_file": pin.get("running_answer", {}).get("file")}
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print("rows", result["counts"], "-> wrote", OUT.name)
    print("sizeof forms:", result["sizeof_forms"])
    print("sizeof spellings (top 25):", list(result["sizeof_spellings"].items())[:25])
    print("cases with no sizeof in their own files:", [c for c, e in result["sizeof"].items() if not e["sizeof"]])


if __name__ == "__main__":
    main()
