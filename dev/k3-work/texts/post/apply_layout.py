# apply_layout.py FILE: the waits of a Thread in layout.lm2, for exchange.lm2
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def r(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:70]); t=t.replace(o,n)
r("        KernelChunk:\n","""        # a `post:` that waits for the outcome of its call (kernel/exchange.lm2): its number and the method that makes the calls of its answers
        ExchangeWait:
            next :@ExchangeWait
            number :ulonglong
            answers :@
        KernelChunk:
""")
r("            platforms :int\n","            platforms :int\n            # the waits of the Thread of this arena (ExchangeWait) and the number given last, which never comes twice\n            waits :@\n            wait_last :ulonglong\n")
open(p,'w',encoding='utf-8').write(t)
