#!/usr/bin/env python3
# apply.py (mac-haiku, 27 December 2026): the mend for 227 of the empty text default (opus's letter, the join refusal).
# The Array writer (walk.lm2 array_local) opens the input's default block `if: lm_in_<name> = 0` for any literal text (`chars_text != 0`).
# The empty literal `""` has chars_count 0: the block opens with no body, and the L1 reader refuses it (block_form: the frame holds one
# slot, the condition, where it needs two). The writer's own body test, walk.lm2 `if: chars_text != 0 && chars_count != 0U` (the characters
# written below the block), counts characters; this mend gives the block the same test. Only the condition of that one `if:` changes.
# Bases: walk.lm2 of 677f60eed (sha256 a0a93c78…, 2293767 bytes), or of the 226 base, which is 677f60eed with the silent14 mend
# (sha256 7878a9e8…). Each old text must occur exactly once; walk.lm2 is written only when every check passes.
#   python3 -B apply.py KERNEL_FOLDER        (the folder that holds walk.lm2: a copy, not the pristine folder)
import hashlib
import pathlib
import sys

PINNED = {
    "a0a93c78f9dd25eccfe4c21f3a39f5dfd07288d4aa465c9b35721dba94e5d949": "677f60eed",
    "7878a9e8ca6e117e6b56ffe714f8a207bfb02d9e5a43d7d48d0d5b907a503aa8": "226 base (677f60eed + silent14)",
}
EDITS = [
    ("the default block of an input opens only when its literal text has characters (walk.lm2 array_local, the block at 9623)",
     "                if: unless_given != 0 && (elements != 0U || source_cell != 0 || chars_text != 0)\n",
     "                if: unless_given != 0 && (elements != 0U || source_cell != 0 || (chars_text != 0 && chars_count != 0U))\n"),
]

if len(sys.argv) != 2:
    sys.exit("usage: python3 -B apply.py KERNEL_FOLDER")
path = pathlib.Path(sys.argv[1]) / "walk.lm2"
if not path.is_file():
    sys.exit(f"refused: {path} is not a file; nothing written")
raw = path.read_bytes()
digest = hashlib.sha256(raw).hexdigest()
if digest not in PINNED:
    sys.exit(f"refused: {path} has sha256 {digest}, neither base is pinned; nothing written")
text = raw.decode("utf-8")
for label, old, new in EDITS:
    count = text.count(old)
    if count != 1:
        sys.exit(f"refused: {label}: the old text occurs {count} times; nothing written")
    text = text.replace(old, new)
path.write_bytes(text.encode("utf-8"))
print(f"applied {len(EDITS)} of {len(EDITS)} blocks on {PINNED[digest]}")
