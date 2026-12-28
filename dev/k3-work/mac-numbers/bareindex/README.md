# bareindex: an element through a bare `@`

`source[i]` where `source :@` holds an Array whose element TYPE is known only as the program runs (the library's `arrayRead` and `arrayWrite`; fable_pc, 27 December).
A read takes the TYPE of the place the value goes to (or of the operand beside it); the element is converted by the table of the actor that runs. A write converts the value into the
element's TYPE; a number is neither read out of nor written into an entry of a Structure: it is an address.

    python3 -B bareindex/apply.py TREE      (names.lm2, walk.lm2, interpreter.lm2; over release 229 or 230)

Not yet: `p[i] += v` and a group assignment through a bare `@`.
