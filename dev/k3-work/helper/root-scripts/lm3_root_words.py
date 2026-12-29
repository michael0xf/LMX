#!/usr/bin/env python3
# lm3_root_words.py SRC DST (helper, 27 December 2026; item 3 for 228, option (b) of my message to opus: a root line after the last group is refused in words).
# tools/lm3/lm3.lm2 (answer) took the last CELL of the script as its group: `group := cells[length(graph) - 1U]`. A script that ends with a root line (a C call,
# a call of a method, a declaration) after its last group has no group in that cell, so the method lookup read junk and the runner died (139). The runner
# runs only the last method of the last group, so it refuses such a script by words and exits 1. The last group is the last cell that is no comment, no
# skip and no mark (the interpreter's own list of cells that are no statement). It edits SRC (tools/lm3/lm3.lm2 from main) into DST and keeps each line's
# ending; the old block must occur exactly once.
import sys

SRC, DST = sys.argv[1], sys.argv[2]
raw = open(SRC, 'rb').read().decode('utf-8')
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
    assert len(hits) == 1, (len(hits), old[0][:90])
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
open(DST, 'wb').write(out.encode('utf-8'))
print('written', DST, 'lines', len(content))
