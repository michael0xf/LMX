"""Rewrite attempt for graph texts (SONNET-HAIKU-TESTMIG-20261129-38): old fn:/sub: headers and root (...) blocks to the
area form of rules 1-3, 6, 9, 12, 22 (plain sub: main without an entry name is transferred). Writes an attempt to
--out; reports constructs it could not map, so that a class B reason is named by the rule of that construct.

Usage: python -I -B conv6.py <out_dir> <file.lm3> [...]
"""
import re
import sys
from pathlib import Path

HEAD = re.compile(r"^(\s*)(fn|sub):\s*([A-Za-z_]\w*)\s*\(")
END = re.compile(r"^(\s*)end:\s*([A-Za-z_]\w*)\s*$")
REC = re.compile(r"^(\s*)([A-Z][A-Za-z_]\w*):\s*$")


def balanced(text, start):
    """Return (inner, index after the closing paren) for the '(' at text[start]."""
    depth = 0
    for i in range(start, len(text)):
        c = text[i]
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return text[start + 1:i], i + 1
    return None, None


def split_top(text, sep=";"):
    out, depth, cur = [], 0, ""
    for c in text:
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
        if c == sep and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += c
    if cur.strip():
        out.append(cur.strip())
    return [x for x in out if x]


def formal(text):
    t = text.strip()
    m = re.match(r"^@:\s*([A-Za-z_]\w*)\s+([A-Za-z_][\w.]*)(.*)$", t)
    if m:
        return "@" + m.group(2) + ": " + m.group(1) + m.group(3)
    return t


class Unmapped(Exception):
    pass


def records(lines, indent_ctx):
    """Convert `Name:` ... `end: Name` records (lines at the same indent) to `@: Name (` ... `)`."""
    out = []
    i = 0
    while i < len(lines):
        l = lines[i]
        m = REC.match(l)
        if m:
            ind, name = m.group(1), m.group(2)
            j = i + 1
            body = []
            closed = False
            while j < len(lines):
                e = END.match(lines[j])
                if e and e.group(2) == name:
                    closed = True
                    break
                if lines[j].strip() and len(lines[j]) - len(lines[j].lstrip()) <= len(ind):
                    break
                body.append(lines[j])
                j += 1
            out.append(f"{ind}@: {name} (")
            out += [f"{ind}    " + b.strip() for b in body if b.strip()]
            out.append(f"{ind})")
            i = j + 1 if closed else j
            continue
        out.append(l)
        i += 1
    return out


def convert(src_lines, names):
    out = []
    i = 0
    while i < len(src_lines):
        line = src_lines[i]
        if line.strip() == "(" and len(line) - len(line.lstrip()) == 0:
            # root block: records of the root DATA
            j = i + 1
            block = []
            while j < len(src_lines) and src_lines[j].rstrip() != ")":
                block.append(src_lines[j])
                j += 1
            nonblank = [b for b in block if b.strip()]
            cut = min((len(b) - len(b.lstrip()) for b in nonblank), default=0)
            out += records([b[cut:] for b in block], 0)
            i = j + 1
            continue
        m = HEAD.match(line)
        if m:
            ind, kind, name = m.group(1), m.group(2), m.group(3)
            open_at = line.index("(")
            formals, after = balanced(line, open_at)
            if formals is None:
                raise Unmapped(f"header without closing formals: {line.strip()}")
            rest = line[after:].strip()
            ret = None
            data_inline = None
            data_open = False
            if kind == "fn":
                mm = re.match(r"^([A-Za-z_]\w*)?\s*(\(.*)?$", rest)
                if rest:
                    parts = rest.split(None, 1)
                    if parts and re.match(r"^[A-Za-z_]\w*$", parts[0]):
                        ret = parts[0]
                        rest = parts[1] if len(parts) > 1 else ""
                    rest = rest.strip()
            else:
                rest = rest.strip()
            if rest.startswith("("):
                d_inner, d_after = balanced(rest, 0)
                if d_inner is None:
                    data_open = True
                else:
                    data_inline = d_inner
            elif rest == "(":
                data_open = True
            # body and optional multi-line DATA
            j = i + 1
            data_lines = []
            if data_open:
                while j < len(src_lines) and src_lines[j].rstrip() != ind + ")":
                    data_lines.append(src_lines[j])
                    j += 1
                j += 1
            body = []
            end_seen = False
            while j < len(src_lines):
                e = END.match(src_lines[j])
                if e and e.group(2) == name:
                    end_seen = True
                    j += 1
                    break
                if src_lines[j].strip() and not src_lines[j].lstrip().startswith("#"):
                    if not src_lines[j].startswith(ind + " ") and len(src_lines[j]) - len(src_lines[j].lstrip()) <= len(ind):
                        break
                body.append(src_lines[j])
                j += 1
            if not end_seen:
                pass
            out.append(f"{ind}@: {name}_case (")
            for f in split_top(formals):
                out.append(f"{ind}    {formal(f)}")
            if data_inline:
                for f in split_top(data_inline):
                    out.append(f"{ind}    {f}")
            if data_lines:
                for d in records(data_lines, ind):
                    out.append(d if d.startswith(ind) else f"{ind}    " + d.strip())
            if kind == "fn" and ret and ret != "void":
                out.append(f"{ind}    return: {ret}")
            out.append(f"{ind}    {name}:")
            for b in convert(body, names):
                if b.strip() == "@: shared node[0]":
                    continue
                out.append(("    " + b.replace("shared\\", "")) if b.strip() else "")
            out.append(f"{ind}    end: {name}")
            out.append(f"{ind})")
            names.add(name)
            i = j
            continue
        out.append(line)
        i += 1
    return out


def call_fix(lines, names):
    fixed = []
    for line in lines:
        if line.lstrip().startswith("#") or re.match(r"^\s*@: \w+_case \(", line):
            fixed.append(line)
            continue
        m12 = re.match(r"^(\s*)@: ([A-Za-z_]\w*) ([A-Za-z_][\w.]*)(\s.*)?$", line)
        if m12 and not re.match(r"^\s*@: \w+_case \(", line):
            line = m12.group(1) + "@" + m12.group(3) + ": " + m12.group(2) + (m12.group(4) or "")
            fixed.append(line)
            continue
        for n in sorted(names, key=len, reverse=True):
            line = re.sub(r"(?<![\w.\\])" + re.escape(n) + r"\(", n + "_case\\\\" + n + "(", line)
        fixed.append(line)
    return fixed


def main():
    out_dir = Path(sys.argv[1])
    out_dir.mkdir(parents=True, exist_ok=True)
    for f in sys.argv[2:]:
        src = Path(f)
        lines = src.read_text(encoding="utf-8").split("\n")
        names = set()
        try:
            conv = convert(lines, names)
            conv = call_fix(conv, names)
            status = "ok"
        except Unmapped as e:
            conv = lines
            status = "UNMAPPED " + str(e)
        dst = out_dir / src.name
        dst.write_text("\n".join(conv) + "\n", encoding="utf-8", newline="\n")
        print(status, src.name, "names", sorted(names))


if __name__ == "__main__":
    main()
