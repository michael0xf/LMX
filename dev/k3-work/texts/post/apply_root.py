# apply_root.py FOLDER: the turns of the ROOT send its letters and take one letter a turn (stub.lm2, exchange.lm2, layout.lm2); agreed with fifth, 23 December. FOLDER holds the three files
import sys,os
d=sys.argv[1]
def lay(name,prs):
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:80]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('layout.lm2',[("            leaving :@\n            leaving_last :@\n","""            leaving :@
            leaving_last :@
            # how the turns of the program's own Thread exchange letters (Exchange item_end turned), laid by its first `post:`: a program that writes none has 0 here, and nothing of the exchange is in it
            exchange :@
""")])
lay('exchange.lm2',[("""        arena_kind_wait_path_inputs_value:
""","""        # THE TURNS OF THE ROOT. Every other Thread is stepped by its lane, whose Turn finish sends the letters and whose body takes one; the CODE of the root is called by `main` (stub.lm2), which asks this method through
        # KernelArena exchange. end 1: the letters of the turn that is over leave. end 0: one letter of the box is served, a turn of its own (15.5.1), and what it laid leaves; 1 where there was one
        Turned :: @(Exchange\\item_end)
        item_end:
            item :@KernelLmx
            end :int
            return: int
            turned:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(item)
                if: end != 0
                    Exchange\\arena_item_success\\boundary(arena item 1)
                    return: 0
                letter :@KernelLmx ThreadMail\\item_queue_to_ref_lmx\\take(item Post\\lane\\inbox)
                if: letter = 0
                    return: 0
                outcome :int Exchange\\served\\done
                kind :int Exchange\\letter_to_int\\kind(letter)
                if: kind = Exchange\\kinds\\call
                    outcome := Exchange\\call\\run(letter)
                if: kind = Exchange\\kinds\\reply
                    outcome := Exchange\\reply\\run(letter)
                Exchange\\arena_item_success\\boundary(arena item (cast: (int) (outcome != Exchange\\served\\memory)))
                return: 1
        ---
        arena_kind_wait_path_inputs_value:
"""),("                ask\\to := to\n","                ask\\to := to\n                arena\\exchange := (cast: (@) @(Exchange\\item_end\\turned))\n")])
lay('stub.lm2',[("""                fields :@ThreadFields Thread\\item_to_ref_ThreadFields\\fields(thread)
                if: fields = 0 || Memory\\flag\\load(fields\\success) != 0 || Thread\\item_to_int\\running(thread) = 0
                    return: 0
""","""                fields :@ThreadFields Thread\\item_to_ref_ThreadFields\\fields(thread)
                if: fields = 0
                    return: 0
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(thread)
                turned :@Exchange\\Turned 0
                if: arena != 0
                    turned := (cast: (@Exchange\\Turned) arena\\exchange)
                # the letters of the turn that is over leave, whatever comes next
                if: turned != 0
                    turned(thread, 1)
                if: Memory\\flag\\load(fields\\success) != 0 || Thread\\item_to_int\\running(thread) = 0
                    return: 0
                # one letter of the box, one turn, then the CODE at its entry, so that neither starves the other
                if: turned != 0
                    if: turned(thread, 0) != 0
                        if: Memory\\flag\\load(fields\\success) != 0 || Thread\\item_to_int\\running(thread) = 0
                            return: 0
                        return: 1
"""),("""                Thread\\item_to_int\\leave(thread)
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(thread)
                if: arena = 0
                    return: result
""","""                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(thread)
                # a root that returns has ended its last turn well: what it laid leaves before the program ends
                if: arena != 0
                    if: arena\\exchange != 0
                        turned :@Exchange\\Turned (cast: (@Exchange\\Turned) arena\\exchange)
                        turned(thread, 1)
                Thread\\item_to_int\\leave(thread)
                if: arena = 0
                    return: result
""")])
lay('thread.lm2',[("""                if: Schedule\\item_now\\wait(schedule Clock\\ulong\\now()) != 0 || RunningLane\\arena_schedule\\start(own schedule) != 0
                    return: 0
                return: made
""","""                if: Schedule\\item_now\\wait(schedule Clock\\ulong\\now()) != 0 || RunningLane\\arena_schedule\\start(own schedule) != 0
                    return: 0
                # the maker may be asked by the Thread it made without ever posting itself: its turns take letters from now on (Exchange item_end)
                arena\\exchange := (cast: (@) @(Exchange\\item_end\\turned))
                return: made
""")])
