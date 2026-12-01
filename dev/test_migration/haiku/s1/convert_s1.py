"""Draft converter for Sonnet's batch s1 (SONNET-HAIKU-TESTMIG-20261129-30). Writes drafts only (batches/s1/<base path>).

Rules applied (sonnet/RULES.md): 1 and 3 (old `fn: name (formals) RET` becomes an area with the formals first, the fields,
the return and the body as the child block named as the old function); 12 (`@: p char` becomes `@char: p`, `T@:` becomes
`@T:`); 41 (`T@` result becomes `return: @T`, `@: T` result becomes `@T`); 6 (every call of a converted name becomes
`area\\name(...)`); 10 (sendMessage becomes send). Comments are kept (rule 15); a body ends at `end: name` of the same
indent, or at the first shallower code line when the header has no end line.
Class B texts (callable formals or results, rr2 merge) are NOT drafted here: rules 32 and 38 keep them as B.
Usage: python -I -B convert_s1.py
"""
import re
import shutil
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "batches" / "s1"
BASE = "2b3f59f0a"
FILES = [
    "selfbuild/tests/bits/bit_values.lm2",
    "selfbuild/tests/cdoor/c_call_one_actual.lm2",
    "selfbuild/tests/sha/sha256_vectors.lm2",
    "selfbuild/tests/suite/entry_large.lm2",
    "selfbuild/tests/suite/entry_negative.lm2",
    "selfbuild/tests/cdoor/define_struct_tm.lm2",
    "selfbuild/tests/os/os_bodies.lm2",
    "selfbuild/tests/os/os_implements.lm2",
    "selfbuild/tests/os/os_select_only.lm2",
    "selfbuild/tests/os/os_signatures_differ.lm2",
    "selfbuild/tests/os/os_throws.lm2",
    "selfbuild/tests/os/os_unselected_invalid.lm2",
    "selfbuild/tests/os/os_walk_values.lm2",
    "selfbuild/tests/os/unit_os_prologue.lm2",
]

HEADER = re.compile(r"^(\s*)fn:\s*([A-Za-z_]\w*)\s*\((.*?)\)\s*(.*?)\s*$")
END = re.compile(r"^(\s*)end:\s*([A-Za-z_]\w*)\s*$")
COMMENT = re.compile(r"^\s*#")
AREA_LINE = re.compile(r"^\s*@: \w+_case \($")


def git_text(path):
    out = subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:{path}"], capture_output=True, check=True)
    return out.stdout.decode("utf-8")


def convert_formal(text):
    """Old formal -> rule 12 form: `@: p char` -> `@char: p`; `size_t@: out` -> `@size_t: out`; `const: (char@: t)`."""
    t = text.strip()
    m = re.match(r"^@:\s*([A-Za-z_]\w*)\s+(.+)$", t)
    if m:
        return "@" + m.group(2).strip() + ": " + m.group(1)
    m = re.match(r"^(const:\s*\(\s*)([A-Za-z_][\w.]*)(@{1,2}):\s*([A-Za-z_]\w*)(\s*\))$", t)
    if m:
        return m.group(1) + m.group(3) + m.group(2) + ": " + m.group(4) + m.group(5)
    m = re.match(r"^([A-Za-z_][\w.]*)(@{1,2}):\s*([A-Za-z_]\w*)$", t)
    if m:
        return m.group(2) + m.group(1) + ": " + m.group(3)
    return t


def convert_result(text):
    """Old result -> rule 41 form: `char@` -> `@char`; `@: char` -> `@char`; `int` and `void` stay."""
    t = text.strip()
    if not t:
        return ""
    m = re.match(r"^@:\s*([A-Za-z_][\w.]*)$", t)
    if m:
        return "@" + m.group(1)
    m = re.match(r"^([A-Za-z_][\w.]*)(@{1,2})$", t)
    if m:
        return m.group(2) + m.group(1)
    return t


def split_args(args):
    out, depth, cur = [], 0, ""
    for c in args:
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
        if c == ";" and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += c
    if cur.strip():
        out.append(cur.strip())
    return out


def body_of(lines, i, indent, name):
    """Return (body lines, index of the first line after the function)."""
    j = i + 1
    body = []
    while j < len(lines):
        e = END.match(lines[j])
        if e and e.group(2) == name and len(e.group(1)) == len(indent):
            return body, j + 1
        if lines[j].strip() and not COMMENT.match(lines[j]) and len(lines[j]) - len(lines[j].lstrip(" ")) <= len(indent):
            break
        body.append(lines[j])
        j += 1
    while body and not body[-1].strip():
        body.pop()
    return body, j


def convert(path):
    lines = git_text(path).split("\n")
    names = [HEADER.match(l).group(2) for l in lines if HEADER.match(l)]
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = HEADER.match(line)
        if not m:
            out.append(line)
            i += 1
            continue
        indent, name, args, ret = m.group(1), m.group(2), m.group(3), m.group(4)
        body, nxt = body_of(lines, i, indent, name)
        out.append(f"{indent}@: {name}_case (")
        if args.strip():
            for a in split_args(args):
                out.append(f"{indent}    {convert_formal(a)}")
        if ret.strip():
            out.append(f"{indent}    return: {convert_result(ret)}")
        out.append(f"{indent}    {name}:")
        for b in body:
            out.append(("    " + b) if b.strip() else "")
        out.append(f"{indent}    end: {name}")
        out.append(f"{indent})")
        i = nxt
    fixed = []
    for line in out:
        if COMMENT.match(line) or AREA_LINE.match(line):
            fixed.append(line)
            continue
        for name in set(names):
            line = re.sub(r"(?<![\w.\\])" + re.escape(name) + r"\(", name + "_case" + "\\\\" + name + "(", line)
        line = re.sub(r"\bsendMessage:", "send:", line)
        # rule 12 for local declarations in bodies: `@: s char "abc"` -> `@char: s "abc"` (not for area headers `@: x (`)
        line = re.sub(r"^(\s*)@: ([A-Za-z_]\w*) ([A-Za-z_][\w.]*)(\s.*)?$", lambda m: m.group(1) + "@" + m.group(3) + ": " + m.group(2) + (m.group(4) or ""), line)
        fixed.append(line)
    return "\n".join(fixed)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for path in FILES:
        new = convert(path)
        target = OUT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(new if new.endswith("\n") else new + "\n", encoding="utf-8", newline="\n")
        print("drafted", (OUT / path).relative_to(HERE.parent).as_posix())


if __name__ == "__main__":
    main()
