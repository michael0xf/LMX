"""Find a kernel Structure or field definition inside the header text that tools/build.lm2 emits (a long fputs string).

    python fputs_find.py BUILD_LM2 NEEDLE [BEFORE [AFTER]]
Prints the line number of build.lm2 and the decoded text lines around the first lines containing NEEDLE.
"""
import io
import re
import sys


def main():
    path, needle = sys.argv[1], sys.argv[2]
    before = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    after = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    lines = io.open(path, encoding="utf-8", newline="").read().split("\n")
    hits = 0
    for number, line in enumerate(lines, 1):
        if needle not in line:
            continue
        hits += 1
        # the emitted text: every C string literal of the line, decoded
        text = "".join(re.findall(r'"((?:[^"\\]|\\.)*)"', line))
        text = text.replace("\\n", "\n").replace('\\"', '"')
        shown = text.split("\n")
        for index, piece in enumerate(shown):
            if needle in piece:
                lo, hi = max(0, index - before), min(len(shown), index + after + 1)
                sys.stdout.write("build.lm2:%d (piece %d):\n" % (number, index))
                for offset in range(lo, hi):
                    sys.stdout.write("  %s\n" % shown[offset])
        if hits >= 3:
            break
    if not hits:
        print("not found")


if __name__ == "__main__":
    main()
