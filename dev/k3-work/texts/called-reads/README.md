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
2. A declared value that surely needs its own place, or a place of the group computed after it, is refused by words, as at the top level: «the declared value of a place needs that place before it has a value». Before: 0 in silence. The interpreter says «a declared value is named before it is computed at the call».

Tests: called_reads, eight right programs; translate_called_reads, four refused texts. Each of the twelve was asked of the interpreter: the same answers but one.

THE ONE THAT DIFFERS: the method called reads the place under a condition that does not hold (`if: k = 0`, `return: 4`, then `return: r`). The interpreter gives 4; the translator refuses, for it does not weigh conditions. Such a program was compiled before, and gave 4.

NOT EXAMINED: the same shallow look serves another question, whether a call leaves out an input that has NO value and that the method reads. Looking deeper there refuses two calls of the kernel itself (L1Unit\write, `holder`; L1EmitHeader\parts\includes, `unit`). Whether these are faults of the kernel or of the look I have not read; that question keeps its old look.

PROOF (RP9): running, not ended.
