# apply_222.py (haiku): the changes of kernel 222 as anchored blocks: (1) the bare-@ head decision in walk.lm2; (2) the one counter of the literal serial (lm_v) in walk.lm2; (3) a step's second operand has no C brackets (l1_emit_expr.lm2).
# Usage: python apply_222.py PATH/TO/lmx-dev/kernel-3/kernel   (the folder holding walk.lm2 and l1_emit_expr.lm2)
# Each old block must occur once; a re-run on an applied folder reports it and changes nothing. Anchored by text, not by line numbers.
import os, sys

WALK = [
    ("                else:\n                    outcome := Walk\\state_slot_out_to_int\\start(state operands base)\n                    out\\container := base\\container\n                # the steps `graph` of this path, and whether one of them is read in a record that holds the running root, or in one not known (state_read_to_int)\n                graph_steps :int 0\n                graph_held :int 0",
     "                else:\n                    outcome := Walk\\state_slot_out_to_int\\start(state operands base)\n                    out\\container := base\\container\n                # a step through a bare `@` head (LMX_semantics 9, 11.3): the head's place is an input (K1, 15) or a declaration whose written value holds a sys operation (K2, 15); the step's own refusal (11) stands for the rest\n                if: outcome = 0 && length(holder) > 1U && state\\pathtype = Types\\arena_to_ref_lmx\\pointer(arena)\n                    head_kind :int 0\n                    head_met :c.NameHit sys.c\\zero(c.NameHit)\n                    head_met\\level := 2\n                    kept_head_wanted :@KernelLmx state\\wanted\n                    kept_head_found :@KernelLmx state\\found\n                    state\\wanted := Names\\arena_slot\\lookup(arena operands)\n                    state\\found := 0\n                    if: Walk\\state_into_to_int\\find(state @head_met) = 1 && head_met\\cell != 0\n                        head_kind := Walk\\state_bare_step_to_int\\kind(state head_met\\cell)\n                    state\\wanted := kept_head_wanted\n                    state\\found := kept_head_found\n                    if: head_kind = 1\n                        return: Walk\\state_form_to_int\\note(state \"a field read through a bare pointer, whose Structure is not named at the place, is not written yet\" 0)\n                    if: head_kind = 2\n                        return: Walk\\state_form_to_int\\note(state \"the sys operations are not written in this slice\" 0)\n                # the steps `graph` of this path, and whether one of them is read in a record that holds the running root, or in one not known (state_read_to_int)\n                graph_steps :int 0\n                graph_held :int 0"),
    ("                out\\path_cell := met\\cell\n                out\\path_owner := met\\owner\n                out\\container := 0\n                return: 0\n        ---\n        state_step_out_to_int:",
     "                out\\path_cell := met\\cell\n                out\\path_owner := met\\owner\n                out\\container := 0\n                return: 0\n        ---\n        # the kind of the place a bare `@` head names: 2 where a declaration's cell is a sys operation (its written value is one: not written yet, 15); 1 where it is an input (a record with no value, or a declaration with no value: its Structure the call gives, LMX_semantics 9); 0 otherwise\n        state_bare_step_to_int:\n            state :@WalkState\n            cell :@@\n            return: int\n            kind:\n                arena :@KernelArena state\\arena\n                if: cell = 0\n                    return: 0\n                field :int Printer\\arena_place\\field(arena cell)\n                if: field = Printer\\field\\record\n                    written_as :@KernelTypeFields (cast: (@KernelTypeFields) Records\\value\\type_of((cast: (@byte) cell@))\\storage)\n                    if: written_as\\family != Types\\arena_to_ref_lmx\\absent_size(arena)\n                        return: 0\n                    return: 1\n                if: field = Printer\\field\\declaration\n                    held :@KernelLmx (cast: (@KernelLmx) cell@)\n                    kids :@@ (cast: (@@) held\\storage)\n                    at :size_t 0U\n                    while: at < length(held)\n                        if: Walk\\state_slot_to_int\\sys_inside(state kids + at) != 0\n                            return: 2\n                        at := at + 1U\n                    if: length(held) < 2U\n                        return: 1\n                return: 0\n        ---\n        state_step_out_to_int:"),
    ("                name_text :@LowerText LowerOut\\to_ref_text\\new()\n                if: name_text = 0\n                    return: 2\n                state\\held_serial := state\\held_serial + 1U\n                serial :size_t state\\held_serial\n                if: LowerOut\\text_word_to_int\\add(name_text \"lm_v\") != 0 || LowerOut\\text_number_to_int\\write(name_text serial) != 0\n                    LowerOut\\text_to_int\\release(name_text)\n                    return: 2",
     "                name_text :@LowerText LowerOut\\to_ref_text\\new()\n                if: name_text = 0\n                    return: 2\n                state\\array_serial := state\\array_serial + 1U\n                serial :size_t state\\array_serial\n                state\\held_serial := serial\n                if: LowerOut\\text_word_to_int\\add(name_text \"lm_v\") != 0 || LowerOut\\text_number_to_int\\write(name_text serial) != 0\n                    LowerOut\\text_to_int\\release(name_text)\n                    return: 2"),
]

EMIT_MARK = "# the second operand of a step is a postfix chain"
EMIT_OLD = "                    if: parent\\kind = 6 || parent\\kind = 5\n                        nested := 1\n"
EMIT_NEW = "                    if: parent\\kind = 6 || parent\\kind = 5\n                        nested := 1\n                    # the second operand of a step is a postfix chain (a path element, an index, a dereference): C reads `p->x[i]` as `(p->x)[i]`, so it has no brackets; the index of a step belongs to the step (LMX_grammar: `name[index]` takes the element of what the last step names)\n                    if: parent\\kind = 6 && parent\\mode = 5 && parent\\operands >= 1U\n                        nested := 0\n"

def apply_blocks(path, pairs, tag):
    text = open(path, encoding='utf-8', newline='').read()
    done = 0
    for number, (old, new) in enumerate(pairs, 1):
        if text.count(new) == 1 and text.count(old) == 0:
            done += 1
            continue
        count = text.count(old)
        assert count == 1, f'{tag} block {number}: old text occurs {count} times, expected 1'
        text = text.replace(old, new)
        print(f'{tag} block {number}: applied')
    if done == len(pairs):
        print(f'{tag}: already applied; nothing changed')
    else:
        open(path, 'w', encoding='utf-8', newline='').write(text)
        print(f'{tag}: written', path)

def apply_emit(path):
    text = open(path, encoding='utf-8', newline='').read()
    if EMIT_MARK in text:
        print('emit: already applied; nothing changed')
        return
    count = text.count(EMIT_OLD)
    assert count == 1, f'emit: old text occurs {count} times, expected 1'
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(EMIT_OLD, EMIT_NEW))
    print('emit: applied; written', path)

kernel = sys.argv[1]
apply_blocks(os.path.join(kernel, 'walk.lm2'), WALK, 'walk')
apply_emit(os.path.join(kernel, 'l1_emit_expr.lm2'))
