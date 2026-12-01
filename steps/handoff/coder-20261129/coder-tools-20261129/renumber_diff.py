# Compare two generated C (or L1) files of one program whose temporary numbers differ: every identifier
# `l2_<family><number>` gets the rank of the first appearance of its NUMBER in the file (numbers shared by a record
# and its typed pointer stay together), identity hashes are erased, and the two normalized texts are diffed.
#   python -I renumber_diff.py BASE_FILE NEW_FILE [MAX_LINES]
import io
import re
import sys

IDENT = re.compile(r"\b(l2_[a-z_]+?)([0-9]+)\b")
TAG = re.compile(r"(L2S|l2_u)[0-9A-F]{16}")


def normalize(path):
    text = io.open(path, encoding="utf-8", errors="replace").read()
    order = {}

    def repl(m):
        number = m.group(2)
        if number not in order:
            order[number] = len(order)
        return "%s#%d" % (m.group(1), order[number])
    return TAG.sub(lambda m: m.group(1) + "H", IDENT.sub(repl, text)).split("\n")


def main():
    base, new = normalize(sys.argv[1]), normalize(sys.argv[2])
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 80
    import difflib
    out = list(difflib.unified_diff(base, new, lineterm="", n=0))
    changed = [line for line in out if line.startswith("+") and not line.startswith("+++")]
    print("base lines %d | new lines %d | changed lines in new: %d | hunks: %d" % (
        len(base), len(new), len(changed), sum(1 for line in out if line.startswith("@@"))))
    for line in out[2:2 + limit]:
        print(line[:200])


if __name__ == "__main__":
    main()
