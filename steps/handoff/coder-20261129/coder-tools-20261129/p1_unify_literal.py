# A working tool of coder for the slice П1.1: replace the array literal construction of the run module (the function
# lmx_graph_array_literal, the provisional lmx_graph_array_chars and lmx_graph_literal_ints) by the unified text of
# the file given -- one check of the shape and one making of the descriptor for the bases int and char.
#   python -I p1_unify_literal.py RUN_LM2 NEW_TEXT
import io
import sys

FIRST = "# Dense literal construction shares the same layout validation for a"
LAST = "end: lmx_graph_literal_ints"
REQUIRED = ("fn: lmx_graph_array_literal (", "fn: lmx_graph_array_chars (", "fn: lmx_graph_literal_ints (")


def main():
    path, new_path = sys.argv[1:3]
    raw = io.open(path, encoding="utf-8", newline="").read()
    crlf = "\r\n" in raw
    lines = raw.replace("\r\n", "\n").split("\n")
    for needle in REQUIRED:
        if sum(1 for line in lines if line.startswith(needle)) != 1:
            raise SystemExit("not exactly one line starts with " + needle)
    start = lines.index(FIRST)
    end = lines.index(LAST)
    new = io.open(new_path, encoding="utf-8", newline="").read().rstrip("\n").split("\n")
    old = lines[start:end + 1]
    lines[start:end + 1] = new
    io.open(path, "w", encoding="utf-8", newline="").write(("\r\n" if crlf else "\n").join(lines))
    text = "\n".join(lines)
    print("replaced %d lines by %d; lmx_graph_array_chars left in the module: %d; lmx_graph_literal_ints left: %d" % (
        len(old), len(new), text.count("lmx_graph_array_chars"), text.count("lmx_graph_literal_ints")))


if __name__ == "__main__":
    main()
