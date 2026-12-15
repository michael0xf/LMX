"""Draft converter for Sonnet's batches -31 (refuses, links, twins), SONNET-HAIKU-TESTMIG-20261129-31.

Writes drafts only to batches/s2/<path as in base>. Base texts are read from git commit 2b3f59f0a (the base of part 5).
Rules (sonnet/RULES.md): 1 and 2 (`fn:` and `sub:` become an area with the formals first, the fields, the return for fn,
and the body as the child block named as the old function); 12 (`@: p char` -> `@char: p`); 41 (`char@` result ->
`return: @char`); 6 (calls of converted names -> `area\\name(`); 10 (sendMessage -> send); 15 (comments kept).
A text with a callable formal or result (`fn:` inside a formal, `op(fn:`) is NOT drafted: it is class B (rules 32, 38).
Usage: python -I -B convert_s2.py
"""
import re
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "batches" / "s2"
BASE = "2b3f59f0a"

FILES = [
    "selfbuild/tests/bits/bit_mixed_refused.lm2",
    "selfbuild/tests/bits/bit_reference_refused.lm2",
    "selfbuild/tests/os/os_branch_head_refused.lm2",
    "selfbuild/tests/os/os_branch_twice_refused.lm2",
    "selfbuild/tests/os/os_duplicate_refused.lm2",
    "selfbuild/tests/os/os_implements_refused.lm2",
    "selfbuild/tests/os/os_item_refused.lm2",
    "selfbuild/tests/os/os_second_block_refused.lm2",
    "selfbuild/tests/os/os_unknown_name_refused.lm2",
    "selfbuild/tests/lib/lib_a.lm2",
    "selfbuild/tests/lib/lib_b.lm2",
    "selfbuild/tests/lib/lib_c.lm2",
    "selfbuild/tests/lib/lib_m.lm2",
    "selfbuild/tests/lib/lib_owner.lm2",
    "selfbuild/tests/os_twins/callable_value_os.lm2",
    "selfbuild/tests/os_twins/callable_value_unit.lm2",
    "selfbuild/tests/os_twins/calls_unit_below_os.lm2",
    "selfbuild/tests/os_twins/calls_unit_below_unit.lm2",
    "selfbuild/tests/os_twins/forward_header_os.lm2",
    "selfbuild/tests/os_twins/forward_header_unit.lm2",
    "selfbuild/tests/os_twins/hidden_input_os.lm2",
    "selfbuild/tests/os_twins/hidden_input_unit.lm2",
    "selfbuild/tests/os_twins/method_above_os.lm2",
    "selfbuild/tests/os_twins/method_above_unit.lm2",
    "selfbuild/tests/os_twins/named_call_below_os.lm2",
    "selfbuild/tests/os_twins/named_call_below_unit.lm2",
    "selfbuild/tests/os_twins/recursion_os.lm2",
    "selfbuild/tests/os_twins/recursion_unit.lm2",
    "selfbuild/tests/os_twins/root_colon_above_os.lm2",
    "selfbuild/tests/os_twins/root_colon_above_unit.lm2",
    "selfbuild/tests/os_twins/root_path_read_os.lm2",
    "selfbuild/tests/os_twins/root_path_read_unit.lm2",
    "selfbuild/tests/os_twins/root_vertical_above_os.lm2",
    "selfbuild/tests/os_twins/root_vertical_above_unit.lm2",
    "selfbuild/tests/os_twins/sub_call_os.lm2",
    "selfbuild/tests/os_twins/sub_call_unit.lm2",
]

# class B (not drafted): callable formals or results, predef (machine module)
CLASS_B = {
    "selfbuild/tests/native_closure_values.lm2": "predef: (машинный модуль, класс B по правилу 30) и callable",
}

HEADER = re.compile(r"^(\s*)(fn|sub):\s*([A-Za-z_]\w*)\s*\((.*?)\)\s*(.*?)\s*$")
END = re.compile(r"^(\s*)end:\s*([A-Za-z_]\w*)\s*$")
COMMENT = re.compile(r"^\s*#")
AREA_LINE = re.compile(r"^\s*@: \w+_case \($")


def git_text(path):
    out = subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:{path}"], capture_output=True, check=True)
    return out.stdout.decode("utf-8")


def is_callable_text(text):
    return bool(re.search(r"\(\s*fn:|\bop\(fn:|\bfn:\s*\(", text))


def convert_formal(text):
    t = text.strip()
    m = re.match(r"^@:\s*([A-Za-z_]\w*)\s+(.+)$", t)
    if m:
        return "@" + m.group(2).strip() + ": " + m.group(1)
    m = re.match(r"^([A-Za-z_][\w.]*)(@{1,2}):\s*([A-Za-z_]\w*)$", t)
    if m:
        return m.group(2) + m.group(1) + ": " + m.group(3)
    return t


def convert_result(text):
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


def convert(text):
    lines = text.split("\n")
    names = [HEADER.match(l).group(3) for l in lines if HEADER.match(l)]
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = HEADER.match(line)
        if not m:
            out.append(line)
            i += 1
            continue
        indent, kind, name, args, ret = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        body, nxt = body_of(lines, i, indent, name)
        out.append(f"{indent}@: {name}_case (")
        if args.strip():
            for a in split_args(args):
                out.append(f"{indent}    {convert_formal(a)}")
        if kind == "fn" and ret.strip():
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
        line = re.sub(r"^(\s*)@: ([A-Za-z_]\w*) ([A-Za-z_][\w.]*)(\s.*)?$",
                      lambda m: m.group(1) + "@" + m.group(3) + ": " + m.group(2) + (m.group(4) or ""), line)
        fixed.append(line)
    return "\n".join(fixed)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    skipped = []
    for path in FILES:
        text = git_text(path)
        if is_callable_text(text):
            skipped.append((path, "callable: класс B (правила 32, 38)"))
            continue
        new = convert(text)
        target = OUT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(new if new.endswith("\n") else new + "\n", encoding="utf-8", newline="\n")
        print("drafted", path)
    for path, why in list(CLASS_B.items()) + skipped:
        print("class B", path, "|", why)


if __name__ == "__main__":
    main()
