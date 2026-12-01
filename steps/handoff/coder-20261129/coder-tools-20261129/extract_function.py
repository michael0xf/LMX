# Extract one generated C function (by name) from a file into a new file; then compare two extractions with the
# numbers renumbered by first appearance (renumber_diff logic): numbers shared by a record and its typed pointer
# or its roots record stay together only when they first appear together.
#   python -I extract_renumber.py BASE_C NEW_C FUNCTION_NAME [MAX_LINES]
import difflib
import io
import re
import sys

HEAD = re.compile(r"^[A-Za-z_][A-Za-z_0-9 *]*\b" + r"FUNCTION" + r"\(")


def function(path, name):
    lines = io.open(path, encoding="utf-8", errors="replace").read().split("\n")
    head = re.compile(r"^[A-Za-z_][A-Za-z_0-9 *]*\b" + re.escape(name) + r"\(")
    out, depth, started = [], 0, False
    inside = False
    for line in lines:
        if not inside:
            if head.match(line) and not line.rstrip().endswith(";"):
                inside = True
                out, depth, started = [], 0, False
            else:
                continue
        out.append(line)
        if "{" in line:
            started = True
        depth += line.count("{") - line.count("}")
        if started and depth <= 0:
            break
    return out


IDENT = re.compile(r"\b(l2_[a-z_]+?(?:_[a-z_]+?)?)([0-9]+)((?:_[a-z_0-9]+)*)\b")


def renumber(lines):
    text = "\n".join(lines)
    # the address form onto the dotted one, so both spellings compare equal
    for _ in range(6):
        folded = re.sub(r"\(& \((l2_[a-z_]+?)\d+\)\) -> ([a-z_]+)", r"\1#.\2", text)
        if folded == text:
            break
        text = folded
    text = re.sub(r"\s*->\s*", ".", text)
    text = re.sub(r"\s*\.\s*", ".", text)
    order = {}

    def repl(m):
        family, number, suffix = m.group(1), m.group(2), m.group(3)
        if family.startswith("l2_gr_") or family.startswith("l2_gh_"):
            return "ROOTS"
        if family.startswith("l2_t"):
            return "l2_tPTR"
        key = (family, number)
        if key not in order:
            order[key] = len(order)
        return "%s#%d%s" % (family, order[key], suffix)
    text = IDENT.sub(repl, text)
    text = re.sub(r"(L2S|l2_u)[0-9A-F]{16}", r"\1H", text)
    text = re.sub(r"^[A-Za-z_][A-Za-z_0-9]* \* l2_tPTR = \(& \(l2_[a-z_]+?#[0-9]+[a-z_0-9]*\)\);\n", "", text, flags=re.M)
    return [line.strip() for line in text.split("\n") if line.strip()]


def main():
    a = renumber(function(sys.argv[1], sys.argv[3]))
    b = renumber(function(sys.argv[2], sys.argv[3]))
    limit = int(sys.argv[4]) if len(sys.argv) > 4 else 80
    out = [x for x in difflib.unified_diff(a, b, lineterm="", n=0) if x[:1] in "+-" and x[:3] not in ("+++", "---")]
    print("%s: base %d lines | new %d lines | differing %d" % (sys.argv[3], len(a), len(b), len(out)))
    for x in out[:limit]:
        print("   " + x[:200])


if __name__ == "__main__":
    main()
