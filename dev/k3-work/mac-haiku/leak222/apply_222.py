#!/usr/bin/env python3
"""The leak set of 222 over kernel 221 (commit 18faae8e54 on main, byte for byte the join of 221 with aimed-last): the ten verified edits of the map
(R01 x2 l1_graph, R02 walk.lm2 [the 12-line walk patch], X1 l1_unit, X2 l1_receivers, R03 x3 catalogue, R04 x2 reader) and R10 (interpreter.lm2,
the one cleaning at the end of run). Every old text is checked to occur exactly once in its file as it stands when its edit comes; a refusal writes nothing.
Usage: python3 -B dev/k3-work/mac-haiku/leak222/apply_222.py KERNEL_DIR   (the kernel/ folder of a copy, the one that holds walk.lm2)
"""
import sys
from pathlib import Path

EDITS = [
    ('R01', 0, 'l1_graph.lm2',
     '                signs :@ExpressionSign Operations\\arena_to_ref_sign\\table(arena @signs_count)\n                if: signs = 0\n                    return: 0\n                return: Operations\\arena_signs_count_to_ref_list\\open(arena signs signs_count)\n',
     '                signs :@ExpressionSign Operations\\arena_to_ref_sign\\table(arena @signs_count)\n                if: signs = 0\n                    return: 0\n                list :@OperationList Operations\\arena_signs_count_to_ref_list\\open(arena signs signs_count)\n                if: list = 0\n                    Memory\\address\\free(signs)\n                return: list\n'),
    ('R01', 1, 'l1_graph.lm2',
     '            release:\n                if: list != 0\n                    Operations\\list_to_int\\release(list)\n                return: 0\n',
     '            release:\n                if: list != 0\n                    Memory\\address\\free(list\\signs)\n                    Operations\\list_to_int\\release(list)\n                return: 0\n'),
    ('R02', 0, 'walk.lm2',
     '                if: ops = 0 || cells = 0\n                    Memory\\address\\free(cells)\n                    Memory\\address\\free(signs)\n                    Memory\\address\\free(state)\n                    return: 0\n',
     '                if: ops = 0 || cells = 0\n                    if: ops != 0\n                        Operations\\list_to_int\\release(ops)\n                    Memory\\address\\free(block)\n                    Memory\\address\\free(cells)\n                    Memory\\address\\free(signs)\n                    Memory\\address\\free(state)\n                    return: 0\n'),
    ('X1', 0, 'l1_unit.lm2',
     '                Memory\\address\\free(head)\n                head := headed\n            places :@char 0\n',
     '                Memory\\address\\free(head)\n                head := headed\n            Memory\\address\\free(checks)\n            places :@char 0\n'),
    ('X2', 0, 'l1_receivers.lm2',
     '                        if: stated = 0\n                            refusal\\refuse(rule\\scalar(), scalar_name)\n                            return: 0\n                        if: scalar_check\\write(arena scalar_name stated) != 0\n                            return: 0\n',
     '                        if: stated = 0\n                            refusal\\refuse(rule\\scalar(), scalar_name)\n                            Memory\\address\\free(out)\n                            out := 0\n                            return: 0\n                        if: scalar_check\\write(arena scalar_name stated) != 0\n                            Memory\\address\\free(out)\n                            out := 0\n                            return: 0\n'),
    ('R03', 0, 'catalogue.lm2',
     '                if: walk = 0 || line = 0 || field = 0 || writer = 0 || ids = 0 || counts = 0 || signs = 0\n                    return: 1\n                list :@OperationList Operations\\arena_signs_count_to_ref_list\\open(arena signs signs_count)\n                if: list = 0\n                    return: 1\n                writer\\page := field\n                writer\\signs := list\n                if: GraphWalk\\walk_address\\met(walk root) = 0\n                    return: 1\n                ids[0] := 0U\n                counts[0] := 0U',
     '                if: walk = 0 || line = 0 || field = 0 || writer = 0 || ids = 0 || counts = 0 || signs = 0\n                    failed := 1\n                list :@OperationList 0\n                if: failed = 0\n                    list := Operations\\arena_signs_count_to_ref_list\\open(arena signs signs_count)\n                    if: list = 0\n                        failed := 1\n                if: failed = 0\n                    writer\\page := field\n                    writer\\signs := list\n                    if: GraphWalk\\walk_address\\met(walk root) = 0\n                        failed := 1\n                if: failed = 0\n                    ids[0] := 0U\n                    counts[0] := 0U'),
    ('R03', 1, 'catalogue.lm2',
     '                            if: wider_ids = 0 || wider_counts = 0\n                                failed := 1\n                                continue',
     '                            if: wider_ids = 0 || wider_counts = 0\n                                Memory\\address\\free(wider_ids)\n                                Memory\\address\\free(wider_counts)\n                                failed := 1\n                                continue'),
    ('R03', 2, 'catalogue.lm2',
     '                GraphWalk\\walk\\close(walk)\n                Catalogue\\page\\close(line)\n                Catalogue\\page\\close(field)\n                Memory\\address\\free(writer)\n                Operations\\list_to_int\\release(list)\n                Memory\\address\\free(signs)',
     '                if: walk != 0\n                    GraphWalk\\walk\\close(walk)\n                if: line != 0\n                    Catalogue\\page\\close(line)\n                if: field != 0\n                    Catalogue\\page\\close(field)\n                Memory\\address\\free(writer)\n                if: list != 0\n                    Operations\\list_to_int\\release(list)\n                Memory\\address\\free(signs)'),
    ('R04', 0, 'reader.lm2',
     '                state\\hold := Graph\\arena_parent_count\\create(arena 0 0U)\n                if: state\\template = 0 || state\\hold = 0\n                    Document\\document_to_int\\out_of_memory(document)\n                    return: document\n                if: Reader\\state_kind_head_level_to_ref_list\\push(state Reader\\kind\\root 0 0U) != 0 && Reader\\state_to_int\\run(state) = 0\n                    document\\root := Reader\\state_to_ref_lmx\\root(state)',
     '                state\\hold := Graph\\arena_parent_count\\create(arena 0 0U)\n                memory_short :int 0\n                if: state\\template != 0 && state\\hold != 0\n                    if: Reader\\state_kind_head_level_to_ref_list\\push(state Reader\\kind\\root 0 0U) != 0 && Reader\\state_to_int\\run(state) = 0\n                        document\\root := Reader\\state_to_ref_lmx\\root(state)\n                else:\n                    Document\\document_to_int\\out_of_memory(document)\n                    memory_short := 1'),
    ('R04', 1, 'reader.lm2',
     '                if: given = 0\n                    Operations\\list_to_int\\release(state\\template)\n                    Memory\\address\\free(signs)\n                if: state\\code = 0 && document\\root != 0\n                    return: document',
     '                if: given = 0\n                    if: state\\template != 0\n                        Operations\\list_to_int\\release(state\\template)\n                    Memory\\address\\free(signs)\n                if: memory_short != 0\n                    return: document\n                if: state\\code = 0 && document\\root != 0\n                    return: document'),
    ('R10', 0, 'interpreter.lm2',
     '                if: arena\\interpreted = 1\n                    arena\\system_end := state\\system_end\n                Memory\\address\\free(state\\structured)\n                Memory\\address\\free(state)\n',
     '                if: arena\\interpreted = 1\n                    arena\\system_end := state\\system_end\n                Memory\\address\\free(state\\structured)\n                # the one cleaning of every way out of the run (the only return after the state is made is the one below): the pairs that\n                # kept made (each a cell and a frame, read only through state\\codes of this run), the array of the codes, the cells that bound\n                # keeps, and the value of supplied\n                pieces :size_t 0U\n                while: pieces < state\\codes_count\n                    Memory\\address\\free(state\\codes[pieces])\n                    pieces := pieces + 1U\n                Memory\\address\\free(state\\codes)\n                Memory\\address\\free(state\\bound_cells)\n                Memory\\address\\free(state\\supplied)\n                # the table of asked calls (made lazily by a call with faults, `state\\asked_calls`, 768 pointers, zeroed when made): one per run, never freed before\n                Memory\\address\\free(state\\asked_calls)\n                Memory\\address\\free(state)\n'),
]

# the line that frees state\structured, in R10's pair: present in kernel 221 on main, absent once its field is gone (see main)
STRUCTURED_FREE = "                Memory\\address\\free(state\\structured)\n"

# the rows of 222 are installed in the tests of the copy (kernel-3/tests), beside the kernel; the acceptance table takes them by its own lines
ROWS = [
    ("rows/r10_row1_piece_twice.lm2", "r10_row1_piece_twice.lm2"),
    ("rows/r10_row2_inner_run.lm2", "r10_row2_inner_run.lm2"),
    ("rows/r10_row3_every_exit.lm2", "r10_row3_every_exit.lm2"),
    ("meter/meter_200.lm2", "r10_meter_200.lm2"),
    ("meter/meter_2000.lm2", "r10_meter_2000.lm2"),
]


def main():
    if len(sys.argv) != 2:
        print("usage: apply_222.py KERNEL_DIR (the kernel/ folder of a copy)", file=sys.stderr)
        sys.exit(2)
    kernel = Path(sys.argv[1])
    texts = {}
    for row, n, name, old, new in EDITS:
        if name not in texts:
            texts[name] = (kernel / name).read_text(encoding="utf-8")
        if row == "R10" and STRUCTURED_FREE not in texts[name]:
            # the field state\structured is gone from this kernel (its owner removed it in a merge, and its free went with it): the same pair
            # without that line, so the cleaning does not free a field that is not there
            old = old.replace(STRUCTURED_FREE, "", 1)
            new = new.replace(STRUCTURED_FREE, "", 1)
            print("R10: this kernel has no free of state\\structured; the pair without that line")
        count = texts[name].count(old)
        if count != 1:
            print(f"REFUSED {row} #{n} {name}: the old text occurs {count} times; nothing written", file=sys.stderr)
            sys.exit(2)
        texts[name] = texts[name].replace(old, new, 1)
        print(f"applied {row} #{n} to {name}")
    for name, text in texts.items():
        (kernel / name).write_text(text, encoding="utf-8")
    tests = kernel.parent / "tests"
    here = Path(__file__).resolve().parent
    for source, target in ROWS:
        if not (tests / target).parent.is_dir():
            print(f"REFUSED no tests folder beside {kernel}; nothing of the rows written", file=sys.stderr)
            sys.exit(2)
        (tests / target).write_text((here / source).read_text(encoding="utf-8"), encoding="utf-8")
        print(f"installed tests/{target}")
    print(f"done: {len(EDITS)} edits over {len(texts)} files; {len(ROWS)} rows installed")


if __name__ == "__main__":
    main()
