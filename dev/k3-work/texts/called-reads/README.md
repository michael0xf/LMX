# Who reads a place whose declared value is a call (25 December 2026, over 207, d68226d63, and ../own-initial)

Found while the silent 0 of ../own-initial was looked into, and worse than it: a RIGHT program read 0.
```
Main:
    r :int F\seven()
    P:
        return: int
        read:
            return: r
    return: int
    go:
        return: P\read()
```
gave 0 compiled and 7 interpreted. The declared value of `r` is computed at the head of a method that reads `r`; whether it does was asked of the method's own text and of the methods of its own group, and a call by a path, `P\read()`, was not looked into. A method of one line, `return: r`, was not looked into either, in the group itself.

`apply.py KERNELFOLDER`, walk.lm2 and layout.lm2, by words:
1. The method called is found by the words of the call, from the method where the call stands, in the group or in any group inside it. A nearer place of the name is another place; an input that the call itself gives, by its label or by its position, is no read of the caller's.

Test: called_reads, nine right programs; each was asked of the interpreter too, the same answers.

NOT HERE: a declared value whose call does read its own place, or a place computed after it, still gives 0 in silence; the interpreter stops, «a declared value is named before it is computed at the call». opus, by the book (17.3.4): the program is to stop where the read is reached and not to be refused before. ../not-ready.

NOT EXAMINED: the same shallow look serves another question, whether a call leaves out an input that has NO value and that the method reads. Looking deeper there refuses two calls of the kernel itself (L1Unit\write, `holder`; L1EmitHeader\parts\includes, `unit`). Whether these are faults of the kernel or of the look I have not read; that question keeps its old look.

PROOF (RP10, macOS, 25 December, over d68226d63 with ../own-initial laid): generations equal, C c3ee46a9e1aa51cc; the C of main by the two tools the same byte for byte; 146 cases asked, 146 passed.
