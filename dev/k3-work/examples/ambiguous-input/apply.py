#!/usr/bin/env python3
# ambiguous-input (examples, 25 December 2026; over fd4d6a9c3 with nine/block-auto-type, group-pointer and lexical-deep, applied first). `read(x := 5)`, where the group declares two inputs `x`, is refused: «the receiving name is
# ambiguous» (LMX_semantics 7.2.1); the interpreter gave the value of the first one, silently. Usage: apply.py KERNELFOLDER
import pathlib, sys

where = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
text = open(where, newline="").read()

def lay(old, new):
    global text
    assert text.count(old) == 1, (old, text.count(old))
    text = text.replace(old, new)

lay("""                    if: target@ = inputs
                        return: Interpreter\\state_rule_to_int\\refuse(state "the call names an input the method does not have")
""", """                    if: target@ = inputs
                        return: Interpreter\\state_rule_to_int\\refuse(state "the call names an input the method does not have")
                    if: Interpreter\\state_group_holder_label_times_to_size_t\\counted(state group group label) > 1U
                        return: Interpreter\\state_rule_to_int\\refuse(state "the name is declared more than once at this level; write (i)name")
""")

lay("""        state_group_holder_label_seen_to_int:
""", """        # how many inputs named label the cells of holder declare, counted as state_group_holder_label_seen_to_int meets them: the labels of the level, not the
        # places of C (`T: a b a` declares `a` twice)
        state_group_holder_label_times_to_size_t:
            state :@InterpreterState
            group :@KernelLmx
            holder :@KernelLmx
            label :@KernelLmx
            return: size_t
            counted:
                arena :@KernelArena state\\arena
                places :@@ (cast: (@@) holder\\storage)
                times :size_t 0U
                over :size_t 0U
                while: over < length(holder)
                    modified :@KernelLmx Interpreter\\state_block_to_ref_lmx\\modified(state places + over)
                    if: modified != 0
                        times := times + Interpreter\\state_group_holder_label_times_to_size_t\\counted(state group modified label)
                    else:
                        if: Builder\\list_place_to_int\\cell(state\\list places + over) = Builder\\cells\\declaration
                            if: Interpreter\\state_group_label_marker_to_int\\is_type(state group Names\\arena_slot\\lookup(arena places + over)) = 0 && Names\\arena_slot\\lookup(arena places + over) = label
                                times := times + 1U
                            ---
                        else:
                            body :@KernelLmx Interpreter\\state_block_to_ref_lmx\\body(state places + over)
                            if: body = 0 && Printer\\arena_place\\field(arena places + over) = Printer\\field\\frame && Interpreter\\state_group_label_marker_to_int\\is_type(state group Names\\arena_slot\\lookup(arena places + over)) != 0
                                body := (cast: (@KernelLmx) (places + over)@)
                            if: body != 0
                                names_of :@@ (cast: (@@) body\\storage)
                                in_it :size_t 0U
                                while: in_it < length(body)
                                    if: Interpreter\\state_block_to_ref_lmx\\named(state names_of + in_it) = label
                                        times := times + 1U
                                    in_it := in_it + 1U
                                ---
                            ---
                        ---
                    over := over + 1U
                return: times
        ---
        state_group_holder_label_seen_to_int:
""")
open(where, "w", newline="").write(text)
