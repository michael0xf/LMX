# The key of a call of C takes a pointer's TYPE of C from the declaration (mac, 25 December 2026, over 215, for 216; asked by opus)

`calls214` promised `@c.T` in the key and did not give it: the walk holds no TYPE for a place of a TYPE of C, so `@x` with `x :c.T` took the bare `@`, and `p` with `p :@c.T` got no key at all. On macOS the test passed by the grace of the headers, for FD_SET takes a bare address there; on Linux it did not build. Now the class is read from the declaration (`c_pointed`, walk.lm2).

`kernel-3/kernel` (walk, native_rows, native_thunks) are whole files over `BASE` (215): `calls214` and this mend. `apply.py KERNELFOLDER` puts this mend alone into a walk.lm2 that has `calls214` (216); it was checked to give the proven file. The test `kernel-3/tests/c_macro_pointer.lm2` replaces that of `calls214`: it has `sigemptyset`, `sigaddset` (macros that write through the pointer in the headers of macOS) beside FD_SET and FD_ISSET (macros in glibc), so on each platform a bare address does not build.

PROOF (macOS, 25 December): the test red before the mend (`operation on void value`), built and run after it, every key `@c.…`; generations equal; the C and text of main (fd4d6a9c3) by main's own tool and by the new one the same; 264 cases asked, 264 passed.
