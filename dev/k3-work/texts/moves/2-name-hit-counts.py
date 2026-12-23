# D, second move: how many declarations a lookup met, whether the TYPE of the first is unknown, and the level it searches go into its own record; the cell and the block of a hit are actuals
import sys,re
D=sys.argv[1]+'/'
def rd(n): return open(D+n,encoding='utf-8',newline='').read()
def wr(n,t): open(D+n,'w',encoding='utf-8',newline='').write(t)
def sub(t,o,n,c=1):
    assert t.count(o)==c,(t.count(o),o[:170]); return t.replace(o,n)
t=rd('walk.lm2')
Z='met :c.NameHit sys.c\\zero(c.NameHit)'
# the hit
t=sub(t,"        state_known_into_to_int:\n            state :@WalkState\n            known :int\n            into :@NameHit\n","        state_known_cell_block_into_to_int:\n            state :@WalkState\n            known :int\n            cell :@@\n            block :int\n            into :@NameHit\n")
t=sub(t,"                if: state\\hits = 0\n                    into\\type := state\\found\n                    into\\place := state\\level\n","                if: into\\hits = 0\n                    into\\type := state\\found\n                    into\\place := into\\level\n")
t=sub(t,"                    into\\cell := state\\cell\n                    into\\block := state\\block\n                    state\\unknown := (cast: (int) (known = 2))\n","                    into\\cell := cell\n                    into\\block := block\n                    into\\unknown := (cast: (int) (known = 2))\n")
t=sub(t,"                state\\hits := state\\hits + 1\n","                into\\hits := into\\hits + 1\n")
t=sub(t,"                        state\\block := 0\n                        # the reading of the TYPE","                        # the reading of the TYPE")
t=sub(t,"                        state\\cell := cell\n                        Walk\\state_known_into_to_int\\hit(state seen into)","                        Walk\\state_known_cell_block_into_to_int\\hit(state seen cell 0 into)")
t=sub(t,"                        state\\block := (cast: (int) (names > 1U))\n","")
t=sub(t,"                        state\\cell := inner + at\n                        Walk\\state_known_into_to_int\\hit(state known into)","                        Walk\\state_known_cell_block_into_to_int\\hit(state known (inner + at) (cast: (int) (names > 1U)) into)")
# the scan of a level
t=sub(t,"                hits_before :int state\\hits\n","                hits_before :int into\\hits\n"); t=sub(t,"while: entry != 0U && state\\hits < hits_before + 2","while: entry != 0U && into\\hits < hits_before + 2")
# find
i=t.index("        state_into_to_int:\n"); j=t.index("        ---\n",i); w=t[i:j]
w=re.sub(r'state\\(hits|unknown|level)\b',r'into\\\1',w); assert 'into\\unknown_door' not in w; t=t[:i]+w+t[j:]
# the step of a path: whether the level held several Structures of the name is taken when it is told
t=sub(t,"""                        if: state\\named != 1
                            # no Structure of that name in the one the path has reached""","""                        level_named :int state\\named
                        """+Z+"""
                        met\\level := 2
                        if: level_named != 1
                            # no Structure of that name in the one the path has reached""")
t=sub(t,"""                            if: state\\named = 0
                                state\\hits := 0
                                state\\unknown := 0
                                state\\level := 2
                                state\\block := 0
                                state\\found := 0
                                """+Z+"\n","""                            if: level_named = 0
                                state\\found := 0
""")
t=sub(t,"                            if: state\\hits > 1\n","                            if: level_named > 1 || met\\hits > 1\n")
# the one that kept five of them by hand
for f in ('hits','unknown','level','block'):
    t=sub(t,"                kept_%s :int state\\%s\n"%(f,f),""); t=sub(t,"                state\\%s := kept_%s\n"%(f,f),"")
# those who read a list themselves: the resets are the empty record
L=t.split('\n'); out=[]
for l in L:
    s=l.strip()
    if s in ('state\\hits := 0','state\\unknown := 0','state\\level := 2','state\\block := 0'): continue
    out.append(l)
    if s==Z and not (out[-2].strip()=='level_named :int state\\named'): out.append(l[:len(l)-len(l.lstrip())]+'met\\level := 2')
t='\n'.join(out)
t=re.sub(r'state\\(hits|unknown)\b',r'met\\\1',t)
# find of the old name, and those who ask by find, need no level
t=t.replace(Z+"\n                met\\level := 2\n                return: Walk\\state_into_to_int\\find(state @met)",Z+"\n                return: Walk\\state_into_to_int\\find(state @met)")
t=re.sub(re.escape(Z)+r"\n( *)met\\level := 2\n(?=[^\n]*Walk\\state_into_to_int\\find\(state @met\))",lambda m:Z+"\n",t)
print('level set at',t.count('met\\level := 2'),'places'); 
print('left:',[(n+1,l.strip()[:110]) for n,l in enumerate(t.split('\n')) if re.search(r'state\\(hits|unknown|level|block|cell)\b',l)])
wr('walk.lm2',t)
l=rd('layout.lm2')
i=l.index("            # the level that is searched (1 a list of the CODE"); j=l.index("            level :int, hits :int, unknown :int\n",i)+len("            level :int, hits :int, unknown :int\n"); l=l[:i]+l[j:]
l=sub(l,"            # the slot that the declaration of the hit stands at\n            cell :@@\n","")
k=l.index("            block :int\n            # how many Structures of the name that a TYPE head names"); c=l.rindex("            # whether the declaration that is searched is one of a block that declares",0,k); l=l[:c]+l[k+len("            block :int\n"):]
l=sub(l,"""        NameHit:
            type :@KernelLmx
            place :int
            owner :@KernelLmx
            cell :@@
            block :int
""","""        NameHit:
            type :@KernelLmx
            place :int
            owner :@KernelLmx
            cell :@@
            block :int
            # the level that is searched (what place says of a hit there), how many declarations of the name it holds, and 1 where the first of them has a TYPE that the walk does not know
            level :int, hits :int, unknown :int
""")
wr('layout.lm2',l); print('done')
