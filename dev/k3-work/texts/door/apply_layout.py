# apply_layout.py FILE: the cells of the text door in layout.lm2
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def r(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:70]); t=t.replace(o,n)
r("        KernelChunk:\n","""        # THE TEXT DOOR (kernel/door.lm2): a document that came whole, on the heap, and the queue of them between the lane that reads the input and the owner; `text` to `held` are the reading lane's alone: the
        # document that is gathered, and the length of its name (0: its first line begins no block)
        DoorDocument:
            next :@DoorDocument
            text :@char
            count :size_t
        DoorInput:
            first :@DoorDocument
            last :@DoorDocument
            text :@char
            used :size_t, room :size_t
            named :size_t
            # what was read of the input and not yet given out: a block of 4096 bytes, from `from` to `held`
            block :@char
            from :size_t, held :size_t
        KernelChunk:
""")
r("            platforms :int\n","            platforms :int\n            # the open text door of the program (DoorInput, kernel/door.lm2); 0 till its first `Door\\answered()`\n            door :@\n")
open(p,'w',encoding='utf-8').write(t)
