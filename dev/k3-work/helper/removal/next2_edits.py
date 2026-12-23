#!/usr/bin/env python3
"""next2_edits.py (helper, 23 December 2026): the next portion of removals, laid on the base 73681a12e (main's kernel, with the 31).

Input: a copy of the base kernel (lmx-dev/kernel-3/kernel), given as the first argument; the edits are made in place in that copy.
Removed:
  - post.lm2: the matcher signature `owned_match` with its two comment lines, and the group `arena_box_model_match_result` (its
    formal `match :@Post_OwnedMatch` and its only method `select_owned`);
  - layout.lm2: the alias `Post_OwnedMatch :: @(Post\\owned_match)`;
  - l1_emit_expr.lm2: the group `single_element` (its formals `list` and `return`, and its only method `unwrap`, no reference left);
  - memory.lm2: the two method blocks `load` of the two groups `cell` (the two cell groups keep their `acquire` and formals).
Every edit is found by its text, and each anchor must occur exactly once: the script stops, changing nothing further, on a mismatch.
Usage: next2_edits.py <kernel folder>"""
import os
import sys


def read(path):
    with open(path, encoding='utf-8', newline='') as f:
        text = f.read()
    assert '\r' not in text, 'CRLF in ' + path
    return text.split('\n')


def write(path, lines):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(lines))


def indent(line):
    return len(line) - len(line.lstrip(' '))


def main():
    kernel = sys.argv[1]
    # post.lm2: the group arena_box_model_match_result, from its header to its closing `---` (before cursor_to_int)
    post_path = os.path.join(kernel, 'post.lm2')
    post = read(post_path)
    h = [i for i, l in enumerate(post) if l == '        arena_box_model_match_result:']
    c = [i for i, l in enumerate(post) if l == '        cursor_to_int:']
    assert len(h) == 1 and len(c) == 1, (h, c)
    assert post[c[0] - 1] == '            ---', repr(post[c[0] - 1])
    assert 'select_owned:' in '\n'.join(post[h[0]:c[0]]) and 'match :@Post_OwnedMatch' in '\n'.join(post[h[0]:c[0]])
    del post[h[0]:c[0]]
    # post.lm2: the signature method owned_match with its two comment lines just above it, up to the next sibling
    o = [i for i, l in enumerate(post) if l == '        owned_match:']
    assert len(o) == 1, o
    assert post[o[0] - 2].lstrip().startswith('# Internal mailbox predicate'), repr(post[o[0] - 2])
    assert post[o[0] - 1].lstrip().startswith('# pointers, call user CODE'), repr(post[o[0] - 1])
    nxt = o[0] + 1
    while indent(post[nxt]) > 8 or not post[nxt].strip():
        nxt += 1
    assert post[nxt].startswith('        box_to_ref_PostFields:'), repr(post[nxt])
    del post[o[0] - 2:nxt]
    write(post_path, post)

    # layout.lm2: the alias line
    layout_path = os.path.join(kernel, 'layout.lm2')
    layout = read(layout_path)
    a = [i for i, l in enumerate(layout) if l == '        Post_OwnedMatch :: @(Post\\owned_match)']
    assert len(a) == 1, a
    del layout[a[0]]
    write(layout_path, layout)

    # l1_emit_expr.lm2: the group single_element, up to its closing `---` at its own indent (8)
    l1_path = os.path.join(kernel, 'l1_emit_expr.lm2')
    l1 = read(l1_path)
    s = [i for i, l in enumerate(l1) if l == '        single_element:']
    assert len(s) == 1, s
    e = s[0] + 1
    while not (l1[e] == '        ---'):
        assert indent(l1[e]) > 8 or not l1[e].strip(), repr(l1[e])
        e += 1
    assert l1[e - 1] == '            ---', repr(l1[e - 1])
    assert 'unwrap:' in '\n'.join(l1[s[0]:e]) and 'list :@KernelLmx' in '\n'.join(l1[s[0]:e])
    del l1[s[0]:e + 1]
    write(l1_path, l1)

    # memory.lm2: the load block of each cell group (the group header at 16, its members at 20), up to its acquire
    mem_path = os.path.join(kernel, 'memory.lm2')
    mem = read(mem_path)
    cells = [i for i, l in enumerate(mem) if l == '                cell:']
    assert len(cells) == 2, cells
    for ci in reversed(cells):
        ld = [i for i in range(ci + 1, ci + 8) if mem[i] == '                    load:']
        assert len(ld) == 1, (ci, ld)
        ac = [i for i in range(ld[0] + 1, ld[0] + 6) if mem[i] == '                    acquire:']
        assert len(ac) == 1, (ci, ac)
        del mem[ld[0]:ac[0]]
    write(mem_path, mem)
    print('edited', kernel)


if __name__ == '__main__':
    main()
