# A working tool of coder: repair one line of the slice П1.1 whose backslash was eaten on the way through a Python
# string (the member access `g\arena` of lmx_graph_literal_chars). Only that function's line is touched.
#   python -I p1_fix_arena.py FILE
import io
import sys

BEGIN = "fn: lmx_graph_literal_chars ("
END = "end: lmx_graph_literal_chars"
GOOD = "    text := c.lmx_array_new_owned(c.LMX_TYPE_ARRAY_OF_CHAR, count, (cast: (c.LmxArena@) g" + chr(92) + "arena))"
BAD_PREFIX = "    text := c.lmx_array_new_owned(c.LMX_TYPE_ARRAY_OF_CHAR, count, (cast: (c.LmxArena@) g"


def main():
    path = sys.argv[1]
    raw = io.open(path, encoding="utf-8", newline="").read()
    crlf = "\r\n" in raw
    lines = raw.replace("\r\n", "\n").split("\n")
    begin = next(i for i, line in enumerate(lines) if line.startswith(BEGIN))
    end = next(i for i, line in enumerate(lines) if line.startswith(END))
    hits = [i for i in range(begin, end) if lines[i].startswith(BAD_PREFIX)]
    if len(hits) != 1:
        raise SystemExit("expected one line with the eaten backslash, found %d" % len(hits))
    print("before: %r" % lines[hits[0]])
    lines[hits[0]] = GOOD
    print("after:  %r" % lines[hits[0]])
    io.open(path, "w", encoding="utf-8", newline="").write(("\r\n" if crlf else "\n").join(lines))
    text = "\n".join(lines[begin:end])
    odd = [c for c in text if ord(c) < 32 and c != "\n"]
    print("control characters left in the function: %d" % len(odd))


if __name__ == "__main__":
    main()
