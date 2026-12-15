"""H15b index v2 (scratch tool): one row per (line, class), so a line that touches two operators is listed for each.

Field accesses (x\\length, x\\parent, x\\capacity) are separate from calls: a namespace call (Child\\parent\\name(...)) and
a method call (Thread\\item_to_ref_lmx\\parent(x)) get their own classes and are not field accesses. Fence lines (---)
and comment lines (-- not followed by more dashes) are not code. The block chain is the stack of pure headers
(name: with no value after the colon), by indentation.

Output: TSV with columns file, line, class, method, text; and headers.tsv (every block header: file, line, block).
usage: index_sites_v2.py REPO_ROOT OUTPUT_TSV
"""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
OUT = Path(sys.argv[2])

CLASSES = [
    ("length_field", re.compile(r"\\length\b(?!\s*\()(?!\\\w+\s*\()")),
    ("length_call", re.compile(r"\\length\s*\(|(?<![\\\w])length\s*\(")),
    ("parent_field", re.compile(r"\\parent\b(?!\s*\()(?!\\\w+\s*\()")),
    ("parent_namespace_call", re.compile(r"\\parent\\\w+\s*\(")),
    ("parent_call", re.compile(r"\\parent\s*\(|(?<![\\\w])parent\s*\(")),
    ("parent_bare_write", re.compile(r"(?<![\\\w])parent\s*:=")),
    ("capacity_field", re.compile(r"\\capacity\b(?!\s*\()(?!\\\w+\s*\()")),
    ("capacity_local_write", re.compile(r"(?<![\\\w])capacity\s*:=")),
    ("reserve_call", re.compile(r"\\reserve\b\s*\(|(?<![\\\w])reserve\s*\(")),
    ("resize_call", re.compile(r"\\resize\b\s*\(|(?<![\\\w])resize\s*\(")),
    ("loop", re.compile(r"^\s*(while|for):")),
    ("membership_move", re.compile(r"\\(contains|append|remove)\b")),
    ("allocation", re.compile(r"allocate\(|reallocate\(|\\bytes\\\w+\(|\\create\s*\([^)]*\b(capacity|length|count|size)\b")),
    ("index_call", re.compile(r"\\index\w*\s*\(|(?<![\\\w])index\w*\s*\(")),
]


def is_fence(stripped: str) -> bool:
    return stripped.startswith("---")


def is_comment(stripped: str) -> bool:
    return stripped.startswith("--") and not stripped.startswith("---")


def main() -> None:
    files = sorted(list((ROOT / "lmx-dev/kernel-draft/kernel").glob("*.lm2"))
                   + list((ROOT / "lmx-dev/kernel-draft/tests").glob("*.lm2")))
    rows = []
    headers = []
    counts = {name: 0 for name, _ in CLASSES}
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        stack = []  # (indent, name) of open pure headers
        for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            stripped = raw.strip()
            if not stripped or is_fence(stripped) or is_comment(stripped):
                continue
            indent = len(raw) - len(raw.lstrip(" "))
            while stack and stack[-1][0] >= indent:
                stack.pop()
            method = "\\".join(name for _, name in stack)
            if stripped.endswith(":") and " " not in stripped[:-1]:
                name = stripped[:-1]
                headers.append((rel, number, method + ("\\" if method else "") + name))
                stack.append((indent, name))
                continue
            for cls, pattern in CLASSES:
                if pattern.search(stripped):
                    counts[cls] += 1
                    rows.append((rel, number, cls, method, stripped))
    with OUT.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("file\tline\tclass\tmethod\ttext\n")
        for rel, number, cls, method, text in rows:
            handle.write(f"{rel}\t{number}\t{cls}\t{method}\t{text}\n")
    header_path = OUT.with_name("headers.tsv")
    with header_path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("file\tline\tblock\n")
        for rel, number, block in headers:
            handle.write(f"{rel}\t{number}\t{block}\n")
    print("files", len(files), "rows", len(rows), "block headers", len(headers))
    for name, count in counts.items():
        print(f"{name:22} {count}")


if __name__ == "__main__":
    main()
