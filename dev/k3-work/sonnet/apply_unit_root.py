#!/usr/bin/env python3
# LAID in 228 by opus (27 December, 22:31). apply_unit_program_graph.py goes over it.
# Item 36, sys.translate (opus, 27 December): the unit asked for the root of a kernel place — `Thread\item_to_ref_lmx\graph(Thread\ref_lmx\current())` — at the
# place of the read, so after Thread\item\make_current(other) it read in the other Thread's graph, past its end (t_interpreter_turns_hold, in 227 too). The root
# is now taken once, at the head of the method (the local lm_root), as a compiled method takes lm0_graph.
# usage: python3 -I apply_unit_root.py TREE (over join228)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/walk.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")

old = '''                state\\owner_marking := 1
                state\\callee := graph_call
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                state\\callee := current_call
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "())") != 0
                    return: 2
                state\\callee := kept_callee
                state\\owner_marking := kept_marking
                state\\bind_callee := kept_bound
                state\\want_name := kept_want
                state\\wanted := kept_wanted
                state\\reached_number := kept_reached
                return: 0
'''
new = '''                # a unit of sys.translate takes this root once, at the head of the method: the program may switch the Thread before the place is read
                target :@LowerText text
                if: state\\protos != 0 && state\\method != 0
                    if: state\\heads = 0
                        state\\heads := LowerOut\\to_ref_text\\new()
                    if: state\\heads = 0
                        return: 2
                    line :@char "    lm_root :@KernelLmx "
                    size :size_t Memory\\text\\measure(line)
                    seen :int 0
                    at :size_t 0U
                    while: seen = 0 && at + size <= state\\heads\\used
                        if: Memory\\left_right_count\\compare(state\\heads\\bytes + at line size) = 0
                            seen := 1
                        at := at + 1U
                    if: seen != 0
                        if: LowerOut\\text_word_to_int\\add(text "lm_root") != 0
                            return: 2
                        return: 0
                    if: LowerOut\\text_word_to_int\\add(state\\heads line) != 0
                        return: 2
                    target := state\\heads
                state\\owner_marking := 1
                state\\callee := graph_call
                if: Walk\\state_slot_text_to_int\\named_path(state 0 target) != 0 || LowerOut\\text_char_to_int\\put(target '(') != 0
                    return: 2
                state\\callee := current_call
                if: Walk\\state_slot_text_to_int\\named_path(state 0 target) != 0 || LowerOut\\text_word_to_int\\add(target "())") != 0
                    return: 2
                state\\callee := kept_callee
                state\\owner_marking := kept_marking
                state\\bind_callee := kept_bound
                state\\want_name := kept_want
                state\\wanted := kept_wanted
                state\\reached_number := kept_reached
                if: target != text
                    if: LowerOut\\text_char_to_int\\put(target '\\n') != 0 || LowerOut\\text_word_to_int\\add(text "lm_root") != 0
                        return: 2
                return: 0
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied unit root")
