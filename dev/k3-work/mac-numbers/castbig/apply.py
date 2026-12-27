#!/usr/bin/env python3
# `cast:` with a `bigint`, `decimal` or `real` (mac-opus, opus; fable_pc, 27 December: «these three are types that C does not have»; opus: the pair of TYPEs decides, one rule
# for a program and for a package, a package being ordinary LMX). A `bigint` is a reference to its words: its cast to a pointer and back is a machine cast of an address, as
# any other, for everybody. Every other pair with one of the three is refused: to or from a number it was silently a cast of the ADDRESS (a `bigint` field under
# `(cast: (int) ...)` gave a wrong number, with the package C that does not compile; the interpreter gave 0 for all three), and a `decimal` or `real` is a C Structure
# by value, which C casts to nothing, so the words come before C does.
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
''', '''                # `bigint`, `decimal`, `real` are TYPEs that C does not have: a cast that joins one of them to another TYPE is refused, save a `bigint` with a pointer (it is a reference)
                if: at\\type != 0 && (Types\\arena_type_to_int\\decimal_cell(arena made) != Types\\arena_type_to_int\\decimal_cell(arena at\\type) || Types\\arena_type_to_int\\bigint_cell(arena made) != Types\\arena_type_to_int\\bigint_cell(arena at\\type) || Types\\arena_type_to_int\\real_cell(arena made) != Types\\arena_type_to_int\\real_cell(arena at\\type)) && !(Types\\arena_type_to_int\\bigint_cell(arena made) != 0 && Walk\\arena_type_to_int\\pointer(arena at\\type) != 0 || Types\\arena_type_to_int\\bigint_cell(arena at\\type) != 0 && Walk\\arena_type_to_int\\pointer(arena made) != 0)
                    return: Walk\\state_form_to_int\\note(state "cast: does not convert a bigint, decimal or real, which are no machine TYPE: give the value to a place of the TYPE you want" 0)
''', 1)])

edit("interpreter.lm2", [(
    '''                answer :@StaticValue state\\answer
                if: Interpreter\\state_type_to_int\\pointered(state kind) != 0
                    lost :longlong Interpreter\\state_type_value_to_longlong\\bare(state kind answer)''', '''                answer :@StaticValue state\\answer
                # `cast:` converts no `bigint`, `decimal` or `real`: C has no such TYPE, and a machine cast of one would be of its address (as the translator refuses it)
                if: answer\\type != 0 && (Types\\arena_type_to_int\\decimal_cell(arena kind) != Types\\arena_type_to_int\\decimal_cell(arena answer\\type) || Types\\arena_type_to_int\\bigint_cell(arena kind) != Types\\arena_type_to_int\\bigint_cell(arena answer\\type) || Types\\arena_type_to_int\\real_cell(arena kind) != Types\\arena_type_to_int\\real_cell(arena answer\\type)) && !(Types\\arena_type_to_int\\bigint_cell(arena kind) != 0 && Walk\\arena_type_to_int\\pointer(arena answer\\type) != 0 || Types\\arena_type_to_int\\bigint_cell(arena answer\\type) != 0 && Walk\\arena_type_to_int\\pointer(arena kind) != 0)
                    return: Interpreter\\state_rule_to_int\\refuse(state "cast: does not convert a bigint, decimal or real, which are no machine TYPE: give the value to a place of the TYPE you want")
                # a `bigint` is a reference to its words: to a pointer it gives the address its cell holds, and an address gives the value back
                if: answer\\type != 0 && answer\\floating = 3 && Types\\arena_type_to_int\\bigint_cell(arena answer\\type) != 0 && Interpreter\\state_type_to_int\\pointered(state kind) != 0
                    answer\\magnitude := answer\\cell_low
                    answer\\negative := 0
                    answer\\floating := 0
                    answer\\type := kind
                    return: Interpreter\\flows\\next
                if: Types\\arena_type_to_int\\bigint_cell(arena kind) != 0 && answer\\floating = 0 && answer\\type != 0 && Walk\\arena_type_to_int\\pointer(arena answer\\type) != 0
                    answer\\cell_low := answer\\magnitude
                    answer\\cell_high := 0ULL
                    answer\\floating := 3
                    answer\\type := kind
                    return: Interpreter\\flows\\next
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
