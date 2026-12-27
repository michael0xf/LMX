# finally, slice 4a: a failure that leaps (mac-sonnet, 27 December 2026): for opus

`python3 -I apply.py KERNELFOLDER`. BASE: kernel 227 (7098bae00) with `finally2` (4427a6b20) and `finally-flag` (1cc70af88).
layout.lm2, message.lm2, thread.lm2, walk.lm2.

**Written now** (translator). An implicit failure `interpreter` that leaps from below, or from the scope's own statements, runs the actions of the
scopes it passes, innermost first, and goes on. Where no catch stands above, the actions run and the program ends with the same words. 227 skips the
action silently.

**How.** A scope of a program method with statements after its `finally:` links a guard of its own, as a covered call does: `jmp_buf` in the method,
`if: c.setjmp = 0` over the rest of the block. A leap lands there: the guard is put back, the action runs, the failure is raised again with the words
the Thread kept (`leap_words`, `leap_aborts`). Every way out of the scope puts the guard back first. A method without `finally` pays nothing; a scope
pays one `setjmp` for each entry.

**Locals.** C calls a local indeterminate after the leap if the scope changed it. The acceptance compiles without optimisation; with clang and
gcc 14 at -O2 on the Mac the values are right all the same.

**For the owner records** of mac-opus, when they come back: the landing has to put their top back too, as the guard of a call does.

**Not yet:** a stop (slice 4b).

**Rows** ACCEPTANCE-ROWS.tsv: finally_leap 0.

Checked on the Mac over 227 with the two shares, with the tool of the third generation: generations equal, interpreter check failed 0, main's C the
same to the byte (MAIN SAME); 77 rows with no difference made by this share.
