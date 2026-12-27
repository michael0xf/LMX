#!/usr/bin/env python3
# apply.py (mac-haiku, 27 December 2026): the silent-stop mend for kernel 677f60eed, as one text script. Its five blocks are the
# blocks of dev/k3-work/mac-haiku/hunt14/apply_advance_fix.py, copied exactly: the signature of a call through a path asks nothing
# when its label group is 0; the three places-short returns (asks and rooted in state_to_int, read_apart in state_read_to_int)
# give the words of a true want of memory; the places note gives the words for container 0 (a fault) and for the other places.
# Before anything is written, walk.lm2 must have the sha256 of 677f60eed (pinned below) and each old text must occur exactly once.
# walk.lm2 is written only when every check passes.
#   python3 -B apply.py KERNEL_FOLDER   (the folder that holds walk.lm2, e.g. lmx-dev/kernel-3/kernel)
import hashlib, pathlib, sys

# walk.lm2 at 677f60eed: git show 677f60eed:lmx-dev/kernel-3/kernel/walk.lm2 (2293767 bytes)
PINNED_SHA256 = "a0a93c78f9dd25eccfe4c21f3a39f5dfd07288d4aa465c9b35721dba94e5d949"

if len(sys.argv) != 2:
    sys.exit("usage: python3 -B apply.py KERNEL_FOLDER")
path = pathlib.Path(sys.argv[1]) / "walk.lm2"
if not path.is_file():
    sys.exit(f"refused: {path} is not a file; nothing written")
raw = path.read_bytes()
digest = hashlib.sha256(raw).hexdigest()
if digest != PINNED_SHA256:
    sys.exit(f"refused: {path} has sha256 {digest}, not the sha256 of 677f60eed; nothing written")
text = raw.decode("utf-8")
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
    if count != 1:
        sys.exit(f"refused: {label}: the old text occurs {count} times; nothing written")
    text = text.replace(old, new)
path.write_bytes(text.encode("utf-8"))
print(f"applied {len(EDITS)} of {len(EDITS)} blocks")
