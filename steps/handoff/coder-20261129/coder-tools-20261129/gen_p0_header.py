# Write the P0 types header exactly as tools/build.lm2 writes it (declaration 39: the five fputs calls from the
# `<stddef.h>` include to the scratch structs), for a by-hand check before the chain.
#   python -I gen_p0_header.py BUILD_LM2 OUT_HEADER
import io
import re
import sys


def main():
    build, out = sys.argv[1], sys.argv[2]
    lines = io.open(build, encoding="utf-8", newline="").read().split("\n")
    start = None
    for n, line in enumerate(lines):
        if 'c.fputs("include: \\"<stddef.h>\\"' in line and "define: LM_UNUSED(x)" in line:
            start = n
            break
    if start is None:
        raise SystemExit("the first fputs of declaration 39 is not found")
    literal = re.compile(r'c\.fputs\("((?:[^"\\]|\\.)*)", f\)')
    parts = []
    for line in lines[start:start + 12]:
        m = literal.search(line)
        if not m:
            continue
        parts.append(m.group(1).replace("\\n", "\n").replace('\\"', '"').replace("\\\\", "\\"))
        if "struct: LmP0FileScratch" in line:
            break
    else:
        raise SystemExit("the last fputs of declaration 39 is not found")
    text = "".join(parts)
    io.open(out, "w", encoding="utf-8", newline="\n").write(text)
    print("fputs calls: %d, bytes: %d" % (len(parts), len(text.encode("utf-8"))))


if __name__ == "__main__":
    main()
