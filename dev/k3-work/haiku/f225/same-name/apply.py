# apply.py (f225 same-name, FINDING 2 of letter 14:16): a path call without an occurrence, `S\f()`, where the Structure S holds two or more methods of the name f,
# is refused by the rule the translator keeps for the same path (the walk counts the Structures of the name in the group at a path call); the interpreter answered the first one.
# Two anchored blocks in interpreter.lm2: the new function state_base_method_name_to_int (method several), placed before state_base_step_to_ref_ref; and its call in the
# path branch of state_slot_to_int's called, before state_base_name_to_ref_lmx stepped, only where no occurrence is written (counted_call = 0).
# Each new text is checked before its old text is required once. A second run changes nothing.
# Usage: python -I -B apply.py PATH/TO/lmx-dev/kernel-3/kernel
import os, sys

BLOCKS = [
    ("        state_base_step_to_ref_ref:\n",
     "        # a method that the path `base\\name()` calls without an occurrence: where base holds two or more methods of that name, the call is refused by the rule that the\n"
     "        # translator keeps for the same path (the walk counts the Structures of the name in the group at a path call; LMX_semantics 7.6, :1184); no one of them is taken.\n"
     "        # Where the walk is not asked, nothing is refused here and the call goes on as before\n"
     "        state_base_method_name_to_int:\n"
     "            state :@InterpreterState\n"
     "            base :@KernelLmx\n"
     "            name :@KernelLmx\n"
     "            return: int\n"
     "            several:\n"
     "                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)\n"
     "                if: walking = 0 || base = 0 || name = 0\n"
     "                    return: Interpreter\\flows\\next\n"
     "                if: Walk\\state_holder_name_to_size_t\\occurrence(walking base name (cast: (size_t) -1) 0 1 0 0) > 1U\n"
     "                    return: Interpreter\\state_rule_to_int\\refuse(state \"the name is declared more than once at this level; write (i)name\")\n"
     "                return: Interpreter\\flows\\next\n"
     "        ---\n"
     "        state_base_step_to_ref_ref:\n"),
    ("                    if: base != 0 && counted_call = 0\n"
     "                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base Names\\arena_slot\\lookup(arena steps + length(holder) - 1U))\n",
     "                    if: base != 0 && counted_call = 0\n"
     "                        # `S\\f()` without an occurrence: where S holds two or more methods of the name the call is refused, not taken as the first (state_base_method_name_to_int)\n"
     "                        doubled :int Interpreter\\state_base_method_name_to_int\\several(state base Names\\arena_slot\\lookup(arena steps + length(holder) - 1U))\n"
     "                        if: doubled != Interpreter\\flows\\next\n"
     "                            return: doubled\n"
     "                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base Names\\arena_slot\\lookup(arena steps + length(holder) - 1U))\n"),
]

path = os.path.join(sys.argv[1], 'interpreter.lm2')
text = open(path, encoding='utf-8', newline='').read()
changed = 0
for number, (old, new) in enumerate(BLOCKS, 1):
    if text.count(new) >= 1:
        continue
    count = text.count(old)
    assert count == 1, f'block {number}: old text occurs {count} times, expected 1'
    text = text.replace(old, new)
    changed += 1
if changed == 0:
    print('already applied; nothing changed')
else:
    open(path, 'w', encoding='utf-8', newline='').write(text)
    print('applied', changed, 'of', len(BLOCKS), 'blocks to', path)
