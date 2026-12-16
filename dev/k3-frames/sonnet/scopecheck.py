"""scopecheck.py WT BASE FILE...: a scope-aware check of the plain names (variables) used on the lines a commit added, as the bootstrap resolves them.

For each file: the lines added since BASE (git diff -U0) are collected; the file is read by indentation: a group (indent 4) has inputs (declarations before its first method),
a method (indent 8) has a body (indent >= 12). A block opened by `if:`, `else:`, `while:` (a line that ends the header and has a deeper body) is a scope: a name declared in it is
unknown after it. A line `type:` alone (size_t: a b, @char:) declares into the enclosing scope. A name is a plain word that starts with a lower-case letter or _ and is not after a
backslash, not inside a string or comment, not a keyword or a type word. Reports `file:line: unknown name 'x'` for each use of a name no open scope or group input declares."""
import re, subprocess, sys, pathlib

wt = pathlib.Path(sys.argv[1]); base = sys.argv[2]; files = sys.argv[3:]
KEYWORDS = set("""if else while until return break continue cast sizeof alignof length parent priority os win linux const dynamic required immutable context uninit zero layout include external struct
fnptr c sys true false nil null int char byte size_t uint64_t uint32_t uint16_t uint8_t int64_t int32_t int16_t int8_t uchar uint long ulong short float double void bool unsigned signed self""".split())
TYPEWORDS = KEYWORDS

def added_lines(path):
    out = subprocess.run(["git", "-C", str(wt), "diff", "-U0", base, "HEAD", "--", path], capture_output=True, text=True, encoding="utf-8").stdout
    lines = set()
    for m in re.finditer(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", out, re.M):
        start = int(m.group(1)); count = int(m.group(2) or "1")
        lines.update(range(start, start + count))
    return lines

def strip(line):
    """the code of a line: strings removed (kept as empty quotes), the comment cut off"""
    res = []; i = 0; in_str = False
    while i < len(line):
        c = line[i]
        if in_str:
            if c == "\\":
                i += 2; continue
            if c == '"':
                in_str = False; res.append('"')
            i += 1; continue
        if c == '"':
            in_str = True; res.append('"'); i += 1; continue
        if c == "'":
            # a character literal
            j = i + 1
            if j < len(line) and line[j] == "\\":
                j += 2
            else:
                j += 1
            if j < len(line) and line[j] == "'":
                i = j + 1; res.append("0"); continue
        if c == "#":
            break
        res.append(c); i += 1
    return "".join(res)

WORD = re.compile(r"(?<![\\A-Za-z0-9_@.])([a-z_][A-Za-z0-9_]*)")
problems = 0
for rel in files:
    text = (wt / rel).read_bytes().decode("utf-8").split("\n")
    added = added_lines(rel)
    n = len(text)
    # find groups and methods
    group_inputs = []; i = 0
    cur_group_inputs = set(); method_lines = []
    idx = 0
    def indent(s): return len(s) - len(s.lstrip(" "))
    # build a list of (group start, inputs, methods)
    groups = []; g = None
    for ln in range(n):
        s = text[ln]
        if not s.strip() or s.lstrip().startswith("#") or s.strip() == "---":
            continue
        ind = indent(s)
        if ind == 0 and s.rstrip().endswith(":"):
            g = {"inputs": set(), "methods": [], "header_open": False}
            groups.append(g); continue
        if g is None:
            continue
        if ind == 4 and s.rstrip().endswith(":") and not s.strip().startswith("#"):
            g = {"inputs": set(), "methods": [], "header": True, "start": ln}; groups.append(g); continue
        if g is not None and ind == 8 and s.rstrip().endswith(":") and re.match(r"\s+[a-z_][A-Za-z0-9_]*:$", s):
            g["methods"].append([ln, ln]); continue
        if g is not None and ind >= 8 and not g["methods"]:
            # a group input declaration (before the first method)
            code = strip(s)
            m = re.match(r"\s+([a-z_][A-Za-z0-9_]*) :", code)
            if m: g["inputs"].add(m.group(1))
            m = re.match(r"\s+(?:[@a-zA-Z_][@A-Za-z0-9_]*): ([A-Za-z0-9_ ]+)$", code)
            if m and not code.strip().startswith(("return", "if", "while")):
                for w in m.group(1).split():
                    g["inputs"].add(w)
            continue
        if g is not None and g["methods"] and ind >= 12:
            g["methods"][-1][1] = ln
    for g in groups:
        for start, end in g["methods"]:
            scopes = []  # (header indent, names)
            base_names = set(g["inputs"]) | set()
            top = {"ind": 8, "names": set()}
            stack = [top]
            for ln in range(start + 1, end + 1):
                s = text[ln]
                if not s.strip() or s.lstrip().startswith("#"):
                    continue
                code = strip(s); ind = indent(s)
                while len(stack) > 1 and stack[-1]["ind"] >= ind:
                    stack.pop()
                visible = set(base_names)
                for sc in stack: visible |= sc["names"]
                # declarations on this line
                declared = set()
                m = re.match(r"\s+([a-z_][A-Za-z0-9_]*) :[^=]", code)
                if m: declared.add(m.group(1))
                m = re.match(r"\s+([a-z_][A-Za-z0-9_]*) := ", code)
                # the children of a typed group header alone (`size_t:` then `name := value` lines, or a line of bare names) declare their names
                if stack[-1].get("alias") and ind > stack[-1]["ind"]:
                    gm2 = re.match(r"\s+([a-z_][A-Za-z0-9_]*)(?= :=|\s*$)", code)
                    if gm2: declared.add(gm2.group(1))
                    if re.match(r"\s+[a-z_][A-Za-z0-9_]*(?: [a-z_][A-Za-z0-9_]*)*\s*$", code): declared |= set(code.split())
                # `type: a := x, b := y` or `type: a b` groups
                m2 = re.match(r"\s+(?:@?[A-Za-z_][A-Za-z0-9_]*): (.*)$", code)
                header = code.strip()
                is_control = bool(re.match(r"(if|while|until): ", header)) or header == "else:" or header.startswith("else:")
                if m2 and not is_control and not header.startswith("return:"):
                    for part in m2.group(1).split(","):
                        pm = re.match(r"\s*([a-z_][A-Za-z0-9_]*)", part)
                        if pm and not re.match(r"\s*[a-z_][A-Za-z0-9_]*\s*:=", part) is None or pm:
                            if pm: declared.add(pm.group(1))
                if re.match(r"(@?[A-Za-z_][A-Za-z0-9_]*): ?$", header) and not is_control:
                    pass  # a typed group: its children declare into this scope
                # a line of a typed group: `name := value` with no type on the line
                gm = re.match(r"\s+([a-z_][A-Za-z0-9_]*) := ", code)
                if gm and ind > 12 and text[ln - 1].strip().endswith(":") is False:
                    pass
                uses = []
                scan = code
                for w in WORD.finditer(scan):
                    name = w.group(1)
                    if name in KEYWORDS or name in declared:
                        continue
                    # a name followed by `:` + space in `name :TYPE` is a declaration
                    uses.append((name, w.start()))
                if (ln + 1) in added:
                    for name, pos in uses:
                        if name in visible:
                            continue
                        # a typed group member (`at := ...` under `size_t:`) declares
                        if re.match(r"\s+" + re.escape(name) + r" := ", code) and text[ln - 1].strip().endswith(":") and not re.match(r"\s*(if|while|else)", text[ln - 1].strip()):
                            continue
                        print("%s:%d: unknown name '%s'   %s" % (rel, ln + 1, name, code.strip()[:100])); problems += 1
                # register declarations on this line
                stack[-1]["names"] |= declared
                # typed group children: names assigned with := under a `type:` header line declare into the scope of that header
                if re.match(r"\s+[a-z_][A-Za-z0-9_]*(?: [a-z_][A-Za-z0-9_]*)*$", code) and False:
                    pass
                # a block opens
                if is_control:
                    stack.append({"ind": ind, "names": set()})
                elif re.match(r"\s*(@?[A-Za-z_][A-Za-z0-9_]*|@@|@[A-Za-z]+):\s*$", code):
                    # a typed group header alone: the children declare into the enclosing scope
                    stack.append({"ind": ind, "names": stack[-1]["names"], "alias": True})
print("scopecheck: %d suspicious uses" % problems)
