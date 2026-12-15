# Splice a block of a file between two marker lines (the first line of the file that starts with BEGIN, exclusive,
# and the first line after it that starts with END, exclusive) with the text of a file. Working tool of coder.
#   python -I splice_block.py FILE BEGIN_PREFIX END_PREFIX NEW_TEXT_FILE
import io
import sys


def main():
    path, begin, end, new_path = sys.argv[1:5]
    raw = io.open(path, encoding="utf-8", newline="").read()
    eol = "\r\n" if "\r\n" in raw else "\n"
    lines = raw.split(eol)
    start = next(n for n, line in enumerate(lines) if line.startswith(begin))
    stop = next(n for n, line in enumerate(lines) if n > start and line.startswith(end))
    new = io.open(new_path, encoding="utf-8", newline="").read().replace("\r\n", "\n").split("\n")
    if new and new[-1] == "":
        new = new[:-1]
    out = lines[:start] + new + lines[stop:]
    io.open(path, "w", encoding="utf-8", newline="").write(eol.join(out))
    print("replaced lines %d..%d (%d lines) with %d lines; eol %r" % (start + 1, stop, stop - start, len(new), eol))


if __name__ == "__main__":
    main()
