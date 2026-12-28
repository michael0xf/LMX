#!/usr/bin/env python3
# apply_lm3_last_group.py TREE (helper, 28 December 2026; opus, 229 item 2; haiku's runs of its product, the same four lines in three shapes: the text with the
# closing marker `end: Probe` as its last line gave exit 139 (Segmentation fault, no stdout); the text with the root line `Probe\run()` after the group gave exit 1,
# the words «the run is not returned and known»; the four lines alone gave 7 and exit 0). The cause: tools/lm3 takes the LAST CELL of the script as its group
# (`group := cells[length(graph) - 1U]`); the closing marker `end:` is such a cell, and so is a line of the root, and the method lookup read junk.
# The README says the closing markers are optional and the script is the last method of its last group. So this change takes as the group the last cell that is
# no comment, no skip, no mark and no closing marker `end`; a cell after it that is no group is a line of the root, which the runner does not run: it is refused in
# words with exit 5 (no exit code of the runner's is 5; the README's codes stay 0, 1 and 2).
# A named structure at the top (`Probe:`) is a Printer\field\frame whose value is a Structure: the kernel's own test (interpreter.lm2:212 and :343); a bracket group is a group.
# haiku's runs (28 December): the group kind refused the four lines, and so did the record kind (graph.lm2 kind(): a named Structure is a frame); the test is frame plus Structure value. It edits TREE/tools/lm3/lm3.lm2 in place. The old line must occur
# exactly once; otherwise nothing is written.
import os
import shutil
import sys

TREE = sys.argv[1]
PATH = os.path.join(TREE, 'tools', 'lm3', 'lm3.lm2')
if not os.path.isfile(PATH):
    print('apply_lm3_last_group: no runner: ' + PATH, file=sys.stderr)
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
        print('apply_lm3_last_group: the old line is found %d times (must be once): %s' % (len(hits), old[0].strip()[:90]), file=sys.stderr)
        sys.exit(2)
    i = hits[0]
    ending = eol[i] or '\n'
    content[i:i + n] = new
    eol[i:i + n] = [ending] * len(new)


OLD = r"""            group :@KernelLmx (cast: (@KernelLmx) cells[length(graph) - 1U])
"""

NEW = r"""            # the runner starts the last method of the last group (helper, 28 December; haiku's runs: the closing marker `end:` as the last line gave exit 139): the
            # closing marker `end`, the comments, the skips and the marks are no cell of the script (the README: the closing markers are optional), so the group is the
            # last cell that is none of them; a cell after the last group that is no group is a line of the root, which the runner does not run: refused in words
            last :size_t length(graph)
            while: last > 0U && (Printer\arena_place\field(arena cells + (last - 1U)) = Printer\field\comment || Printer\arena_place\field(arena cells + (last - 1U)) = Printer\field\skip || Printer\arena_place\field(arena cells + (last - 1U)) = Printer\field\mark || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena cells + (last - 1U)) "end") != 0)
                last := last - 1U
            fits :int 0
            if: last > 0U
                fits := (cast: (int) (Printer\arena_place\field(arena cells + (last - 1U)) = Printer\field\frame && Records\value\type_of((cast: (@byte) cells[last - 1U])) = Types\arena_to_ref_lmx\structure(arena)))
                # a root call line is a frame named `\` (the Reader's frame of a path: l1_emit_expr.lm2:1096), so a named Structure's name is a word with no `\` in it (helper, 28 December; haiku's (b): the call line passed the test above)
                if: fits != 0
                    head :@KernelLmx Names\arena_slot\lookup(arena cells + (last - 1U))
                    if: head = 0
                        fits := 0
                    else:
                        head_bytes :@char (cast: (@char) head\storage)
                        path_at :size_t 0U
                        while: path_at < length(head)
                            if: head_bytes[path_at] = '\\'
                                fits := 0
                            path_at := path_at + 1U
            if: fits = 0
                c.puts("lm3: this runner starts the last method of the text; a line of the root after it is not run: put it into a method, or run the text by the Commander")
                Memory\address\free(text)
                return: 5
            group :@KernelLmx (cast: (@KernelLmx) cells[last - 1U])
"""

replace_block(OLD, NEW)
out = ''.join(c + e for c, e in zip(content, eol))
work = PATH + '.lastgroup.tmp'
open(work, 'wb').write(out.encode('utf-8'))
shutil.move(work, PATH)
print('apply_lm3_last_group: tools/lm3/lm3.lm2: the group is the last cell that is no comment, skip, mark or end; a root line after it is refused with exit 5')
