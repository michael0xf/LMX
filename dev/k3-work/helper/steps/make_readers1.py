#!/usr/bin/env python3
"""make_readers1.py (helper, 22 December 2026): the first two readers move to the list of the places (LIST-PLACES, step 2).

block (the names of the inputs of a group) and open (the names of the places of a table) read the list made by
`state_places_ensure\\ensure` where it is first read, in place of one call of before per place (the loops that counted
and named the places: n + 1 and 2n + 1 calls, each walking the container). The state the last call of the loop left is
given by `state_places_restore\\restore` from the entry of the place that call matched. The walk is otherwise the same.

Proof, before this step is in a commit (LIST-PLACES, the order of 22 December): the C of the kernel's sources and the
products of the acceptance are byte for byte the same as the base's; the check build (LMX_PLACES_CHECK) stays clean.

usage: make_readers1.py PLACES_STEP_FOLDER OUT_FOLDER
  PLACES_STEP_FOLDER  a folder with kernel-3/kernel/{walk,layout}.lm2 (steps/places1-f70)
  OUT_FOLDER          the folder to write: OUT_FOLDER/kernel-3/kernel/{walk,layout}.lm2
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_places1 import load, replace_once  # noqa: E402

BLOCK_OLD = (
    "            # the inputs of the group, by their names, in the order of their declaration\n"
    "            count :size_t 0U\n"
    "            while: count < (cast: (size_t) -1)\n"
    "                state\\want_name := 0\n"
    "                state\\want_on := 1\n"
    "                state\\want_at := count\n"
    "                total :size_t 0U\n"
    "                Walk\\state_container_cell_size_to_int\\before(state group 0 @total)\n"
    "                state\\want_on := 0\n"
    "                if: state\\want_name = 0\n"
    "                    break\n"
    "                if: count != 0U && LowerOut\\text_word_to_int\\add(call \", \") != 0\n"
    "                    return: 2\n"
    "                if: LowerOut\\text_lmx_to_int\\add(call state\\want_name) != 0\n"
    "                    return: 2\n"
    "                count := count + 1U\n")

BLOCK_NEW = (
    "            # the inputs of the group, by their names, in the order of their declaration: read from the list of the places of the\n"
    "            # group, made where it is first read; the state the calls left is that of the last input they matched (restore)\n"
    "            places_list :@PlaceList Walk\\state_places_ensure\\ensure(state group)\n"
    "            if: places_list = 0\n"
    "                return: 2\n"
    "            count :size_t 0U\n"
    "            while: count < places_list\\count\n"
    "                place_entry :@PlaceEntry (places_list\\entries + count)\n"
    "                if: place_entry\\name = 0\n"
    "                    break\n"
    "                if: count != 0U && LowerOut\\text_word_to_int\\add(call \", \") != 0\n"
    "                    return: 2\n"
    "                if: LowerOut\\text_lmx_to_int\\add(call place_entry\\name) != 0\n"
    "                    return: 2\n"
    "                count := count + 1U\n"
    "            if: places_list\\count = 0U\n"
    "                state\\want_on := 0\n"
    "                state\\want_name := 0\n"
    "            else:\n"
    "                last_place :size_t count\n"
    "                if: count >= places_list\\count\n"
    "                    last_place := places_list\\count - 1U\n"
    "                Walk\\state_places_restore\\restore(state places_list last_place)\n"
    "                state\\want_name := 0\n")

OPEN_OLD = (
    "            count :size_t 0U\n"
    "            while: count < (cast: (size_t) -1)\n"
    "                state\\want_name := 0\n"
    "                state\\want_on := 1\n"
    "                state\\want_at := count\n"
    "                total :size_t 0U\n"
    "                Walk\\state_container_cell_size_to_int\\before(state owner 0 @total)\n"
    "                state\\want_on := 0\n"
    "                if: state\\want_name = 0\n"
    "                    break\n"
    "                count := count + 1U\n"
    "            table\\places := (cast: (@@) Memory\\count_size\\allocate(count + 1U sizeof(size_t)))\n"
    "            if: table\\places = 0\n"
    "                return: 1\n"
    "            index :size_t 0U\n"
    "            while: index < count\n"
    "                state\\want_name := 0\n"
    "                state\\want_on := 1\n"
    "                state\\want_at := index\n"
    "                again :size_t 0U\n"
    "                Walk\\state_container_cell_size_to_int\\before(state owner 0 @again)\n"
    "                state\\want_on := 0\n"
    "                table\\places[index] := (cast: (@) state\\want_name)\n"
    "                index := index + 1U\n")

OPEN_NEW = (
    "            # the places of the owner by their names: read from the list of the places, made where it is first read; the table\n"
    "            # holds the names up to the first place with no name; the state the calls left is that of the last place asked (restore)\n"
    "            places_list :@PlaceList Walk\\state_places_ensure\\ensure(state owner)\n"
    "            if: places_list = 0\n"
    "                return: 1\n"
    "            count :size_t 0U\n"
    "            while: count < places_list\\count\n"
    "                place_entry :@PlaceEntry (places_list\\entries + count)\n"
    "                if: place_entry\\name = 0\n"
    "                    break\n"
    "                count := count + 1U\n"
    "            table\\places := (cast: (@@) Memory\\count_size\\allocate(count + 1U sizeof(size_t)))\n"
    "            if: table\\places = 0\n"
    "                return: 1\n"
    "            index :size_t 0U\n"
    "            while: index < count\n"
    "                place_entry :@PlaceEntry (places_list\\entries + index)\n"
    "                table\\places[index] := (cast: (@) place_entry\\name)\n"
    "                index := index + 1U\n"
    "            if: places_list\\count = 0U\n"
    "                state\\want_at := 0U\n"
    "                state\\want_name := 0\n"
    "                state\\want_on := 0\n"
    "            else:\n"
    "                last_place :size_t 0U\n"
    "                if: count > 0U\n"
    "                    last_place := count - 1U\n"
    "                Walk\\state_places_restore\\restore(state places_list last_place)\n"
    "                state\\want_at := last_place\n")


def main():
    folder, out = sys.argv[1], sys.argv[2]
    walk = load(os.path.join(folder, 'kernel-3', 'kernel', 'walk.lm2'))
    walk = replace_once(walk, BLOCK_OLD, BLOCK_NEW, 'block: the names of the inputs')
    walk = replace_once(walk, OPEN_OLD, OPEN_NEW, 'open: the names of the places of a table')
    target = os.path.join(out, 'kernel-3', 'kernel')
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, 'walk.lm2'), 'wb') as f:
        f.write(walk.encode('utf-8'))
    shutil.copyfile(os.path.join(folder, 'kernel-3', 'kernel', 'layout.lm2'), os.path.join(target, 'layout.lm2'))
    print('written: %s (walk %d lines)' % (target, walk.count('\n')))


if __name__ == '__main__':
    main()
