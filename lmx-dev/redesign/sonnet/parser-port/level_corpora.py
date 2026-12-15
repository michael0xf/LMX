r"""The sources that level_compare.py reads with the former P0 and with the new parser (design/stage-2-parser/PARSER-LEVELS.md). Each function
returns {name: source}. `hand` holds the cases the author named, then the cases of the former parser's instruction (close_rules sections
3, 4 and 5); `grid` the systematic ones: every pair and triple of line kinds at every pair and triple of indents.
"""
import itertools
import os
from pathlib import Path


def hand():
    cases = {}

    def add(name, *lines):
        cases[name] = "\n".join(lines) + "\n"

    # the author's pair, and the same with the line deeper (close_rules section 3: the argument level of a short form is K + 1)
    add("author_same_level", "int: n 0", "\\p := m")
    add("author_semicolon", "int: n 0; \\p := m")
    add("author_deeper", "int: n 0", "    \\p := m")
    add("author_two_deeper", "int: n 0", "        \\p := m")
    add("author_in_block_same", "a:", "    int: n 0", "    \\p := m")
    add("author_in_block_deeper", "a:", "    int: n 0", "        \\p := m")
    add("author_in_block_outer", "a:", "    int: n 0", "\\p := m")
    add("author_in_block_between", "a:", "        int: n 0", "    \\p := m")
    # words instead of the assignment, so that a sign is not a short form of the former parser
    add("word_same", "f: a b", "c d")
    add("word_deeper", "f: a b", "    c d")
    add("word_two_deeper", "f: a b", "        c d")
    add("word_deeper_then_same", "f: a b", "    c d", "e f")
    add("word_deeper_twice", "f: a b", "    c d", "    e f", "g h")
    add("word_deeper_then_deeper", "f: a b", "    c d", "        e f", "g h")
    add("word_deeper_then_back_one", "f: a b", "    c d", "        e f", "    g h", "i j")
    add("vertical_same", "f:", "    a", "    b", "c")
    add("vertical_after_short_tail", "f: a", "    b", "    c", "d")
    add("short_in_short_deeper", "f: g: a", "    b", "c")
    add("short_in_short_deeper_two", "f: g: a", "    b", "        c", "d")
    add("short_in_short_deeper_second", "f: g: a", "        b", "    c", "d")
    # compact frames and atoms are no short forms: a following line at their own level continues, a deeper line opens a Structure
    add("compact_same", "f(a b)", "c d")
    add("compact_deeper", "f(a b)", "    c d")
    add("atoms_same", "a b", "c d")
    add("atoms_deeper", "a b", "    c d")
    add("atoms_sign_same", "1 + 2", "+ 3")
    add("atoms_sign_deeper", "1 + 2", "    + 3")
    add("compact_sign_same", "f(a)", "+ 3")
    add("compact_sign_deeper", "f(a)", "    + 3")
    add("short_sign_same", "f: a", "+ 3")
    add("short_sign_deeper", "f: a", "    + 3")
    add("short_semicolon_sign", "f: a; + 3")
    # nesting of short forms and the levels they hold
    add("nested_inline", "f: a g: b c", "d")
    add("nested_inline_deeper", "f: a g: b c", "    d", "e")
    add("two_short_same", "f: a", "g: b", "h: c")
    add("two_short_second_deeper", "f: a", "    g: b", "    h: c", "i: d")
    add("short_block_inside", "f: a", "    g:", "        b", "        c", "    d", "e")
    # comments and blank lines between
    add("comment_between", "f: a", "# note", "g b")
    add("comment_deeper_between", "f: a", "    # note", "g b")
    add("blank_between", "f: a", "", "    g b")
    add("blank_then_same", "f: a", "", "g b")
    add("blank_in_block", "f:", "    a", "", "    b")
    # dotted levels and the fence
    add("dots_after_short", "f: a", ". g b", "h")
    add("fence_after_short", "f: a", "---", "g b")
    add("fence_between_block", "f:", "    a", "    ---", "    b")
    return cases


# ---------------------------------------------------------------------------------------------------------------------------
# the systematic ones

LINES = {
    "short": "f: a b",
    "empty": "f:",
    "nested": "f: g: a",
    "compact": "f(a b)",
    "atoms": "a b",
    "sign": "+ c",
    "semi": "f: a; g",
    "semi_end": "f: a;",
    "comma": "a, b",
    "comma_end": "a b,",
    "numbers": "1 + 2",
    "group": "(a b)",
    "square": "[i]",
    "head_value": "x: 5",
    "fence": "---",
    "comment": "# c",
    "blank": "",
}
STRUCTURAL = ("fence", "comment", "blank")


def stream(seed):
    """xorshift64, as the draft's random generators write it"""
    state = seed & 0xFFFFFFFFFFFFFFFF
    while True:
        state ^= (state << 13) & 0xFFFFFFFFFFFFFFFF
        state ^= state >> 7
        state ^= (state << 17) & 0xFFFFFFFFFFFFFFFF
        yield state


def pair_grid():
    """Every pair of line kinds at every pair of indents of 0, 4 and 8."""
    cases = {}
    indents = (0, 4, 8)
    for one, two in itertools.product(LINES, LINES):
        for first, second in itertools.product(indents, indents):
            if one in STRUCTURAL and first:
                continue
            lines = [" " * first + LINES[one] if one != "blank" else "", " " * second + LINES[two] if two != "blank" else ""]
            cases[f"pair_{one}_{first}_{two}_{second}"] = "\n".join(lines) + "\n"
    return cases


COMMAS = ("comma", "comma_end")


def random_levels(count=2000, seed=88172645463325252, commas=False):
    """Sources of two to five lines of the kinds above at the indents 0, 2, 4, 6, 8 and 12."""
    cases = {}
    numbers = stream(seed)
    kinds = [kind for kind in LINES if commas or kind not in COMMAS]
    indents = (0, 0, 2, 4, 4, 6, 8, 8, 12)
    for index in range(count):
        lines = []
        for _ in range(2 + next(numbers) % 4):
            kind = kinds[next(numbers) % len(kinds)]
            indent = indents[next(numbers) % len(indents)]
            lines.append("" if kind == "blank" else " " * indent + LINES[kind])
        cases[f"rand_{index:05d}"] = "\n".join(lines) + "\n"
    return cases


# items that take several physical lines: a bounded form, a raw quote; each line after the first at its own indent relative to the item
MULTI = {
    "mgroup": ("(a", "b", "c)"),
    "mcall": ("f(a", "b)"),
    "msquare": ("[a", "b]"),
    "mshort_group": ("(f: a", "g: b)"),
    "mnest_group": ("(a", "(b", "c)", "d)"),
    "mcall_short": ("f(g: a", "b", "c: d)"),
    "mraw": ('"""x', 'y"""'),
    "mhead_group": ("f: (a", "b)"),
}
DOTTED = {
    "dot1": ". a b",
    "dot2": ". . c",
    "dot1_short": ". f: a b",
    "dot_only": ".",
    "dot2_only": ". .",
}


def bounded_levels(count=2000, seed=88172645463325252 + 7919, commas=False):
    """Sources of one to four items, each a line of the kinds above, a dotted line or an item of several lines, every line at an indent
    of its own."""
    cases = {}
    numbers = stream(seed)
    kinds = [kind for kind in LINES if commas or kind not in COMMAS] + list(MULTI) * 2 + list(DOTTED)
    indents = (0, 0, 2, 4, 4, 6, 8, 8, 12)
    for index in range(count):
        lines = []
        for _ in range(1 + next(numbers) % 4):
            kind = kinds[next(numbers) % len(kinds)]
            indent = indents[next(numbers) % len(indents)]
            if kind in MULTI:
                pieces = MULTI[kind]
                lines.append(" " * indent + pieces[0])
                for piece in pieces[1:]:
                    extra = indents[next(numbers) % len(indents)]
                    lines.append(" " * (indent + extra) + piece)
            elif kind in DOTTED:
                lines.append(DOTTED[kind])
            else:
                lines.append("" if kind == "blank" else " " * indent + LINES[kind])
        cases[f"bnd_{index:05d}"] = "\n".join(lines) + "\n"
    return cases


def random_commas(count=2000):
    return random_levels(count, 88172645463325252 + 2 * 7919, commas=True)


def bounded_commas(count=2000):
    return bounded_levels(count, 88172645463325252 + 3 * 7919, commas=True)


def inline_sources(count, seed, semicolons=True, commas=False, lines=True, blanks=False, dotted=False):
    """Sources written as token lists the way the grammar builds them: words, colon forms that hold the rest of their item, calls, groups
    and squares, `;` between items, and a line break after any token, the next line at an indent of its own. A bounded form is balanced
    by construction; where the break puts a line inside it, the indent is whatever the stream gives, and both parsers may refuse it."""
    numbers = stream(seed)

    def pick(limit):
        return next(numbers) % limit

    def fields(depth, tail_ok=True):
        out = []
        for _ in range(1 + pick(4)):
            kind = pick(12)
            if kind < 4:
                out.append(["a", "b", "c", "1"][pick(4)])
            elif kind == 4:
                out.append("+")
            elif kind == 5 and depth < 3:
                out.append("f(" + " ".join(fields(depth + 1, False)) + ")")
            elif kind == 6 and depth < 3:
                out.append("(" + " ".join(fields(depth + 1, False)) + ")")
            elif kind == 7 and depth < 3:
                out.append("[" + " ".join(fields(depth + 1, False)) + "]")
            elif kind == 8 and tail_ok and depth < 3:
                out.append("g: " + " ".join(fields(depth + 1, True)))
                break
            elif kind == 9 and semicolons:
                out.append(";")
            elif kind == 10 and commas:
                out.append(",")
            else:
                out.append("c")
        return out

    cases = {}
    indents = (0, 0, 4, 4, 8)
    for index in range(count):
        text = []
        for _ in range(1 + pick(3)):
            tokens = fields(0)
            line = " " * indents[pick(len(indents))]
            for token in tokens:
                line += token + " "
                # a break inside the item only where the stream asks for it; the next line at an indent of its own
                if lines and pick(6) == 0:
                    text.append(line.rstrip())
                    if blanks and pick(4) == 0:
                        text.append("")
                    if dotted and pick(5) == 0:
                        text.append("." * (1 + pick(2)) + " " * pick(2))
                        line = ""
                    else:
                        line = " " * indents[pick(len(indents))]
            text.append(line.rstrip())
        cases[f"inl_{index:05d}"] = "\n".join(text) + "\n"
    return cases


def semicolons(count=2000):
    return inline_sources(count, 88172645463325252 + 4 * 7919)


def semicolons_one_line(count=2000):
    return inline_sources(count, 88172645463325252 + 5 * 7919, lines=False)


def stable(parts):
    """a name that does not change from run to run"""
    import hashlib
    return hashlib.sha256(repr(parts).encode("utf-8")).hexdigest()[:8]


def semicolon_lines():
    """Lines that begin with, or hold only, a `;`, after each kind of line and at each indent (the debugged behaviour of `;` in the former
    P0: a separator marks the last field of the list, whichever line it came from)."""
    cases = {}
    firsts = ("a b", "f: a b", "f: a", "f:", "f(a b)", "g: f: a", "1 + 2", "(a b)", "[i]", "x: 5")
    seconds = (";", "; c d", "; ;", ";; c", "; f: c d", "; f:", "c; d", "; (c d)", "; [i]")
    for first, second in itertools.product(firsts, seconds):
        for one, two in itertools.product((0, 4), (0, 4, 8)):
            cases[f"semi_{stable((first, second, one, two))}"] = " " * one + first + "\n" + " " * two + second + "\n"
    # three lines: the separator after a block
    for first, second in itertools.product(("f:", "f: a"), (";", "; c")):
        for third in ("g: b", "g"):
            for one, two, three in itertools.product((0,), (4,), (0, 4)):
                cases[f"semi3_{stable((first, second, third, three))}"] = first + "\n    c d\n" + " " * three + second + "\n" + third + "\n"
    return cases


def mix():
    """Mix marks in every placement the author named (design/stage-2-parser/PARSER-LEVELS.md, the Mix section): in the middle of a word, in
    a string, a broken mark in a string, before and after an item, on lines of their own, eating the indent of the item they precede."""
    cases = {}

    def add(name, *lines):
        cases[name] = "\n".join(lines) + "\n"

    # a mark inside a word: the word is read round it
    add("word_mark_comment", "fo{# comment inside for}r")
    add("word_mark_plain", "fo{mark}r")
    add("word_mark_two", "f{a}o{b}r x")
    add("word_mark_start", "{mark}for")
    add("word_mark_end", "for{mark}")
    add("word_mark_call", "f{m}oo(a b)")
    add("word_mark_head", "fo{m}o: a b")
    add("word_mark_path", "a\\b{m}c")
    # in a string: the mark is parsed by the common parser and the whole text stays in the string
    add("string_mark_comment", 'x: "text {# a comment inside the string} more"')
    add("string_mark_plain", 'x: "keep {mark} inside string"')
    add("string_mark_head", 'x: "keep {color: red} inside"')
    add("string_mark_end", 'x: "a {end: red} b"')
    add("string_mark_two", 'x: "a {m} b {n} c"')
    add("string_mark_nested", 'x: "a {outer {inner} more} b"')
    # a broken mark in a string: it fails silently and the text still goes into the string up to the quote
    add("string_broken_paren", 'x: "text{)}text{mix}"')
    add("string_broken_close", 'x: "a {broken mix}} b"')
    add("string_broken_open", 'x: "a {broken mix b"')
    add("string_broken_brace_in_text", 'x: "a } b"')
    add("string_author", 'x: "это {# mix внутри строки } а тут {битый MIX который падает {)} до кавычки}} "')
    add("string_unclosed_mark_to_quote", 'x: "a {b c" d')
    # outside strings
    add("outside_unclosed", "x: a {b c")
    add("outside_broken", "x: a {)} b")
    add("outside_stray_close", "x: a } b")
    # placements: leading, trailing, inline, standalone lines
    add("lead_mark", "{color: red}    item: value")
    add("lead_mark_block", "root:", "{style: x}    item", "end: root")
    add("lead_mark_deeper", "root:", "    {style: x}    item", "    other")
    add("lead_mark_dotted", "root:", ". {style: x} item", ". other")
    add("lead_mark_run", "root:", "{a}{b}    item", "    other")
    add("lead_mark_only_line", "root:", "{style: x}", "    item", "    other")
    add("mark_only_between", "dataset: harvest", "    meta:", "{color: blue}", "            title: \"R\"")
    add("mark_only_then_same", "a", "{m}", "b")
    add("mark_only_end", "a", "{m}")
    add("mark_only_blank", "a", "{m}", "", "b")
    add("mark_only_indented", "f:", "    a", "    {m}", "    b")
    add("mark_trailing", "item: value {color: red}")
    add("mark_inline", "item: {color: red} value")
    add("mark_inline_tail_line", "item: value {color: red}", "    next")
    add("mark_multiline", "item: {color:", "    red} value")
    add("mark_multiline_blank", "item: {color:", "", "    red} value")
    add("mark_after_short", "f: a", "{m}", "g: b")
    add("mark_after_short_deeper", "f: a", "    {m}", "    g: b")
    add("mark_prefix_eats", "f:", "    {m}  a", "    b")
    add("mark_prefix_eats_second", "f:", "    {m}  a", "      b")
    add("mark_prefix_run_next_indent", "f:", "    {m}{n}  a", "      b")
    add("mark_margin_next_indent", "f:", "{m}", "    a", "    b")
    add("mark_in_group", "f(a {m} b)")
    add("mark_in_group_lines", "f(a", "  {m}", "  b)")
    add("mark_in_square", "x: [a {m} b]")
    add("mark_in_call_arg", "f({m} a)")
    add("mark_comment_close", "{# )}", "a")
    add("mark_block_string_payload", "x:", "    ===", "    a {m} b", "    ===")
    add("mark_quoted_close", 'print: hello {text: "2 } 3"} world')
    return cases


# ---------------------------------------------------------------------------------------------------------------------------
# the test sources of the old parsers, read from disk: {path with / as __ : text}

OLD_WORKED = os.environ.get("LMX_PREVIOUS_REPO", "")
LMX = str(Path(os.environ.get("LMX_REPO") or Path(__file__).resolve().parents[4]).resolve())


def files(root, patterns, relative_to):
    import pathlib
    cases = {}
    if not root or not pathlib.Path(root).is_dir():
        raise RuntimeError("UNAVAILABLE: corpus directory is absent; set LMX_PREVIOUS_REPO for an external historical repository")
    base = pathlib.Path(root)
    for pattern in patterns:
        for path in sorted(base.glob(pattern)):
            if path.is_file():
                data = path.read_bytes()
                try:
                    text = data.decode("utf-8")
                except UnicodeDecodeError:
                    continue
                name = str(path.relative_to(relative_to)).replace("\\", "/").replace("/", "__")
                cases[name] = text.replace("\r\n", "\n")
    return cases


def old_lmx():
    return files(OLD_WORKED, ["tests/*.lmx", "tests/p0_tree_contract/*.lmx", "tests/fixtures/*.lmx"], OLD_WORKED)


def old_lm2():
    return files(OLD_WORKED, ["tests/*.lm2", "tests/fixtures/*.lm2", "tests/old/*.lm2"], OLD_WORKED)


def imported():
    return files(LMX + "/tests/parser/imported", ["**/*"], LMX + "/tests/parser/imported")


def current():
    return files(LMX + "/tests/parser/current", ["*.lmx"], LMX + "/tests/parser/current")


def mix_fence():
    """A Mix mark after a fence or a level marker on its line, and a comment there."""
    cases = {}

    def add(name, *lines):
        cases[name] = "\n".join(lines) + "\n"

    add("fence_mark", "a", "--- {m}", "b")
    add("fence_mark_deeper", "f:", "    a", "    --- {m}", "    b")
    add("fence_mark_comment", "a", "--- {m} # note", "b")
    add("fence_comment_mark", "a", "--- # note {m}", "b")
    add("fence_mark_blank", "a", "--- {m}", "", "b")
    add("fence_mark_eof", "a", "--- {m}")
    add("fence_two_marks", "a", "--- {m}{n}", "b")
    add("dots_mark", "a", ". {m}", ". . b")
    add("dots_mark_only", "a", ".", "{m}", ". . b")
    add("fence_then_mark_line", "a", "---", "{m}", "b")
    add("fence_then_mark_line_deeper", "f:", "    ---", "{m}", "        b")
    add("fence_mark_before_item", "f:", "    --- {m}", "        b", "    --- {n}", "        c")
    return cases


def semicolons_blank(count=2000):
    return inline_sources(count, 88172645463325252 + 6 * 7919, blanks=True)


def dotted_levels(count=2000):
    return inline_sources(count, 88172645463325252 + 7 * 7919, blanks=True, dotted=True)


def colon():
    """The same item written as a short form and as a compact form: the graph holds one tree for both (no 'short form' is stored), and a comma
    after the item shows what the layer on top reads from the base."""
    cases = {}

    def add(name, *lines):
        cases[name] = "\n".join(lines) + "\n"

    add("colon_then_sign", "int: n 0", "\\p := m")
    add("compact_then_sign", "int(n 0)", "\\p := m")
    add("colon_then_sign_comma", "int: n 0", "\\p := m, x")
    add("compact_then_sign_comma", "int(n 0)", "\\p := m, x")
    add("colon_comma_before", "x, int: n 0", "\\p := m")
    add("call_plus_comma", "f(a) + 1, x")
    add("colon_plus_next_line_comma", "f: a", "+ 1, x")
    add("compact_plus_next_line_comma", "f(a)", "+ 1, x")
    add("semicolon_colon_comma", "int: n 0; \\p := m, x")
    add("block_colon_comma", "a:", "    int: n 0", "    \\p := m, x")
    return cases


def mix_indent():
    """Marks that eat the indentation of the item they precede: the item's column is the column after the marks, so the lines that follow stand
    at that column (the same level), deeper, or back at an outer column."""
    cases = {}

    def add(name, *lines):
        cases[name] = "\n".join(lines) + "\n"

    add("eats_aligned", "root:", "{a}{b}    item", "          other")
    add("eats_aligned_one", "root:", "{style: x}    item", "              other")
    add("eats_child", "root:", "{style: x}    item:", "                  child: 1")
    add("eats_back_to_root", "root:", "{style: x}    item", "end: root")
    add("eats_back_one", "a:", "    b:", "{m}        c", "    d")
    add("eats_back_two", "a:", "    b:", "{m}        c", "d")
    add("eats_second_item_marked", "root:", "{m}    one", "    {n}two")
    add("eats_second_item_marked_aligned", "root:", "{m}    one", "{n}    two")
    add("eats_short_form", "f: a", "{m}    g: b")
    add("eats_before_dots", ". {m} a", ". . {n} b", ". c")
    add("eats_vertical_body", "f:", "{m}    g:", "          h: 1", "    i: 2")
    add("eats_top_level_item", "{m}  a b", "c")
    add("eats_top_level_then_deeper", "{m}  a:", "      b", "c")
    add("eats_top_level_then_less", "{m}  a:", "    b", "c")
    add("eats_tab", "root:", "{m}\\titem", "\\tother")
    return cases


def draft():
    """The draft's own modules, the real code the new parser reads every day."""
    return files(Path(LMX) / "lmx-dev/kernel-3", ["kernel/*.lm2", "tests/*.lm2"], Path(LMX) / "lmx-dev/kernel-3")


WORD_BYTES_NOT = set(" \t\r\n,;()[]{}#`\"'") | set("=:.\\?+-*/%!<>&|^~")


def is_word_byte(char):
    return char not in WORD_BYTES_NOT and char != "\0"


def mark_end(text, start):
    """past the } of the mark whose { is at start, its strings, characters and comments passed whole; None where it never closes (a model of Scan\\mark_end
    for the corpora, not a second grammar: the draft's own scanner is the one that counts)"""
    depth, i = 0, start
    while i < len(text):
        char = text[i]
        if char in "\"'" and not text.startswith(char * 3, i):
            j = i + 1
            while j < len(text) and text[j] != char and text[j] != "\n":
                j += 2 if text[j] == "\\" else 1
            i = j + 1 if j < len(text) and text[j] == char else i + 1
            continue
        if char == "#" and i + 1 < len(text) and (text[i + 1] in " \t\r\n}"):
            while i < len(text) and text[i] not in "\n}":
                i += 1
            continue
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return None


def cut_glued_marks(text):
    """The source with the Mix marks that stand inside a word cut out: a byte of a word directly before the first { of marks that follow one another,
    and one directly after the last } (the author, 10 December 2026: `fo{# c}r` is the one word `for`). Strings, characters, raw strings and
    comments at the top level are passed whole, as their braces are no marks."""
    out, i = [], 0
    while i < len(text):
        char = text[i]
        if char in "\"'`":
            run = 1
            while i + run < len(text) and text[i + run] == char:
                run += 1
            if char != "`" and run >= 3:
                close = text.find(char * run, i + run)
                end = len(text) if close < 0 else close + run
            else:
                j = i + 1
                while j < len(text) and text[j] != char and (char == "`" or text[j] != "\n"):
                    j += 2 if (text[j] == "\\" and char == '"') else 1
                end = min(j + 1, len(text))
            out.append(text[i:end])
            i = end
            continue
        if char == "#" and (i + 1 >= len(text) or text[i + 1] in " \t\r\n"):
            end = text.find("\n", i)
            end = len(text) if end < 0 else end
            out.append(text[i:end])
            i = end
            continue
        if char == "{" and i > 0 and is_word_byte(text[i - 1]):
            j = i
            while j < len(text) and text[j] == "{":
                past = mark_end(text, j)
                if past is None:
                    j = -1
                    break
                j = past
            if j > 0 and j < len(text) and is_word_byte(text[j]):
                i = j
                continue
        out.append(char)
        i += 1
    return "".join(out)
