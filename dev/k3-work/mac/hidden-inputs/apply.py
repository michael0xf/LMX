# An input a method only hands on to its neighbour is not asked of its caller (mac, 26 December 2026; FINDS-RULES row 10, LMX_semantics :1230: an explicit
# argument sets the input): the walk asked what a call already gives only of a call by path; a plain call of a neighbour now asks it too. apply.py KERNELFOLDER
import os, sys
p = os.path.join(sys.argv[1], 'walk.lm2')
s = open(p, encoding='utf-8', newline='').read()
old = '''                    if: called != 0 && (plain != 0 || Walk\\state_node_name_to_int_reads\\reaches(state called name call_node) != 0 && Walk\\state_node_name_to_int_reads\\given(state called name call_node) = 0)
'''
new = '''                    # a call of a neighbour by name gives its inputs as a call by path does: what it gives is not read from the caller
                    given_plain :int 0
                    if: plain != 0 && called != 0
                        kept_owner :@KernelLmx state\\reads_owner
                        state\\reads_owner := state\\group
                        given_plain := Walk\\state_node_name_to_int_reads\\given(state called name call_node)
                        state\\reads_owner := kept_owner
                    if: called != 0 && (plain != 0 && given_plain = 0 || plain = 0 && Walk\\state_node_name_to_int_reads\\reaches(state called name call_node) != 0 && Walk\\state_node_name_to_int_reads\\given(state called name call_node) = 0)
'''
assert s.count(old) == 1, s.count(old)
open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
print('a plain call of a neighbour gives its inputs')
