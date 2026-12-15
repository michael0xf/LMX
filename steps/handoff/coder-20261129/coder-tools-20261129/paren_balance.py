# Parenthesis balance of the added emission literals: every string literal of the ADDED lines of `git diff` (the
# working tree against HEAD) that holds the address form `(@ (` is rendered with its specifiers replaced by `x`
# (c.fprintf / c.fputs / c.snprintf / c.sprintf); for c.lm_compiler_tx_join every part is rendered in order with
# the non-literal arguments as `x`. A literal is reported when its balance is not zero; a split call (a literal
# that ends inside a form) is legitimate only when the next call completes it -- every report is for the eye.
#   python -I paren_balance.py REPO_FILE...
import io
import re
import subprocess
import sys

CALL = re.compile(r"c\.(fprintf|fputs|snprintf|sprintf|lm_compiler_tx_join)\(")
LITERAL = re.compile(r'"((?:[^"\\]|\\.)*)"')
SPEC = re.compile(r"%[-+ #0]*[0-9]*(?:\.[0-9]+|\*)?(?:hh|h|ll|l|z|j|t|L)?[diouxXeEfgGcsp]")


def split_args(text):
    args, depth, start, i = [], 0, 0, 0
    while i < len(text):
        ch = text[i]
        if ch == '"':
            i += 1
            while i < len(text) and text[i] != '"':
                if text[i] == "\\":
                    i += 1
                i += 1
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == "," and depth == 0:
            args.append(text[start:i])
            start = i + 1
        i += 1
    args.append(text[start:])
    return args


def close(text, start):
    depth, i = 0, start
    while i < len(text):
        ch = text[i]
        if ch == '"':
            i += 1
            while i < len(text) and text[i] != '"':
                if text[i] == "\\":
                    i += 1
                i += 1
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return -1


def balance(text):
    text = text.replace("\\(", "(").replace("\\)", ")")
    return text.count("(") - text.count(")")


def main():
    diff = subprocess.run(["git", "-C", "C:/Nyasha_Planet/LMX", "diff", "-U0", "HEAD", "--"] + sys.argv[1:],
                          capture_output=True).stdout.decode("utf-8", "replace")
    reports = 0
    checked = 0
    current = ""
    number = 0
    for line in diff.split("\n"):
        if line.startswith("+++ "):
            current = line[6:].split("/")[-1]
        match = re.match(r"@@ -[0-9,]+ \+([0-9]+)", line)
        if match:
            number = int(match.group(1)) - 1
        if not line.startswith("+") or line.startswith("+++") or "(@ (" not in line:
            if line.startswith("+") and not line.startswith("+++"):
                number += 1
            continue
        number += 1
        text = line[1:]
        for call in CALL.finditer(text):
            kind = call.group(1)
            end = close(text, call.end() - 1)
            if end < 0:
                continue
            args = [a.strip() for a in split_args(text[call.end():end])]
            if kind == "lm_compiler_tx_join":
                parts = []
                for arg in args[1:]:
                    if arg == "0":
                        break
                    lit = LITERAL.fullmatch(arg)
                    parts.append(lit.group(1) if lit else "x")
                rendered = "".join(parts)
            else:
                slot = {"fprintf": 1, "fputs": 0, "snprintf": 2, "sprintf": 1}[kind]
                lit = LITERAL.fullmatch(args[slot])
                if not lit:
                    continue
                rendered = SPEC.sub("x", lit.group(1))
            checked += 1
            value = balance(rendered)
            if value != 0:
                reports += 1
                print("%s:%d balance %+d | %s | %s" % (current, number, value, kind, rendered[:200]))
    print("added address-form literals checked: %d | with a non-zero balance: %d" % (checked, reports))


if __name__ == "__main__":
    main()
