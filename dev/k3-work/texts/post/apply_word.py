# apply_word.py FILE: whether a handler of `unanswered:` declares `time` or `state` is asked by a text of C: the storage of an interned name has no NUL behind it (24 December); exchange.lm2 of 2b9778d65 or 6206c06e0
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def r(o,n,c=1):
    global t
    assert t.count(o)==c,(t.count(o),o[:90]); t=t.replace(o,n)
r("        arena_handler_name_to_int:\n            arena :@KernelArena\n            @KernelLmx: handler name\n            return: int\n            # whether the handler has an input of that name\n",
  "        arena_handler_word_to_int:\n            arena :@KernelArena\n            handler :@KernelLmx\n            const: word :@char\n            return: int\n            # whether the handler has an input of that name; a text of C, for the storage of a name of the arena has no NUL behind it\n")
r("equals(arena declared (cast: (@char) name\\storage)) != 0","equals(arena declared word) != 0")
r("Exchange\\arena_handler_name_to_int\\declares(arena ask\\handler timed)","Exchange\\arena_handler_word_to_int\\declares(arena ask\\handler \"time\")",2)
r("Exchange\\arena_handler_name_to_int\\declares(arena ask\\handler stated)","Exchange\\arena_handler_word_to_int\\declares(arena ask\\handler \"state\")",2)
open(p,'w',encoding='utf-8').write(t); print('laid')
