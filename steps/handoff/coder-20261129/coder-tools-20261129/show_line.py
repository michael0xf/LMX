# Working tool of coder (debug): prints the lines of a file that start with the given prefix, as repr.
#   python -I show_line.py FILE PREFIX
import io
import sys

path, prefix = sys.argv[1], sys.argv[2]
for number, line in enumerate(io.open(path, encoding="utf-8", newline="").read().split("\n"), 1):
    if line.startswith(prefix):
        print("%d: %r" % (number, line[:230]))
