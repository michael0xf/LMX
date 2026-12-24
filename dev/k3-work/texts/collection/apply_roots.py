# apply_roots.py KERNELFOLDER: what stands on the heap and points into an arena is a root of its collection: the posts that wait (their handlers, `catch:`, the Threads they name) and the packet of the lane that reads the door's input. collection, layout, door; over ff8010a7c, with or
# without speed's 3a
import sys,os
d=sys.argv[1]
def lay(name,prs):
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:110]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('layout.lm2',[('''            title :@KernelLmx
            later :int
''','''            title :@KernelLmx
            # the lane that reads the input: its packet stands in the arena, and only this names it (Collection waiting)
            lane :@KernelLmx
            later :int
''')])
lay('door.lm2',[('''                lane :@KernelLmx RunningWork\\arena_entry_argument\\prepare(arena @(Door\\payload\\listen) input)
''','''                lane :@KernelLmx RunningWork\\arena_entry_argument\\prepare(arena @(Door\\payload\\listen) input)
                input\\lane := lane
''')])
lay('collection.lm2',[('''                    roots :@KernelRootFields (cast: (@KernelRootFields) root\\storage)
                    # the rows of the descriptions that this arena made itself''','''                    # what waits stands on the heap: nothing in the arena names what it points to
                    if: state_arena\\waiting(state arena) != 0
                        return: 1
                    roots :@KernelRootFields (cast: (@KernelRootFields) root\\storage)
                    # the rows of the descriptions that this arena made itself'''),
('''                state_box:
                    @KernelLmx: state box
''','''                state_ask:
                    state :@KernelLmx
                    ask :@ExchangeAsk
                    return: int
                    # the prepared calls of a wait: a handler that stands in the graph, or in the document of an agent that no graph names, and the Thread it goes to; the rest stands in an arena of the call's own
                    handlers:
                        at :@ExchangeAsk ask
                        while: at != 0
                            if: state_value_ref_to_int\\push(state (cast: (@) at\\handler)) != 0 || state_value_ref_to_int\\push(state (cast: (@) at\\to)) != 0
                                return: 1
                            at := (cast: (@ExchangeAsk) at\\next)
                        return: 0
                    ---
                state_arena:
                    state :@KernelLmx
                    arena :@KernelArena
                    return: int
                    # THE POSTS THAT WAIT and the lane of the door (kernel/exchange.lm2, door.lm2): their records are on the heap and point into the arena
                    waiting:
                        wait :@ExchangeWait (cast: (@ExchangeWait) arena\\waits)
                        while: wait != 0
                            if: state_value_ref_to_int\\push(state (cast: (@) wait\\caught)) != 0 || state_value_ref_to_int\\push(state (cast: (@) wait\\to)) != 0
                                return: 1
                            if: state_ask\\handlers(state (cast: (@ExchangeAsk) wait\\answers)) != 0 || state_ask\\handlers(state (cast: (@ExchangeAsk) wait\\lost)) != 0
                                return: 1
                            if: state_ask\\handlers(state (cast: (@ExchangeAsk) wait\\late)) != 0
                                return: 1
                            wait := wait\\next
                        if: arena\\door != 0
                            input :@DoorInput (cast: (@DoorInput) arena\\door)
                            if: state_value_ref_to_int\\push(state (cast: (@) input\\lane)) != 0
                                return: 1
                        return: 0
                    ---
                state_box:
                    @KernelLmx: state box
''')])
