#!/usr/bin/env python3
# apply_occ3.py (mac-haiku, 26 December 2026): item 10 on the kernel of 34ffc4039 (BASE), third version: the second version plus the runtime
# frame test for a composite occurrence in the interpreter (part 2 of item 10): the occurrence is the runtime slot its read selects.
#  walk.lm2: place: opens to a composite occurrence `(i)name` where its reading selects a local (chosen_occurrence's own question);
#            state_met_to_int_const: one method asked by the binding a name or an occurrence selects;
#            state_slot_to_int_const: the occurrence a composite selects, asked by that method;
#            state_slot_const_written: the one question every writing road asks (the statement, the suffix, the prefix and the infix operators),
#            for a bare name, a composite, and a group that wraps either (the leaf of the grouping).
#  interpreter.lm2: a composite cell asks the same walk question (state_slot_to_int_const) for the binding it selects, in the same gate.
# Usage: python3 apply_occ2.py KERNEL_DIR. Every anchor must match exactly once; nothing is written unless all of them match.
import pathlib, sys

kernel = pathlib.Path(sys.argv[1])
walk = kernel / "walk.lm2"
interp = kernel / "interpreter.lm2"
REFUSE = 'the binding is const: nothing writes it by name (LMX_semantics :1648)'

WALK = [
    (r'''                if: field != Printer\field\frame && field != Printer\field\square
                    return: 0
                name :@KernelLmx Names\arena_slot\lookup(arena unwrapped)
''', r'''                # a composite occurrence `(i)name` is a place where it selects a local, the question its reading asks (chosen_occurrence; LMX_semantics :2275)
                if: field = Printer\field\composite
                    chosen :c.NameHit sys.c\zero(c.NameHit)
                    asked_here :int Walk\state_slot_into_to_int\occurrence(state unwrapped @chosen)
                    return: (cast: (int) (asked_here = 1 || asked_here = 4 || asked_here = 5))
                if: field != Printer\field\frame && field != Printer\field\square
                    return: 0
                name :@KernelLmx Names\arena_slot\lookup(arena unwrapped)
'''),
    (r'''                if: (found != 1 && found != 2) || met\owner = 0
                    return: 0
                label :@KernelLmx Names\arena_address\lookup(arena (cast: (@) met\owner))
                return: (cast: (int) (label != 0 && Printer\arena_name_word\equals(arena label "const") != 0))
''', r'''                if: found != 1 && found != 2
                    return: 0
                return: Walk\state_met_to_int_const\bound(state @met)
        ---
        # the question of const asked by the binding that a name or an occurrence selects (met): 1 where it stands in a `const:` block (LMX_semantics :1648, :1653)
        state_met_to_int_const:
            state :@WalkState
            met :@NameHit
            return: int
            bound:
                if: met\owner = 0
                    return: 0
                arena :@KernelArena state\arena
                label :@KernelLmx Names\arena_address\lookup(arena (cast: (@) met\owner))
                return: (cast: (int) (label != 0 && Printer\arena_name_word\equals(arena label "const") != 0))
        ---
        # a composite occurrence `(i)name` written by name: 1 where the binding it selects stands in a `const:` block, the same question a bare name asks
        state_slot_to_int_const:
            state :@WalkState
            slot :@@
            return: int
            bound:
                kept :@KernelLmx state\wanted
                chosen :c.NameHit sys.c\zero(c.NameHit)
                asked :int Walk\state_slot_into_to_int\occurrence(state slot @chosen)
                state\wanted := kept
                if: asked != 1 && asked != 4 && asked != 5
                    return: 0
                return: Walk\state_met_to_int_const\bound(state @chosen)
        ---
        # whether a write at slot stands on a const binding: a bare name or a composite, or a group wrapping one (its leaf); the one question each road that writes asks
        state_slot_const_written:
            state :@WalkState
            slot :@@
            return: int
            const_written:
                arena :@KernelArena state\arena
                leaf :@@ Walk\state_grouped_to_ref_ref\left(state slot)
                if: Printer\arena_place\field(arena leaf) = Printer\field\atom
                    return: Walk\state_name_to_int_const\bound(state Names\arena_slot\lookup(arena leaf))
                if: Printer\arena_place\field(arena leaf) = Printer\field\composite
                    return: Walk\state_slot_to_int_const\bound(state leaf)
                return: 0
'''),
    (r'''                            return: Walk\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                        each_named := each_named + 1U
''', r'''                            return: Walk\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                        # a composite occurrence, or a group that wraps one, written by name: the same question (state_slot_const_written)
                        if: Walk\state_slot_const_written\const_written(state written + each_named) != 0
                            return: Walk\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                        each_named := each_named + 1U
'''),
    (r'''                        state\rule := "the operand of ++ and -- after it is a place (CORE 5; C99 6.5.2.4)"
''', r'''                        state\rule := "the operand of ++ and -- after it is a place (CORE 5; C99 6.5.2.4)"
                    # the suffix operand under const: the same question as the statement road (state_slot_const_written)
                    if: kind = Operations\kinds\increment
                        if: Walk\state_slot_to_int\place(state (cast: (@@) holder\storage)) != 0
                            if: Walk\state_slot_const_written\const_written(state (cast: (@@) holder\storage)) != 0
                                outcome := Walk\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
'''),
    (r'''                        state\rule := "the operand of @ before it and of ++ and -- is a place (CORE 5: an operation consumes each occurrence as a value or a place by its contract; C99 6.5.2.4, 6.5.3.1, 6.5.3.2)"
''', r'''                        state\rule := "the operand of @ before it and of ++ and -- is a place (CORE 5: an operation consumes each occurrence as a value or a place by its contract; C99 6.5.2.4, 6.5.3.1, 6.5.3.2)"
                    # the prefix operand under const: the same question as the statement road (state_slot_const_written)
                    if: kind = Operations\kinds\increment
                        if: outcome = 0
                            if: Walk\state_slot_to_int\place(state (cast: (@@) holder\storage)) != 0
                                if: Walk\state_slot_const_written\const_written(state (cast: (@@) holder\storage)) != 0
                                    outcome := Walk\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
'''),
    (r'''                    if: kind = Operations\kinds\assignment && Walk\state_slot_to_int\place(state operands) = 0
                        out\type := 0
                        state\rule := "the left side of an assignment is a place (E8; CORE 5: an operation consumes each occurrence as a value, a place or an unevaluated expression by its contract; C99 6.5.16)"
''', r'''                    if: kind = Operations\kinds\assignment && Walk\state_slot_to_int\place(state operands) = 0
                        out\type := 0
                        state\rule := "the left side of an assignment is a place (E8; CORE 5: an operation consumes each occurrence as a value, a place or an unevaluated expression by its contract; C99 6.5.16)"
                    # an assignment inside an expression under const: the same question as the statement road (state_slot_const_written)
                    if: outcome = 0
                        if: kind = Operations\kinds\assignment
                            if: Walk\state_slot_to_int\place(state operands) != 0
                                if: Walk\state_slot_const_written\const_written(state operands) != 0
                                    outcome := Walk\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
'''),
]

INTERP = [
    (r"""            bound:
                if: Printer\arena_place\field(state\arena cell) != Printer\field\atom
                    return: 0
""", r"""            bound:
                if: Printer\arena_place\field(state\arena cell) != Printer\field\atom && Printer\arena_place\field(state\arena cell) != Printer\field\composite
                    return: 0
"""),
    (r"""                here :@@ Interpreter\state_name_to_ref_ref\visible(state Names\arena_slot\lookup(state\arena cell))
""", r"""                here :@@ 0
                if: Printer\arena_place\field(state\arena cell) = Printer\field\atom
                    here := Interpreter\state_name_to_ref_ref\visible(state Names\arena_slot\lookup(state\arena cell))
                # a composite `(i)name` stands in the runtime occurrence that its read selects (occurred's own question, state_name_index_to_ref_ref);
                # the same frame test follows, so a const block that the method runs is seen for an occurrence as it is for a bare name
                walking_here :@WalkState 0
                occurrence_number :size_t 0U
                occurrence_name :@KernelLmx 0
                if: Printer\arena_place\field(state\arena cell) = Printer\field\composite
                    walking_here := Interpreter\state_to_ref_WalkState\asked(state)
                    if: walking_here != 0 && Walk\state_slot_number_to_int\parsed(walking_here cell @occurrence_number @occurrence_name) != 0
                        here := Interpreter\state_name_index_to_ref_ref\occurrence(state occurrence_name (cast: (size_t) occurrence_number))
"""),
    (r"""                answer :int Walk\state_name_to_int_const\bound(walking Names\arena_slot\lookup(state\arena cell))
""", r"""                answer :int 0
                if: Printer\arena_place\field(state\arena cell) = Printer\field\atom
                    answer := Walk\state_name_to_int_const\bound(walking Names\arena_slot\lookup(state\arena cell))
                if: Printer\arena_place\field(state\arena cell) = Printer\field\composite
                    answer := Walk\state_slot_to_int_const\bound(walking cell)
"""),
]

def patch(path, edits):
    text = path.read_text(encoding="utf-8")
    for old, new in edits:
        n = text.count(old)
        if n != 1:
            sys.exit(f"REFUSED: {path.name}: an anchor matches {n} times, nothing is written")
        text = text.replace(old, new, 1)
    return text

walk_text = patch(walk, WALK)
interp_text = patch(interp, INTERP)
walk.write_text(walk_text, encoding="utf-8")
interp.write_text(interp_text, encoding="utf-8")
print(f"applied: walk.lm2 {len(WALK)} edits, interpreter.lm2 {len(INTERP)} edits")
