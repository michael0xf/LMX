# Add the missing data declarations `int: NAME 0` of the typed-pointer numbers (mptr, mptr2, ...) in every function
# of an LMX source: a name that a function uses without declaring it is declared before its first statement.
#   python -I declare_mptr.py IN_FILE OUT_FILE
# Prints every declaration it adds (function, line, name). Nothing is written in place.
import io
import re
import sys

STATEMENT = re.compile(r"^(if:|while:|return:|else:|---|continue\b|break\b)|^[^\s:=]+(?:\[[^\]]*\])? := |^(?:c\.|lm_compiler_|lmx_)[A-Za-z_0-9.]*\(")
HEAD = re.compile(r"^(fn|sub): ")
USE = re.compile(r"\bmptr[0-9]*\b")


def main():
    lines = io.open(sys.argv[1], encoding="utf-8", newline="").read().split("\n")
    out = []
    start = None
    added = 0
    for index, line in enumerate(lines):
        if HEAD.match(line):
            start = index
        out.append(line)
        # the first statement of the function closes its data block
        stripped = line.strip()
        if start is not None and index > start and stripped and not stripped.startswith("#") and STATEMENT.match(stripped):
            block = "\n".join(lines[start:index])
            used = set(USE.findall("\n".join(lines[start:index + 400])))
            # the function ends at its first line that starts at column 0 (its `end:` label or the next head)
            end = start + 1
            while end < len(lines) and (not lines[end].strip() or lines[end].startswith(" ")):
                end += 1
            used = set(USE.findall("\n".join(lines[start:end])))
            declared = set(re.findall(r"\bint: (mptr[0-9]*) ", block))
            for name in sorted(used - declared):
                out.insert(len(out) - 1, "    int: %s 0" % name)
                added += 1
                print("%s:%d %s: added int: %s 0" % (sys.argv[1].replace("\\", "/").split("/")[-1], start + 1, lines[start].split("(")[0][4:], name))
            start = None
    io.open(sys.argv[2], "w", encoding="utf-8", newline="").write("\n".join(out))
    print("declarations added:", added)


if __name__ == "__main__":
    main()
