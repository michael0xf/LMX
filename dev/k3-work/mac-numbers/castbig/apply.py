#!/usr/bin/env python3
# A `cast` between a library number (`bigint`, `real`, `decimal`) and a C number (mac-opus, 27 December). The conversion table writes no row for them (conversion_table.lm2
# lists bigint, decimal, real among the categories it does not author) and a machine cast of such a value is a cast of its ADDRESS: the translator wrote it silently for a
# `bigint` field (without the package, a wrong number; with it, C that does not compile) and for a `real` local, and the interpreter gave 0 for all three. Both roads now
# refuse in the words the translator already had for `decimal`. A cast to a pointer TYPE is not touched (the library itself casts its values so).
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
    '''                if: Types\\arena_type_to_int\\decimal_cell(arena made) != Types\\arena_type_to_int\\decimal_cell(arena at\\type)
                    return: Walk\\state_form_to_int\\note(state "no row of the conversion table for these TYPEs: decimal" 0)
''', '''                if: Types\\arena_type_to_int\\decimal_cell(arena made) != Types\\arena_type_to_int\\decimal_cell(arena at\\type)
                    return: Walk\\state_form_to_int\\note(state "no row of the conversion table for these TYPEs: decimal" 0)
                # nor from `bigint` or `real` into a number or back: a machine cast of such a value would be of its address. A cast to a pointer TYPE stays
                if: at\\type != 0 && Types\\arena_type_to_int\\bigint_cell(arena made) != Types\\arena_type_to_int\\bigint_cell(arena at\\type) && (Types\\item_to_ref_lmx\\numeric(made) != 0 || Types\\arena_type_to_int\\bigint_cell(arena made) != 0) && (Types\\item_to_ref_lmx\\numeric(at\\type) != 0 || Types\\arena_type_to_int\\bigint_cell(arena at\\type) != 0)
                    return: Walk\\state_form_to_int\\note(state "no row of the conversion table for these TYPEs: bigint" 0)
                if: at\\type != 0 && Types\\arena_type_to_int\\real_cell(arena made) != Types\\arena_type_to_int\\real_cell(arena at\\type) && (Types\\item_to_ref_lmx\\numeric(made) != 0 || Types\\arena_type_to_int\\real_cell(arena made) != 0) && (Types\\item_to_ref_lmx\\numeric(at\\type) != 0 || Types\\arena_type_to_int\\real_cell(arena at\\type) != 0)
                    return: Walk\\state_form_to_int\\note(state "no row of the conversion table for these TYPEs: real" 0)
''', 1)])

edit("interpreter.lm2", [(
    '''                answer :@StaticValue state\\answer
                if: Interpreter\\state_type_to_int\\pointered(state kind) != 0
                    lost :longlong Interpreter\\state_type_value_to_longlong\\bare(state kind answer)''', '''                answer :@StaticValue state\\answer
                # no row of the conversion table joins a library number and a C number: a machine cast of one would be of its address (as the translator refuses it)
                if: answer\\type != 0
                    of :@KernelLmx answer\\type
                    big_into :int Types\\arena_type_to_int\\bigint_cell(arena kind)
                    big_from :int Types\\arena_type_to_int\\bigint_cell(arena of)
                    real_into :int Types\\arena_type_to_int\\real_cell(arena kind)
                    real_from :int Types\\arena_type_to_int\\real_cell(arena of)
                    decimal_into :int Types\\arena_type_to_int\\decimal_cell(arena kind)
                    decimal_from :int Types\\arena_type_to_int\\decimal_cell(arena of)
                    if: decimal_into != decimal_from
                        return: Interpreter\\state_rule_to_int\\refuse(state "no row of the conversion table for these TYPEs: decimal")
                    if: big_into != big_from && (Types\\item_to_ref_lmx\\numeric(kind) != 0 || big_into != 0) && (Types\\item_to_ref_lmx\\numeric(of) != 0 || big_from != 0)
                        return: Interpreter\\state_rule_to_int\\refuse(state "no row of the conversion table for these TYPEs: bigint")
                    if: real_into != real_from && (Types\\item_to_ref_lmx\\numeric(kind) != 0 || real_into != 0) && (Types\\item_to_ref_lmx\\numeric(of) != 0 || real_from != 0)
                        return: Interpreter\\state_rule_to_int\\refuse(state "no row of the conversion table for these TYPEs: real")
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
print("applied: a cast between a library number and a C number is refused")
