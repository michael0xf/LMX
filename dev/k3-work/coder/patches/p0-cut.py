"""The cut of the former parser P0, on a tree of the repository: everything that leaves when the reading in portions leaves.
usage: cut_p0.py <the root of the tree>
What stays is computed: the methods of source_document, fields and parser that the rest of the kernel and the tests still
reach. They become the group Document in source_document.lm2; fields.lm2 and parser.lm2 go; of scan.lm2 goes what only
the leaving methods reached; of layout.lm2 the records nothing names."""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
base = root / "lmx-dev/kernel-3"
OLD = {"Parser": "kernel/source_document.lm2", "Fields": "kernel/fields.lm2", "P0Support": "kernel/parser.lm2", "Scan": "kernel/scan.lm2"}
TESTS_GONE = ["p0_colon", "parser_output"]


def read(path):
    text = path.read_text(encoding="utf-8", newline="") if sys.version_info >= (3, 13) else path.open(encoding="utf-8", newline="").read()
    return text.replace("\r\n", "\n"), "\r\n" in text


def write(path, text, crlf):
    path.open("w", encoding="utf-8", newline="\n").write(text.replace("\n", "\r\n") if crlf else text)


def code(text):
    return "\n".join(l for l in text.split("\n") if not l.lstrip().startswith("#"))


def spans(lines):
    """(group, method) -> the lines of the method, its comments above it not counted."""
    out, group, method, start = {}, None, None, None
    for n, line in enumerate(lines + ["end"]):
        ends = n == len(lines) or re.match(r"^    ([A-Za-z_0-9]+:\s*$|---)", line) or re.match(r"^        ([A-Za-z_0-9]+:\s*$|---)", line) \
            or (line and not line.startswith(" "))
        if method and ends:
            out[(group, method)] = (start, n)
            method = None
        if m := re.match(r"^    ([A-Za-z_0-9]+):\s*$", line):
            group = m[1]
        elif (m := re.match(r"^        ([A-Za-z_0-9]+):\s*$", line)) and group:
            method, start = m[1], n
    return out


for name in TESTS_GONE:
    (base / "tests" / (name + ".lm2")).unlink()
for name in ("p0-colon-before.txt", "parser-output-reference.txt"):
    (base / "tests" / name).unlink()

# parser_set reads its two sources by the Reader
p = base / "tests/parser_set.lm2"
s, crlf = read(p)
s = s.replace("Parser\\arena_source_count\\parse(", "Reader\\arena_source_count\\read(")
# the Reader keeps a prefix operation as its Frame over the operand, where the former P0 kept one atom
rows = s.split("\n")
for n, row in enumerate(rows):
    if '"method(@(@A, @B)' in row:
        for x in "AB":
            row = row.replace('      atom \\"@%s\\"\\n' % x, '      frame head=\\"@\\" body=structure fields=1\\n        atom \\"%s\\"\\n' % x)
        rows[n] = row
s = "\n".join(rows)
# the hand cases of parser_set whose tree the Reader gives another way: rewritten where the difference is the Reader's graph
# following the grammar, left out (and named to the owner of the Reader) where the Reader does not read the form
import json
for number, expected in json.load(open(Path(__file__).with_name("p0-cut-table.json"), encoding="utf-8")).items():
    found = re.search(r'( *if: text_expected\\differs\("(?:\\.|[^"\\])*" ")((?:\\.|[^"\\])*)("\) != 0\n *return: %s\n)' % number, s)
    assert found, number
    s = s[:found.start()] + (found[1] + expected + found[3] if expected is not None else "") + s[found.end():]
write(p, s, crlf)

files = {module: read(base / rel) for module, rel in OLD.items()}
lines = {module: text.split("\n") for module, (text, _) in files.items()}
methods = {(module, g, m): span for module in OLD for (g, m), span in spans(lines[module]).items()}
bodies = {key: code("\n".join(lines[key[0]][a + 1:b])) for key, (a, b) in methods.items()}


def named(text, key, own_module=None, own_group=None):
    module, group, method = key
    if re.search(r"(?<![A-Za-z_0-9])" + module + r"\\" + re.escape(group) + r"\\" + re.escape(method) + r"(?![A-Za-z_0-9])", text):
        return True
    if module == own_module and re.search(r"(?<![A-Za-z_0-9\\])" + re.escape(group) + r"\\" + re.escape(method) + r"(?![A-Za-z_0-9])", text):
        return True
    # a sibling by its bare name, or a method of a group nested in a sibling
    return module == own_module and group == own_group and bool(re.search(r"(?<![\\A-Za-z_0-9])" + re.escape(method) + r"(\(|\\[A-Za-z_])", text))


graph = {key: {other for other in methods if named(bodies[key], other, key[0], key[1])} for key in methods}


def reach(seed):
    seen, stack = set(seed), list(seed)
    while stack:
        for nxt in graph[stack.pop()]:
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


outside = [code(read(q)[0]) for d in ("kernel", "tests") for q in sorted((base / d).glob("*.lm2")) if d + "/" + q.name not in OLD.values()]
outside += [code(read(q)[0]) for q in sorted(base.glob("*.lm2"))]
roots = {key for key in methods if any(named(t, key) for t in outside)}
kept = reach(roots)
leaving = {key for key in methods if key[0] != "Scan" and key not in kept}
scan_leaving = {key for key in reach(leaving) if key[0] == "Scan" and key not in kept}
dead_scan = [key for key in methods if key[0] == "Scan" and key not in kept and key not in scan_leaving]
stays = sorted(key for key in kept if key[0] != "Scan")
print("stays of P0: %d: %s" % (len(stays), ", ".join("%s\\%s" % (g, m) for _, g, m in stays)))
print("scan: %d methods leave with P0; %d reached by nothing before too, kept: %s" % (
    len(scan_leaving), len(dead_scan), ", ".join("%s\\%s" % (g, m) for _, g, m in dead_scan)))


def remove(module_lines, gone):
    """The lines without the methods of gone; a group left with none goes with its formals and the comments above it."""
    found = spans(module_lines)
    groups = {}
    for (g, m) in found:
        groups.setdefault(g, []).append(m)
    drop = set()
    heads = [n for n, l in enumerate(module_lines) if re.match(r"^    [A-Za-z_0-9]+:\s*$", l)]
    for g, ms in groups.items():
        if all((g, m) in gone for m in ms):
            first_method = min(found[(g, m)][0] for m in ms)
            head = max(n for n in heads if n < first_method)
            end = head + 1
            while end < len(module_lines) and (not module_lines[end] or module_lines[end].startswith("     ")
                                                or module_lines[end].startswith("    #") and end < max(found[(g, m)][1] for m in ms)):
                end += 1
            if end < len(module_lines) and module_lines[end] == "    ---":
                end += 1
            first = head
            while first and module_lines[first - 1].startswith("    #"):
                first -= 1
            drop.update(range(first, end))
        else:
            for m in ms:
                if (g, m) in gone:
                    a, b = found[(g, m)]
                    while module_lines[a - 1].lstrip().startswith("#"):
                        a -= 1
                    while b > a and module_lines[b - 1].lstrip().startswith("#"):
                        b -= 1
                    drop.update(range(a, b))
    return [l for n, l in enumerate(module_lines) if n not in drop]


# the group of position_in_slice goes over from parser.lm2 whole, with what stays of it
support = remove(lines["P0Support"], {(g, m) for mod, g, m in leaving if mod == "P0Support"})
moved_from = next((n for n, l in enumerate(support) if re.match(r"^    [A-Za-z_0-9]+:\s*$", l) and "position_in_slice" in "\n".join(support[n:])), None)
moved = []
if any(mod == "P0Support" for mod, _, _ in stays):
    starts = [n for n, l in enumerate(support) if re.match(r"^    [A-Za-z_0-9]+:\s*$", l)]
    for n in starts:
        end = n + 1
        while end < len(support) and (not support[end] or support[end].startswith("     ") or support[end] == "    ---"):
            end += 1
            if support[end - 1] == "    ---":
                break
        block = support[n:end]
        if any(l.strip() == "position_in_slice:" for l in block):
            moved = block
kept_document = remove(lines["Parser"], {(g, m) for mod, g, m in leaving if mod == "Parser"})
top = next(n for n, l in enumerate(kept_document) if l == "Parser:")
header = ['include: "<stddef.h>"', "",
          "# The source document that the Reader and the scanner fill (the record P0Document): its open and close, its first diagnostic,",
          "# the line and column of a place, the memory of a closed node and the writing of a word and of a number.",
          "Document:"]
tail = kept_document[top + 1:]
end_line = next((n for n, l in enumerate(tail) if l.startswith("end:")), len(tail))
body = tail[:end_line]
while body and body[-1] in ("", "    ---"):
    body.pop()
new_document = header + body + (["    ---"] + moved if moved else []) + ["end: Document", ""]
if moved and new_document[-3] == "    ---":
    del new_document[-3]
new_document = [l for l in new_document if l.strip() != "document\\stream := 0"]
write(base / OLD["Parser"], "\n".join(new_document), files["Parser"][1])
(base / OLD["Fields"]).unlink()
(base / OLD["P0Support"]).unlink()
write(base / OLD["Scan"], "\n".join(remove(lines["Scan"], {(g, m) for _, g, m in scan_leaving})), files["Scan"][1])

# the calls take the new name
for q in list((base / "kernel").glob("*.lm2")) + list((base / "tests").glob("*.lm2")) + list(base.glob("*.lm2")):
    s, crlf = read(q)
    t = re.sub(r"(?<![A-Za-z_0-9])(Parser|P0Support)\\(?=[A-Za-z_0-9]+\\)", r"Document\\", s)
    if t != s:
        write(q, t, crlf)

# the records of layout.lm2 that nothing names any more
p = base / "kernel/layout.lm2"
s, crlf = read(p)
ls = s.split("\n")
records = {}
for n, l in enumerate(ls):
    if m := re.match(r"^    (P0[A-Za-z]+):\s*$", l):
        end = n + 1
        while end < len(ls) and ls[end].startswith("        "):
            end += 1
        first = n
        while ls[first - 1].startswith("    #"):
            first -= 1
        records[m[1]] = (first, n, end)
others = "\n".join(code(read(q)[0]) for d in ("kernel", "tests") for q in (base / d).glob("*.lm2") if q.name != "layout.lm2")
outside_records = "\n".join(l for n, l in enumerate(ls) if not l.lstrip().startswith("#") and not any(a <= n < b for a, _, b in records.values()))
used = {r for r in records if re.search(r"\b%s\b" % r, others) or re.search(r"\b%s\b" % r, outside_records)}
grew = True
while grew:
    grew = False
    for r in list(used):
        _, a, b = records[r]
        for other in records:
            if other not in used and other != "P0Stream" and re.search(r"\b%s\b" % other, code("\n".join(ls[a:b]))):
                used.add(other)
                grew = True
drop = set()
for r, (first, _, end) in records.items():
    if r not in used:
        drop.update(range(first, end))
ls = [l for n, l in enumerate(ls) if n not in drop]
ls = [l for l in ls if not re.match(r"^        stream :@P0Stream\s*$", l)]
write(p, "\n".join(ls), crlf)
print("records stay: %s; leave: %s" % (", ".join(sorted(used)), ", ".join(sorted(set(records) - used))))

# the lists that name the files and the two tests
p = root / "tools/layout_src.sh"
s, crlf = read(p)
s = s.replace("source_document parser fields parser_service", "source_document parser_service")
write(p, s, crlf)
p = root / "tools/lmx_dev/acceptance_cases.tsv"
s, crlf = read(p)
s = "\n".join(l for l in s.split("\n") if l.split("\t")[0] not in TESTS_GONE)
write(p, s, crlf)

# what speaks of a source read in parts goes from the checks: the author, 22 December, asks for no such reading
def change(rel, old, new, count=1):
    p = base / rel
    s, crlf = read(p)
    assert s.count(old) == count, (rel, old[:60], s.count(old))
    write(p, s.replace(old, new), crlf)


rel = "tests/parser_set.lm2"
change(rel, """# names a source of tests/parser; it is parsed and its graph""", """# names a source of tests/parser; it is read and its graph""") if False else None
s, crlf = read(base / rel)
ls = s.split("\n")
first = next(n for n, l in enumerate(ls) if l.startswith("# printed as the former P0 printed trees"))
last = next(n for n, l in enumerate(ls) if l.startswith("# The Reader reads every case whole"))
ls[first:last + 1] = ["# printed as the former P0 printed trees, or its refusal as `REFUSED code line:column`. Every case is read whole. Every failing",
                      "# source is printed with its record number and its entry of the no-space catalogue if it has one, the first forty with what was",
                      "# read. Then the whole set goes through the parser service, each graph that of the parser called in place and built; then a[i]",
                      "# and a [i] are one graph, and the comma rule, .(E), the squares and heads give theirs. A case the Reader does not write yet is",
                      "# counted apart, as the reader check does. Five numbers of a record's head are read and asked by no check."]
write(base / rel, "\n".join(ls), crlf)
change(rel, "                waiting := 0U\n", "")
change(rel, """                    mode := place\\number(@cursor)
                    split := place\\number(@cursor)
                    offset := place\\number(@cursor)
                    line := place\\number(@cursor)
                    phase := place\\number(@cursor)
""", """                    past_1 := place\\number(@cursor)
                    past_2 := place\\number(@cursor)
                    past_3 := place\\number(@cursor)
                    past_4 := place\\number(@cursor)
                    past_5 := place\\number(@cursor)
""")
change(rel, """                if: mode = 2U
                    waiting := waiting + 1U
                if: mode != 2U && ParserSetCheck\\record_to_int\\rewritten(record) != 0
""", """                if: ParserSetCheck\\record_to_int\\rewritten(record) != 0
""")
change(rel, """                if: mode != 2U && ParserSetCheck\\record_to_int\\rewritten(record) = 0
                    matched := ParserSetCheck\\source_size_expected_bytes_splits\\read(source, size, expected, expected_bytes, 0)
""", """                if: ParserSetCheck\\record_to_int\\rewritten(record) = 0
                    matched := ParserSetCheck\\source_size_expected_bytes\\read(source, size, expected, expected_bytes)
""")
change(rel, "ParserSetCheck\\source_size_first_each_to_ref_char\\printed(source size size 0U)", "ParserSetCheck\\source_size_to_ref_char\\printed(source size)")
change(rel, """            Platform\\text_code\\line("stream records, left to P0" (cast: (int) waiting))
""", "")
change(rel, "equal := found - failed - waiting - rewritten - unwritten - operations", "equal := found - failed - rewritten - unwritten - operations")
s, crlf = read(base / rel)
a = s.index("    source_size_expected_bytes_splits:\n")
b = s.index("    printed_expected_bytes:\n")
s = s[:a] + """    source_size_expected_bytes:
        source :@char
        size :size_t
        expected :@char
        bytes :size_t
        return: int
        # 1 where the reading prints as expected, 0 where it does not, 2 where the Reader does not write the form yet
        read:
            printed :@char ParserSetCheck\\source_size_to_ref_char\\printed(source size)
            if: printed = 0
                return: 0
            if: Memory\\text\\measure(printed) = 15U && Memory\\left_right_count\\compare(printed "NOT WRITTEN YET" 15U) = 0
                Memory\\address\\free(printed)
                return: 2
            result :int ParserSetCheck\\printed_expected_bytes\\matches(printed expected bytes)
            Memory\\address\\free(printed)
            return: result
    ---
    source_size_to_ref_char:
        source :@char
        size :size_t
        return: @char
        # The tree or refusal of a reading. A reading has an arena of its own, so that none searches the names the others left.
        printed:
""" + s[s.index("            own :@KernelArena Arena\\chunk_size\\create(4096U)\n", a):b] + s[b:]
write(base / rel, s, crlf)
change("tests/p6_address_dump.lm2", "ParserSetCheck\\source_size_first_each_to_ref_char\\printed(text size size 0U)", "ParserSetCheck\\source_size_to_ref_char\\printed(text size)")
s, crlf = read(base / "tests/reader_check.lm2")
a = s.index(" The cases that wait at a place of a\n# source read in parts") if " The cases that wait at a place of a\n# source read in parts" in s else s.index(" The cases that wait at a place of a")
b = s.index("checked through the same printer.", a) + len("checked through the same printer.")
write(base / "tests/reader_check.lm2", s[:a] + s[b:], crlf)
s, crlf = read(base / "tests/parser_stream.lm2")
a = s.index("Then files of the repository. ") + len("Then files of the repository. ")
b = s.index("The numbers of dot_numbers keep", a)
write(base / "tests/parser_stream.lm2", s[:a] + s[b:], crlf)
change("tests/parser_stream.lm2", "a file longer than one part: each read by the Reader from its text", "a long file: each read by the Reader from its text")
change("kernel/layout.lm2", """    # a parse of P0 into arena: its source, its first diagnostic, the scratch arena of its open bodies, the root when the
    # source is read, and the state of a stream whose source still arrives
""", """    # the document of a reading into arena: its source, its first diagnostic, the scratch arena of its open bodies and the root
    # when the source is read
""")

# the two places of the document that only a reading in parts used
change("kernel/layout.lm2", "        source_length :size_t, source_room :size_t\n", "        source_length :size_t\n")
change("kernel/layout.lm2", "        incomplete :int, code :int\n", "        code :int\n")
change("kernel/source_document.lm2", "            document\\source_room := 0U\n            document\\incomplete := 0\n", "")

# row 12 of the checks of the grammar, both editions
for name, old, new in (("docs/spec/LMX_grammar.en.md", "; different portions of the input in streaming reading |", " |"),
                       ("docs/spec/LMX_grammar.ru.md", "; разные порции входа при потоковом чтении |", " |")):
    p = root / name
    s, crlf = read(p)
    assert s.count(old) == 1, name
    s = s.replace(old, new)
    write(p, s, crlf)
