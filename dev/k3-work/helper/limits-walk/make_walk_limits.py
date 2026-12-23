#!/usr/bin/env python3
"""make_walk_limits.py (helper, 23 December 2026; coder's request: the limits refused at translation by the walk).

Takes kernel/walk.lm2 of the coder's commit 0a0c9346a and inserts, in the group array_local, before the comment of `count :size_t elements`,
the limits of the book (LMX_blog/2026-12-23-array-axes-and-size-limits.md) as a refusal by the walk: at most sizeof(size_t) * CHAR_BIT - 1
axes, and the written size extents multiply to at most SIZE_MAX / the width of an element, tested before each multiplication by division;
a zero extent gives zero elements, and then nothing is multiplied. The refusal is Walk\\state_rule_to_int\\refuse, as the other rules of the
group give it. Writes kernel/walk.lm2 into this folder; the diff against the base is made by the caller.

usage: make_walk_limits.py <base walk.lm2> <out walk.lm2>
"""
import sys

BASE, OUT = sys.argv[1], sys.argv[2]
ANCHOR = '# the count of the instance: the elements written, or the product of the written extents'
BLOCK = r'''                # the limits of the book (LMX_blog/2026-12-23-array-axes-and-size-limits.md), refused at translation, not at the run: at most
                # sizeof(size_t) * CHAR_BIT - 1 axes; the written size extents multiply to at most SIZE_MAX / the width of an element, tested
                # before each multiplication by division; a zero extent gives zero elements, and then nothing is multiplied
                if: length(shape) > sizeof(size_t) * c.CHAR_BIT - 1U
                    LowerOut\text_to_int\release(element_text)
                    return: Walk\state_rule_to_int\refuse(state "an Array has more axes than a size can count: at most sizeof(size_t) * CHAR_BIT - 1")
                limit_width :size_t Types\item\bytes(element)
                if: limit_width = 0U
                    limit_width := 1U
                limit_bound :size_t (cast: (size_t) -1) / limit_width
                limit_count :size_t 1U
                limit_zero :int 0
                limit_axis :size_t 0U
                while: limit_axis < length(shape)
                    limit_value :@byte (cast: (@byte) Records\owner_index_to_ref\read(shape limit_axis))
                    if: Records\value\type_of(limit_value) = Types\arena_to_ref_lmx\size(arena)
                        limit_extent :@size_t (cast: (@size_t) limit_value)
                        if: limit_extent@ = 0U
                            limit_zero := 1
                    limit_axis += 1U
                if: limit_zero = 0
                    limit_axis := 0U
                    while: limit_axis < length(shape)
                        limit_value :@byte (cast: (@byte) Records\owner_index_to_ref\read(shape limit_axis))
                        if: Records\value\type_of(limit_value) = Types\arena_to_ref_lmx\size(arena)
                            limit_extent :@size_t (cast: (@size_t) limit_value)
                            if: limit_count > limit_bound / limit_extent@
                                LowerOut\text_to_int\release(element_text)
                                return: Walk\state_rule_to_int\refuse(state "the written extents of an Array multiply to more elements than a size can count")
                            limit_count := limit_count * limit_extent@
                        limit_axis += 1U
'''
with open(BASE, encoding='utf-8', newline='') as f:
    text = f.read()
assert '\r' not in text, 'CRLF in the base file'
lines = text.split('\n')
hits = [i for i, l in enumerate(lines) if ANCHOR in l]
assert len(hits) == 1, 'anchor found %d times' % len(hits)
i = hits[0]
assert lines[i].startswith(' ' * 16 + '#'), repr(lines[i][:40])
new_lines = lines[:i] + BLOCK.rstrip('\n').split('\n') + lines[i:]
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(new_lines))
print('inserted %d lines before line %d' % (len(BLOCK.rstrip('\n').split('\n')), i + 1))
