# Shape comparison of generated C functions in two files of ONE program (a passing and a failing build): the
# differences that are only spelling or numbering are folded away -- temporary numbers dropped (l2_cv18 -> l2_cv#),
# the address form folded onto the dotted one ((& (x)) -> f  becomes  x.f), a typed pointer's declaration dropped and
# its writes credited to the record it points to -- and the rest is printed per function.
#   python -I shape_diff.py BASE_C NEW_C "*" [MAX_LINES_PER_FUNCTION]
#   python -I shape_diff.py BASE_C NEW_C FUNCTION_NAME [MAX_LINES]
import difflib
import io
import re
import sys

HEAD = re.compile(r"^[A-Za-z_][A-Za-z_0-9 *]*\b(l2_m\d+)\(")


def functions(path):
    lines = io.open(path, encoding="utf-8", errors="replace").read().split("\n")
    result = {}
    current, body, depth, started = None, [], 0, False
    for line in lines:
        if current is None:
            m = HEAD.match(line)
            if m and not line.rstrip().endswith(";"):
                current, body, depth, started = m.group(1), [], 0, False
            else:
                continue
        body.append(line)
        if "{" in line:
            started = True
        depth += line.count("{") - line.count("}")
        if started and depth <= 0:
            result[current] = body
            current = None
    return result


def shape(lines):
    # typed pointers first, on the raw lines: a declaration `T * P = (& (R));` goes, and P->f on the lines that
    # follow it (a numbered pointer: until a line without it) is credited to R
    out = []
    record = None
    for line in lines:
        line = line.strip()
        m = re.match(r"^[A-Za-z_][A-Za-z_0-9]*\s*\*\s*(l2_t\d+|l2_wp\d+_[a-z_0-9]+)\s*=\s*\(&\s*\((l2_[A-Za-z_0-9]+)\)\);$", line)
        if m:
            record = (m.group(1), m.group(2))
            continue
        if record and re.search(r"\b" + record[0] + r"\s*->", line):
            line = re.sub(r"\b" + record[0] + r"\s*->\s*([a-z_]+)", record[1] + r".\1", line)
            if record[0].startswith("l2_t"):
                continue_flag = True
            else:
                record = None
        elif record and record[0].startswith("l2_t") and line:
            record = None
        out.append(line)
    text = "\n".join(out)
    # the address form onto the dotted one
    for _ in range(8):
        folded = re.sub(r"\(&\s*\((l2_[A-Za-z_0-9]+)\[([^\]]*)\]\)\)\s*->\s*([a-z_]+)", r"\1[\2].\3", text)
        folded = re.sub(r"\(&\s*\((l2_[A-Za-z_0-9]+?(?:\d+)?(?:\s*(?:->|\.)\s*[a-z_][A-Za-z_0-9]*(?:\[[^\]]*\])?)*)\)\)\s*->\s*([a-z_]+)", r"\1.\2", folded)
        folded = re.sub(r"\(&\s*\((l2_[A-Za-z_0-9]+?(?:\d+)?(?:\s*(?:->|\.)\s*[a-z_][A-Za-z_0-9]*(?:\[[^\]]*\])?)*)\)\)", r"\1", folded)
        if folded == text:
            break
        text = folded
    text = re.sub(r"\s*->\s*", ".", text)
    text = re.sub(r"\s*\.\s*", ".", text)
    text = re.sub(r"\b(l2_[a-z_]+?)\.([a-z_]+)", r"\1#.\2", text)
    text = re.sub(r"\b(l2_[a-z_]+?)\d+\b", r"\1#", text)
    text = re.sub(r"\bl2_(?:gr|gh)_l2_[A-Za-z_0-9#]+", "l2_root", text)
    text = re.sub(r"(L2S|l2_u)[0-9A-F]{16}", r"\1H", text)
    text = re.sub(r" ?([=,;(){}]|\+|-|\*|==|!=)", r"\1", text)
    return [line for line in text.split("\n") if line]


def main():
    base, new = functions(sys.argv[1]), functions(sys.argv[2])
    limit = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    names = sorted(set(base) & set(new), key=lambda n: int(n[4:])) if sys.argv[3] == "*" else [sys.argv[3]]
    if sys.argv[3] == "*":
        print("functions: base %d | new %d | only new %s | only base %s" % (
            len(base), len(new), sorted(set(new) - set(base))[:6], sorted(set(base) - set(new))[:6]))
    total = 0
    for name in names:
        a, b = shape(base[name]), shape(new[name])
        if a == b:
            continue
        out = [x for x in difflib.unified_diff(a, b, lineterm="", n=0) if x[:1] in "+-" and x[:3] not in ("+++", "---")]
        total += 1
        print("== %s: base %d lines, new %d lines, differing %d" % (name, len(a), len(b), len(out)))
        for x in out[:limit]:
            print("   " + x[:190])
    print("functions with a difference beyond spelling and numbering:", total)


if __name__ == "__main__":
    main()
