#!/usr/bin/env python3
# «The type `lmx` means a pointer to any Structure», «a checked initialization of the pointer, not a general cast from any address» (LMX_semantics :1950, :1952): the address of a value
# whose TYPE is known and is no Structure (a number, a char, a pointer) has no route into `lmx`. An untyped `@` stays admitted.
#   python3 -B apply.py TREE   (over kernel 223; stops if a block is not there)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
assert "`lmx` holds the address of a Structure" not in t, "applied already"
old = '''                # a `bigint` place takes the value of a `bigint` as it is (the value is immutable, the place holds the reference). No other TYPE has a route yet, either way
'''
assert t.count(old) == 1, t.count(old)
t = t.replace(old, '''                # `lmx` holds the address of a Structure (LMX_semantics :1950, :1952): the address of a number, a char or a pointer has no route; an untyped `@` is taken
                if: outcome = 0 && shown\\type != 0 && shown\\type != into && Walk\\arena_type_to_int\\link(arena into) != 0 && Walk\\arena_type_to_int\\pointer(arena shown\\type) != 0
                    held_type :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena shown\\type)
                    if: held_type != 0 && (Walk\\arena_type_to_int\\number(arena held_type) != 0 || Walk\\arena_type_to_int\\pointer(arena held_type) != 0)
                        state\\callee := kept_callee
                        state\\wanted := kept_wanted
                        return: 0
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
print("applied: no address of a value into lmx")
