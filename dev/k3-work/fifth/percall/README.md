# The callee's copy of an owner's place is made AT THE CALL (fifth, 25 December; over main 10c3b39fc) — mends a wrong value
Before: the caller copied the value into its local at its own HEAD, so a store made before the call was not seen (`Shared\n := 7`, the callee read 5).
Now: the local of the call site is declared at the head, and the value is copied inside the call (`Records\place_source_bytes_to_ref`), one local for
each call site (LMX_semantics 17.2, 17.3; fable_pc). Files: kernel/walk.lm2 (`hidden`, the foreign branch only), kernel/records.lm2.
Cases (tests/, rows.tsv): stale_int, stale_zero, stale_bump (2 and 2), stale_twice (two calls in one expression), stale_loop, stale_actual — PASS;
168 of 168 named before the last three were added. stale_computed (`n :int base + 1`) is refused by words today («a declared value that names another
input…»): it does not run at the head; not in the table. A declared value with no address (a literal expression) stays at the head.
Calls of one translation of the kernel (speed's calls.sh): 2 966 375 028 before, 2 963 066 536 after.
NOT run: the interpreter's answer to these cases; the whole table. Overlap: sonnet's `pick` after «@lm_h» (join206) stays after this call's text.
