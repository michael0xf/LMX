#!/usr/bin/env python3
# apply_root_rewrite.py TREE (helper, 28 December 2026; opus, from its trial on j228b: "statement_told writes the line twice").
# Runs on walk.lm2 as it stands BEFORE apply_root_throws.py (that script is not used: its route line is not touched here).
# The cause: where a statement has a failing call inside (state\fault_inner), statement_told writes the line with statement_once, cuts the text back to `from`,
# writes the calls with failures (statement_calls) and writes the line again. The first writing eats the root's flag (state\ret_word, consumed by expression)
# and may set the done mark (state\ret_done); the second writing finds the flag down, writes no `return: `, and the root's fallback `return: 0` is then
# left out because the done mark is 1. The four places below:
#   A. statement_told keeps the flag and the done mark at its entry (beside serial and held);
#   B. the flag is put away while statement_calls writes the calls with failures: their pieces are not the value of the root (with the flag they would
#      write `return: ` in front of the call); the flag is put back after them;
#   C. the second writing gets the flag and the done mark of the entry;
#   D. the fallback `return: 0` of the root is written whenever the root has its code (opus: a needless `return: 0` after a return does no harm; the
#      skip is no longer decided by a mark that any `return` sets).
# Each anchor is found exactly once (else nothing is written and the script exits 2). Lines are kept with their own line ends.
import os
import shutil
import sys

TREE = sys.argv[1]
WALK = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'kernel', 'walk.lm2')
if not os.path.isfile(WALK):
    print('apply_root_rewrite: no walk: ' + WALK, file=sys.stderr)
    sys.exit(2)

raw = open(WALK, 'rb').read().decode('utf-8')
parts = raw.split('\n')
last = parts.pop()
content, eol = [], []
for p in parts:
    if p.endswith('\r'):
        content.append(p[:-1])
        eol.append('\r\n')
    else:
        content.append(p)
        eol.append('\n')
if last != '':
    content.append(last)
    eol.append('')


def replace_block(old, new):
    n = len(old)
    hits = [i for i in range(len(content) - n + 1) if content[i:i + n] == old]
    if len(hits) != 1:
        print('apply_root_rewrite: a block is found %d times (must be once): %s' % (len(hits), old[0].strip()[:80]), file=sys.stderr)
        sys.exit(2)
    i = hits[0]
    ending = eol[i] or '\n'
    content[i:i + n] = new
    eol[i:i + n] = [ending] * len(new)


# A. the entry of statement_told: beside serial and held
replace_block(
    ['                serial :size_t state\\array_serial',
     '                held :size_t state\\held_count'],
    ['                serial :size_t state\\array_serial',
     '                held :size_t state\\held_count',
     '                # the flag of the root and its done mark are kept while the line is written twice (helper, 28 December; opus, the trial on j228b)',
     '                kept_return :int state\\ret_word',
     '                kept_done :int state\\ret_done'])

# B. the flag is put away while the calls with failures are written; they are not the value of the root
replace_block(
    ['                outcome := Walk\\state_root_slot_unsure_indent_text_to_int\\statement_calls(state := state, root := 0, slot := slot, unsure := 0, indent := indent, text := text)'],
    ['                # the calls with failures written before the line are no value of the root: the flag is put away while they are written (helper, 28 December)',
     '                state\\ret_word := 0',
     '                outcome := Walk\\state_root_slot_unsure_indent_text_to_int\\statement_calls(state := state, root := 0, slot := slot, unsure := 0, indent := indent, text := text)'])

# C. the second writing of the line gets the flag and the done mark of the entry
replace_block(
    ['                if: outcome = 0',
     '                    outcome := Walk\\state_slot_indent_text_to_int\\statement_once(state slot indent text)'],
    ['                # the line is written again: it gets the flag and the done mark of the entry, so that its return is written (helper, 28 December)',
     '                state\\ret_word := kept_return',
     '                state\\ret_done := kept_done',
     '                if: outcome = 0',
     '                    outcome := Walk\\state_slot_indent_text_to_int\\statement_once(state slot indent text)'])

# D. the fallback return of the root: written whenever the root has its code
replace_block(
    ['                if: root_code != 0 && state\\ret_done = 0'],
    ['                # the root ends with `return: 0` unless it is written by its last cell; a needless one after a return does no harm (helper, 28 December)',
     '                if: root_code != 0'])

out = ''.join(c + e for c, e in zip(content, eol))
work = WALK + '.rewrite.tmp'
open(work, 'wb').write(out.encode('utf-8'))
shutil.move(work, WALK)
print('apply_root_rewrite: statement_told keeps the flag and the done mark, and the root falls back to return: 0 (walk.lm2)')
