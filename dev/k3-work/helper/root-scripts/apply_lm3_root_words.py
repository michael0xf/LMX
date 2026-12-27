#!/usr/bin/env python3
# apply_lm3_root_words.py TREE (helper, 28 December 2026; the runner's words of item 3, for 228; to be run over the join worktree, C:/Nyasha_Planet/worktrees/join228,
# which changes tools/lm3 by sonnet's printf). It edits TREE/tools/lm3/lm3.lm2 in place: the line that takes the last CELL of the script as its group
# (`group := cells[length(graph) - 1U]`) becomes the last GROUP: the last cell that is no comment, no skip and no mark. A script whose last group is not
# the last cell (a root line after it) is refused in words by the runner with exit 1, not run (the old read of the junk cell crashed with exit 139).
# The old line must occur exactly once in TREE; otherwise nothing is written. Its own check: the file is written only after the change is complete.
import os
import shutil
import sys

TREE = sys.argv[1]
PATH = os.path.join(TREE, 'tools', 'lm3', 'lm3.lm2')
if not os.path.isfile(PATH):
    print('apply_lm3_root_words: no runner: ' + PATH, file=sys.stderr)
    sys.exit(2)

raw = open(PATH, 'rb').read().decode('utf-8')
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


def replace_block(old_text, new_text):
    old = old_text.rstrip('\n').split('\n')
    new = new_text.rstrip('\n').split('\n')
    n = len(old)
    hits = [i for i in range(len(content) - n + 1) if content[i:i + n] == old]
    if len(hits) != 1:
        print('apply_lm3_root_words: the old line is found %d times (must be once): %s' % (len(hits), old[0][:90]), file=sys.stderr)
        sys.exit(2)
    i = hits[0]
    ending = eol[i] or '\n'
    content[i:i + n] = new
    eol[i:i + n] = [ending] * len(new)


OLD = r"""            group :@KernelLmx (cast: (@KernelLmx) cells[length(graph) - 1U])
"""

NEW = r"""            # the runner runs the last method of the last group (helper, 27 December): the group is the last cell of the script that is no comment, no skip and no
            # mark; a root line after the last group is not run by the runner, so the script is refused in words (the last cell taken for the group before made
            # the method lookup read junk: exit 139)
            last :size_t length(graph)
            while: last > 0U && (Printer\arena_place\field(arena cells + (last - 1U)) = Printer\field\comment || Printer\arena_place\field(arena cells + (last - 1U)) = Printer\field\skip || Printer\arena_place\field(arena cells + (last - 1U)) = Printer\field\mark)
                last := last - 1U
            if: last = 0U || Records\value\type_of((cast: (@byte) cells[last - 1U])) != Types\arena_to_ref_lmx\structure(arena)
                c.puts("lm3: this runner starts the last method of the text; a line of the root after it is not run: put it into a method, or run the text by the Commander")
                Memory\address\free(text)
                return: 1
            group :@KernelLmx (cast: (@KernelLmx) cells[last - 1U])
"""

replace_block(OLD, NEW)
out = ''.join(c + e for c, e in zip(content, eol))
work = PATH + '.words.tmp'
open(work, 'wb').write(out.encode('utf-8'))
shutil.move(work, PATH)
print('apply_lm3_root_words: tools/lm3/lm3.lm2 changed: the last group is taken as the last cell that is no comment, skip or mark')
