#!/usr/bin/env python3
# apply_occ.py (mac-haiku, 26 December 2026): item 10 on the kernel of 34ffc4039 (BASE), both roads, one patch.
#  walk.lm2: place: opens to a composite occurrence `(i)name` where its reading selects a local (chosen_occurrence's own question);
#            state_name_to_int_const's test moves to one method, state_met_to_int_const, asked by the binding that was selected;
#            a composite occurrence written by name under the statement path asks the same method through state_slot_to_int_const.
#  interpreter.lm2: a composite cell asks the same walk question (state_slot_to_int_const) for the binding it selects, in the same gate.
# Usage: python3 apply_occ.py KERNEL_DIR. Every anchor must match exactly once; nothing is written unless all of them match.
import pathlib, sys

kernel = pathlib.Path(sys.argv[1])
walk = kernel / "walk.lm2"
interp = kernel / "interpreter.lm2"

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
'''),
    (r'''                            return: Walk\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                        each_named := each_named + 1U
''', r'''                            return: Walk\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                        # a composite occurrence written by name asks the binding it selects the same question (one method, state_met_to_int_const)
                        if: Printer\arena_place\field(arena written + each_named) = Printer\field\composite && Walk\state_slot_to_int_const\bound(state written + each_named) != 0
                            return: Walk\state_rule_to_int\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                        each_named := each_named + 1U
'''),
]

INTERP = [
    (r'''            bound:
                if: Printer\arena_place\field(state\arena cell) != Printer\field\atom
                    return: 0
''', r'''            bound:
                if: Printer\arena_place\field(state\arena cell) != Printer\field\atom && Printer\arena_place\field(state\arena cell) != Printer\field\composite
                    return: 0
'''),
    (r'''                if: here != 0 && state\frame != 0 && state\running_block != 0
''', r'''                if: here != 0 && state\frame != 0 && state\running_block != 0 && Printer\arena_place\field(state\arena cell) = Printer\field\atom
'''),
    (r'''                answer :int Walk\state_name_to_int_const\bound(walking Names\arena_slot\lookup(state\arena cell))
''', r'''                answer :int 0
                if: Printer\arena_place\field(state\arena cell) = Printer\field\atom
                    answer := Walk\state_name_to_int_const\bound(walking Names\arena_slot\lookup(state\arena cell))
                if: Printer\arena_place\field(state\arena cell) = Printer\field\composite
                    answer := Walk\state_slot_to_int_const\bound(walking cell)
'''),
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
