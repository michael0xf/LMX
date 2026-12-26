# apply.py KERNELFOLDER: `S\(1)field` is not asked for the last sign of its name, for that name is a Structure and its bytes are addresses (lies over 223 alone and over any of my parts). Exact text, once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('walk.lm2',[(r"""Printer\arena_place\field(arena operands + 1U) != Printer\field\atom && length(member) > 1U && ((cast: (@char) member\storage))[length(member) - 1U] = '['""",r"""Printer\arena_place\field(arena operands + 1U) != Printer\field\atom && Printer\arena_name\composite(arena member) = 0 && length(member) > 1U && ((cast: (@char) member\storage))[length(member) - 1U] = '['""")])
