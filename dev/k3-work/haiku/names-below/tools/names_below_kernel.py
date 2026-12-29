# names_below_mover4.py (haiku, 29 December 2026). Opus's rule: a line of DATA that names a name declared BELOW it (same level or further out) is moved
# with its group: the ancestor of the naming line that stands on the declaration's level goes right AFTER the LAST declaration of the names the group names
# on that level. Not moved (reported): a line inside a METHOD (a block with return:/run:); a method input default (@( in the line) -> METHOD-INPUT;
# a circle (the group's own name is named again in the declaration's subtree). Repeats until no line of DATA names what stands below (capped).
# Declarations: name: / name :type / name :@ ... (a name, a colon, then a space or the end). Writes moved3 only; reads the repository files (read only).
# Structural check per file: the multiset of (line, chain of ancestor headers) is equal before and after, so only the order of siblings changes.
import collections
import os
import re
import sys

REPO = r"C:\Nyasha_Planet\LMX"
SCOPE = r"C:\Nyasha_Planet\LMX\dev\k3-work\haiku\names-below\SCOPE-20261229.tsv"
OUT = r"C:\Nyasha_Planet\LMX\dev\k3-work\haiku\names-below\kernel-232L-moved"
BASE = "refs/opus/232L"

TOKEN = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
DECL = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*::?(?!=)")  # a colon not followed by = (x := is an assignment, not a declaration)


def norm(s):
    return " ".join(s.split())


def indent(s):
    return len(s) - len(s.lstrip(" "))


def decl_name(line):
    m = DECL.match(line.strip())
    return m.group(1) if m else None


def parse(lines):
    content = [i for i, l in enumerate(lines) if l.strip() and not l.lstrip().startswith("#")]
    parent = {}
    stack = []
    for i in content:
        ind = indent(lines[i])
        while stack and indent(lines[stack[-1]]) >= ind:
            stack.pop()
        parent[i] = stack[-1] if stack else None
        stack.append(i)
    children = collections.defaultdict(list)
    for i in content:
        children[parent[i]].append(i)
    end = {}
    for i in reversed(content):
        end[i] = max([i] + [end[k] for k in children.get(i, [])])
    return content, parent, children, end


KW = {"if", "else", "elif", "while", "for", "return", "throw", "catch", "try", "switch", "case", "break", "continue", "throws", "run"}
PATH_CALL = re.compile(r"^[A-Za-z_]\w*(\\\w+)+\(")


def is_statement(s):
    t = s.strip()
    m = re.match(r"([A-Za-z_]\w*)", t)
    if m and m.group(1) in KW:
        rest = t[len(m.group(1)):]
        if rest == "" or rest[0] in ": \t":
            return True
    if ":=" in t or re.search(r"\s(\+=|-=|\*=|/=)\s", t):
        return True
    if PATH_CALL.match(t) and not DECL.match(t):
        return True
    return False


def is_method(lines, children, node):
    return node is not None and any(is_statement(lines[k]) for k in children.get(node, []))


def contains_method(lines, children, node):
    if node is None:
        return False
    if is_method(lines, children, node):
        return True
    return any(contains_method(lines, children, k) for k in children.get(node, []))


def find_move(lines, row):
    name, text, table_line, dangerous = row
    content, parent, children, end = parse(lines)
    decls = [i for i in content if decl_name(lines[i]) == name]
    if not decls:
        return ("no-declaration", "the name has no declaration line in the file")
    key = norm(text)[:40]
    cands = [i for i in content if name in TOKEN.findall(lines[i]) and decl_name(lines[i]) != name
             and key and key in norm(lines[i])]
    if not cands:
        return ("no-line", "the naming line is not found by its text")
    cands.sort(key=lambda i: abs((i + 1) - table_line) if table_line else 0)
    for n in cands:
        for d in [d for d in decls if d > n]:
            node = n
            while node is not None and parent.get(node) != parent.get(d):
                node = parent.get(node)
            if node is None:
                continue
            x = node
            if contains_method(lines, children, x):
                return ("method", "the group holds a METHOD (statements, return:, throws:): only DATA is moved, so not moved")
            chain = []
            p = n
            while p is not None:
                chain.append(p)
                if p == x:
                    break
                p = parent.get(p)
            if any(is_method(lines, children, q) for q in chain):
                if "@(" in lines[n] or "by :" in lines[n]:
                    return ("METHOD-INPUT", "a default of a method input: for fable_pc")
                return ("method", "the naming line sits in a METHOD (a block with return: or run:) and names a sibling or further out: not moved")
            x_name = decl_name(lines[x])
            decl_refs = set()
            for k in range(d, end[d] + 1):
                decl_refs.update(TOKEN.findall(lines[k]))
            if x_name and x_name in decl_refs:
                return ("circle", "the group and the declaration name each other: for fable_pc")
            group_tokens = set()
            for k in range(x, end[x] + 1):
                group_tokens.update(TOKEN.findall(lines[k]))
            targets = {d}
            for dd in content:
                if dd > end[x] and parent.get(dd) == parent.get(d) and decl_name(lines[dd]) in group_tokens:
                    targets.add(dd)
            last = max(end[t] for t in targets)
            if last <= end[x]:
                return ("already-below", "the naming line is already below its declaration")
            level = decl_name(lines[parent[x]]) if parent.get(x) is not None else "root"
            return ("move", (x, end[x], last, x_name, decl_name(lines[d]), level))
    if any(d > n for n in cands for d in decls):
        return ("not-same-parent", "no ancestor of the naming line stands on the level of a later declaration of the name")
    return ("already-below", "every naming line is already below the declarations of the name")


def ancestors_chain(lines, content, parent):
    out = {}
    for i in content:
        chain = []
        p = parent[i]
        while p is not None:
            chain.append(norm(lines[p]))
            p = parent[p]
        out[i] = (norm(lines[i]), tuple(reversed(chain)))
    return out


def process(rel, rows):
    import subprocess
    original = subprocess.run(["git", "-C", REPO, "show", BASE + ":" + rel], capture_output=True, check=True).stdout.decode("utf-8", "surrogateescape").split("\n")
    lines = list(original)
    moved_rows = set()
    details = {}
    moves = 0
    while moves < 500:
        progressed = False
        for ri, row in enumerate(rows):
            status, info = find_move(lines, row)
            if status == "move":
                x, xe, last = info[0], info[1], info[2]
                details[ri] = info[3:]
                block = lines[x:xe + 1]
                rest = lines[:x] + lines[xe + 1:]
                L = xe - x + 1
                ins = last - L + 1
                lines = rest[:ins] + block + rest[ins:]
                moved_rows.add(ri)
                moves += 1
                progressed = True
                break
        if not progressed:
            break
    report = []
    for ri, row in enumerate(rows):
        if ri in moved_rows:
            dname, lvl = details[ri][1], details[ri][2]
            report.append((row[0], row[1], row[3], "moved", "group %s moved under the last declaration it names (%s, declared under %s)" % (details[ri][0], dname, lvl)))
        else:
            status, info = find_move(lines, row)
            report.append((row[0], row[1], row[3], status, info if isinstance(info, str) else ""))
    _, p0, _, _ = parse(original)
    c0, p0, _, _ = parse(original)
    a0 = ancestors_chain(original, c0, p0)
    c1, p1, _, _ = parse(lines)
    a1 = ancestors_chain(lines, c1, p1)
    same_multiset = collections.Counter(a0.values()) == collections.Counter(a1.values())
    raw_same = collections.Counter(original) == collections.Counter(lines)
    return lines, report, moves, same_multiset and raw_same


def main():
    rows_by_file = collections.defaultdict(list)
    with open(SCOPE, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                continue
            p = line.rstrip("\n").split("\t")
            if len(p) < 8 or p[6] != "move":
                continue
            area, rel, tl, name, later, dang, action, text = p[:8]
            if area not in ("kernel",):
                continue
            try:
                tl_i = int(tl or 0)
            except ValueError:
                tl_i = 0
            rows_by_file[rel].append((name, text, tl_i, dang))
    os.makedirs(OUT, exist_ok=True)
    totals = collections.Counter()
    bad = []
    for rel in sorted(rows_by_file):
        lines, report, moves, struct_ok = process(rel, rows_by_file[rel])
        dest = os.path.join(OUT, rel.replace("/", os.sep))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write("\n".join(lines))
        with open(dest + ".report.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write("# name\ttext\tdangerous\taction\treason\n")
            for r in report:
                f.write("\t".join(str(x).replace("\t", " ") for x in r) + "\n")
        for r in report:
            totals[r[3]] += 1
        if not struct_ok:
            bad.append(rel)
        print("%-62s moves %2d  structure %s  %s" % (rel, moves, "OK" if struct_ok else "BROKEN",
              dict(collections.Counter(r[3] for r in report))))
    print("totals:", dict(totals))
    print("structure broken in:", bad if bad else "none")


if __name__ == "__main__":
    sys.exit(main())
