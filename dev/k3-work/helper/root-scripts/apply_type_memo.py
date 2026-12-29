#!/usr/bin/env python3
# apply_type_memo.py TREE (helper, 28 December 2026; opus: "the answer for the node is kept in the walk's state while the method is written; a mark that cuts
# the walk would refuse a right program"; the carried pattern of speed, dacc65a62). The TYPE of a node (state_slot_out_to_int\type) is asked again and again
# for the same node: 01a `Tree\(choose(type(x)))\value` asked each node about 8 times in 20 seconds, and the time doubled with each level of the path (the
# count of gdb breakpoints on the forms of 227: type from advance, infix, the text, decimal values, the key walk; framed and path from type; advance from path).
# The answer is kept in the state under the key (node, the path's type, the callee); only an answer with no refusal is kept (a refusal, or an answer found
# under a cut of a cycle, is found anew). The old body of the TYPE form becomes the form `fresh`; the form `type` asks the table first. Two places, each found
# exactly once in the tree (else the step stops and nothing is written):
#   (a) layout.lm2: the WalkState fields type_rows (the table) and type_count (the rows kept), after the line of still_slot;
#   (b) walk.lm2: the header `type:` of state_slot_out_to_int, with its first body lines, becomes the table form and `fresh:`.
import os
import shutil
import sys

TREE = sys.argv[1]
KERNEL = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'kernel')
LAYOUT = os.path.join(KERNEL, 'layout.lm2')
WALK = os.path.join(KERNEL, 'walk.lm2')
for path in (LAYOUT, WALK):
    if not os.path.isfile(path):
        print('apply_type_memo: no kernel file: ' + path, file=sys.stderr)
        sys.exit(2)


class Lines:
    def __init__(self, path):
        raw = open(path, 'rb').read().decode('utf-8')
        parts = raw.split('\n')
        last = parts.pop()
        self.text, self.eol = [], []
        for p in parts:
            if p.endswith('\r'):
                self.text.append(p[:-1])
                self.eol.append('\r\n')
            else:
                self.text.append(p)
                self.eol.append('\n')
        if last != '':
            self.text.append(last)
            self.eol.append('')

    def block_at(self, block):
        n = len(block)
        hits = [i for i in range(len(self.text) - n + 1) if self.text[i:i + n] == block]
        if len(hits) != 1:
            print('apply_type_memo: a block is found %d times (must be once): %s' % (len(hits), block[0][:90]), file=sys.stderr)
            sys.exit(2)
        return hits[0]

    def replace_block(self, old, new):
        i = self.block_at(old)
        ending = self.eol[i] or '\n'
        self.text[i:i + len(old)] = new
        self.eol[i:i + len(old)] = [ending] * len(new)

    def write(self, path):
        out = ''.join(t + e for t, e in zip(self.text, self.eol))
        work = path + '.memo.tmp'
        open(work, 'wb').write(out.encode('utf-8'))
        shutil.move(work, path)


layout = Lines(LAYOUT)
walk = Lines(WALK)

# (a) the fields of WalkState, after its still_slot line
layout.replace_block(
    ['            still_slot :@@, still_names :@@'],
    ['            still_slot :@@, still_names :@@',
     '            # the TYPE answers kept while the method is written (helper, 28 December): rows of 4 pointers (node, the path\'s type, the callee, the record of the answer)',
     '            type_rows :@@',
     '            type_count :size_t'])

# (b) the TYPE form of state_slot_out_to_int: the table first, then the old body as `fresh`
OLD_HEAD = [
    '            type:',
    '                arena :@KernelArena state\\arena',
    '                out\\type := 0',
]
NEW_HEAD = [
    '            # the TYPE of a node is kept in the walk\'s state while the method is written (helper, 28 December; opus: "the answer for the node is kept in the walk\'s',
    '            # state"; the carried pattern of speed): a node asked again is not typed again. Its key is the node, the type of the path it is typed in, and the callee;',
    '            # only an answer with no refusal is kept (a refusal, or an answer found under a cut of a cycle, is found anew). The body below is the form fresh.',
    '            type:',
    '                arena :@KernelArena state\\arena',
    '                if: state\\type_rows = 0',
    '                    state\\type_rows := (cast: (@@) Memory\\count_size\\allocate(4096U * 4U sizeof(@)))',
    '                    if: state\\type_rows = 0',
    '                        return: fresh()',
    '                    Memory\\destination_value_count\\fill(state\\type_rows 0 4096U * 4U * sizeof(@))',
    '                rows :@@ state\\type_rows',
    '                kept_path :@KernelLmx state\\pathtype',
    '                kept_callee :@KernelLmx state\\callee',
    '                mixed :size_t ((cast: (size_t) ((cast: (uintptr_t) slot) >> 4)) * 31U + (cast: (size_t) ((cast: (uintptr_t) kept_path) >> 4)) * 7U + (cast: (size_t) ((cast: (uintptr_t) kept_callee) >> 4)))',
    '                at :size_t mixed % 4096U',
    '                probes :size_t 0U',
    '                found :int 0',
    '                while: rows[4U * at] != 0 && probes < 4096U && found = 0',
    '                    if: rows[4U * at] = (cast: (@) slot) && rows[4U * at + 1U] = (cast: (@) kept_path) && rows[4U * at + 2U] = (cast: (@) kept_callee)',
    '                        found := 1',
    '                    else:',
    '                        at := (at + 1U) % 4096U',
    '                        probes := probes + 1U',
    '                if: found != 0',
    '                    Memory\\destination_source_count\\copy(out (cast: (@WalkType) rows[4U * at + 3U]) sizeof(WalkType))',
    '                    return: 0',
    '                outcome :int fresh()',
    '                if: outcome = 0 && rows[4U * at] = 0 && state\\type_count < 4096U',
    '                    kept :@WalkType (cast: (@WalkType) Memory\\count_size\\allocate(1U sizeof(WalkType)))',
    '                    if: kept != 0',
    '                        Memory\\destination_source_count\\copy(kept out sizeof(WalkType))',
    '                        rows[4U * at] := (cast: (@) slot)',
    '                        rows[4U * at + 1U] := (cast: (@) kept_path)',
    '                        rows[4U * at + 2U] := (cast: (@) kept_callee)',
    '                        rows[4U * at + 3U] := (cast: (@) kept)',
    '                        state\\type_count := state\\type_count + 1U',
    '                return: outcome',
    '            fresh:',
    '                arena :@KernelArena state\\arena',
    '                out\\type := 0',
]
walk.replace_block(OLD_HEAD, NEW_HEAD)

layout.write(LAYOUT)
walk.write(WALK)
print('apply_type_memo: layout (WalkState: type_rows, type_count) and walk (type keeps its answers; the body is fresh) changed, each found once')
