#!/usr/bin/env python3
# The automatic Array input (fable_pc, 27 December, D: `T :lmx`, `A :T` takes the actual's whole TYPE): the translator knew the Array in `A[i][j]`, `length(A)` and `A[k]`, and not
# in `@A`, so no query could ask its shape. A name declared by the automatic TYPE bound to an Array holds that Array.   python3 -B apply.py TREE   (walk.lm2)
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


edit("walk.lm2", [
    ('''                    if: head = 0
                        return: 0
                    if: Walk\\state_pointer_place_head_to_ref_lmx\\written(state head) != 0
                        return: 2
''', '''                    if: head = 0
                        return: 0
                    # `A :T` of an automatic TYPE places the Array that the TYPE bound now is
                    if: state\\auto_name != 0 && state\\auto_type != 0 && Walk\\state_auto_word_to_int\\same(state head state\\auto_name) != 0 && Walk\\arena_type_to_int\\array(arena state\\auto_type) != 0
                        return: 1
                    if: Walk\\state_pointer_place_head_to_ref_lmx\\written(state head) != 0
                        return: 2
''', 1),
    # the call of a method of an automatic TYPE: its failures' values are gathered with this call's T bound, as its name is written (named_path)
    ('''            values_passed:
                values :c.FailureValues sys.c\\zero(c.FailureValues)
                faults :c.FailureList sys.c\\zero(c.FailureList)
                outcome :int Walk\\state_group_values_to_int\\gathered(state Walk\\method_group_to_ref_lmx\\of(state callee) @values)
                if: outcome = 0 && given != 0
                    outcome := Walk\\state_method_faults_to_int\\listed(state callee @faults)
''', '''            values_passed:
                values :c.FailureValues sys.c\\zero(c.FailureValues)
                faults :c.FailureList sys.c\\zero(c.FailureList)
                bound_name :@KernelLmx 0
                if: state\\call_bound != 0
                    bound_name := Walk\\state_auto_to_ref_lmx\\of_group(state Walk\\method_group_to_ref_lmx\\of(state callee))
                kept_auto_name :@KernelLmx state\\auto_name
                kept_auto_type :@KernelLmx state\\auto_type
                if: bound_name != 0
                    state\\auto_name := bound_name
                    state\\auto_type := state\\call_bound
                outcome :int Walk\\state_group_values_to_int\\gathered(state Walk\\method_group_to_ref_lmx\\of(state callee) @values)
                if: outcome = 0 && given != 0
                    outcome := Walk\\state_method_faults_to_int\\listed(state callee @faults)
                state\\auto_name := kept_auto_name
                state\\auto_type := kept_auto_type
''', 1),
    # `type(A)` of an Array input of an automatic TYPE is its header's, as of any Array: the name `T` is no value of the specialized function
    ('''                    if: own_type != 0 && Walk\\state_type_read_to_int\\input_of(state state\\group own_type operands) != 0
''', '''                    if: own_type != 0 && Walk\\state_type_read_to_int\\input_of(state state\\group own_type operands) != 0 && !(state\\auto_type != 0 && Walk\\arena_type_to_int\\array(arena state\\auto_type) != 0)
''', 1),
    # the C name of a method specialized for an Array TYPE says the extents too: the body's strides are of that TYPE, and `[2][3]` and `[3][2]` had one name (a duplicate C name)
    ('''                        if: length(shape) != 1U && LowerOut\\text_number_to_int\\write(text length(shape)) != 0
                            return: 1
''', '''                        if: length(shape) != 1U && LowerOut\\text_number_to_int\\write(text length(shape)) != 0
                            return: 1
                        extent_at :size_t 0U
                        while: extent_at < length(shape)
                            written_extent :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape extent_at))
                            if: LowerOut\\text_char_to_int\\put(text 'x') != 0
                                return: 1
                            if: written_extent != 0 && Records\\value\\type_of(written_extent) = Types\\arena_to_ref_lmx\\size(arena)
                                if: LowerOut\\text_number_to_int\\write(text (cast: (@size_t) written_extent)@) != 0
                                    return: 1
                            else:
                                if: LowerOut\\text_char_to_int\\put(text 'o') != 0
                                    return: 1
                            extent_at := extent_at + 1U
''', 1),
])
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a name of an automatic Array TYPE holds its Array")
