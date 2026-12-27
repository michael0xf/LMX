#!/usr/bin/env python3
# A number that is none, or fits no TYPE, stops nothing at the reading (fable_pc, 25 December; WALK-NOTES-20261222 section 56; grammar :210, semantics :66): it is refused where its value is
# needed. Over release 225 (numbers2 in it).   python3 -B apply.py TREE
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


# the pass of the Reader over what it read goes: the field is recorded as written
p = K / "reader.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
for old, new in (('''                    if: Reader\\state_structure_to_int\\numbers(state block) != 0
                        Memory\\address\\free(out)
                        return: 1
''', ''), ('''                if: Reader\\state_structure_to_int\\numbers(state made) != 0
                    return: 0
''', '')):
    assert t.count(old) == 1, old
    t = t.replace(old, new)
a = t.index("        state_structure_to_int:\n            state :@ReadState\n            structure :@KernelLmx\n")
b = t.index("        state_code_at_message:\n", a)
t = t[:a] + t[b:]
p.write_bytes(t.replace("\n", ends).encode("utf-8"))

sys.path.insert(0, str(here))
import read
read.patch(edit)

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes().splitlines(keepends=True)
        mine = (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True)
        names = {r.split(b"\t")[0] for r in mine}
        rows = [r for r in rows if r.split(b"\t")[0] not in names] + mine
        table.write_bytes(b"".join(rows))
print("applied: a number that is none stops nothing at the reading")
