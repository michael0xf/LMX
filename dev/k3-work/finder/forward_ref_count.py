"""Count DATA names that refer to a Structure declared later (finder, only reading).

Input: lmx-dev/kernel-3/kernel/*.lm2 joined in byte order of the file names (tool.lm2 folder_name_text_index),
and each lmx-dev/kernel-3/tests/*.lm2 alone (a test is its own text; no join is assumed).

Heuristics (stated in FORWARD-REFERENCE.md):
- A header is a line `Name:` (identifier, colon, optional rest). A group opens at a header; the block is the
  indented lines below it. Depth = indentation.
- A declaration is `name :@*Type` (space before the colon) or a header `Type: fields` whose name is a Structure.
- A Structure is declared by a header `Name:` (any rest). The TYPE must be declared somewhere in the joined text,
  otherwise it is a C type or a name the text does not declare, and the line is not counted.
- CODE when the line lies under a `run:` header or a control word (if, while, else, until, for, each, retryable,
  catch, finally) or is itself such a line or `return:`. Otherwise DATA. Lines inside a header whose rest is an
  expression beginning with `(` or a digit are marked "not told".
- Forward: the declaration of the Type that is visible from the use (its container is the use's container or an
  ancestor of it) lies later in the text, and no earlier visible one exists.
- Other file: the Type's visible declaration lies in a later file of the joined text.
- import: lines `import: @X`: X declared first at a later line of the joined text.
"""
import os
import re
import sys
from collections import defaultdict

KERNEL = r"C:\Nyasha_Planet\LMX\lmx-dev\kernel-3\kernel"
TESTS = r"C:\Nyasha_Planet\LMX\lmx-dev\kernel-3\tests"
OUTDIR = r"C:\Users\mtkra\AppData\Local\Temp\claude\s\427285794013\scratchpad"

HEADER = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*)\s*:(?!:|=)(.*)$")
DECL = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*)\s+:(@*)\s*([A-Za-z_][A-Za-z0-9_]*)")
IMPORT = re.compile(r"^\s*import:\s*@([A-Za-z_][A-Za-z0-9_]*)")
CONTROL = {"if", "while", "else", "until", "for", "each", "retryable", "catch", "finally", "elif", "run", "return"}
C_TYPES = {"int", "char", "byte", "uchar", "size_t", "void", "long", "short", "double", "float", "ulonglong",
           "uintptr_t", "ssize_t", "bool", "uint8_t", "uint32_t", "int64_t", "uint64_t", "int32_t", "ldouble",
           "unsigned", "signed", "FILE", "uint", "ulong", "ushort", "ulonglong", "c", "py"}


def strip_comment(line):
    if line.lstrip().startswith("#"):
        return ""
    out = []
    q = False
    i = 0
    while i < len(line):
        c = line[i]
        if c == '"' and (i == 0 or line[i - 1] != "\\"):
            q = not q
        if c == "#" and not q:
            break
        out.append(c)
        i += 1
    return "".join(out).rstrip()


def load(folder, names):
    files = []
    for n in names:
        p = os.path.join(folder, n)
        with open(p, encoding="utf-8", errors="replace") as fh:
            raw = fh.read().split("\n")
        files.append((n, raw))
    return files


def analyse(units, label):
    """units: list of (filename, raw lines) joined in this order."""
    # build joined list of records
    recs = []  # dict(file, line, text, indent, parent)
    gidx = 0
    for fi, (fname, raw) in enumerate(units):
        stack = []  # (indent, record index)
        for ln, raw_line in enumerate(raw, 1):
            text = strip_comment(raw_line)
            if not text.strip():
                continue
            indent = len(text) - len(text.lstrip(" "))
            while stack and stack[-1][0] >= indent:
                stack.pop()
            parent = stack[-1][1] if stack else None
            rec = {"gi": gidx, "file": fname, "fi": fi, "line": ln, "text": text.strip(), "indent": indent,
                   "parent": parent, "raw": raw_line.rstrip()}
            m = HEADER.match(text)
            rec["header"] = m.group(2) if m else None
            rec["rest"] = m.group(3).strip() if m else ""
            recs.append(rec)
            if m:
                stack.append((indent, gidx))
            gidx += 1
    # declared structures: header names (first occurrence and all)
    decl_of = defaultdict(list)
    for r in recs:
        if r["header"] and r["header"] not in CONTROL:
            decl_of[r["header"]].append(r["gi"])
    by_gi = {r["gi"]: r for r in recs}

    def chain(gi):
        out = []
        p = by_gi[gi]["parent"]
        while p is not None:
            out.append(p)
            p = by_gi[p]["parent"]
        return out

    def is_code(gi):
        r = by_gi[gi]
        if r["text"].split(":")[0].split()[0] in CONTROL and r["header"] in CONTROL:
            return True
        for a in chain(gi):
            ar = by_gi[a]
            if ar["header"] in CONTROL:
                return True
        return False

    def visible_decls(name, use_gi):
        """declarations of name whose container is the use's container or an ancestor of it."""
        cont = set([by_gi[use_gi]["parent"]] + chain(use_gi))
        res = []
        for d in decl_of.get(name, []):
            if d == use_gi:
                continue
            if by_gi[d]["parent"] in cont:
                res.append(d)
        return res

    results = {"forward_same_file": [], "forward_other_file": [], "import_later": [], "not_told": []}
    seen_import = defaultdict(list)
    for r in recs:
        gi = r["gi"]
        m = DECL.match(r["raw"]) if r["raw"] else None
        typ = None
        if m:
            typ = m.group(4)
            if typ in C_TYPES:
                continue
            if typ not in decl_of:
                continue
            kind = "decl"
        else:
            mi = IMPORT.match(r["text"])
            if mi:
                x = mi.group(1)
                decls = decl_of.get(x, [])
                later = [d for d in decls if d > gi]
                if decls and not any(d < gi for d in decls):
                    results["import_later"].append((r["file"], r["line"], x, r["text"], min(decls)))
                    seen_import[x].append((r["file"], r["line"]))
                continue
            continue
        if typ is None:
            continue
        code = is_code(gi)
        if code:
            continue  # locals of a method's code are not counted
        vis = visible_decls(typ, gi)
        earlier = [d for d in vis if d < gi]
        later = [d for d in vis if d > gi]
        if earlier:
            continue
        if not later:
            # a later declaration may be invisible from here (other container); check any declaration later
            anylater = [d for d in decl_of[typ] if d > gi]
            if not anylater:
                continue
            if any(by_gi[d]["file"] == r["file"] for d in anylater):
                results["not_told"].append((r["file"], r["line"], r["text"], typ, "declared later in file, not in a visible container"))
            else:
                results["forward_other_file"].append((r["file"], r["line"], r["text"], typ,
                                                     by_gi[anylater[0]]["file"], by_gi[anylater[0]]["line"]))
            continue
        d = later[0]
        if by_gi[d]["file"] == r["file"]:
            results["forward_same_file"].append((r["file"], r["line"], r["text"], typ, by_gi[d]["line"]))
        else:
            results["forward_other_file"].append((r["file"], r["line"], r["text"], typ, by_gi[d]["file"], by_gi[d]["line"]))
    return results


def main():
    kfiles = sorted(n for n in os.listdir(KERNEL) if n.endswith((".lm2", ".lm3", ".lmx")))
    kunits = load(KERNEL, kfiles)
    kres = analyse(kunits, "kernel")
    tfiles = sorted(n for n in os.listdir(TESTS) if n.endswith(".lm2"))
    tres = defaultdict(list)
    for n in tfiles:
        units = load(TESTS, [n])
        r = analyse(units, n)
        for k, v in r.items():
            tres[k].extend(v)
    out = []
    out.append("kernel joined files: %d; test files: %d" % (len(kfiles), len(tfiles)))
    for name, res in [("kernel", kres), ("tests", tres)]:
        out.append("== " + name)
        for k in ["forward_same_file", "forward_other_file", "import_later", "not_told"]:
            out.append("%s: %d" % (k, len(res[k])))
    out.append("kernel joined order: " + " ".join(kfiles))
    with open(os.path.join(OUTDIR, "forward_ref_result.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
        for name, res in [("kernel", kres), ("tests", tres)]:
            for k in ["forward_same_file", "forward_other_file", "import_later", "not_told"]:
                fh.write("\n### %s %s\n" % (name, k))
                for row in res[k]:
                    fh.write("\t".join(str(x) for x in row) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
