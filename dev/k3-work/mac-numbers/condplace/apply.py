#!/usr/bin/env python3
# A conditional with a `bigint`, `decimal` or `real` branch (opus and fable_pc, 27 December, 228; NUMBERS-LIBRARY-20261223.md, last section). Where the conditional fills a
# place, an input or a result of a stated TYPE, the taken branch is admitted by it exactly as the same value written alone (a written number read by the destination, any other by
# its route): both branches are asked at translation, one is evaluated. Where no position states a TYPE, it is the common TYPE of the table of pairs (no row: refused). Machine
# TYPEs as C99, no answer changes. The translator refused the decimal ones and wrote C that did not compile for `bigint` and `real` with an int branch.
# Over release 226 (with or without the nine parts for 227).   python3 -B apply.py TREE   (layout.lm2, walk.lm2, operations.lm2)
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


def library(x):
    return "(Types\\arena_type_to_int\\decimal_cell(arena %s) != 0 || Types\\arena_type_to_int\\bigint_cell(arena %s) != 0 || Types\\arena_type_to_int\\real_cell(arena %s) != 0)" % (x, x, x)


edit("layout.lm2", [(
    '''            quoted :@@
            # the written literals given to Array inputs''', '''            quoted :@@
            # a conditional at a place of a library TYPE (`bigint`, `decimal`, `real`) while it is written, so that each branch is written into the place (Walk
            # state_into_value_text_to_int opening, chosen)
            branch_into :@KernelLmx
            # the written literals given to Array inputs''', 1)])

edit("walk.lm2", [
    # the conditional that stands at a cell, grouping left
    ('''        state_grouped_to_ref_ref:
            state :@WalkState''', '''        state_conditional_to_ref_ref:
            state :@WalkState
            value :@@
            return: @@
            # the conditional at value, grouping left: a Frame `?:` of the condition and the two branches; 0 else
            of:
                arena :@KernelArena state\\arena
                node :@@ Walk\\state_grouped_to_ref_ref\\left(state value)
                if: Printer\\arena_place\\field(arena node) != Printer\\field\\frame
                    return: 0
                name :@KernelLmx Names\\arena_slot\\lookup(arena node)
                if: name = 0 || Printer\\arena_name_word\\equals(arena name "?:") = 0 || length((cast: (@KernelLmx) node@)) != 3U
                    return: 0
                return: node
        ---
        state_grouped_to_ref_ref:
            state :@WalkState''', 1),
    # the typing of the conditional: a written number branch takes the place's TYPE
    ('''                if: outcome = 0
                    Walk\\state_left_right_to_int\\decide(state first other)
                    Walk\\state_left_right_to_int\\nulled(state first other)
                    out\\type := Walk\\state_name_left_right_to_ref_lmx\\conditional(state 0 first\\type other\\type)''', '''                if: outcome = 0
                    Walk\\state_left_right_to_int\\decide(state first other)
                    Walk\\state_left_right_to_int\\nulled(state first other)
                    # a branch that is a written number beside one of a library TYPE takes it (a literal conversion, as in a sum)
                    side :size_t 1U
                    while: side < 3U
                        beside :@KernelLmx other\\type
                        if: side = 2U
                            beside := first\\type
                        if: beside != 0
                            written :int 0
                            if: Types\\arena_type_to_int\\decimal_cell(arena beside) != 0 && Walk\\state_slot_to_int\\decimal_literal(state operands + side) = 1
                                written := 1
                            if: Types\\arena_type_to_int\\real_cell(arena beside) != 0 && Walk\\state_slot_to_int\\real_literal(state operands + side) = 1
                                written := 1
                            if: Types\\arena_type_to_int\\bigint_cell(arena beside) != 0 && Walk\\state_slot_to_int\\bigint_literal(state operands + side) != 0
                                written := 1
                            if: written != 0 && side = 1U
                                first\\type := beside
                            if: written != 0 && side = 2U
                                other\\type := beside
                        side := side + 1U
                    out\\type := Walk\\state_name_left_right_to_ref_lmx\\conditional(state 0 first\\type other\\type)''', 1),
    # a place takes a conditional as it takes each branch alone
    ('''            routed_into:
                arena :@KernelArena state\\arena
                if: into = 0
                    return: 1
''', '''            routed_into:
                arena :@KernelArena state\\arena
                if: into = 0
                    return: 1
                if: %s && Walk\\state_conditional_to_ref_ref\\of(state value) != 0
                    conditional_at :@@ Walk\\state_conditional_to_ref_ref\\of(state value)
                    held :@@ (cast: (@@) ((cast: (@KernelLmx) conditional_at@))\\storage)
                    if: Walk\\state_route_into_to_int\\routed_into(state into held + 1U) = 0
                        return: 0
                    return: Walk\\state_route_into_to_int\\routed_into(state into held + 2U)
''' % library("into"), 1),
    # writing a value into a place: a conditional at a library place is written branch by branch
    ('''                if: Walk\\state_into_value_text_to_int\\c_taken(state into value text place_name place_number) != 0
                    return: -1
''', '''                if: Walk\\state_into_value_text_to_int\\c_taken(state into value text place_name place_number) != 0
                    return: -1
                if: %s && Walk\\state_conditional_to_ref_ref\\of(state value) != 0
                    state\\branch_into := into
                    return: 0
''' % library("into"), 1),
    # the writer of the conditional
    ('''                if: LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                at :size_t 0U
                while: at < 3U
                    if: at = 1U && LowerOut\\text_word_to_int\\add(text " ? ") != 0
                        return: 2
                    if: at = 2U && LowerOut\\text_word_to_int\\add(text " : ") != 0
                        return: 2
                    if: LowerOut\\text_char_to_int\\put(text '(') != 0
                        return: 2
                    part :int Walk\\state_slot_text_to_int\\node(state operands + at text)
                    if: part != 0
                        return: part
                    if: LowerOut\\text_char_to_int\\put(text ')') != 0
                        return: 2
                    at := at + 1U
''', '''                # at a place of a library TYPE, or where its own TYPE is one, each branch is written into that TYPE and only the taken one is evaluated
                branches :@KernelLmx state\\branch_into
                state\\branch_into := 0
                if: branches = 0
                    shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                    if: shown = 0
                        return: 2
                    kept_callee :@KernelLmx state\\callee
                    kept_wanted :@KernelLmx state\\wanted
                    outcome :int Walk\\state_slot_out_to_int\\type(state slot shown)
                    state\\top := state\\top - 1U
                    state\\callee := kept_callee
                    state\\wanted := kept_wanted
                    if: outcome = 0 && shown\\type != 0 && %s
                        branches := shown\\type
                if: LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                at :size_t 0U
                while: at < 3U
                    if: at = 1U && LowerOut\\text_word_to_int\\add(text " ? ") != 0
                        return: 2
                    if: at = 2U && LowerOut\\text_word_to_int\\add(text " : ") != 0
                        return: 2
                    if: LowerOut\\text_char_to_int\\put(text '(') != 0
                        return: 2
                    closes :int 0
                    if: at != 0U && branches != 0
                        closes := Walk\\state_into_value_text_to_int\\opening(state branches operands + at text 0 0)
                        if: closes < 0
                            return: 2
                    part :int Walk\\state_slot_text_to_int\\node(state operands + at text)
                    if: part != 0
                        return: part
                    while: closes > 0
                        if: LowerOut\\text_char_to_int\\put(text ')') != 0
                            return: 2
                        closes := closes - 1
                    if: LowerOut\\text_char_to_int\\put(text ')') != 0
                        return: 2
                    at := at + 1U
''' % library("shown\\type"), 1),
])

edit("operations.lm2", [(
    '''                answer\\common := CommonTable\\arena_left_right_to_ref_lmx\\find(arena left right)
                if: Types\\arena_type_to_int\\decimal_cell(arena left) != 0 || Types\\arena_type_to_int\\decimal_cell(arena right) != 0
                    answer\\rule := "no row of the conversion table for these TYPEs: decimal"
                    if: answer\\common = 0
                        answer\\rule := "there is no common TYPE for these two: decimal and"
                        if: Types\\arena_type_to_int\\decimal_cell(arena left) != 0
                            answer\\other := Types\\arena_type_to_ref_lmx\\system_name(arena right)
                        else:
                            answer\\other := Types\\arena_type_to_ref_lmx\\system_name(arena left)
                        return: 1
                    return: 2
''', '''                answer\\common := CommonTable\\arena_left_right_to_ref_lmx\\find(arena left right)
                if: %s || %s
                    if: answer\\common = 0
                        answer\\rule := "there is no common TYPE for these two: decimal and"
                        if: Types\\arena_type_to_int\\bigint_cell(arena left) != 0 || Types\\arena_type_to_int\\bigint_cell(arena right) != 0
                            answer\\rule := "there is no common TYPE for these two: bigint and"
                        if: Types\\arena_type_to_int\\real_cell(arena left) != 0 || Types\\arena_type_to_int\\real_cell(arena right) != 0
                            answer\\rule := "there is no common TYPE for these two: real and"
                        if: %s
                            answer\\other := Types\\arena_type_to_ref_lmx\\system_name(arena right)
                        else:
                            answer\\other := Types\\arena_type_to_ref_lmx\\system_name(arena left)
                        return: 1
                    answer\\rule := "a conditional of a library number is of the common TYPE of the table of pairs"
                    answer\\result := answer\\common
                    return: 0
''' % (library("left"), library("right"), library("left")), 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a conditional with a library number")
