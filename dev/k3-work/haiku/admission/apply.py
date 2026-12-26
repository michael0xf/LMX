# apply.py (haiku): the admission of a number whose value is not known at translation into a pointer place, with one warning that names the place (fable 58; Opus's ruling).
# Apply AFTER bare-step/apply.py (its walk is the base). Anchored blocks in walk.lm2; each new text is checked before its old text is required once. A second run changes nothing.
# Usage: python apply.py PATH/TO/lmx-dev/kernel-3/kernel
import os, sys

BLOCKS = [
    ("                if: LowerOut\\text_word_to_int\\add(said \"warning: an Array whose length is known only when the program runs goes into a place of \") != 0 || LowerOut\\text_number_to_int\\write(said product) != 0 || LowerOut\\text_word_to_int\\add(said \" elements: the lengths are compared when it runs\") != 0\n                    failed := 1\n",
     "                if: LowerOut\\text_word_to_int\\add(said \"warning: an Array whose length is known only when the program runs goes into a place of \") != 0 || LowerOut\\text_number_to_int\\write(said product) != 0 || LowerOut\\text_word_to_int\\add(said \" elements: the lengths are compared when it runs\") != 0\n                    failed := 1\n                if: failed = 0 && state\\method != 0 && state\\method != state\\code_root\n                    if: LowerOut\\text_word_to_int\\add(said \", in \") != 0 || Walk\\state_node_text_to_int\\written(state state\\method said) != 0\n                        failed := 1\n                if: failed = 0\n                    Platform\\text_count\\line(said\\bytes said\\used)\n                LowerOut\\text_to_int\\release(said)\n                return: failed\n        ---\n        # the warning of a number that is no literal given to a pointer place: a line of the same door as the Array lengths (:2106); it changes neither the verdict nor the exit nor the C\n        state_admission_warn_to_int:\n            state :@WalkState\n            return: int\n            warned:\n                arena :@KernelArena state\\arena\n                # one door as the Array's: the second walk of an own product says nothing\n                if: arena\\own_product != 0\n                    return: 0\n                said :@LowerText LowerOut\\to_ref_text\\new()\n                if: said = 0\n                    return: 2\n                failed :int 0\n                if: LowerOut\\text_word_to_int\\add(said \"warning: a number that is no literal comes to a pointer place and is taken as an address (LMX_semantics 11.3); the interpreter and L3 check it, native L2 does not\") != 0\n                    failed := 1\n"),
    ("                    return: 1\n                # an Array has no row into a number: the rows of an address are those of a pointer (conversion_table.lm2)\n",
     "                    return: 1\n                # an integer variable given to a pointer place is an address candidate as a written number is (LMX_semantics 11.3): the same admission, not a route of the conversion table\n                if: written_number = 0 && wanted\\family = Types\\arena_to_ref_lmx\\pointer(arena) && Walk\\arena_type_to_int\\integral(arena from) != 0\n                    return: 1\n                # an Array has no row into a number: the rows of an address are those of a pointer (conversion_table.lm2)\n"),
    ("                if: number_in != 0\n                    return: 1\n                # an address goes into a number through the integer of its own width, and from there as the table converts it\n",
     "                if: number_in != 0\n                    # the warning of a number that is no literal given to a pointer place (LMX_semantics 11.3): one door with the Array lengths; verdict, exit and C do not change by it\n                    if: Walk\\state_admission_warn_to_int\\warned(state) != 0\n                        return: 2\n                    if: LowerOut\\text_word_to_int\\add(text \"(cast: (uintptr_t) \") != 0\n                        return: -1\n                    return: 2\n                # an address goes into a number through the integer of its own width, and from there as the table converts it\n"),
]

path = os.path.join(sys.argv[1], 'walk.lm2')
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
