#!/usr/bin/env python3
# A `cast` with a `bigint`, `decimal` or `real` on one side (mac-opus, opus; fable_pc, 27 December: «`cast:` stays what it is … These three are types that C does not have:
# there is no machine cast of them»; «the condition is "not a machine TYPE"»). A machine cast of such a value is a cast of its ADDRESS: the translator wrote it silently for
# a `bigint` field (without the package a wrong number, with it C that does not compile) and for a `real` local, and the interpreter gave 0 for all three. A program is
# refused whatever the other side is, a pointer too; the library of numbers is what these TYPEs are made of (a `bigint` is a reference to its words) and keeps its own.
# Over release 225 (or 226).   python3 -B apply.py TREE   (walk.lm2, interpreter.lm2)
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


edit("walk.lm2", [(
    '''            # the row of the methods looked into has room for one more: 1 where no place could be had for it
            reads_place:
''', '''            # 1 where the method whose text is written is of the library of numbers, which `bigint`, `real` and `decimal` are made of: its module at the root is `number`
            number_method:
                top :@KernelLmx state\\method
                if: top = 0 || top\\parent = 0
                    return: 0
                while: top\\parent\\parent != 0
                    top := top\\parent
                root :@KernelLmx top\\parent
                cells :@@ (cast: (@@) root\\storage)
                at :size_t 0U
                while: at < length(root)
                    if: (cast: (@byte) cells[at]) = (cast: (@byte) top)
                        name :@KernelLmx Names\\arena_slot\\lookup(state\\arena cells + at)
                        return: (cast: (int) (name != 0 && Printer\\arena_name_word\\equals(state\\arena name "number") != 0))
                    at := at + 1U
                return: 0
            # the row of the methods looked into has room for one more: 1 where no place could be had for it
            reads_place:
''', 1), (
    '''                if: Types\\arena_type_to_int\\decimal_cell(arena made) != Types\\arena_type_to_int\\decimal_cell(arena at\\type)
                    return: Walk\\state_form_to_int\\note(state "no row of the conversion table for these TYPEs: decimal" 0)
''', '''                # `bigint`, `decimal`, `real` are no machine TYPE: `cast:` converts none of them, to anything or from anything. The library of numbers keeps its own casts
                if: at\\type != 0 && (Types\\arena_type_to_int\\decimal_cell(arena made) != Types\\arena_type_to_int\\decimal_cell(arena at\\type) || Types\\arena_type_to_int\\bigint_cell(arena made) != Types\\arena_type_to_int\\bigint_cell(arena at\\type) || Types\\arena_type_to_int\\real_cell(arena made) != Types\\arena_type_to_int\\real_cell(arena at\\type)) && Walk\\state_to_int\\number_method(state) = 0
                    return: Walk\\state_form_to_int\\note(state "cast: does not convert a bigint, decimal or real, which are no machine TYPE: give the value to a place of the TYPE you want" 0)
''', 1)])

edit("interpreter.lm2", [(
    '''                answer :@StaticValue state\\answer
                if: Interpreter\\state_type_to_int\\pointered(state kind) != 0
                    lost :longlong Interpreter\\state_type_value_to_longlong\\bare(state kind answer)''', '''                answer :@StaticValue state\\answer
                # `cast:` converts no `bigint`, `decimal` or `real`: C has no such TYPE, and a machine cast of one would be of its address (as the translator refuses it)
                if: answer\\type != 0 && (Types\\arena_type_to_int\\decimal_cell(arena kind) != Types\\arena_type_to_int\\decimal_cell(arena answer\\type) || Types\\arena_type_to_int\\bigint_cell(arena kind) != Types\\arena_type_to_int\\bigint_cell(arena answer\\type) || Types\\arena_type_to_int\\real_cell(arena kind) != Types\\arena_type_to_int\\real_cell(arena answer\\type))
                    return: Interpreter\\state_rule_to_int\\refuse(state "cast: does not convert a bigint, decimal or real, which are no machine TYPE: give the value to a place of the TYPE you want")
                if: Interpreter\\state_type_to_int\\pointered(state kind) != 0
                    lost :longlong Interpreter\\state_type_value_to_longlong\\bare(state kind answer)''', 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: cast converts no bigint, decimal or real")
