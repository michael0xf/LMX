# Splice generated C: take the NEW file and replace the bodies of the given functions (l2_m<N>) by their bodies of the
# ACCEPTED file (the prototypes and names are the same). For the bisection of a behavioural difference to one function.
#   python -I splice_functions.py ACC_C NEW_C OUT_C NAMES     NAMES: a-b,c,d (method numbers) or all
import io
import re
import sys

HEAD = re.compile(r"^[A-Za-z_][A-Za-z_0-9 *]*\b(l2_m\d+)\(")


def spans(lines):
    result = {}
    current, start, depth, started = None, 0, 0, False
    for number, line in enumerate(lines):
        if current is None:
            m = HEAD.match(line)
            if m and not line.rstrip().endswith(";"):
                current, start, depth, started = m.group(1), number, 0, False
            continue
        if "{" in line:
            started = True
        depth += line.count("{") - line.count("}")
        if started and depth <= 0:
            result[current] = (start, number + 1)
            current = None
    return result


def parse_names(spec):
    numbers = set()
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-")
            numbers.update(range(int(a), int(b) + 1))
        elif part.isdigit():
            numbers.add(int(part))
    return set("l2_m%d" % n for n in numbers)


def main():
    acc, new, out, spec = sys.argv[1:5]
    a_lines = io.open(acc, encoding="utf-8", errors="replace").read().split("\n")
    n_lines = io.open(new, encoding="utf-8", errors="replace").read().split("\n")
    # identity tags of another stage directory (a hash of the module's path): the accepted bodies take the new tags
    a_text, n_text = "\n".join(a_lines), "\n".join(n_lines)
    # every tag is matched by what follows it (the spelling of the type or the symbol)
    moved = 0
    unmapped = 0
    for kind in ("L2S", "l2_u"):

        def swap(match):
            nonlocal moved, unmapped
            tail = match.group(1)
            found = re.search(kind + r"[0-9A-F]{16}" + re.escape(tail), n_text)
            if not found:
                unmapped += 1
                return match.group(0)
            moved += 1
            return found.group(0)[:len(kind) + 16] + tail

        a_text = re.sub(kind + r"[0-9A-F]{16}((?:_[A-Za-z0-9]+)+)", swap, a_text)
    a_lines = a_text.split("\n")
    print("identity tags moved to the new stage's:", moved, "| unmapped:", unmapped)
    a_spans, n_spans = spans(a_lines), spans(n_lines)
    wanted = set(a_spans) if spec == "all" else parse_names(spec)
    result = []
    pos = 0
    replaced = 0
    for name in sorted(n_spans, key=lambda n: n_spans[n][0]):
        start, end = n_spans[name]
        result.extend(n_lines[pos:start])
        if name in wanted and name in a_spans:
            a_start, a_end = a_spans[name]
            result.extend(a_lines[a_start:a_end])
            replaced += 1
        else:
            result.extend(n_lines[start:end])
        pos = end
    result.extend(n_lines[pos:])
    io.open(out, "w", encoding="utf-8", newline="").write("\n".join(result))
    print("functions taken from the accepted file:", replaced, "of", len(n_spans))


if __name__ == "__main__":
    main()
