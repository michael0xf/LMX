# Working tool of coder: do the L2 sources of the project use a function before its definition in the same file?
#   python -I forward_uses.py FILE [FILE ...]
import io
import re
import sys

HEAD = re.compile(r"^(fn|sub): ([A-Za-z0-9_]+) ")


def main():
    for path in sys.argv[1:]:
        with io.open(path, encoding="utf-8", errors="replace") as handle:
            lines = handle.read().split("\n")
        where = {}
        for number, line in enumerate(lines, 1):
            hit = HEAD.match(line)
            if hit:
                where.setdefault(hit.group(2), number)
        forwards = 0
        first = None
        for number, line in enumerate(lines, 1):
            if line.startswith("#"):
                continue
            for name in re.findall(r"\b([A-Za-z0-9_]+)\(", line):
                if name in where and where[name] > number:
                    forwards += 1
                    if first is None:
                        first = (name, number, where[name])
        print("%s: functions %d | uses before the definition %d | first %s" % (path.split("/")[-1], len(where), forwards, first))


if __name__ == "__main__":
    main()
