# apply_layout.py FILE: the waits of a Thread in layout.lm2, for exchange.lm2
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def r(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:70]); t=t.replace(o,n)
r("        KernelChunk:\n","""        # a `post:` that waits for the outcome of its call (kernel/exchange.lm2)
        ExchangeWait:
            next :@ExchangeWait
            number :ulonglong
            # the calls that take the value, in their order, bound when the post was made (ExchangeAsk, each to the sender itself)
            answers :@
            # 1 since the boundary of the turn that made it: its letter has left
            sent :int
        # a letter that leaves at the end of the turn, if the turn ends well (LMX_semantics 15.8.2), with the arena it stands in
        ExchangeLeaving:
            next :@ExchangeLeaving
            letter :@KernelLmx
            to :@KernelLmx
            donor :@KernelArena
        # an `ask` that is being formed: its letter's arena, the recipient, the names and the actuals laid so far; `failed` once memory was short, and then it is not sent
        ExchangeAsk:
            donor :@KernelArena
            to :@KernelLmx
            path :@KernelLmx
            inputs :@KernelLmx
            named :size_t, given :size_t
            failed :int
            next :@
        KernelChunk:
""")
r("            platforms :int\n","            platforms :int\n            # the waits of the Thread of this arena (ExchangeWait) and the number given last, which never comes twice\n            waits :@\n            wait_last :ulonglong\n            # the letters that leave at the end of this turn (ExchangeLeaving), in their order\n            leaving :@\n            leaving_last :@\n")
open(p,'w',encoding='utf-8').write(t)
