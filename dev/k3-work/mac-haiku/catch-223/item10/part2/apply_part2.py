#!/usr/bin/env python3
# apply_part2.py KERNEL (mac-haiku, 26 December 2026): part 2 on top of the part-1 tree (clean a705e6c4e + apply_occ2.py). Applies, in this order,
# the exact replacements that turn the part-1 walk.lm2 and interpreter.lm2 into those of the part-2 tree (clean + apply_occ3.py + apply_occ4.py
# + apply_occ5.py). Each old text must occur exactly once at the moment it is applied, or the script stops and writes nothing.
import pathlib, sys

kernel = pathlib.Path(sys.argv[1])
WALK = [
    ('                            if: Walk\\state_slot_const_written\\const_written(state (cast: (@@) holder\\storage)) != 0\n                                outcome := Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")',
     '                            if: Walk\\state_slot_const_written\\const_written(state (cast: (@@) holder\\storage)) != 0\n                                const_number :size_t 0U\n                                const_name :@KernelLmx 0\n                                if: Walk\\state_slot_number_to_int\\parsed(state (cast: (@@) holder\\storage) @const_number @const_name) != 0\n                                    state\\wanted := const_name\n                                outcome := Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")'),
    ('                                if: Walk\\state_slot_const_written\\const_written(state (cast: (@@) holder\\storage)) != 0\n                                    outcome := Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")',
     '                                if: Walk\\state_slot_const_written\\const_written(state (cast: (@@) holder\\storage)) != 0\n                                    const_number :size_t 0U\n                                    const_name :@KernelLmx 0\n                                    if: Walk\\state_slot_number_to_int\\parsed(state (cast: (@@) holder\\storage) @const_number @const_name) != 0\n                                        state\\wanted := const_name\n                                    outcome := Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")'),
    ('                                if: Walk\\state_slot_const_written\\const_written(state operands) != 0\n                                    outcome := Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")',
     '                                if: Walk\\state_slot_const_written\\const_written(state operands) != 0\n                                    const_number :size_t 0U\n                                    const_name :@KernelLmx 0\n                                    if: Walk\\state_slot_number_to_int\\parsed(state operands @const_number @const_name) != 0\n                                        state\\wanted := const_name\n                                    outcome := Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")'),
    ('                        if: Walk\\state_slot_const_written\\const_written(state written + each_named) != 0\n                            return: Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")',
     '                        if: Walk\\state_slot_const_written\\const_written(state written + each_named) != 0\n                            const_number :size_t 0U\n                            const_name :@KernelLmx 0\n                            if: Walk\\state_slot_number_to_int\\parsed(state written + each_named @const_number @const_name) != 0\n                                state\\wanted := const_name\n                            return: Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")'),
]
INTERP = [
    ('                here :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(state\\arena cell))\n                if: here != 0 && state\\frame != 0 && state\\running_block != 0 && Printer\\arena_place\\field(state\\arena cell) = Printer\\field\\atom',
     "                here :@@ 0\n                if: Printer\\arena_place\\field(state\\arena cell) = Printer\\field\\atom\n                    here := Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(state\\arena cell))\n                # a composite `(i)name` stands in the runtime occurrence that its read selects (occurred's own question, state_name_index_to_ref_ref);\n                # the same frame test follows, so a const block that the method runs is seen for an occurrence as it is for a bare name\n                walking_here :@WalkState 0\n                occurrence_number :size_t 0U\n                occurrence_name :@KernelLmx 0\n                if: Printer\\arena_place\\field(state\\arena cell) = Printer\\field\\composite\n                    walking_here := Interpreter\\state_to_ref_WalkState\\asked(state)\n                    if: walking_here != 0 && Walk\\state_slot_number_to_int\\parsed(walking_here cell @occurrence_number @occurrence_name) != 0\n                        here := Interpreter\\state_name_index_to_ref_ref\\occurrence(state occurrence_name (cast: (size_t) occurrence_number))\n                if: here != 0 && state\\frame != 0 && state\\running_block != 0"),
]

def apply(path, pairs):
    text = path.read_text(encoding="utf-8")
    for n, (old, new) in enumerate(pairs, start=1):
        found = text.count(old)
        if found != 1:
            sys.exit(f"{path.name}: replacement {n} occurs {found} times, expected 1; nothing written")
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8")
    return len(pairs)

w = apply(kernel / "walk.lm2", WALK)
i = apply(kernel / "interpreter.lm2", INTERP)
print(f"applied: walk.lm2 {w} replacements, interpreter.lm2 {i} replacements")
