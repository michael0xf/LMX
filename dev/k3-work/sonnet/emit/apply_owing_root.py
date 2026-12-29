#!/usr/bin/env python3
# apply_owing_root.py TREE (over refs/opus/233H): a text appended apart (S1) only reads the owner's old root cells (the shadow, builder.lm2 "continue"), and the
# list of waiting cells holds no root cell (`at != root`): a root declaration whose Model comes with a later text stayed a Frame (builder_continue, case 30). `owing`
# asks the root's own old cells that wait, the four steps over each, as the direct pass over the owner does.
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/builder.lm2"
raw = path.read_bytes().decode("utf-8")
newline = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")

old = """                    if: brought != 0
                        Memory\\address\\free(brought\\met)
                        Memory\\address\\free(brought\\table)
                        Memory\\address\\free(brought)
                return: failed
"""
new = """                    if: brought != 0
                        Memory\\address\\free(brought\\met)
                        Memory\\address\\free(brought\\table)
                        Memory\\address\\free(brought)
                    # THE ROOT'S OWN CELLS are not in the list (a pass that builds a root whole asks them all), and a text appended apart only reads them: they
                    # are asked here, as the direct pass over the owner does
                    r :size_t 0U
                    while: failed = 0 && r < from && r < length(root)
                        if: Builder\\arena_structure_at_to_int\\waits(arena root r) != 0
                            root_was :@ ((cast: (@@) root\\storage) + r)@
                            failed := Builder\\arena_structure_at_to_int\\owed(arena root r)
                            if: failed = 0
                                failed := Builder\\arena_structure_at_to_int\\aimed(arena root r)
                            if: failed = 0
                                failed := Builder\\arena_structure_at_to_int\\blocked(arena root r)
                            if: failed = 0
                                failed := Builder\\arena_level_index_to_int\\typed(arena root r)
                            if: ((cast: (@@) root\\storage) + r)@ != root_was
                                settled_out@ := settled_out@ + 1U
                        r := r + 1U
                return: failed
"""
assert text.count(old) == 1, text.count(old)
text = text.replace(old, new)
path.write_bytes(text.replace("\n", newline).encode("utf-8"))
print("applied owing_root: the root's own old cells that wait are asked after a text is appended")
