#!/usr/bin/env python3
"""make_named0.py (helper, 22 December 2026): the one-line candidate `named0` (LIST-PLACES; fable_pc, 22 December).

Writes `state\\named := 0` as the FIRST statement of `Walk\\state_name_to_ref_lmx\\structure`, before the dispatch to `path`,
so that every return of the method, by either branch, has a count of its own. The layout is copied unchanged.

usage: make_named0.py SOURCE_STEP_FOLDER OUT_FOLDER
  SOURCE_STEP_FOLDER  a folder with kernel-3/kernel/{walk,layout}.lm2
  OUT_FOLDER          the folder to write: OUT_FOLDER/kernel-3/kernel/{walk,layout}.lm2
"""
import os
import shutil
import sys

HEAD = '        structure:\n            # a PATH of names'
FIRST = '            if: name != 0 && length(name) > 2U\n'
LINE = '            state\\named := 0\n'


def main():
    source, out = sys.argv[1], sys.argv[2]
    with open(os.path.join(source, 'kernel-3', 'kernel', 'walk.lm2'), 'rb') as f:
        text = f.read().decode('utf-8').replace('\r\n', '\n')
    if text.count(HEAD) != 1:
        sys.exit('structure head must occur once, found %d' % text.count(HEAD))
    start = text.index(HEAD)
    at = text.index(FIRST, start)
    if at - start > 600:
        sys.exit('the first statement of structure is too far from its head')
    target = os.path.join(out, 'kernel-3', 'kernel')
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, 'walk.lm2'), 'wb') as f:
        f.write((text[:at] + LINE + text[at:]).encode('utf-8'))
    shutil.copyfile(os.path.join(source, 'kernel-3', 'kernel', 'layout.lm2'), os.path.join(target, 'layout.lm2'))
    print('written: %s' % target)


if __name__ == '__main__':
    main()
