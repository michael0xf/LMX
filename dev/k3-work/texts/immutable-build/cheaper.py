# cheaper.py KERNELFOLDER, for 231, over immutable-build (b6465ee19): a program that never writes the word `immutable` pays nothing for the check of 9.3.2. The word is remembered
# when a text gives it (Names intern), as the words of the numeric TYPEs are; the names of the kernel's own snapshot are not interned again, so the kernel's word does not count
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8',newline='').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8',newline='').write(s)
ed('layout.lm2',("""            immutable_asked :@KernelLmx
""","""            immutable_asked :@KernelLmx
            # 1 from the moment a text gives the word `immutable`: without it no branch stands under it, and the trees are not walked for one
            immutable_met :int
"""))
ed('names.lm2',("""                # the word of the system TYPE `decimal`, met: the roots remember it (layout.lm2, decimal_written)
""","""                # the modifier `immutable`, met (layout.lm2, immutable_met)
                if: count = 9U && bytes[0] = 'i' && bytes[1] = 'm' && bytes[2] = 'm' && bytes[8] = 'e' && Memory\\left_right_count\\compare((cast: (@) bytes) "immutable" 9U) = 0
                    arena\\immutable_met := 1
                # the word of the system TYPE `decimal`, met: the roots remember it (layout.lm2, decimal_written)
"""))
ed('unit.lm2',("""                        if: outcome = 0
                            broken_branch := ""","""                        if: outcome = 0 && arena\\immutable_met != 0
                            broken_branch := """))
ed('interpreter.lm2',("""                    if: flow = Interpreter\\flows\\next && group != 0
                        asked_root :@KernelLmx group
""","""                    if: flow = Interpreter\\flows\\next && group != 0 && arena\\immutable_met != 0
                        asked_root :@KernelLmx group
"""))
print('cheaper lies')
