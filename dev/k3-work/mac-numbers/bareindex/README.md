# bareindex: an element through a bare `@`

`source[i]` where `source :@` holds an Array whose element TYPE is known only as the program runs (the library's `arrayRead` and `arrayWrite`; fable_pc, 27 December).
A read takes the TYPE of the place the value goes to (or of the operand beside it); the element is converted by the table of the actor that runs. A write converts the value into the
element's TYPE; a number is neither read out of nor written into an entry of a Structure: it is an address.

    python3 -B bareindex/apply.py TREE      (names.lm2, walk.lm2, interpreter.lm2; over release 229 or 230)

Not yet: `p[i] += v` and a group assignment through a bare `@`.

**Rows of the whole table that this part turns** (found by opus's trial t231c): `probe_read_int` now answers 6; `entry_lmx_bare_number` (`p :@ @ElRec`, `p[0] := 7`), refused at the
translation by 230, translates and stops as the program runs (abort: «a number is not written through a pointer into what is no Array of numbers: p»). By fable_pc's ruling of
27 December the written value of a bare `@` is no proof of what it holds.
