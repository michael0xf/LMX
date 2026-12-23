# D, first move: the answer of one lookup of a name is a record of the one who asks (NameHit), not five fields of the walk's state. Over the files of slice 4
import sys,re
D=sys.argv[1]+'/'
def rd(n): return open(D+n,encoding='utf-8',newline='').read()
def wr(n,t): open(D+n,'w',encoding='utf-8',newline='').write(t)
def sub(t,o,n,c=1):
    assert t.count(o)==c,(t.count(o),o[:170]); return t.replace(o,n)
ALL='(cast: (size_t) -1)'
Z='met :c.NameHit sys.c\\zero(c.NameHit)'
t=rd('walk.lm2')
# the chain: find -> scan -> visit -> headed -> hit, each hands the record on
t=sub(t,"        state_known_to_int:\n            state :@WalkState\n            known :int\n","        state_known_into_to_int:\n            state :@WalkState\n            known :int\n            into :@NameHit\n")
t=sub(t,"""                    state\\first := state\\found
                    state\\first_place := state\\level
                    state\\first_owner := state\\scanned
                    state\\first_cell := state\\cell
                    state\\first_block := state\\block
""","""                    into\\type := state\\found
                    into\\place := state\\level
                    into\\owner := state\\scanned
                    into\\cell := state\\cell
                    into\\block := state\\block
""")
t=sub(t,"Walk\\state_known_to_int\\hit(state seen)","Walk\\state_known_into_to_int\\hit(state seen into)")
t=sub(t,"Walk\\state_known_to_int\\hit(state known)","Walk\\state_known_into_to_int\\hit(state known into)")
t=sub(t,"        state_container_limit_to_int:\n            state :@WalkState\n            container :@KernelLmx\n            limit :size_t\n","        state_container_limit_into_to_int:\n            state :@WalkState\n            container :@KernelLmx\n            limit :size_t\n            into :@NameHit\n")
t=sub(t,"        state_slot_limit_to_int:\n            state :@WalkState\n            slot :@@\n            limit :size_t\n","        state_slot_limit_into_to_int:\n            state :@WalkState\n            slot :@@\n            limit :size_t\n            into :@NameHit\n")
i=t.index("            visit:\n"); h=t.rindex("        state_container_cell_to_int:\n",0,i); head=t[h:i]; assert head.count('\n')<22,head
r=head.replace("state_container_cell_to_int:","state_container_cell_into_to_int:"); k=r.index("            return: "); r=r[:k]+"            into :@NameHit\n"+r[k:]
others=re.findall(r'^            (\w+):$',t[i:t.index('        ---\n',i)],re.M); print('methods of the group of visit:',others)
t=t[:h]+r+t[i:]
t=sub(t,"Walk\\state_container_cell_to_int\\visit(state container index\\cells[entry - 1U])","Walk\\state_container_cell_into_to_int\\visit(state container index\\cells[entry - 1U] into)")
t=sub(t,"Walk\\state_slot_limit_to_int\\headed(state cell "+ALL+")","Walk\\state_slot_limit_into_to_int\\headed(state cell "+ALL+" into)")
t=sub(t,"Walk\\state_container_limit_to_int\\scan(state block limit)","Walk\\state_container_limit_into_to_int\\scan(state block limit into)")
# find: a group of its own, its record given by the asker; the old name asks for the answer alone
f=t.index("            find:\n"); e=t.index("        ---\n",f); body=t[f:e]
c=t.rindex("            # whether the name that state wanted is declared where the walk looks for it",0,f); comment=t[c:f]
b=body
b=sub(b,"Walk\\state_slot_limit_to_int\\headed(state slots + position limit)","Walk\\state_slot_limit_into_to_int\\headed(state slots + position limit into)")
b=sub(b,"Walk\\state_container_limit_to_int\\scan(state cur limit)","Walk\\state_container_limit_into_to_int\\scan(state cur limit into)")
b=sub(b,"Walk\\state_container_limit_to_int\\scan(state state\\group "+ALL+")","Walk\\state_container_limit_into_to_int\\scan(state state\\group "+ALL+" into)")
b=sub(b,"Walk\\state_container_limit_to_int\\scan(state outer "+ALL+")","Walk\\state_container_limit_into_to_int\\scan(state outer "+ALL+" into)")
b=sub(b,"                state\\found := state\\first\n                state\\place := state\\first_place\n","                state\\found := into\\type\n")
t=t[:c]+"""            # the same question where the asker needs no more than the answer and the TYPE (state found)
            find:
                """+Z+"""
                return: Walk\\state_into_to_int\\find(state @met)
        ---
        state_into_to_int:
            state :@WalkState
            into :@NameHit
            return: int
"""+comment.replace("its TYPE in state found and where it stands in state place (1 a local","its TYPE in state found and all of it in the record into, where it stands in into place (1 a local")+b+t[e:]
# those who read more of the answer
def site(t,start,n,edits):
    # edits inside the n characters after the one occurrence of start
    assert t.count(start)==1,(t.count(start),start[:120]); i=t.index(start); w=t[i:i+n]
    for o,m,c in edits: w=sub(w,o,m,c)
    return t[:i]+w+t[i+n:]
FIND="Walk\\state_to_int\\find(state)"; INTO="Walk\\state_into_to_int\\find(state @met)"
t=site(t,"                found :int "+FIND+"\n                if: found != 1 && found != 2\n",400,[("                found :int "+FIND,"                "+Z+"\n                found :int "+INTO,1),("state\\first_owner","met\\owner",1)])
i=t.index("                    if: state\\place != 1\n                        # a modifier"); j=t.rindex("                seen :int "+FIND+"\n",0,i); w=t[j:i+1900]
w=sub(w,"                seen :int "+FIND+"\n","                "+Z+"\n                seen :int "+INTO+"\n"); w=sub(w,"state\\place != 1","met\\place != 1"); k=w.count("state\\first_owner"); print('row of a name: owners',k); w=w.replace("state\\first_owner","met\\owner").replace("state\\first_cell","met\\cell"); t=t[:j]+w+t[i+1900:]
t=site(t,"                if: name = 0 || "+FIND+" != 1 || state\\found = 0\n",300,[("                if: name = 0 || "+FIND,"                "+Z+"\n                if: name = 0 || "+INTO,1),("state\\first_owner","met\\owner",1)])
i=t.index("            # the word in state wanted, as the place it names or as it stands\n            named:\n"); w=t[i:t.index("            # a place of the DATA of a group, written as a step of the frame",i)]; o=w
w=sub(w,"                seen :int "+FIND+"\n","                "+Z+"\n                seen :int "+INTO+"\n"); w=sub(w,"Walk\\state_value_to_int\\aggregate(state)","Walk\\state_met_to_int\\aggregate(state @met)"); w=sub(w,"state\\place != 1","met\\place != 1"); w=sub(w,"return: spot()","return: Walk\\state_met_text_to_int\\spot(state @met text)"); w=sub(w,"state\\first_block","met\\block"); t=t.replace(o,w)
i=t.index("            # a place of the DATA of a group, written as a step of the frame"); j=t.index("            # an index, `slots[i]`: the Frame is named by its base",i); spot=t[i:j]; t=t[:i]+t[j:]
spot=sub(spot,"state\\first_owner","met\\owner"); spot=spot.replace("state\\first_cell","met\\cell")
g=t.rindex("        state_slot_text_to_int:\n",0,i)
t=t[:g]+"        state_met_text_to_int:\n            state :@WalkState\n            met :@NameHit\n            text :@LowerText\n            return: int\n"+spot+"        ---\n"+t[g:]
i=t.index("        state_value_to_int:\n            state :@WalkState\n            return: int\n"); j=t.index("        ---\n",i); w=t[i:j]; print('methods of the group of aggregate:',re.findall(r'^            (\w+):$',w,re.M))
w=w.replace("        state_value_to_int:\n            state :@WalkState\n","        state_met_to_int:\n            state :@WalkState\n            met :@NameHit\n").replace("(state first_cell, first_owner)","(met cell, owner)").replace("state\\first_cell","met\\cell").replace("state\\first_owner","met\\owner"); t=t[:i]+w+t[j:]
t=site(t,"                        if: "+FIND+" = 1\n                            declared_in :@KernelLmx state\\first_owner\n",200,[("                        if: "+FIND,"                        "+Z+"\n                        if: "+INTO,1),("state\\first_owner","met\\owner",1)])
# the five that kept the answer of an outer path by hand: an inner lookup has a record of its own now
for n in ("                kept_first_cell :@@ state\\first_cell\n","                kept_first_owner :@KernelLmx state\\first_owner\n","                state\\first_cell := kept_first_cell\n","                state\\first_owner := kept_first_owner\n"):
    print('gone:',t.count(n),n.strip()); t=t.replace(n,'')
t=sub(t,"                kept_first :@KernelLmx state\\first\n",""); t=sub(t,"                state\\first := kept_first\n","")
# those who read one list themselves
out=[]; L=t.split('\n'); k=0
S=re.compile(r'^( *)Walk\\state_container_limit_to_int\\scan\(state (.+) \(cast: \(size_t\) -1\)\)$|^( *)Walk\\state_container_cell_to_int\\visit\(state holder holder_at\)$')
sites=[n for n,l in enumerate(L) if S.match(l)]; print('own scans:',len(sites))
for n in sites:
    m=S.match(L[n]); ind=m[1] or m[3]
    if m[2]: L[n]=ind+Z+'\n'+ind+'Walk\\state_container_limit_into_to_int\\scan(state '+m[2]+' '+ALL+' @met)'
    else: L[n]=ind+Z+'\n'+ind+'Walk\\state_container_cell_into_to_int\\visit(state holder holder_at @met)'
    for q in range(n+1,min(n+22,len(L))):
        if S.match(L[q]) or L[q].strip()=='---': break
        L[q]=re.sub(r'state\\first_cell\b',r'met\\cell',L[q]); L[q]=re.sub(r'state\\first_owner\b',r'met\\owner',L[q]); L[q]=re.sub(r'state\\first\b(?! :=)',r'met\\type',L[q])
L=[l for l in L if l.strip()!='state\\first := 0']
t='\n'.join(L)
left=[(n+1,l.strip()[:120]) for n,l in enumerate(t.split('\n')) if re.search(r'state\\first\b|state\\first_|state\\place\b|state_known_to_int|state_container_limit_to_int|state_slot_limit_to_int|state_container_cell_to_int\\visit|state_value_to_int',l)]
print('left:',left); wr('walk.lm2',t)
u=rd('unit.lm2'); u=sub(u,"Walk\\state_slot_limit_to_int\\headed(state cell "+ALL+")","Walk\\state_slot_limit_into_to_int\\headed(state cell "+ALL+" 0)"); wr('unit.lm2',u)
l=rd('layout.lm2'); i=l.index("            first :@KernelLmx\n            first_place :int\n"); print(l[i-700:i+1500])
l=sub(l,"""            # where the name wanted was found: 1 in a list of the CODE of the method (a local), 2 in the group that holds it (a place of its DATA)
            place :int
""","")
l=sub(l,"""            # the level that is searched (1 a list of the CODE, 2 the DATA of the group), how many declarations of the name wanted it holds, whether the first of them has a TYPE the walk does not know,
            # and the TYPE and the level of the first
            level :int, hits :int, unknown :int
            first :@KernelLmx
            first_place :int
            # the Structure that the declaration of the first hit stands in (the one scan read), and the text a trace""","""            # the level that is searched (1 a list of the CODE, 2 the DATA of the group), how many declarations of the name wanted it holds, whether the first of them has a TYPE the walk does not know (the
            # first itself is told in the NameHit of the one who asks)
            level :int, hits :int, unknown :int
            # the Structure that scan reads, and the text a trace""")
l=sub(l,"            scanned :@KernelLmx, first_owner :@KernelLmx\n            # the slot that the declaration of the hit stands at, and that of the first hit (the row of a name: the slot it denotes)\n            cell :@@, first_cell :@@\n","            scanned :@KernelLmx\n            # the slot that the declaration of the hit stands at\n            cell :@@\n")
l=sub(l,"(an atom or the left of an assignment of `int: a b`), and whether the first one found was\n            block :int, first_block :int\n","(an atom or the left of an assignment of `int: a b`)\n            block :int\n")
l=sub(l,"        # the names of the failures that a method declares, in the order of its `throws:`","""        # THE ANSWER OF ONE LOOKUP OF A NAME, a local of the method that asks (Walk state_into_to_int find; WALK-STATE-IN-THE-FRAME, D): the first declaration met at the nearest level that has one: its TYPE (0 where
        # the walk knows none), where it stands (1 in a list of the CODE of the method, a local; 2 in the DATA of a group), the Structure that holds it, its slot there (the slot the name denotes), and whether it is one
        # of the names of a block that declares (`int: a b`). A lookup made while another is in use has a record of its own
        NameHit:
            type :@KernelLmx
            place :int
            owner :@KernelLmx
            cell :@@
            block :int
        # the names of the failures that a method declares, in the order of its `throws:`""")
wr('layout.lm2',l); t=rd('walk.lm2'); t=t.replace("(state_slot_limit_to_int headed)","(state_slot_limit_into_to_int headed)"); wr('walk.lm2',t); print('layout done')
