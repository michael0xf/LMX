"""Which rows of a verdict directory are green, and which of their sources use `call(` with two or more operands
(the reading "a given data" that the norm does not have) or a by-name record with an actual `Name(...)`.

    python given_data_rows.py VERDICT_DIR FIXTURES_DIR OUT.tsv
"""
import io
import os
import re
import sys


def source(fixtures, name):
    for suffix in (".lm3", ".lm2"):
        path = os.path.join(fixtures, name + suffix)
        if os.path.isfile(path):
            return io.open(path, encoding="utf-8", errors="replace").read()
    return ""


def operands(text):
    """the text of each call(...) record and its operand count (top-level semicolons)"""
    out = []
    for match in re.finditer(r"(?<![\w\\])call\(", text):
        depth, index = 0, match.end() - 1
        parts, current = [], []
        while index < len(text):
            char = text[index]
            if char == "(":
                depth += 1
                if depth > 1:
                    current.append(char)
            elif char == ")":
                depth -= 1
                if depth == 0:
                    parts.append("".join(current))
                    break
                current.append(char)
            elif char == ";" and depth == 1:
                parts.append("".join(current))
                current = []
            else:
                current.append(char)
            index += 1
        out.append((match.start(), [part.strip() for part in parts]))
    return out


def main():
    verdicts, fixtures, out = sys.argv[1:4]
    green, red, given_green, given_red, named_green, named_red = 0, 0, [], [], [], []
    for entry in sorted(os.listdir(verdicts)):
        if not entry.endswith(".verdict"):
            continue
        name = entry[:-8]
        text = io.open(os.path.join(verdicts, entry), encoding="utf-8").read()
        ok = text.startswith("exit 0") and "interp=PASS native=PASS forced=PASS" in text
        src = source(fixtures, name)
        code = "\n".join(line for line in src.split("\n") if not line.lstrip().startswith("#"))
        calls = [parts for _, parts in operands(code) if len(parts) >= 2]
        named = [parts for _, parts in operands(code) if len(parts) == 1 and parts[0].startswith("args")]
        if ok:
            green += 1
            if calls:
                given_green.append(name)
            if named:
                named_green.append(name)
        else:
            red += 1
            if calls:
                given_red.append(name)
            if named:
                named_red.append(name)
    with io.open(out, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("state\tcall with 2+ operands\tname\n")
        for name in given_green:
            handle.write("green\tgiven-data candidate\t%s\n" % name)
        for name in given_red:
            handle.write("red\tgiven-data candidate\t%s\n" % name)
        for name in named_green:
            handle.write("green\tcall(args ...)\t%s\n" % name)
        for name in named_red:
            handle.write("red\tcall(args ...)\t%s\n" % name)
    print("green %d, red %d" % (green, red))
    print("call with 2+ operands: green %d, red %d" % (len(given_green), len(given_red)))
    print("call(args ...) already: green %d, red %d" % (len(named_green), len(named_red)))
    print("GREEN given-data candidates: " + " ".join(given_green))


if __name__ == "__main__":
    main()
