# bareindex: an element through a bare `@`

`source[i]` where `source :@` holds an Array whose element TYPE is known only as the program runs (the library's `arrayRead` and `arrayWrite`; fable_pc, 27 December).
A read takes the TYPE of the place the value goes to (or of the operand beside it); the element is converted by the table of the actor that runs. A write converts the value into the
element's TYPE; a number is neither read out of nor written into an entry of a Structure: it is an address.

    python3 -B bareindex/apply.py TREE      (names.lm2, walk.lm2, interpreter.lm2; over release 229 or 230)

Not yet: `p[i] += v` and a group assignment through a bare `@`.

**Where the element's TYPE is found as the program runs**: only `p[i]` of a bare `@`. A base of a named Structure (`b :@Body @Body`, `b[1]`) is read as before: its refusals stay at the translation.
A written `0` into an entry of addresses is the null address, as before; into an Array of numbers it is the number 0.

**Rows of the whole table that this part turns** (opus's trials t231c, t231e; `ACCEPTANCE-CHANGED.tsv`): `probe_read_int` → 6, `probe_write_int` → 40, `probe_write_double` → 2,
`entry_lmx_bare_number` (`p :@ @ElRec`, `p[0] := 7`) → abort as the program runs («a number is not written through a pointer into what is no Array of numbers: p»): by fable_pc's ruling of
27 December the written value of a bare `@` is no proof of what it holds.
