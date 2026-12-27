#!/usr/bin/env python3
# apply_advance_fix.py (mac-haiku, 27 December 2026): the mend of opus's advance fix over the clean 224 walk (a705e6c4e), three parts, each
# old text asserted to occur once; writes nothing on any failure.
#   1. the signature of a call through a path (step_out\advance, walk.lm2:23264, the ensure at 23269): no signature is asked when the label group
#      is nothing (container 0: the path ended in a value); the actual is read as the value it is, no method here.
#   2. the three places-short refusals (:278, :290, :433): the words of a true want of memory, by state_form_to_int\note (not silent).
#   3. state_places_memory\note (:7595): the words for a container 0 (a fault, heard) and for a true want of memory.
#   python3 -B apply_advance_fix.py KERNEL_FOLDER   (the folder that holds walk.lm2)
import pathlib, sys
path = pathlib.Path(sys.argv[1]) / "walk.lm2"
text = path.read_text(encoding="utf-8")
EDITS = [
    ("signature of a call through a path: none when its label group is nothing (the path ends in a value; walk.lm2:23264)",
     "                    if: through != 0 && label_group != group\n",
     "                    if: through != 0 && label_group != group && label_group != 0\n"),
    ("places-short at asks (state_to_int)",
     "                    if: asks_made = 0\n"
     "                        state\\places_short := 1\n"
     "                        return: 1\n",
     "                    if: asks_made = 0\n"
     "                        state\\places_short := 1\n"
     "                        return: Walk\\state_form_to_int\\note(state \"no_memory_asks\" \"The translator has no working memory left for the list of the methods this program asks (not a form of the language).\")\n"),
    ("places-short at rooted (state_to_int)",
     "                    if: root_made = 0\n"
     "                        state\\places_short := 1\n"
     "                        return: 1\n",
     "                    if: root_made = 0\n"
     "                        state\\places_short := 1\n"
     "                        return: Walk\\state_form_to_int\\note(state \"no_memory_rooted\" \"The translator has no working memory left for the methods reached from the root of the program (not a form of the language).\")\n"),
    ("places-short at read_apart (state_read_to_int)",
     "                    if: made = 0\n"
     "                        state\\places_short := 1\n"
     "                        return: 1\n",
     "                    if: made = 0\n"
     "                        state\\places_short := 1\n"
     "                        return: Walk\\state_form_to_int\\note(state \"no_memory_apart\" \"The translator has no working memory left for the places read apart by this program (not a form of the language).\")\n"),
    ("places note: the words for container 0 (a fault) and for a true want of memory",
     "                state\\places_short := 1\n"
     "                arena :@KernelArena state\\arena\n",
     "                state\\places_short := 1\n"
     "                if: container = 0\n"
     "                    Walk\\state_form_to_int\\note(state \"fault_places_of_nothing\" \"A fault of the translator: the places of nothing above the root were asked (not a form of the language).\")\n"
     "                if: container != 0\n"
     "                    Walk\\state_form_to_int\\note(state \"no_memory_places\" \"The translator has no working memory left for the list of the places of this container (not a form of the language).\")\n"
     "                arena :@KernelArena state\\arena\n"),
]
for label, old, new in EDITS:
    count = text.count(old)
    assert count == 1, f"{label}: the old text occurs {count} times"
    text = text.replace(old, new)
path.write_text(text, encoding="utf-8")
print(f"applied {len(EDITS)} of {len(EDITS)} blocks to {path}")
