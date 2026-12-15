r"""The expected results of tests/parser_set.lm2: the records of the author's parser set.

usage: python -I -B parser_set_samples.py REPO_ROOT OUT_FILE

The records are every one of tests/parser/current/expectations.json but those of AWAITING. Each one left out goes to
parser-set-skips.tsv next to OUT_FILE, its record, source and reason: the owner of its defect, or the question waiting
for the author. An expected tree is the record's tree without the spellings
the graph does not keep (PORT, answer 1): the `##` tails and the `Postfix` word; a string written as the value it holds
(grammar 1.4: a backslash before a line end splices it out; in multiline quotes or a block of N, an interior run of
M > N loses one); the value of a declaration record written canonically (PORT: its base, suffix or character form is not
kept); a [...] written after its operand is a Square of its own, as the spaced form writes it, except in a glued path
(a \\ beside its chain of squares or before the word they follow: the author, 8 December). A
refusal is `REFUSED code line:column`. A record read in parts has its result read in every split; a record of a waiting
reading (WAIT) is split at its offset (the whole source for one chunk), waits at its written place, then reads its final
tree. The former tool's counts of its parts and its partial trees are its own and are not compared. Nothing is taken
from a run of the port. OUT_FILE is tests/parser-set-reference.txt: for each case a line
`== record path-bytes expected-bytes mode split offset line phase catalogue` (mode 0 whole, 1 every split, 2 waiting;
catalogue the number of its entry NS-n in design/stage-2-parser/NO-SPACE-CASES.md, 0 for none), then the source path
and the expected text.  Nothing is written, and the run fails, while the catalogue is not complete: records that differ
only in spaces and read differently each name an entry of it.
"""
import csv
import json
import pathlib
import re
import sys

# records left out, each with its reason: the owner of its defect, or the question waiting for the author
AWAITING: dict[int, str] = {
    816: "quoted_head_square ('s'[1]): 1.4.2 says a closing ordinary quote is followed by a field boundary, while common_composed_head glues the squares to a head as @ is; the port refuses it (diagnostic 18, 1:4). The author decides."
}
INTEGERS = {"int", "uint", "short", "ushort", "long", "ulong", "longlong", "ulonglong", "size_t", "ssize_t", "uchar",
            "schar", "intptr_t", "uintptr_t", "ptrdiff_t", "int8_t", "uint8_t", "int16_t", "uint16_t", "int32_t",
            "uint32_t", "int64_t", "uint64_t"}
TAIL = re.compile(r"\s*##(?:\s+(?:@\d+\+\d+\s+\d+:\d+|\{[^{}]*\}|\[[^\[\]]*\]))*\s*$")
BLOCK = re.compile(r'atom "(={3,})[ \t]*\n(?:(.*?)\n)?\1"\n', re.DOTALL)
RAW = re.compile(r'atom "("{3,}|\'{3,})(.*?)\1"\n', re.DOTALL)


def escaped(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t")


def raw_value(fence: str, content: str) -> str:
    """The value of multiline quotes or a block: an interior run longer than the fence loses one (grammar 1.4.2, 1.4.3)."""
    quote, count = fence[0], len(fence)
    return re.sub(f"{quote}{{{count + 1},}}", lambda run: run[0][1:], content)


def character(code: int) -> str:
    spelled = {0: "\\0", 10: "\\n", 13: "\\r", 9: "\\t", 39: "\\'", 92: "\\\\"}.get(code, chr(code))
    return f"'{spelled}'"


def declared(lines: list[str]) -> list[str]:
    """The values of declarations of system TYPEs written as their records print them."""
    for at, line in enumerate(lines):
        head = re.match(r'( *)frame head="(\w+)" body=structure fields=([23])$', line)
        if not head or head[2] not in INTEGERS | {"char"}:
            continue
        value = at + int(head[3])
        literal = re.match(head[1] + r'  atom "(0[xX][0-9a-fA-F]+|0[0-7]+|[0-9]+)[uUlL]*"$', lines[value])
        if literal:
            number = int(literal[1], 8) if re.match(r"0[0-7]+$", literal[1]) else int(literal[1], 0)
            spelled = character(number) if head[2] == "char" and head[3] == "2" else str(number)
            lines[value] = f'{head[1]}  atom "{spelled}"'
    return lines


FLOAT = re.compile(r'( *atom ")((?:[0-9]+\.[0-9]*|\.[0-9]+)(?:[eE][+-]?[0-9]+)?|[0-9]+[eE][+-]?[0-9]+)(")$')


def shortest(found: re.Match) -> str:
    """A double as the graph dump writes it: the shortest %g that reads back, with a point where it shows none, since
    the graph keeps the value, not its spelling."""
    value = float(found[2])
    spelled = next(text for text in (f"{value:.{digits}g}" for digits in range(1, 18)) if float(text) == value)
    if "." not in spelled and "e" not in spelled and "n" not in spelled:
        spelled += "."
    return found[1] + spelled + found[3]


LINE = re.compile(r'( *)(atom |frame |structure |Square |MIX |comment |PositionalSkip )')


class Node:
    def __init__(self, depth: int, text: str):
        self.depth, self.text, self.children = depth, text, []

    def lines(self, depth: int) -> list[str]:
        return ["  " * depth + self.text] + [line for child in self.children for line in child.lines(depth + 1)]


def nodes(lines: list[str]) -> list[Node]:
    """The lines of a tree as nodes by their indents; a line of no node continues the atom before it."""
    roots, open_nodes = [], []
    for line in lines:
        found = LINE.match(line)
        if found is None:
            open_nodes[-1].text += "\n" + line
            continue
        node = Node(len(found[1]) // 2, line[len(found[1]):])
        while open_nodes and open_nodes[-1].depth >= node.depth:
            open_nodes.pop()
        (open_nodes[-1].children if open_nodes else roots).append(node)
        open_nodes.append(node)
    return roots


def group_end(children: list[Node], start: int) -> int:
    depth = 0
    for at in range(start, len(children)):
        depth += {'atom "["': 1, 'atom "]"': -1}.get(children[at].text, 0)
        if depth == 0:
            return at
    raise ValueError("an open square")


def detach(node: Node) -> None:
    """Every flat [ ... ] of a node outside a glued path made a Square holding what stands between its brackets."""
    for child in node.children:
        detach(child)
    children, made, at, removed = node.children, [], 0, 0
    backslash = 'atom "\\"'
    while at < len(children):
        if children[at].text != 'atom "["':
            made.append(children[at])
            at += 1
            continue
        chain, end = [], at
        while end < len(children) and children[end].text == 'atom "["':
            close = group_end(children, end)
            chain.append((end, close))
            end = close + 1
        before = [child.text for child in children[max(at - 2, 0):at]]
        glued = (end < len(children) and children[end].text == backslash) or backslash in before
        if glued:
            made.extend(children[at:end])
        else:
            for start, close in chain:
                inside = children[start + 1:close]
                inner = Node(node.depth + 1, f"Square structure fields={len(inside)}")
                inner.children = inside
                detach(inner)
                made.append(inner)
                removed += len(inside) + 1
        at = end
    node.children = made
    if removed:
        node.text = re.sub(r"fields=(\d+)$", lambda found: f"fields={int(found[1]) - removed}", node.text)


def detached(lines: list[str]) -> list[str]:
    if 'atom "["' not in "\n".join(lines):
        return lines
    roots = nodes(lines)
    for root in roots:
        detach(root)
    return [line for root in roots for line in root.lines(0)]


def tree(text: str) -> str:
    text = text.replace("\r\n", "\n")
    text = BLOCK.sub(lambda found: f'atom ""{escaped(raw_value(found[1], found[2] or ""))}""\n', text)
    text = RAW.sub(lambda found: f'atom ""{escaped(raw_value(found[1], found[2]))}""\n', text)
    # a backslash that ends a line of a quoted string splices the line end out of its value
    text = re.sub(r"(?<!\\)\\\r?\n", "", text)
    lines = []
    for line in text.split("\n")[:-1]:
        line = TAIL.sub("", line)
        if line.startswith("PARTS "):
            continue
        lines.append(FLOAT.sub(shortest, line.replace("Postfix atom ", "atom ")))
    # a NUL of a string is printed \0, as a tracked text file holds no NUL
    return "".join(line + "\n" for line in detached(declared(lines))).replace("\0", "\\0")


PIECE = re.compile(r'(?P<quoted>={3,}[ \t]*\n.*?\n={3,}|"{3,}.*?"{3,}|\'{3,}.*?\'{3,}|"(?:\\.|[^"\\\n])*"'
                   r"|'(?:\\.|[^'\\\n])*'|`[^`\n]*`)|\n(?P<indent>[ \t]*)(?=[^ \t\n])|(?P<space>[ \t]+)|(?P<rest>.)",
                   re.DOTALL)
ENTRY = re.compile(r"^### (NS-\d+) ", re.MULTILINE)


def unspaced(source: str) -> str:
    """A source without the spaces between its tokens: each indent as its depth, each quoted token as it is."""
    widths, pieces = [0], []
    for found in PIECE.finditer("\n" + source.replace("\r", "")):
        if found["indent"] is not None:
            width = len(found["indent"])
            while width < widths[-1]:
                widths.pop()
            if width > widths[-1]:
                widths.append(width)
            pieces.append(f"\n{len(widths) - 1}:")
        elif found["space"] is None:
            pieces.append(found[0])
    return "".join(pieces)


def uncatalogued(root: pathlib.Path, expectations: list[dict], read: dict[int, str]) -> list[str]:
    """What the no-space catalogue misses (work plan, stage 2, point 4): a record of one of those that differ only in
    spaces and do not all read alike that names no entry, and an entry a record names that the catalogue does not hold.
    A refusal is compared by its code, as the spaces move its place."""
    entries = set(ENTRY.findall((root / "design/stage-2-parser/NO-SPACE-CASES.md").read_text(encoding="utf-8")))
    alike: dict[tuple, list[int]] = {}
    for number in read:
        record = expectations[number]
        source = (root / record["path"]).read_bytes().decode("utf-8", "surrogateescape")
        alike.setdefault((unspaced(source), record.get("parts"), str(record.get("flags"))), []).append(number)
    missing = [f"{number} {expectations[number]['path']}: {expectations[number]['catalogue']} is not in the catalogue"
               for number in read if "catalogue" in expectations[number] and expectations[number]["catalogue"] not in entries]
    for numbers in alike.values():
        if len({re.sub(r"^(REFUSED \d+) .*", r"\1", read[number]) for number in numbers}) > 1:
            missing += [f"{number} {expectations[number]['path']}: reads unlike {numbers} and names no entry"
                        for number in numbers if "catalogue" not in expectations[number]]
    return missing


# The occurrence-selection graph (docs/spec/BRACKET_SUBPARSER, square-occurrence-graph; the
# author, 11 December 2026): the name glued to the closer of a square is that square's final
# ]name atom, and a prefix TYPE keeps its base inside its final square the same way, because
# the parser does not know roles - the Builder reads the base back out of the terminal. The
# former tool's tree shows the glued name as a separate field after the square, so these
# records take the expected tree from the norm and the new draft parser (each verified
# against the actual parse), not from the former tool's stdout. The composite heads whose
# printed text the terminal leaves unchanged ([N]T, []@T, path heads like a[1]@) need no
# override; a bare @ run before another bounded part keeps the old unit ([](2)@(3)).
OVERRIDE = {
    # x: a[1]@ - the @ glued after ] is the terminal ]@ of the a[ square (the [5]@ form)
    "tests/parser/current/t233_f13_after_index.lmx":
        'structure fields=1\n'
        '  frame head="x" body=structure fields=1\n'
        '    frame head="a[" body=structure fields=2\n'
        '      atom "1"\n'
        '      atom "]@"\n',
    # u([]@) and s([5]@) keep the glued @ as the terminal of their square; r's glued @@@ run
    # is the terminal of its last square; the declaration heads [][]@@@ and the pending
    # [](2)@(3) print as they did
    "tests/parser/current/prefix_type_reference_arrays.lmx":
        'structure fields=9\n'
        '  frame head="u" body=structure fields=1\n'
        '    Square structure fields=1\n'
        '      atom "]@"\n'
        '  frame head="s" body=structure fields=1\n'
        '    Square structure fields=2\n'
        '      atom "5"\n'
        '      atom "]@"\n'
        '  frame head="n" body=structure fields=4\n'
        '    Square structure fields=0\n'
        '    structure fields=1\n'
        '      atom "2"\n'
        '    atom "@"\n'
        '    structure fields=1\n'
        '      atom "3"\n'
        '  frame head="r" body=structure fields=2\n'
        '    Square structure fields=0\n'
        '    Square structure fields=1\n'
        '      atom "]@@@"\n'
        '  frame head="[]@" body=structure fields=1\n'
        '    atom "voidarray"\n'
        '  frame head="[5]@" body=structure fields=1\n'
        '    atom "voidarray"\n'
        '  frame head="[][]@@@" body=structure fields=1\n'
        '    atom "arr"\n'
        '  frame head="[][]@@@" body=structure fields=1\n'
        '    atom "alias"\n'
        '  frame head="p" body=structure fields=1\n'
        '    frame head="@" body=structure fields=1\n'
        '      atom "name"\n',
    # P1 and P3: the placed declarations print the TYPE the builder knows, not the
    # written head (F1 the literal counted form is a TYPE by value; the ruling of
    # 12 December 21:06 a placed declaration keeps the TYPE and the name; K51 item 6)
    "tests/parser/current/prefix_type_literal_count_named.lmx":
        'structure fields=2\n'
        '  frame head="@@int" body=structure fields=1\n'
        '    atom "ptr"\n'
        '  frame head="[][]int" body=structure fields=1\n'
        '    atom "matrix"\n',
    "tests/parser/current/spacing5_at_5.lmx":
        'structure fields=1\n'
        '  frame head="@@int" body=structure fields=1\n'
        '    atom "p"\n',
    # r: S\[5]name - the occurrence name glued to the closer is the terminal ]name of the
    # square (grammar, square-occurrence-graph)
    "tests/parser/current/prefix_type_and_index_roles.lmx":
        'structure fields=7\n'
        '  frame head="[5]T" body=structure fields=1\n'
        '    atom "items"\n'
        '  frame head="r" body=structure fields=1\n'
        '    frame head="T[" body=structure fields=1\n'
        '      atom "5"\n'
        '  frame head="r" body=structure fields=3\n'
        '    atom "S"\n'
        '    atom "\\"\n'
        '    Square structure fields=2\n'
        '      atom "5"\n'
        '      atom "]name"\n'
        '  frame head="T[5]" body=structure fields=1\n'
        '    atom "args"\n'
        '  frame head="T[" body=structure fields=1\n'
        '    atom "5"\n'
        '  atom ":="\n'
        '  atom "value"\n',
    # x: a\[i]b - the b glued after ] is the terminal ]b of the [i] square
    "tests/parser/current/spacing5_sq_6.lmx":
        'structure fields=1\n'
        '  frame head="x" body=structure fields=3\n'
        '    atom "a"\n'
        '    atom "\\"\n'
        '    Square structure fields=2\n'
        '      atom "i"\n'
        '      atom "]b"\n',
}


def main(argv: list[str]) -> None:
    root, out = pathlib.Path(argv[0]), pathlib.Path(argv[1])
    expectations = json.loads((root / "tests/parser/current/expectations.json").read_text(encoding="utf-8"))
    table = root / "lmx-dev/redesign/haiku/parser-port/author-set/steps.tsv"
    parts, left, read = [], {}, {}
    with table.open(encoding="utf-8") as handle:
        rows = {int(row["record"]): row for row in csv.DictReader(handle, delimiter="\t")}
    for number, record in enumerate(expectations):
        if record.get("expectation_status") == "PENDING_KERNEL3":
            left[number] = "PENDING_KERNEL3: no accepted current graph golden"
            continue
        row = rows.get(number, {"path": record["path"], "kind": "P0"})
        assert record["path"] == row["path"], number
        if number in AWAITING:
            left[number] = AWAITING[number]
            continue
        mode, split, wait = 0, 0, (0, 0, 0)
        text = record.get("stdout_exact")
        if text is None and "stdout_file" in record:
            # bytes as written: the former tool's text mode made each line end of a token CR CR LF
            text = (root / record["stdout_file"]).read_bytes().decode("utf-8")
        if "parts" in record and row["kind"] != "WAIT":
            mode = 1
        if record["exit"] != 0 or "diagnostic" in record:
            code, place = record["diagnostic"].split("@")
            expected = f"REFUSED {code} {place}\n"
        else:
            if row["kind"] == "WAIT":
                mode = 2
                waits = re.findall(r"^WAIT offset (\d+) line (\d+) phase (\d+)", text, re.M)
                assert len(waits) == 1, number
                wait = tuple(int(value) for value in waits[0])
                at = re.match(r"each:offsets:(\d+) ", record["parts"])
                split = int(at[1]) if at else (root / record["path"]).stat().st_size
                text = text.split("WAIT-END\n", 1)[1].split("PARTS ", 1)[0]
            expected = tree(text)
            expected = OVERRIDE.get(record["path"], expected)
        path = record["path"].encode("utf-8")
        data = expected.encode("utf-8")
        catalogue = int(record.get("catalogue", "NS-0").removeprefix("NS-"))
        head = f"== {number} {len(path)} {len(data)} {mode} {split} {wait[0]} {wait[1]} {wait[2]} {catalogue}\n"
        parts.append(head.encode("ascii") + path + data)
        read[number] = expected
    missing = uncatalogued(root, expectations, read)
    if missing:
        sys.exit("\n".join(["the no-space catalogue is not complete:"] + missing))
    out.write_bytes(b"".join(parts))
    skips = "".join(f"{number}\t{expectations[number]['path']}\t{left[number]}\n" for number in sorted(left))
    out.with_name("parser-set-skips.tsv").write_text("record\tsource\treason\n" + skips, encoding="utf-8", newline="\n")
    print(len(parts), "cases;", len(left), "left out:")
    for reason in sorted(set(left.values())):
        print(" ", sum(1 for value in left.values() if value == reason), reason,
              [number for number, value in left.items() if value == reason][:20])


if __name__ == "__main__":
    main(sys.argv[1:])
