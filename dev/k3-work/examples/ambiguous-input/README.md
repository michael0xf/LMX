# Item 28, part 1: a name that two inputs bear is refused (examples, 25 December 2026)

`apply.py KERNELFOLDER` (interpreter.lm2), over fd4d6a9c3 with `../nine/` applied first (216 holds them). `read(x := 5)` with two inputs `x` gave 8, silently; now refused with the words of the translator, «the name is declared more than once at this level; write (i)name».
Case `interpreter_ambiguous_input` (row in `ACCEPTANCE-ROWS.tsv`): 0, asked of the interpreter. By position 8; the named call refused; a bare `x` of the DATA read and written, and a bare local declared twice, were refused already (B5): the case holds them too.

The translator on the same bare names (not changed): two locals `a`, read or written bare, refused 11 in the same words; two `x` of the DATA, read or written bare by a method, refused 15 at the header («no TYPE text … at the name x»): not silent, but the wrong class, which part 3 (the header) mends.
The table's rows are not touched: the change is in a call by name alone.

macOS, a tool built from the seed (215) through two steps: the case, interpreter_check, interpreter_groups, interpreter_method, interpreter_path 0. Linux not run.
