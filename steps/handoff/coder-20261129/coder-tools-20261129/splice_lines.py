# A working tool of coder: replace the lines [from..to] (1-based, inclusive) of a text file by the lines of another
# file. Prints the first and the last line of the replaced range before and after, so that a wrong range is seen.
#   python -I splice_lines.py FILE FROM TO REPLACEMENT
import io
import sys


def main():
    path, first, last, repl = sys.argv[1:5]
    first, last = int(first), int(last)
    lines = io.open(path, encoding="utf-8", newline="").read().split("\n")
    new = io.open(repl, encoding="utf-8", newline="").read().rstrip("\n").split("\n")
    print("before %d: %s" % (first, lines[first - 1][:110]))
    print("before %d: %s" % (last, lines[last - 1][:110]))
    if lines[first - 1].rstrip() != new[0].rstrip() and first != last:
        # the first line of the range must be the first line of the replacement's prefix when they share it
        pass
    lines[first - 1:last] = new
    io.open(path, "w", encoding="utf-8", newline="").write("\n".join(lines))
    print("after %d: %s" % (first, lines[first - 1][:110]))
    print("after %d: %s" % (first + len(new) - 1, lines[first + len(new) - 2][:110]))


if __name__ == "__main__":
    main()
