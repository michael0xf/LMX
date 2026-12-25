# A call of an address that is no method of the program, through a place of a signature (mac, 25 December 2026). UNFINISHED: do not lay it

`kernel-3/kernel` (walk, native_thunks, native_rows, interpreter) are whole files over `BASE` (215) with ../cptr215 laid. Test `kernel-3/tests/c_signed_call.lm2`, row in `ACCEPTANCE-ROWS.tsv`.

THE DESIGN (accepted by mac-opus and opus): the walk, at every compiled call through a place of TYPE `@S`, writes a line with the path of the signature's Structure and the classes of its result and inputs; native_thunks counts its shape with the others and writes a row {`=path`, classes, the thunk of the shape} into `lm_program_c_rows`; the interpreter, where the address is no record of its own, finds the row by the path and calls the thunk with the address as `entry`. No row: refused by words.

WHERE IT STANDS (macOS): the kernel translates, generations equal; the compiled part of the test passes and the rows are written. NOT YET:
1. The classes of the signature are wrong for a declaration of several names: `int: a b` of a signature gives one input (`signature_text` reads the cell as one), so every key of sljit_int says `int int` and the interpreter refuses «this call gives more actuals than the signature declares». The classes have to be taken as the walk itself lists a holder (state_holder_text_to_int\signature) or from the places of the Structure.
2. `c_signed_call` stopped on its own `c.abs(-2)` as an operand of `+` (a call of C with no row, not a fault of this share); the test is changed and not run since.
3. `sljit_wide` goes further, to «an index of what is no Array of a system TYPE or of pointers».
4. A value of a call of C taken straight into a place of a signature TYPE (`f :@S c.dlsym(…)`) does not build ("a cast TYPE that is not one system TYPE name"): seen, not looked into, not of this share.
Still to check before it is taken: a method's own address goes first; throws or a C structure by value get no call; one row for one Structure under two names; a call of C beside it.
