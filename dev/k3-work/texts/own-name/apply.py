# apply.py KERNELFOLDER: which places of its owners a group needs is gathered from the names in its text; a name whose nearest declaration is a PLACE (an input of the group, a place of a level
# between) is that place, and names no Structure further up (LMX_semantics 17.2). walk.lm2, one place, by words
import sys,os
F=sys.argv[1]; T={}; E={}; N={}
def lay(f,o,w):
    if f not in T:
        s=open(os.path.join(F,f),encoding='utf-8',newline='').read(); E[f]='\r\n' in s; T[f]=s.replace('\r\n','\n'); N[f]=0
    assert T[f].count(o)==1,(f,T[f].count(o),o[:120]); T[f]=T[f].replace(o,w); N[f]+=1
# a word that is a place of the group itself, or of a level between, is that place and names no Structure above it: the input `lexical` of a general signature is no call of a group `lexical`
lay('walk.lm2','''                                    while: found = 0 && level_node != 0
                                        found := Walk\\state_holder_name_to_ref_lmx\\level(state level_node word)
                                        level_node := level_node\\parent
''','''                                    met_already :int (cast: (int) (found != 0))
                                    while: found = 0 && level_node != 0
                                        found := Walk\\state_holder_name_to_ref_lmx\\level(state level_node word)
                                        level_node := level_node\\parent
                                    if: found != 0 && met_already = 0
                                        level_node := node
                                        while: found != 0 && level_node != 0 && level_node != found\\parent
                                            level_cells :@@ (cast: (@@) level_node\\storage)
                                            level_at :size_t 0U
                                            while: found != 0 && level_at < length(level_node)
                                                if: Names\\arena_slot\\lookup(arena level_cells + level_at) = word
                                                    level_kind :int Printer\\arena_place\\field(arena level_cells + level_at)
                                                    if: level_kind = Printer\\field\\declaration || level_kind = Printer\\field\\record
                                                        found := 0
                                                level_at := level_at + 1U
                                            if: found != 0
                                                level_node := level_node\\parent
''')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8',newline='').write(T[f].replace('\n','\r\n') if E[f] else T[f]); print(f,N[f])
