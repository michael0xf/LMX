#!/usr/bin/env python3
# COPIED-METHOD-ROW-20261227 (fable_pc; opus, 27 December), job 2: a general entry (its signature has an input of TYPE @KernelLmx, `lexical`) is handed the
# OWNER of the method in it — the `parent` of the method's Structure in its own arena — and takes it as lm0_graph. Its climb to the top and its way down by
# the numbers of the program's root go; its hidden places and the mark of its call are written from the owner, as the method's own body is. An entry whose
# signature says nothing of the graph (the running Thread has it) stays as it was. To lay ONLY together with the callers that hand the owner (mac: by_row;
# `carried` without the test of bit 1). usage: python3 -I apply_entry_owner.py TREE (over join228)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/walk.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


# the signature is read before anything is written: whether the entry is handed the owner decides from where its places and its call are written
once('''                # a sink of the unit begins with the line of its module, which the assembly writes once for all the groups of the module
                # the pointer to the graph of an entry is the root: it is written from the root, so that the mark of its call hands the method its owner
                state\\group := 0
''', '''                # a sink of the unit begins with the line of its module, which the assembly writes once for all the groups of the module
                # THE POINTER TO THE GRAPH of a general entry is its `lexical`, the input of the TYPE @KernelLmx, in which the caller hands the OWNER of the method
                signature_text :@LowerText LowerOut\\to_ref_text\\new()
                if: signature_text = 0 || Walk\\state_holder_text_to_int\\signature(state group signature_text 0U) != 0
                    return: 2
                size_t: line := 0U, line_at := 0U, lexical_line := 1000U
                while: line_at < signature_text\\used
                    stop :size_t line_at
                    while: stop < signature_text\\used && signature_text\\bytes[stop] != '\\n'
                        stop := stop + 1U
                    if: lexical_line = 1000U && stop - line_at = 11U && Memory\\left_right_count\\compare(signature_text\\bytes + line_at ":@KernelLmx" 11U) = 0
                        lexical_line := line
                    line := line + 1U
                    line_at := stop + 1U
                LowerOut\\text_to_int\\release(signature_text)
                if: Walk\\state_entry_to_int\\shaped(state method) = 0
                    lexical_line := 1000U
                # an entry that is handed the owner is written from it; any other from the root, and the mark of its call hands the method its owner
                handed :@KernelLmx 0
                if: lexical_line != 1000U
                    handed := group
                state\\group := handed
''')
once('''                state\\callee := method
                state\\group := 0
                state\\method := method
                state\\list := method
                state\\want_at := count
''', '''                state\\callee := method
                state\\group := handed
                state\\method := method
                state\\list := method
                state\\want_at := count
''')
once('''                # THE POINTER TO THE GRAPH of an entry is reached from its `lexical`, the input of the TYPE @KernelLmx: the top of its chain of parents
                signature_text :@LowerText LowerOut\\to_ref_text\\new()
                if: signature_text = 0 || Walk\\state_holder_text_to_int\\signature(state group signature_text 0U) != 0
                    return: 2
                size_t: line := 0U, line_at := 0U, lexical_line := 1000U
                while: line_at < signature_text\\used
                    stop :size_t line_at
                    while: stop < signature_text\\used && signature_text\\bytes[stop] != '\\n'
                        stop := stop + 1U
                    if: lexical_line = 1000U && stop - line_at = 11U && Memory\\left_right_count\\compare(signature_text\\bytes + line_at ":@KernelLmx" 11U) = 0
                        lexical_line := line
                    line := line + 1U
                    line_at := stop + 1U
                LowerOut\\text_to_int\\release(signature_text)
''', '')
once('''                if: Walk\\state_entry_to_int\\shaped(state method) = 0
                    lexical_line := 1000U
                    state\\callee := Walk\\state_text_text_text_to_ref_lmx\\library(state "Calls" "method_to_ref_lmx" "running")
''', '''                if: Walk\\state_entry_to_int\\shaped(state method) = 0
                    state\\callee := Walk\\state_text_text_text_to_ref_lmx\\library(state "Calls" "method_to_ref_lmx" "running")
''')
once('''                    # the entry is written from the root (`state\\group` is 0 in it): its reads and the mark of its call go from there, and the mark hands the method its owner
                    # a method of the kernel is taken from the product's graph: its numbers are of that graph, and `lexical` may be of another
                    of_kernel :int Walk\\arena_node_to_int\\of_kernel(state\\arena state\\method)
                    state\\callee := Walk\\state_text_text_text_to_ref_lmx\\library(state "Calls" "lexical_graph" "root")
                    if: of_kernel != 0
                        state\\callee := Walk\\state_text_text_text_to_ref_lmx\\library(state "Calls" "product_graph" "root")
                    if: state\\callee = 0
                        return: Walk\\state_form_to_int\\note(state "entry_lexical" "The lexical entry of a block call is not written yet.")
                    if: LowerOut\\text_word_to_int\\add(made "    lm0_graph :@KernelLmx ") != 0 || Walk\\state_slot_text_to_int\\named_path(state 0 made) != 0 || LowerOut\\text_char_to_int\\put(made '(') != 0 || (lexical_prefix != 0 && LowerOut\\text_word_to_int\\add(made "lm_in_") != 0) || LowerOut\\text_lmx_to_int\\add(made lexical_name) != 0 || LowerOut\\text_word_to_int\\add(made ")\\n") != 0
''', '''                    # the caller hands the owner: nothing is climbed and nothing is read from a root
                    if: LowerOut\\text_word_to_int\\add(made "    lm0_graph :@KernelLmx ") != 0 || (lexical_prefix != 0 && LowerOut\\text_word_to_int\\add(made "lm_in_") != 0) || LowerOut\\text_lmx_to_int\\add(made lexical_name) != 0 || LowerOut\\text_char_to_int\\put(made '\\n') != 0
''')
p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied entry owner")
