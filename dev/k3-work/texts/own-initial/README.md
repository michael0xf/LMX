# sys.translate and a line declared by a call (25 December 2026, over 206, c9e72137e; asked by opus)

On this text sys.translate fell by the stack, in 205 and 206, with no word said; a server that translates what it is sent would fall:
```
S:
    a :int 1
Peeker:
    return: int
    read:
        return: S\a
r :int Peeker\read()
```
Two causes, two mends, `apply.py KERNELFOLDER` (walk.lm2, layout.lm2, by words):
1. The table of what a group needs of its owner took `S`, which holds data, for a method that stands in the owner, and such a method is given EVERY place of the owner, `r` among them. A Structure that holds ready values alone takes nothing.
2. A place that its own declared value does need: written into its own hidden input without end. Now refused by words, «the declared value of a place needs that place before it has a value»: the place is not there yet, visibility goes back and up.

Test translate_own_initial, five texts: the one above; the same one level deeper; two lines that need each other (refused); a line whose call reads the very place (refused); two such lines and the call after them.

The same need INSIDE a group is mended by ../called-reads.

PROOF (RP8, macOS, 25 December, over c9e72137e): generations equal; the C of main by the two tools the same byte for byte; 142 cases asked, 142 passed.
