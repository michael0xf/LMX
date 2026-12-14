r"""Does the layout scan of a source (Scan\layout: where an item ends) pass the tokens as the field reader does? A development script, outside
the acceptance; the answer is the evidence for design/stage-2-parser/PARSER-LEVELS.md, section 9, and it needs no former parser.

A source `L1 NEWLINE L2` is read whole, and L1 and L2 are read each alone. When the layout scan ends the item of L1 where L1 ends, the fields of
the whole source are the fields of L1 and then the fields of L2: the printed tree of the whole is the two trees put together (one header with
the sum of the counts, the lines of the first body and then those of the second). When the layout scan ends the item inside a token (it takes a
quote, a mark, a comment or a block for something else than the reader does), or runs past the end of the line the reader ended, the trees differ or
the reader refuses the whole. L1 is built of tokens that carry what the layout scan has to pass over: brackets and line breaks inside strings, characters,
raw strings, exact names, marks (nested, with strings and comments inside), comments and the *** and === blocks.

usage: python -I -B level_lexers.py PROBE_EXE WORKDIR [COUNT] [crlf]
"""
import itertools
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import level_compare  # noqa: E402
import level_corpora  # noqa: E402

NL = "\n"

# tokens that stand between spaces on a line; each is whole in itself and carries a sign the layout scan must not take for its own
TOKENS = [
    '"a"', '"("', '")"', '"(("', '"]"', '"["', '"{"', '"}"', '"#"', '"# not a comment"', '"a\\"b"', '"a\\\\"', '"\\\\\\\\"', '"a\\tb"', '""', '"\'"', '"`"',
    '"a\\' + NL + 'b"',
    '`a b`', '`a``b`', '`(`', '`"`', '`#`', '`{`',
    "'a'", "'('", "')'", "'\\''", "'\\\\'", "'\"'", "'{'", "'#'", "L'x'", 'L"s"', 'L"("',
    '"""a"""', '"""a"b"""', '"""a""b"""', '"""("""', '"""a' + NL + 'b"""', '"""a' + NL + '(' + NL + '"""', '""""a""""', '""""a"""b""""',
    "'''x'''", "'''a'b'''", "'''(" + NL + "'''",
    "{a}", '{"("}', "{a (b) c}", "{a {b} c}", '{"}"}', "{'}'}", "{'('}", "{# c}", "{# )}", "{a" + NL + "b}", '{x: "a\\' + NL + 'b"}', '{"""a}b"""}', '{"""(' + NL + '"""}',
    "{" + NL + "***" + NL + "}" + NL + "***" + NL + "}", "{" + NL + "===" + NL + "}" + NL + "===" + NL + "}",
    "f(a)", "(a b)", "[a]", "f(a" + NL + "  b)", "(a" + NL + "  (b" + NL + "    c))",
    "a", "b", "+", "x(1)",
]
TRAILING = ["", "", "", " # (", " # {", ' # "', " # '''", " # a ) b"]
SECOND = ["z", "z y", "- 1", "w: v"]


def line_one(pick):
    tokens = [TOKENS[pick(len(TOKENS))] for _ in range(1 + pick(4))]
    body = " ".join(tokens)
    shape = pick(4)
    if shape == 0:
        return "x " + body
    if shape == 1:
        return "f(" + body + ")"
    if shape == 2:
        return "x: " + body
    return "x [" + body + "]"


def fences(count, pick):
    """a block string or a raw comment on lines of its own, its closer after lines that carry signs of the layout scan"""
    lines = ["(", ")", '"', "'''", "{", "}", "#", "a b", "", "==", "====", "**", "****", "x: (", "---"]
    out = []
    for _ in range(count):
        sign = "=*"[pick(2)]
        width = 3 + pick(3)
        body = [lines[pick(len(lines))] for _ in range(pick(4))]
        # a line of the sign that is longer or shorter than the opener does not close it
        out.append(sign * width + NL + NL.join(body) + (NL if body else "") + sign * width)
    return out


def sources(count, seed=88172645463325252 + 43 * 7919):
    numbers = level_corpora.stream(seed)

    def pick(limit):
        return next(numbers) % limit

    cases = {}
    for index in range(count):
        one = line_one(pick) + TRAILING[pick(len(TRAILING))]
        cases[f"lex_{index:05d}"] = (one, SECOND[pick(len(SECOND))])
    for index, block in enumerate(fences(max(count // 10, 50), pick)):
        cases[f"lexf_{index:05d}"] = (block, SECOND[pick(len(SECOND))])
    return cases


def parts(tree):
    """(count, body lines) of a printed tree whose first line is `structure fields=N`"""
    lines = tree.split("\n")
    found = re.match(r"^structure fields=(\d+)$", lines[0])
    return (int(found[1]), lines[1:]) if found else (None, lines)


def main(argv):
    probe, workdir = argv[0], argv[1]
    count = int(argv[2]) if len(argv) > 2 and argv[2].isdigit() else 4000
    # `crlf` writes every line break as CR LF, which the layout scan and the reader both take for one break
    crlf = "crlf" in argv[2:]
    cases = sources(count)
    files = {}
    for name, (one, two) in cases.items():
        pieces = (one + NL, two + NL, one + NL + two + NL)
        if crlf:
            pieces = tuple(piece.replace(NL, "\r\n") for piece in pieces)
        files[name + "_a"], files[name + "_b"], files[name + "_ab"] = pieces
    names = level_compare.write_sources(workdir, files)
    trees = level_compare.new_trees(probe, workdir, names)
    same = skipped = differ = 0
    shown = 0
    for name, (one, two) in cases.items():
        a, b, ab = (trees.get(f"{name}_{k}.lmx") for k in ("a", "b", "ab"))
        na, la = parts(a)
        nb, lb = parts(b)
        nab, lab = parts(ab)
        if na is None or nb is None:
            skipped += 1
            continue
        if nab == na + nb and lab == la + lb:
            same += 1
            continue
        differ += 1
        if shown < 6:
            shown += 1
            print("== DIFFERENT:", name)
            print(repr(one + NL + two))
            print("-- L1 alone:\n" + a + "\n-- L2 alone:\n" + b + "\n-- whole:\n" + ab)
    print(f"{len(cases)} sources: L1 and L2 read apart as the whole reads them: {same}; L1 refused alone (not judged): {skipped}; different: {differ}")
    return 0 if differ == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
