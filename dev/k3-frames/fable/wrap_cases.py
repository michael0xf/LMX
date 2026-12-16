"""Put tiled lower-run cases into one package, so that the Python bootstrap can translate them.

Usage: wrap_cases.py <tiled cases> <package.lm2>

Each case becomes a Structure of the package. Main prints "name expected actual" for every case:
the bootstrap accepts one top-level package, the reference file has several roots for each case.
"""
import sys


def read_cases(path):
    """The cases of a tiled file: '== name expected size', then exactly size bytes of source."""
    data = open(path, "rb").read()
    at = 0
    while at < len(data):
        end = data.index(b"\n", at)
        mark, name, expected, size = data[at:end].decode().split()
        body = data[end + 1:end + 1 + int(size)]
        if mark != "==" or len(body) != int(size):
            raise ValueError(f"{name}: the sizes do not tile the file")
        yield name, int(expected), body.decode()
        at = end + 1 + int(size)


def main(source, target):
    lines = ['include: "<stdio.h>"', "Cases:"]
    calls = []
    for name, expected, body in read_cases(source):
        lines.append(f"    {name}:")
        lines.extend("        " + line for line in body.splitlines())
        calls.append(f'            c.printf("{name} {expected} %d\\n" {name}\\probe\\run())')
    lines += ["    Main:", "        return: int", "        run:", *calls, "            return: 0"]
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines) + "\n")


main(sys.argv[1], sys.argv[2])
