#!/usr/bin/env python3
# A search of a ready TYPE by its structure must never answer the row of `bigint` (opus, 27 December: the rare `bigint_into_pointer` 15 for 11). That row is linked as a TYPE of its
# own and only then given the family of a pointer and the target `[]uint32_t`, so it equals the key of an ordinary `@[]uint32_t`; only its place in the index hid it, and the place
# is by where memory lies (and is lost when the index is built again from the rows). The row holds what an ordinary pointer does not, the class of the numbers of the library
# (`numeric`): a search for a pointer asks it. `real` and `decimal` keep a family of their own and are found by no search for another structure.
# Over release 226 (with or without the nine parts for 227).   python3 -B apply.py TREE   (types.lm2)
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


edit("types.lm2", [(
    '''                # `bigint` (opus, 24 December): its cell holds the reference to an immutable Array of uint32_t; the description takes the family of a pointer after it was linked with no target, so no
                # search of the pointers by their target finds it
''', '''                # `bigint` (opus, 24 December): its cell holds the reference to an immutable Array of uint32_t; the description takes the family of a pointer and the target of the limbs. A search of a
                # ready TYPE by its structure passes it by, for it holds the class of its numbers (`numeric`) and a pointer made for such a search holds none (item_to_int matches)
''', 1), (
    '''                    if: template != 0 || (fields\\template)@ != 0
                        return: 0
                    return: left_right\\equal((cast: (@KernelLmx) (fields\\axes)@) shape)
''', '''                    if: template != 0 || (fields\\template)@ != 0
                        return: 0
                    # a row with a TYPE name of its own is no answer to a search by structure: `bigint` is a pointer by family and target and holds its numeric class
                    if: family = arena_to_ref_lmx\\pointer(arena) && (fields\\numeric)@ != 0
                        return: 0
                    return: left_right\\equal((cast: (@KernelLmx) (fields\\axes)@) shape)
''', 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a search of a ready TYPE passes by the row of bigint")
