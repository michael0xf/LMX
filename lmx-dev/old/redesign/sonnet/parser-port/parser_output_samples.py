"""The former P0's trees of the samples of tests/parser_output.lm2, which builds the same graphs by the calls of the
output layer and prints them in the same form.

usage: python -I -B parser_output_samples.py GRAPH_TRANS_PROD_EXE OUT_FILE

GRAPH_TRANS_PROD_EXE is the win-s5-19 graph tool (build2/opus-lw/stage-win-s5-19/opus-win-s5-19-graph02/
graph_trans-prod.exe), run as `0 entry 0 -- p0 FILE flags` in the stage's src. Every `##` tail is dropped: it records how
a structure was written, which the clean graph does not keep. OUT_FILE is tests/parser-output-reference.txt.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

SAMPLES = {
    "words": "D:\n    x: a + b\n    p\\field\n    f: g () (a b)\n",
    "literals": "D:\n    x: 5 0x1f 010 10U 1.5 'c' L'd' \"a\\nb\"\n",
    "calls": "D:\n    f(a,,c)\n    g()\n    h: a b\n",
    "squares": "D:\n    x: [1 2]\n    y: a [i]\n",
    "records": 'D:\n    int: x 5\n    int: n -5\n    char: c \'a\'\n    int: u\n    @@int: pp\n    @: q\n    lmx: m\n'
               '    [2]int: a\n    []char: s "ab"\n',
    "trees": 'D:\n    int: x f()\n    @char: s "ab"\n    []int: a [1 2]\n    char: c 300\n    uint: v -1\n'
             '    bool: b 2\n    @int: p 0\n',
    "heads": "D:\n    @Model: m\n    [n + 1]int: a\n",
    "comment": "# top\nD:\n    # inner\n    f: a # tail\n",
}
# Where the former P0 differs from the grammar, the expected tree comes from the grammar (STEP2-PLAN 5). It joins
# .(d) with the + after it into the Frame + of d; the grammar keeps the modifier a field of its own, the Frame "."
# (grammar 5.6): a .(d)+ b is a, .(d), +, b. And it joins a path into one head; the grammar keeps its atoms, the last
# step heading the Frame (grammar 6.1).
FROM_GRAMMAR = {
    "depth": 'structure fields=1\n  frame head="D" body=structure fields=1\n    frame head="x" body=structure fields=4\n'
             '      atom "a"\n      frame head="." body=structure fields=1\n        atom "d"\n'
             '      atom "+"\n      atom "b"\n',
    "paths": 'structure fields=1\n  frame head="D" body=structure fields=3\n    atom "a"\n    atom "\\"\n'
             '    frame head="b" body=structure fields=1\n      atom "1"\n',
}
TAIL = re.compile(r"\s##(?:\s+(?:\{[^{}]*\}|\[[^\[\]]*\]))*\s*$")


def tree(tool: pathlib.Path, source: pathlib.Path) -> str:
    done = subprocess.run([str(tool), "0", "entry", "0", "--", "p0", str(source), "flags"],
                          cwd=tool.parents[1] / "src", capture_output=True, timeout=60)
    text = done.stdout.decode("utf-8").replace("\r\n", "\n").split("l2_eternal_driver:", 1)[0]
    if done.returncode != 0:
        raise SystemExit(f"{source.name}: the former P0 refused it: {done.stderr.decode('utf-8', 'replace')}")
    return "".join(TAIL.sub("", line) + "\n" for line in text.splitlines())


def main(argv: list[str]) -> None:
    tool, out = pathlib.Path(argv[0]).resolve(), pathlib.Path(argv[1])
    with tempfile.TemporaryDirectory() as work:
        parts = []
        for name, text in SAMPLES.items():
            source = pathlib.Path(work, name + ".lm2")
            source.write_bytes(text.encode("utf-8"))
            parts.append(f"== {name}\n{tree(tool, source)}")
    parts.extend(f"== {name}\n{text}" for name, text in FROM_GRAMMAR.items())
    out.write_bytes("".join(parts).encode("utf-8"))


if __name__ == "__main__":
    main(sys.argv[1:])
