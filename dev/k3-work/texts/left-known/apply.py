# apply.py KERNELFOLDER, over the released kernel: a refused method of a field that is left out already is nothing new (unit.lm2 left). Where it came back by a road that no record tells, it was noted
# again as new, and the whole program was translated again without end. Now the list grows with every pass, or the next pass is the last
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('unit.lm2',('''                    if: found != 0U
                        kept :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, 2U * sizeof(@), sys.alignof(@)))
''','''                    # one that is left out already and came back by a road that no record tells is nothing new: the next pass would be this one again
                    known :int 0
                    left_link :@@ (cast: (@@) arena\\aimed_left)
                    while: found != 0U && left_link != 0 && known = 0
                        if: (cast: (@byte) left_link[0]) = (cast: (@byte) record[0])
                            known := 1
                        left_link := (cast: (@@) left_link[1])
                    if: known != 0
                        state\\aimed_failed[found] := 0
                        found := 0U
                    if: found != 0U
                        kept :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena, 2U * sizeof(@), sys.alignof(@)))
'''))
print('left-known lies')
