#!/usr/bin/env python3
# dev/k3-work/mac-haiku/measure/count_natives.py (mac-haiku, 23 December 2026, for mac's measure of the table of native entries, asked
# through fable_pc): reads one generated C file and counts (1) the definitions of functions whose name starts with l_ (the methods
# printed as their own C function), (2) the distinct C signatures among them (return type and parameter types, names dropped), and
# writes the definitions and the signatures as JSON, for the scratch C that the measure builds. Changes no file it reads.
#   python3 -B dev/k3-work/mac-haiku/measure/count_natives.py <the generated C file> <the JSON to write>
import collections
import json
import pathlib
import re
import sys

TOKEN = re.compile(r"[A-Za-z_]\w*|\d+|\.\.\.|[^\s\w]")
NAME = re.compile(r"\b(l_\w+)\s*\(")
TYPE_WORDS = {"void", "char", "short", "int", "long", "float", "double", "signed", "unsigned", "_Bool",
              "struct", "union", "enum", "const", "volatile", "restrict", "static", "inline", "extern"}
DROP_WITH_RET = {"static", "inline", "extern", "__inline", "__inline__"}


def canon(tokens):
    return " ".join(tokens)


def drop_name(text):
    """The parameter's type without its name: the last identifier goes when a type comes before it."""
    toks = TOKEN.findall(text)
    if len(toks) >= 2 and re.match(r"^[A-Za-z_]\w*$", toks[-1]) and toks[-1] not in TYPE_WORDS:
        toks = toks[:-1]
    return toks


def canonical_param(text):
    text = text.strip()
    if text in ("", "void"):
        return None
    if text == "...":
        return "..."
    # a function pointer parameter: the name inside (*name) goes
    text = re.sub(r"\(\s*\*\s*\w+\s*\)", "(*)", text)
    if "[" in text:  # an array parameter is a pointer to its element
        base = text[: text.index("[")]
        return canon(drop_name(base) + ["*"])
    return canon(drop_name(text))


def split_params(text):
    parts, depth, cur = [], 0, ""
    for ch in text:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return [p.strip() for p in parts]


def read_header(lines, start):
    """The text of a definition or declaration from line start to its ';' or '{' at parenthesis depth 0."""
    depth, buf = 0, []
    for i in range(start, min(len(lines), start + 400)):
        line = lines[i]
        for j, ch in enumerate(line):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            elif depth == 0 and ch in ";{":
                buf.append(line[:j])
                return " ".join(buf), ch
        buf.append(line)
    return None, None


def parse(header):
    m = NAME.search(header)
    name = m.group(1)
    ret_tokens = [t for t in TOKEN.findall(header[: m.start()]) if t not in DROP_WITH_RET]
    depth, j = 1, m.end()
    while j < len(header) and depth > 0:
        if header[j] == "(":
            depth += 1
        elif header[j] == ")":
            depth -= 1
        j += 1
    params = [p for p in (canonical_param(x) for x in split_params(header[m.end(): j - 1])) if p is not None]
    return name, canon(ret_tokens), params


def main(path, out):
    lines = pathlib.Path(path).read_text(encoding="utf-8", errors="replace").split("\n")
    defs, decls, failed = [], 0, []
    for i, line in enumerate(lines):
        if not line or not (line[0].isalpha() or line[0] == "_") or line.startswith("#"):
            continue
        if not NAME.search(line):
            continue
        header, term = read_header(lines, i)
        if header is None or not NAME.search(header):
            failed.append(i + 1)
            continue
        if term == ";":
            decls += 1
            continue
        name, ret, params = parse(header)
        defs.append({"line": i + 1, "name": name, "ret": ret, "params": params})
    sigs = collections.OrderedDict()
    shape = {}
    for d in defs:
        key = f"{d['ret']} ( {' , '.join(d['params'])} )"
        d["sig"] = key
        if key not in sigs:
            sigs[key] = len(sigs)
            shape[key] = {"ret": d["ret"], "params": d["params"]}
    result = {
        "file": str(path),
        "definitions": len(defs),
        "declarations": decls,
        "distinct_signatures": len(sigs),
        "parse_failures": failed[:20],
        "signatures": [{"index": k, "text": s, **shape[s]} for s, k in sigs.items()],
        "rows": [{"name": d["name"], "line": d["line"], "sig": sigs[d["sig"]]} for d in defs],
    }
    pathlib.Path(out).write_text(json.dumps(result, indent=1), encoding="utf-8")
    print(f"file: {path}")
    print(f"l_ definitions: {len(defs)}  (declarations of l_ names skipped: {decls})")
    print(f"distinct C signatures: {len(sigs)}")
    print(f"header parse failures: {len(failed)} {failed[:5]}")
    print(f"json: {out}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
