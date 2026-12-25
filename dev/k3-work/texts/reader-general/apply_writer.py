# apply_writer.py KERNELFOLDER: writer.lm2 writes what the Reader of apply.py reads. Laid by words, beside coder's change of the same file (refusal, `into`)
import sys,os
p=os.path.join(sys.argv[1],'writer.lm2'); t=open(p,encoding='utf-8').read()
def lay(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:90]); t=t.replace(o,n)
# a step of a path is an operand that waits, as the right side of any sign is: `p\-f`, `a\\b`, `a\@b` need no bracket. Where a further step follows, the `\` of it climbs from inside
# the step, and a prefix weaker than the path would take that step too: there the bracket stands
lay(r'''                if: use = Writer\use\prefix || (use = Writer\use\two && at = 1U) || (use = Writer\use\conditional && at != 0U)
''',r'''                if: use = Writer\use\prefix || (use = Writer\use\two && at = 1U) || (use = Writer\use\path && at != 0U) || (use = Writer\use\conditional && at != 0U)
''')
lay(r'''                    # an operation with nothing on its left is read as the operand that waits, whatever its sign: a bracket would make a group of it
                    if: own = ''',r'''                    # a step with another step behind it: the \ of that one climbs from inside this one, and has to stop above it
                    further :int 0
                    if: use = Writer\use\path && own != 0 && at + 1U < length(parent\node)
                        further := Writer\arena_node_use_row_to_int\gives(arena state\signs state\walk\place use Writer\arena_node_list_to_ref_sign\row(arena state\signs parent\node)) = 0
                    if: further != 0
                        Printer\state_word\write(state\page "(")
                        form\flags := Writer\flag\bracket
                        form\outer := 0
                        form\stopped := 0
                        return
                    # an operation with nothing on its left is read as the operand that waits, whatever its sign: a bracket would make a group of it
                    if: own = ''')
i=t.index('                    # `K.*` at the end of the name, as the Reader reads it (kernel/scan.lm2)\n')
t=t[:i]+r'''                    # the first member of a name may be an exact name, which ends it
                    if: bytes[i] = '.' && Scan\text_end_index_start_to_size_t\exact_end(bytes count i + 1U) = count
                        return: 1
'''+t[i:]
open(p,'w',encoding='utf-8').write(t); print('writer.lm2 3')
