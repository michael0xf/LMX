# apply.py (haiku, warnings): the Array-length warning names its place and its method, through one method (state_warning_place_to_int) that every warning will use.
# Apply AFTER bare-step/apply.py and admission/apply.py (their walk is the base). Anchored blocks in walk.lm2; a block whose new text is present is skipped. A second run changes nothing.
# The admission warning keeps its words (method only) until its place is passed to its writer (six callers: see README).
# Usage: python apply.py PATH/TO/lmx-dev/kernel-3/kernel
import os, sys

BLOCKS = [
    ("        # do not share storage afterwards\n        state_array_lengths_to_int:\n",
     "        # do not share storage afterwards\n        # the place of a warning, written as the refusals write it: the sentence, then the place (its name where the walk has one, else the number of the actual in the call), then «in <method>»; one method for every warning\n        state_warning_place_to_int:\n            state :@WalkState\n            said :@LowerText\n            name :@KernelLmx\n            number :size_t\n            return: int\n            written:\n                if: name != 0\n                    if: LowerOut\\text_word_to_int\\add(said \": \") != 0 || LowerOut\\text_name_bytes_to_int\\add(said (cast: (@char) name\\storage) length(name)) != 0\n                        return: 1\n                if: name = 0 && number != 0U\n                    if: LowerOut\\text_word_to_int\\add(said \": the actual \") != 0 || LowerOut\\text_number_to_int\\write(said number) != 0 || LowerOut\\text_word_to_int\\add(said \" of the call\") != 0\n                        return: 1\n                if: name = 0 && number = 0U\n                    if: LowerOut\\text_word_to_int\\add(said \":\") != 0\n                        return: 1\n                if: state\\method != 0 && state\\method != state\\code_root\n                    if: LowerOut\\text_word_to_int\\add(said \" in \") != 0 || Walk\\state_node_text_to_int\\written(state state\\method said) != 0\n                        return: 1\n                return: 0\n        ---\n        state_array_lengths_to_int:\n"),
    ("            source :@KernelLmx\n            return: int\n",
     "            source :@KernelLmx\n            place :@KernelLmx\n            number :size_t\n            return: int\n"),
    ("                if: LowerOut\\text_word_to_int\\add(said \"warning: an Array whose length is known only when the program runs goes into a place of \") != 0 || LowerOut\\text_number_to_int\\write(said product) != 0 || LowerOut\\text_word_to_int\\add(said \" elements: the lengths are compared when it runs\") != 0\n                    failed := 1\n                if: failed = 0 && state\\method != 0 && state\\method != state\\code_root\n                    if: LowerOut\\text_word_to_int\\add(said \", in \") != 0 || Walk\\state_node_text_to_int\\written(state state\\method said) != 0\n                        failed := 1\n                if: failed = 0\n                    Platform\\text_count\\line(said\\bytes said\\used)\n",
     "                if: LowerOut\\text_word_to_int\\add(said \"warning: an Array whose length is known only when the program runs goes into a place of \") != 0 || LowerOut\\text_number_to_int\\write(said product) != 0 || LowerOut\\text_word_to_int\\add(said \" elements: the lengths are compared when it runs\") != 0\n                    failed := 1\n                if: failed = 0 && Walk\\state_warning_place_to_int\\written(state said place number) != 0\n                    failed := 1\n                if: failed = 0\n                    Platform\\text_count\\line(said\\bytes said\\used)\n"),
    ("                    instances := 1\n                admitted :int Walk\\state_array_lengths_to_int\\admits(state into from)\n                if: admitted != 1 && Walk\\state_array_lengths_to_int\\warned(state into from) != 0\n                    return: 2\n",
     "                    instances := 1\n                admitted :int Walk\\state_array_lengths_to_int\\admits(state into from 0 0)\n                if: admitted != 1 && Walk\\state_array_lengths_to_int\\warned(state into from Walk\\state_place_name_to_ref_lmx\\of(state cell) 0) != 0\n                    return: 2\n"),
    ("                        state\\found := kept_found\n                        admitted :int Walk\\state_array_lengths_to_int\\admits(state taking giving)\n                        if: admitted != 1 && Walk\\state_array_lengths_to_int\\warned(state taking giving) != 0\n                            return: 2\n",
     "                        state\\found := kept_found\n                        admitted :int Walk\\state_array_lengths_to_int\\admits(state taking giving 0 0)\n                        if: admitted != 1 && Walk\\state_array_lengths_to_int\\warned(state taking giving Names\\arena_slot\\lookup(arena place) 0) != 0\n                            return: 2\n"),
    ("                            source_cell := given_last\n                            admitted_here :int Walk\\state_array_lengths_to_int\\admits(state kind given_array)\n                            if: admitted_here != 1 && admitted_here != 3 && Walk\\state_array_lengths_to_int\\warned(state kind given_array) != 0\n                                LowerOut\\text_to_int\\release(element_text)\n",
     "                            source_cell := given_last\n                            admitted_here :int Walk\\state_array_lengths_to_int\\admits(state kind given_array 0 0)\n                            if: admitted_here != 1 && admitted_here != 3 && Walk\\state_array_lengths_to_int\\warned(state kind given_array 0 given_at + 1U) != 0\n                                LowerOut\\text_to_int\\release(element_text)\n"),
    ("                                    return: Walk\\state_form_to_int\\note(state \"an Array actual that is no named Array\" 0)\n                            admitted_given :int Walk\\state_array_lengths_to_int\\admits(state wanted_array had_array)\n                            if: admitted_given != 1 && admitted_given != 3 && Walk\\state_array_lengths_to_int\\warned(state wanted_array had_array) != 0\n                                return: 2\n",
     "                                    return: Walk\\state_form_to_int\\note(state \"an Array actual that is no named Array\" 0)\n                            admitted_given :int Walk\\state_array_lengths_to_int\\admits(state wanted_array had_array 0 0)\n                            if: admitted_given != 1 && admitted_given != 3 && Walk\\state_array_lengths_to_int\\warned(state wanted_array had_array formal_name 0) != 0\n                                return: 2\n"),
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
