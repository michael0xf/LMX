#!/usr/bin/env python3
# Three numbers from cloud-fable-1's finds: (8) `bool` has a route to every integer TYPE, those of no rank too (schar, uchar, ushort, longlong, ulonglong): a value made a `bool` asks only
# whether it is 0; (7) the interpreter's `bool` from a number that is not 0 is 1, never its low bits; (12) a minus written before a number that carries its own is written `-(-N)`, for
# `--N` reads back as the step of a variable.
#   python3 -B apply.py TREE   (over kernel 223; stops if a block is not there)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new in pairs:
        assert t.count(old) == 1, (name, old[:100], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


edit("conversion_table.lm2", [('''                from_rank :int ConversionTable\\arithmetic_rank\\of(arena from)
''', '''                # a `bool` asks only whether a value is 0 and is 0 or 1 as a number: no rank decides it, those of no rank (schar, uchar, ushort, longlong, ulonglong) pass too
                if: from_class = 0 || to_class = 0
                    if: from_class = 0 && to_class = 0
                        return: 0
                    return: 6
                from_rank :int ConversionTable\\arithmetic_rank\\of(arena from)
''')])

edit("interpreter.lm2", [
    ('''                if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena) && value\\magnitude > 1ULL
                    return: Interpreter\\state_rule_to_int\\refuse(state "a write into a place of this TYPE is not interpreted yet")
''', '''                # any value made a `bool` is 1 where it is not 0 (C99 6.3.1.2)
                if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena) && value\\magnitude != 0ULL
                    value\\magnitude := 1ULL
                    value\\negative := 0
'''),
    ('''                return: Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena type value\\negative value\\magnitude)
''', '''                # any value made a `bool` is 1 where it is not 0 (C99 6.3.1.2), never the low byte of it
                if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena) && value\\magnitude != 0ULL
                    value\\magnitude := 1ULL
                    value\\negative := 0
                return: Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena type value\\negative value\\magnitude)
'''),
])

edit("interpreter.lm2", [('''                ulonglong: bits := Static\\arena_type_negative_magnitude_to_ulonglong\\bits(state\\arena type result\\negative result\\magnitude)
''', '''                # a `bool` result is 1 where the value is not 0 (C99 6.3.1.2), never the low byte of it
                if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(state\\arena) && result\\magnitude != 0ULL
                    result\\magnitude := 1ULL
                    result\\negative := 0
                ulonglong: bits := Static\\arena_type_negative_magnitude_to_ulonglong\\bits(state\\arena type result\\negative result\\magnitude)
''')])

edit("writer.lm2", [
    ('''                        spelled_chars :@char (cast: (@char) state\\walk\\name\\storage)
''', '''                        spelled_chars :@char (cast: (@char) state\\walk\\name\\storage)
                        # a sign glued before a number that carries its own would read back as `--` (the step of a variable): brackets part them, `-(-2147483648L)`
                        bracket :int 0
                        if: state\\page\\used != 0U && (spelled_chars[0] = '-' || spelled_chars[0] = '+') && state\\page\\out[state\\page\\used - 1U] = spelled_chars[0]
                            Printer\\state_word\\write(state\\page "(")
                            bracket := 1
'''),
    ('''                        if: lowest != 0 && spelled_chars[length(state\\walk\\name) - 1U] = 'L'
                            Printer\\state_value\\literal(state\\page state\\walk\\value)
                            return
''', '''                        if: lowest != 0 && spelled_chars[length(state\\walk\\name) - 1U] = 'L'
                            Printer\\state_value\\literal(state\\page state\\walk\\value)
                            if: bracket != 0
                                Printer\\state_word\\write(state\\page ")")
                            return
'''),
    ('''                            Printer\\state_bytes_count\\write(state\\page spelled_chars length(state\\walk\\name))
                            return
''', '''                            Printer\\state_bytes_count\\write(state\\page spelled_chars length(state\\walk\\name))
                            if: bracket != 0
                                Printer\\state_word\\write(state\\page ")")
                            return
'''),
])
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    rows = table.read_bytes()
    for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
        if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
            rows += row
    table.write_bytes(rows)
print("applied: bool routes and values, -(-N)")
