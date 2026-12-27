#!/usr/bin/env python3
# (a) of the extents for 228 (opus, fable_pc, 27 December): an Array input of an open extent keeps the DESCRIPTION its declaration writes and takes from the actual its count and
# elements alone. The translator handed it the actual's description: `type` of it gave the actual's, `sys.resize` of a `[]int` given a `[3]int` ended the run, and a count the
# written axes do not admit (`[][3]int` given four) was taken. The interpreter has done as the book says. One copy at the entry, as before.
# Over release 225 (or 226).   python3 -B apply.py TREE   (arrays.lm2, walk.lm2)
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


edit("arrays.lm2", [(
    '''        source_to_ref_lmx:
            source :@KernelLmx
            return: @KernelLmx
            copied:
                return: Arrays\\duplicate_source_to_ref_lmx\\made(source)
        ---
''', '''        source_to_ref_lmx:
            source :@KernelLmx
            return: @KernelLmx
            copied:
                return: Arrays\\duplicate_source_to_ref_lmx\\made(source)
        ---
        # an Array input of an open extent (LMX_semantics 12.2: «Unspecified axes stay unspecified»): a new Array of the DESCRIPTION of the input's own place, taking only the count and
        # the elements of the source, so that `type` of it is the formal's and a `[]T` input is resized whatever the actual was; the actual is not touched. A count the written axes of
        # the place do not admit is the implicit failure `interpreter`, as of an assignment of an Array
        input_source_to_ref_lmx:
            place :@KernelLmx
            source :@KernelLmx
            # 1 where the code of a program calls, as for an assignment of an Array
            raises :int
            return: @KernelLmx
            taken:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: arena = 0 || place = 0 || source = 0
                    return: 0
                if: Arrays\\admitted_destination_source_to_int\\asked(place, source, raises) != 0
                    return: 0
                made :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena Records\\value\\type_of((cast: (@byte) place)) 0 length(source) source\\storage)
                if: made = 0
                    Platform\\no_local_memory\\end()
                return: made
        ---
''', 1)])

edit("walk.lm2", [(
    '''                        copied_call :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "source_to_ref_lmx")''', '''                        copied_call :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "input_source_to_ref_lmx")''', 1), (
    '''                        if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "(lm_in_") != 0 || LowerOut\\text_lmx_to_int\\add(text input_name) != 0 || LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                            return: 2''', '''                        if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_name_to_int\\add(text input_name) != 0 || LowerOut\\text_word_to_int\\add(text ", lm_in_") != 0 || LowerOut\\text_lmx_to_int\\add(text input_name) != 0 || Walk\\state_raising_to_int\\argument(state text) != 0 || LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                            return: 2''', 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: an open Array input keeps the description of its own place")
