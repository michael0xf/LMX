r"""The sources whose grouped nodes tests/lower_dump.lm2 dumps (a development probe of the lowering, not a check).

usage: python -I -B lower_dump.py OUT_FILE
OUT_FILE is tests/lower-dump-reference.txt: for each source a line `== name source-bytes`, then the source.
"""
import pathlib
import sys

DATA = """    int: a 1
    int: b 2
    @int: p
    @lmx: item
    @char: text
    size_t: count
    return: int
"""

SOURCES = {
    "shape_typed_locals": (
        "probe:\n    @Ctx: e\n    return: int\n    run:\n"
        "        @char: s \"ab\"\n"
        "        char: c 'a'\n"
        "        int: n 5\n"
        "        @int: p 0\n"
        "        @char: w c.strlen(s)\n"
        "        return: 0\n"),
}


def main(argv):
    out = pathlib.Path(argv[0])
    parts = []
    for name, body in SOURCES.items():
        source = body if name.startswith("shape_") or name == "refs" else "probe:\n" + body
        parts.append(f"== {name} {len(source.encode('utf-8'))}\n".encode("utf-8"))
        parts.append(source.encode("utf-8"))
    out.write_bytes(b"".join(parts))
    print(len(SOURCES), "sources")


if __name__ == "__main__":
    main(sys.argv[1:])
