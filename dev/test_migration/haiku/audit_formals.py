"""Acceptance item 1 (SONNET-HAIKU-TESTMIG-20261129-28): formals are the first declared places of each area.

For each batch text that has a base source (git show 2b3f59f0a:<base path>), the formals are read from the base header
`fn: NAME (ARGS) RET` / `sub: NAME (ARGS)` in order. In the batch text the area is the declared Structure `@: AREA (`
whose child body is named NAME; its direct child declarations before `return:` and before the body are compared with
the formals: the first k declared names must equal the formal names, in order (a field before a formal is a violation).
Read-only; prints the verdict per area.
Usage: python -I -B audit_formals.py
"""
import re
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
BASE = "2b3f59f0a"
BATCHES = ["batches/01", "batches/02", "batches/06"]

HEADER = re.compile(r"^(fn|sub):\s*([A-Za-z_]\w*)\s*\(")
AREA = re.compile(r"^(\s*)@[A-Za-z_.]*:\s*([A-Za-z_]\w*)\s*\(\s*$")
CHILD_BODY = re.compile(r"^\s*([A-Za-z_]\w*):\s*$")
DECL_NAME = re.compile(r"^[\s(]*(?:const:\s*\(?\s*)?[@A-Za-z_][\w.@\\]*\s*:\s*([A-Za-z_]\w*)")


def base_path(batch_rel):
    if batch_rel.startswith("batches/06/"):
        return batch_rel[len("batches/06/"):]
    return batch_rel.split("/", 2)[2]


def base_text(path):
    out = subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:{path}"], capture_output=True)
    return out.stdout.decode("utf-8", "replace") if out.returncode == 0 else None


def balanced_args(text, start):
    depth = 0
    for i in range(start, len(text)):
        c = text[i]
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return text[start + 1:i]
    return None


def split_top(args):
    parts, depth, cur = [], 0, ""
    for c in args:
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
        if c == ";" and depth == 0:
            parts.append(cur.strip())
            cur = ""
        else:
            cur += c
    if cur.strip():
        parts.append(cur.strip())
    return parts


def formal_names(base):
    """Headers in the order of the base file: a list of (name, formal names); branches keep their own headers."""
    out = []
    for line in base.split("\n"):
        m = HEADER.match(line.strip())
        if not m:
            continue
        name = m.group(2)
        open_at = line.index("(")
        args = balanced_args(line, open_at)
        if args is None:
            out.append((name, None))
            continue
        names = []
        for part in split_top(args):
            old = re.match(r"^@:\s*([A-Za-z_]\w*)\s", part)
            if old:
                names.append(old.group(1))
                continue
            mm = re.search(r"([A-Za-z_]\w*)\s*\)*\s*$", part)
            names.append(mm.group(1) if mm else part)
        out.append((name, names))
    return out


def declared_children(lines, header_index, indent):
    names = []
    for j in range(header_index + 1, len(lines)):
        line = lines[j]
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        ind = len(line) - len(line.lstrip(" "))
        if ind <= indent:
            break
        if ind != indent + 4:
            continue
        s = line.strip()
        if s.startswith("return:") or CHILD_BODY.match(line):
            break
        m = DECL_NAME.match(line)
        if m:
            names.append(m.group(1))
    return names


unmatched = []


def check(batch_file):
    rel = batch_file.relative_to(HERE).as_posix()
    base = base_text(base_path(rel))
    text = batch_file.read_text(encoding="utf-8")
    lines = text.split("\n")
    if base is None:
        return rel, [], "no base source"
    fn = formal_names(base)
    used_count = {}
    results = []
    for i, line in enumerate(lines):
        m = AREA.match(line)
        if not m:
            continue
        indent = len(m.group(1))
        area = m.group(2)
        children = declared_children(lines, i, indent)
        # which function this area holds: a child body named like a base function
        body_names = []
        for j in range(i + 1, len(lines)):
            l2 = lines[j]
            ind = len(l2) - len(l2.lstrip(" "))
            if l2.strip() and ind <= indent:
                break
            if l2.strip() and ind == indent + 4 and CHILD_BODY.match(l2):
                body_names.append(CHILD_BODY.match(l2).group(1))
        matched_here = False
        for fname in body_names:
            # the n-th area with this body matches the n-th base header with this name (branches keep their order)
            heads = [(n, f) for (n, f) in fn if n == fname and f is not None]
            used = used_count.get(fname, 0)
            if used >= len(heads):
                continue
            matched_here = True
            used_count[fname] = used + 1
            formals = heads[used][1]
            k = len(formals)
            first = children[:k]
            ok = first == formals
            results.append((area, fname, formals, first, ok))
        if not matched_here:
            unmatched.append((rel, i + 1, area, body_names))
    return rel, results, None


def main():
    bad = 0
    for b in BATCHES:
        for f in sorted((HERE / b).rglob("*.lm2")):
            rel, results, note = check(f)
            if note:
                continue
            for area, fname, formals, first, ok in results:
                status = "OK" if ok else "VIOLATION"
                if not ok:
                    bad += 1
                print(f"{status:9} {rel} area={area} body={fname} formals={formals} first={first}")
    print("violations", bad)
    print("areas without a matched base header:", len(unmatched))
    for rel, line, area, bodies in unmatched:
        print(f"  unmatched {rel}:{line} area={area} bodies={bodies}")


if __name__ == "__main__":
    main()
