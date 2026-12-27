#!/usr/bin/env python3
# A numeral takes the TYPE of its neighbour from its TEXT on the interpreter's road too (opus, 27 December): a fraction of more digits than a machine value holds was read as C's double and
# then had no row beside a `decimal` or a `real`. Over release 225, alone or after realsigns and decpow.   python3 -B apply.py TREE   (interpreter.lm2, interpreter_numbers.lm2)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert t.count(old) == count, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


# the value of such a numeral keeps the cell it was written in (StaticValue slot); every other writer of a floating value forgets it, and a sign of one operand keeps it
edit("interpreter.lm2", [(
    '''                value\\floating := 2
                value\\type := type
                value\\negative := 0
                value\\magnitude := 0ULL
''', '''                value\\floating := 2
                value\\slot := 0
                value\\type := type
                value\\negative := 0
                value\\magnitude := 0ULL
''', 1), (
    '''                    value\\floating := 2
                    if: type = Literal\\arena_spelled\\system(arena "float")
                        value\\floated := (cast: (ldouble) ((cast: (@float) record))@)
''', '''                    value\\floating := 2
                    value\\slot := 0
                    if: type = Literal\\arena_spelled\\system(arena "float")
                        value\\floated := (cast: (ldouble) ((cast: (@float) record))@)
''', 1), (
    '''                if: arithmetic != 0
                    result\\floating := 2
                    result\\type := taken
                    result\\floated := value
''', '''                if: arithmetic != 0
                    result\\floating := 2
                    result\\slot := kept_slot
                    result\\type := taken
                    result\\floated := value
''', 1), (
    '''            computed_floating:
                arena :@KernelArena state\\arena
                code :int Static\\arena_name_to_int\\operator(arena sign\\name)
''', '''            computed_floating:
                arena :@KernelArena state\\arena
                code :int Static\\arena_name_to_int\\operator(arena sign\\name)
                # `-` over a numeral keeps it, as the translator reads `-x`: once, so that `-(-x)` is a computed double on both roads
                kept_slot :@@ 0
                if: right = 0 && left\\floating = 2 && code = Static\\operators\\subtract && left\\floated >= (cast: (ldouble) 0)
                    kept_slot := left\\slot
''', 1), (
    '''                                answer\\floating := 2
                                answer\\type := spelt_type
                                answer\\floated := read_value
''', '''                                answer\\floating := 2
                                answer\\type := spelt_type
                                answer\\floated := read_value
                                # with no suffix and in decimal digits: a decimal or a real beside it reads the text
                                answer\\slot := 0
                                if: spelt_type = Literal\\arena_spelled\\system(arena "double") && !(spelt[0] = '0' && length(numeral_name) > 1U && (spelt[1] = 'x' || spelt[1] = 'X'))
                                    answer\\slot := slot
''', 1)])

edit("interpreter_numbers.lm2", [(
    '''                result\\floating := 2
                result\\type := taken
                result\\floated := value
''', '''                result\\floating := 2
                result\\slot := 0
                result\\type := taken
                result\\floated := value
''', 1), (
    '''                binary :int Types\\arena_type_to_int\\real_cell(arena type)
                if: binary != 0 && (value\\type != 0 || value\\floating = 2)
''', '''                binary :int Types\\arena_type_to_int\\real_cell(arena type)
                # a numeral of more digits than a machine value holds is taken from its TEXT, as the translator takes it, never through a double; the sign is the value's own
                if: big = 0 && value\\floating = 2 && value\\slot != 0
                    spelling :@KernelLmx Names\\arena_slot\\lookup(arena value\\slot)
                    if: spelling != 0 && length(spelling) != 0U
                        bytes :@char (cast: (@char) spelling\\storage)
                        written_minus :int (cast: (int) (bytes[0] = '-'))
                        minus :int (cast: (int) (value\\floated < (cast: (ldouble) 0)))
                        copied :@char (cast: (@char) Memory\\count_size\\allocate(length(spelling) + 2U 1U))
                        if: copied = 0
                            return: Interpreter\\flows\\memory
                        at :size_t 0U
                        skip :size_t 0U
                        if: minus != 0 && written_minus = 0
                            copied[0] := '-'
                            at := 1U
                        if: minus = 0 && written_minus != 0
                            skip := 1U
                        Memory\\destination_source_count\\copy(copied + at, bytes + skip, length(spelling) - skip)
                        copied[at + length(spelling) - skip] := '\\0'
                        actuals[0] := (cast: (@) @copied)
                        @char: from_text := "text_to_decimal"
                        if: binary != 0
                            from_text := "text_to_real"
                        taken_made :@byte (cast: (@byte) Memory\\count_size\\allocate(1U Types\\item\\bytes(type)))
                        if: taken_made = 0
                            Memory\\address\\free(copied)
                            return: Interpreter\\flows\\memory
                        taking :int InterpreterNumbers\\state_module_group_method\\called(state module from_text "from" @actuals[0] (cast: (@) taken_made))
                        Memory\\address\\free(copied)
                        if: taking = Interpreter\\flows\\next
                            taking := InterpreterNumbers\\type_cell_value_to_int\\held(type taken_made value)
                        Memory\\address\\free(taken_made)
                        return: taking
                if: binary != 0 && (value\\type != 0 || value\\floating = 2)
''', 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\\n" + row.split(b"\\t")[0] + b"\\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a long fraction beside a decimal is read from its text by the interpreter")
