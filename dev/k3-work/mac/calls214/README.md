# Calls of C: nested ones, those in bit expressions, pointers to a TYPE of C (mac, 25 December 2026, over 214, for 216)

`kernel-3/kernel` (walk, native_rows, native_thunks) are whole files over `BASE`. Tests: `kernel-3/tests/c_nested_call.lm2`, `c_macro_pointer.lm2`, rows in `ACCEPTANCE-ROWS.tsv`.

1. **A call of C that is an actual of another** (`c.sljit_emit_op1(… c.SLJIT_S(place) …)`). The key of the row holds it as it is written, `c.NAME(` its actuals `)`, and the thunk writes it so: LMX needs no TYPE of its result. The interpreter gives the inner actuals to the same thunk. Up to eight levels.
2. **A call of C that is an operand of `|`, `&` or `^`** going into a place of an integer TYPE gets a row in that TYPE: cutting to an integer commutes with these operations. It had no row before.
3. **A pointer to a TYPE of C goes to a call of C by that TYPE** (asked by opus: `c.FD_SET(fd @group)` did not build, for FD_SET is a macro and takes `fd_set *`). The key says `@c.fd_set` where it said `@`, so two calls with different pointees are two rows; the interpreter, which holds no TYPE of C behind a pointer, finds such a row by the bare `@` where it is the only one.

NOT in this share: the general guard for a macro that cannot be written as a thunk in some other way (a macro that wants a constant or an lvalue); `sljit_int` and `sljit_wide` go further than before and stop on `f_bits(x y)`, a call of machine code by a place of a signature TYPE — that is the next share.

PROOF (macOS, 25 December, over 214, 94b9d978d): generations equal; the C and text of main by main's own tool and by the new one the same; 256 cases asked, 256 passed. The five rows of the second count that gave the table answer still give it.
