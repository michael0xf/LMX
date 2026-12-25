# apply.py KERNELFOLDER: a caller whose own INPUT bears the name of an owner's place does not hand that input down for the place: it is another declaration (LMX_semantics 17.2: a nearer `x :int` hides the outer one, it
# does not become it). The callee wrote into the caller's input, in silence. Such a caller has no place of the owner to give, so the callee's is made at the call, as from a caller outside. walk.lm2, by words
import sys,os
p=os.path.join(sys.argv[1],'walk.lm2'); t=open(p,encoding='utf-8',newline='').read(); crlf='\r\n' in t; t=t.replace('\r\n','\n')
def lay(o,w):
    global t
    assert t.count(o)==1,(t.count(o),o[:120]); t=t.replace(o,w)
lay('''                        mark :size_t text\\used
                        if: foreign != 0
''','''                        mark :size_t text\\used
                        # a caller below the owner whose group declares the name itself: the header gives it no hidden formal, and its own place is another declaration
                        apart :int foreign
                        if: foreign = 0 && hops != 0U && Walk\\state_shadow_to_int\\between(state caller caller\\parent state\\want_name) != 0
                            apart := 1
                        if: apart != 0
''')
lay('''                        # a caller below the owner that declares the name itself (a formal of its own: the header gives it no hidden formal) passes the address of that place, as the owner does
                        own :int 0
                        if: hops != 0U && Walk\\state_shadow_to_int\\between(state caller caller\\parent state\\want_name) != 0
                            own := 1
                        if: (hops = 0U || own != 0) && LowerOut''','''                        if: hops = 0U && LowerOut''')
lay('''                        if: hops != 0U && own = 0 && LowerOut''','''                        if: hops != 0U && LowerOut''')
open(p,'w',encoding='utf-8',newline='').write(t.replace('\n','\r\n') if crlf else t); print('walk.lm2 3')
