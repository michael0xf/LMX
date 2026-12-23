#!/usr/bin/env python3
"""make_own1.py (helper, 22 December 2026): the reader `own` of group state_holder_text_to_int (Q3 of WALK-ONE-QUESTION, the
inputs of a group in the order of their declaration) reads the list of the places of its holder, instead of one call of before
for each position.

The loop walks the entries of the list in their order: each entry is copied into the want fields with the restore group (which
keeps the caller's want_on at 0, as the call of before left it), `want_at` is set to the position as before, and the loop ends
where the name is 0 (the old loop ended there too: before gave no name past the last place) or where the list ends. The body of
the loop is unchanged.

usage: make_own1.py WALK OUT_FOLDER     (writes OUT_FOLDER/kernel-3/kernel/walk.lm2; the layout is the one of the step before)
"""
import os
import sys

OLD = (
    "            index :size_t 0U\n"
    "            while: index < (cast: (size_t) -1)\n"
    "                state\\want_name := 0\n"
    "                state\\want_on := 1\n"
    "                state\\want_at := index\n"
    "                total :size_t 0U\n"
    "                Walk\\state_container_cell_size_to_int\\before(state holder 0 @total)\n"
    "                state\\want_on := 0\n"
    "                if: state\\want_name = 0\n"
    "                    break\n")

NEW = (
    "            places_list :@PlaceList Walk\\state_places_ensure\\ensure(state holder)\n"
    "            if: places_list = 0\n"
    "                return: 1\n"
    "            index :size_t 0U\n"
    "            while: index < places_list\\count\n"
    "                state\\want_at := index\n"
    "                Walk\\state_places_restore\\restore(state places_list index)\n"
    "                if: state\\want_name = 0\n"
    "                    break\n")


def main():
    walk_path, out = sys.argv[1], sys.argv[2]
    with open(walk_path, 'rb') as f:
        text = f.read().decode('utf-8').replace('\r\n', '\n')
    found = text.count(OLD)
    if found != 1:
        sys.exit('the loop of own: expected one occurrence, found %d' % found)
    if '    state_holder_text_to_int:\n' not in text:
        sys.exit('the group state_holder_text_to_int is not in the walk')
    text = text.replace(OLD, NEW, 1)
    target = os.path.join(out, 'kernel-3', 'kernel')
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, 'walk.lm2'), 'wb') as f:
        f.write(text.encode('utf-8'))
    print('written: %s (walk %d lines)' % (target, text.count('\n')))


if __name__ == '__main__':
    main()
