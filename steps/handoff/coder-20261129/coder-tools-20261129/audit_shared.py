# Audit of the converted statements: every READ that now goes through a typed pointer (l2_t%d\member used as a value)
# is listed with the argument the dotted read had in HEAD (the argument of its last specifier). A read whose argument
# differs from the argument of the written record is a conversion error.
#   python -I audit_shared.py REPO_FILE...
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import convert_dotted as c  # noqa: E402

SHARED = re.compile(r"l2_t%d\\\\([a-z_]+)(.)")


def dotted_tokens(line):
    out = []
    for call in c.CALL_RE.finditer(line):
        kind = call.group(1)
        open_index = call.end() - 1
        close_index = c.close_paren(line, open_index)
        if close_index < 0:
            continue
        args = c.split_args(line[open_index + 1:close_index])
        slot = {"fprintf": 1, "fputs": 0, "snprintf": 2, "sprintf": 1}[kind]
        if len(args) <= slot:
            continue
        literal = args[slot].strip()
        if not literal.startswith('"'):
            continue
        masked = c.mask(literal[1:-1])
        specs = [m for m in c.SPEC.finditer(masked) if m.group(0) != "%%"]
        varargs = [a.strip() for a in args[slot + 1:]]
        for m in c.TOKEN.finditer(masked):
            base, member = m.group(1), m.group(2)
            if c.name_core(base) == "c" or member in c.NOT_MEMBER:
                continue
            inside = [s for s in specs if m.start() <= s.start() and s.end() <= m.end()]
            arg = varargs[[s.start() for s in specs].index(inside[-1].start())] if inside else "-"
            out.append(("W" if masked[m.end():m.end() + 1] == ":" else "r", base + "." + member, arg))
    return out


def main():
    diff = subprocess.run(["git", "-C", "C:/Nyasha_Planet/LMX", "diff", "-U0", "HEAD", "--"] + sys.argv[1:],
                          capture_output=True).stdout.decode("utf-8", "replace")
    current, number, minus, plus = "", 0, [], []
    reports = 0

    def flush():
        nonlocal reports, minus, plus
        for new in plus:
            reads = [m.group(1) + m.group(2) for m in SHARED.finditer(new) if m.group(2) != ":"]
            if not reads:
                continue
            reports += 1
            print("== %s:%d  shared reads: %s" % (current, number, " ".join(reads)))
            for old in minus:
                for kind, token, arg in dotted_tokens(old):
                    print("     HEAD %-1s %-28s arg %s" % (kind, token, arg))
        minus, plus = [], []

    for line in diff.split("\n"):
        if line.startswith("+++ "):
            current = line[6:].split("/")[-1]
        m = re.match(r"@@ -[0-9,]+ \+([0-9]+)", line)
        if m:
            flush()
            number = int(m.group(1)) - 1
        elif line.startswith("-") and not line.startswith("---"):
            minus.append(line[1:])
        elif line.startswith("+") and not line.startswith("+++"):
            plus.append(line[1:])
            number += 1
    flush()
    print("statements with a pointer-shared read:", reports)


if __name__ == "__main__":
    main()
