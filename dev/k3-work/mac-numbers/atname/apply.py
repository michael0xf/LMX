#!/usr/bin/env python3
# An undeclared name under `@` went to C as written (`length(@nosuchname)`: translation 0, TinyCC refused): the check of an undeclared name asks the name behind the mark,
# wherever an address is taken (an actual, a declaration, a store).
#   python3 -B apply.py TREE   (over kernel 222 or later; stops if a block is not there)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
assert "`@name` written as one word is the address of the name" not in t, "applied already"
old = '''                bytes :@char (cast: (@char) word\\storage)
                at :size_t 0U
                while: at < length(word)
                    symbol :char bytes[at]
                    if: !((symbol >= 'a' && symbol <= 'z') || (symbol >= 'A' && symbol <= 'Z') || symbol = '_' || (at != 0U && symbol >= '0' && symbol <= '9'))
                        return: 0
                    at := at + 1U
                if: Walk\\lmx_text_to_int\\among(word "return if while'''
assert t.count(old) == 1, t.count(old)
new = '''                bytes :@char (cast: (@char) word\\storage)
                at :size_t 0U
                # `@name` written as one word is the address of the name: what is asked is the name
                while: at < length(word) && bytes[at] = '@'
                    at := at + 1U
                if: at != 0U
                    if: at = length(word)
                        return: 0
                    return: Walk\\state_word_to_int\\undeclared(state Names\\arena_bytes_count\\intern(arena bytes + at length(word) - at))
                while: at < length(word)
                    symbol :char bytes[at]
                    if: !((symbol >= 'a' && symbol <= 'z') || (symbol >= 'A' && symbol <= 'Z') || symbol = '_' || (at != 0U && symbol >= '0' && symbol <= '9'))
                        return: 0
                    at := at + 1U
                if: Walk\\lmx_text_to_int\\among(word "return if while'''
t = t.replace(old, new)
# the writer of `@name` as an actual (`length(@x)`) takes the word as it stands: asked here too
old = '''                if: use = 2 && length(holder) = 1U && Printer\\arena_name_word\\equals(arena name "@") != 0
'''
assert t.count(old) == 1, t.count(old)
t = t.replace(old, old + '''                    under_sign :@@ (cast: (@@) holder\\storage)
                    if: Printer\\arena_place\\field(arena under_sign) = Printer\\field\\atom && Walk\\state_word_to_int\\addressed(state Names\\arena_slot\\lookup(arena under_sign)) != 0
                        state\\wanted := Names\\arena_slot\\lookup(arena under_sign)
                        return: Walk\\state_rule_to_int\\refuse(state "the name is not declared")
''')
# the same where the TYPE walk meets `@name`: a declaration and a store
old = '''                if: kind = Operations\\kinds\\address && length(holder) = 1U
'''
assert t.count(old) == 1, t.count(old)
t = t.replace(old, '''                if: kind = Operations\\kinds\\address && length(holder) = 1U
                    typed_under :@@ (cast: (@@) holder\\storage)
                    if: Printer\\arena_place\\field(arena typed_under) = Printer\\field\\atom && Walk\\state_word_to_int\\addressed(state Names\\arena_slot\\lookup(arena typed_under)) != 0
                        state\\wanted := Names\\arena_slot\\lookup(arena typed_under)
                        return: Walk\\state_rule_to_int\\refuse(state "the name is not declared")
''' + old)
old = '''            undeclared:
                if: word = 0 || length(word) = 0U
'''
assert t.count(old) == 1, t.count(old)
t = t.replace(old, '''            # whether nothing declares the name behind `@`: asked as a TYPE word is, for the `@` before a word declares nothing
            addressed:
                kept_asked :int state\\type_asked
                state\\type_asked := 1
                missing :int Walk\\state_word_to_int\\undeclared(state word)
                state\\type_asked := kept_asked
                return: missing
''' + old)
p.write_bytes(t.replace("\n", ends).encode("utf-8"))
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    rows = table.read_bytes()
    for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
        if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
            rows += row
    table.write_bytes(rows)
print("applied: the name behind `@` is asked for its declaration")
