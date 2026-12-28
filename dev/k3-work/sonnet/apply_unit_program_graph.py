#!/usr/bin/env python3
# COPIED-METHOD-ROW-20261227, section 7 (opus, by fable_pc, 27 December): a unit of sys.translate takes the kernel's base from the arena of the Thread that runs
# it — `arena\program_graph`, read by `Calls\product_graph\root`, which falls back to the top of the chain it is given — and never from graph(current()) alone.
# In the root's Thread the two are the same address. usage: python3 -I apply_unit_program_graph.py TREE (over join228, which holds apply_unit_root)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/walk.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


once('''                current_call :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Thread" "ref_lmx" "current")
                state\\method := kept_method
                if: graph_call = 0 || current_call = 0
''', '''                current_call :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Thread" "ref_lmx" "current")
                base_call :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Calls" "product_graph" "root")
                state\\method := kept_method
                if: graph_call = 0 || current_call = 0 || base_call = 0
''')
once('''                state\\owner_marking := 1
                state\\callee := graph_call
                if: Walk\\state_slot_text_to_int\\named_path(state 0 target) != 0 || LowerOut\\text_char_to_int\\put(target '(') != 0
''', '''                state\\owner_marking := 1
                # the unit's head: the program's graph of the arena of the running Thread; the running graph is only what it falls back to
                if: target != text
                    state\\callee := base_call
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 target) != 0 || LowerOut\\text_char_to_int\\put(target '(') != 0
                        return: 2
                state\\callee := graph_call
                if: Walk\\state_slot_text_to_int\\named_path(state 0 target) != 0 || LowerOut\\text_char_to_int\\put(target '(') != 0
''')
once('''                if: target != text
                    if: LowerOut\\text_char_to_int\\put(target '\\n') != 0 || LowerOut\\text_word_to_int\\add(text "lm_root") != 0
''', '''                if: target != text
                    if: LowerOut\\text_char_to_int\\put(target ')') != 0 || LowerOut\\text_char_to_int\\put(target '\\n') != 0 || LowerOut\\text_word_to_int\\add(text "lm_root") != 0
''')
p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied unit program graph")
