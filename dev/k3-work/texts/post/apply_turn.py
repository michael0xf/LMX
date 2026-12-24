# apply_turn.py FILE: the end of a turn sends the letters of the turn, or drops them (turn.lm2)
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def r(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:70]); t=t.replace(o,n)
r("                    Post\\box_to_int\\discard(mail)\n","                    Post\\box_to_int\\discard(mail)\n                    if: arena != 0\n                        Exchange\\arena_item_success\\boundary(arena item 0)\n")
r("                    Child\\parent_arena\\commit(item arena)\n","                    Child\\parent_arena\\commit(item arena)\n                    # the letters that carry calls, each on its own arena: they go last, for a recipient may answer at once\n                    if: arena != 0\n                        Exchange\\arena_item_success\\boundary(arena item 1)\n")
open(p,'w',encoding='utf-8').write(t)
