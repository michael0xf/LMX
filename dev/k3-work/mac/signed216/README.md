# A call of an address that is no method of the program, through a place of a signature (mac, 25 December 2026, over 216)

`kernel-3/kernel` (interpreter, walk, native_rows, native_thunks) are whole files over `BASE`. Test `kernel-3/tests/c_signed_call.lm2`, row in `ACCEPTANCE-ROWS.tsv`. Supersedes ../signed215.

The walk, at every compiled call of a program through a place of TYPE `@S`, writes a line with the path of the signature's Structure and the classes of its result and inputs (the inputs as the walk lists them: `int: a b` is two). native_thunks counts the shape with the others and writes a row {`=path`, classes, the thunk of the shape} into `lm_program_c_rows`. The interpreter, where the address is no record of its own, finds the row by the path and calls the thunk with the address as `entry`; the graph is never handed to such an address. No row: refused by words. The kernel's own C gets no rows and is as before.

A signature gets no row where its Structure takes anything beyond its inputs (throws, hidden places), or where an input has no TYPE the walk holds. An address that is a method of the program is met first, as before. One row for one Structure, under however many names.

PROOF (macOS, 25 December, over 216, db1799ad2a): generations equal; the C and text of main by main's own tool and by the new one the same; 277 cases asked, 277 passed. `c_signed_call`: the address of `abs` and of `strcmp` that C gives, compiled and by the interpreter, with a call of C beside them.

NOT CHECKED: a signature with throws or with a C structure by value. By the second count `sljit_int` and `sljit_wide` pass the call of the made code and stop further on, on «a path whose Structure is not found is not interpreted yet». Seen, not of this share: a value of a call of C taken straight into a place of a signature TYPE (`f :@S c.dlsym(…)`) does not build ("a cast TYPE that is not one system TYPE name").
