r"""The expected results of tests/parser_set.lm2: the records of the author's parser set that steps 4 and 5 carry.

usage: python -I -B parser_set_samples.py REPO_ROOT OUT_FILE

The records are those of tests/parser/current/expectations.json that haiku/parser-port/author-set/steps.tsv gives steps
4 and 5; the records of AWAITING, the rows of the former Mix scan and the trees with marks inside strings are left out,
each with its reason. An expected tree is the record's tree without the spellings
the graph does not keep (PORT, answer 1): the `##` tails and the `Postfix` word; a string written as the value it holds
(grammar 1.4: a backslash before a line end splices it out; in multiline quotes or a block of N, an interior run of
M > N loses one); the value of a declaration record written canonically (PORT: its base, suffix or character form is not
kept). A
refusal is `REFUSED code line:column`. A record read in parts has its result read in every split; a record of a waiting
reading (WAIT) is split at its offset (the whole source for one chunk), waits at its written place, then reads its final
tree. The former tool's counts of its parts and its partial trees are its own and are not compared. Nothing is taken
from a run of the port. OUT_FILE is tests/parser-set-reference.txt: for each case a line
`== record path-bytes expected-bytes mode split offset line phase` (mode 0 whole, 1 every split, 2 waiting), then the
source path and the expected text.
"""
import csv
import json
import pathlib
import re
import sys

# records left out, each with its reason
AWAITING: dict[int, str] = dict.fromkeys(
    (267, 273),
    "the general reading of squares and headless colons (8 December) changes its tree; the record is being rewritten")
AWAITING.update(dict.fromkeys(
    (55, 56, 57, 223, 227, 228, 280, 281, 282, 299, 426, 427, 428, 437, 449),
    "paused by the step 5 audit: the new square rules change its tree"))
AWAITING.update(dict.fromkeys(
    (69, 88, 93, 124), "% disables only a Structure it is glued to (8 December); the record is being rewritten"))
AWAITING.update(dict.fromkeys(
    (445, 446), "the refusal 22 of an unterminated % block is removed: a dedent or the end closes it"))
# marks inside a string stay in its text, and the graph holds nothing beside the string (8 December)
STRING_MARK = re.compile(r"^\s*MIX at \d+ ", re.M)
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
        lines.append(line.replace("Postfix atom ", "atom "))
    # a NUL of a string is printed \0, as a tracked text file holds no NUL
    return "".join(line + "\n" for line in declared(lines)).replace("\0", "\\0")


def main(argv: list[str]) -> None:
    root, out = pathlib.Path(argv[0]), pathlib.Path(argv[1])
    expectations = json.loads((root / "tests/parser/current/expectations.json").read_text(encoding="utf-8"))
    table = root / "lmx-dev/redesign/haiku/parser-port/author-set/steps.tsv"
    parts, left = [], {}
    with table.open(encoding="utf-8") as handle:
        rows = [row for row in csv.DictReader(handle, delimiter="\t") if row["step"] in ("4", "5")]
    for row in rows:
        number = int(row["record"])
        record = expectations[number]
        assert record["path"] == row["path"], number
        if number in AWAITING:
            left[number] = AWAITING[number]
            continue
        mode, split, wait = 0, 0, (0, 0, 0)
        text = record.get("stdout_exact")
        if text is None and "stdout_file" in record:
            # bytes as written: the former tool's text mode made each line end of a token CR CR LF
            text = (root / record["stdout_file"]).read_bytes().decode("utf-8")
        if row["kind"] == "MIX":
            left[number] = "the former tool's rows of its Mix scan, which is no tree"
            continue
        if record["exit"] == 0 and text and STRING_MARK.search(text):
            left[number] = "a mark inside a string stays in its text; the record is being rewritten"
            continue
        if "parts" in record and row["kind"] != "WAIT":
            mode = 1
        if row["kind"] == "PARTS" and record["exit"] == 0 and "diagnostic" not in record:
            left[number] = "its record holds only the former tool's counts of the parts, no tree"
            continue
        if row["kind"] == "PARTS" or record["exit"] != 0:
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
        path = record["path"].encode("utf-8")
        data = expected.encode("utf-8")
        head = f"== {number} {len(path)} {len(data)} {mode} {split} {wait[0]} {wait[1]} {wait[2]}\n"
        parts.append(head.encode("ascii") + path + data)
    out.write_bytes(b"".join(parts))
    print(len(parts), "cases;", len(left), "left out:")
    for reason in sorted(set(left.values())):
        print(" ", sum(1 for value in left.values() if value == reason), reason,
              [number for number, value in left.items() if value == reason][:20])


if __name__ == "__main__":
    main(sys.argv[1:])
