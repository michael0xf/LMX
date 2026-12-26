# apply.py (haiku, acceptance case text_int; letter 14:23 FINDING 3): a reached `return:` whose value has no route into the result's TYPE is refused by the interpreter, as the translator refuses it (walk.lm2 :8605).
# A text returned from an int method is read as the address of its first character (state_type_record_value_to_int\loaded decays it: a pointer TYPE), and the conversion table has no row of an address into an int (conversion_table.lm2 :77-78; admission.lm2 `addressed`): the same test that an actual and a place already pass by state_type_value_to_int_route\none.
# One anchored block in interpreter.lm2 (argv[1] is the kernel directory). The old text occurs once; a second run changes nothing.
# Usage: python apply.py PATH/TO/lmx-dev/kernel-3/kernel
import os, sys

BLOCKS = [
    ("                if: result\\state = Static\\states\\none\n"
     "                    return: Interpreter\\state_rule_to_int\\refuse(state \"a call that gives no value is used as a value\")\n"
     "                # a pointer result takes what a pointer place takes (stored)",
     "                if: result\\state = Static\\states\\none\n"
     "                    return: Interpreter\\state_rule_to_int\\refuse(state \"a call that gives no value is used as a value\")\n"
     "                # the conversion table has no route from the value to the TYPE of the result: an address, a text among them (read as the address of its first character), has no row into a number (conversion_table.lm2 :77-78; LMX_semantics :247 and :1348); the same test as an actual's and a place's\n"
     "                if: Interpreter\\state_type_value_to_int_route\\none(state type result) != 0\n"
     "                    return: Interpreter\\state_rule_to_int\\refuse(state \"the conversion table has no route from the TYPE of the value to the TYPE of the result\")\n"
     "                # an Array as its own value (a call's answer, not read as an address) has no row into a number either: the translator's Array rule (walk.lm2 :5326)\n"
     "                if: result\\type != 0 && Types\\item_to_ref_lmx\\numeric(type) != 0 && ((cast: (@KernelTypeFields) result\\type\\storage))\\family = Types\\arena_to_ref_lmx\\characters(state\\arena)\n"
     "                    return: Interpreter\\state_rule_to_int\\refuse(state \"the conversion table has no route from the TYPE of the value to the TYPE of the result\")\n"
     "                # a pointer result takes what a pointer place takes (stored)"),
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
