# interp (speed, 25 December): the interpreter's slow rows and a loop that does not end

`row.sh` builds a row of the second count on Linux; `whole.sh` profiles a whole run or counts its memory;
`steps/gen.py`, `one.sh` make and run ten-line programs.

**A loop that does not end** (to be passed to the interpreter's owner): `while: i < 3U` with the body `i := i + 1U`
alone, or with a store into a Structure's field, or with a call of the program's method, does not end in 100 s when the
method is left to the interpreter; compiled it ends; with an `if:` or a `c.printf` in the body it ends.

**parser_random, whole run** (tool 213, 1324 s user): `Names arena_slot lookup` 45.9 %, of it the print of a method's
code (`code_deep_named`) 36 %; `Tables head_key_find` 10.5 %. Peak 1.36 GB: names rows 528 MB of asked bytes
(6.0 M names bound at run), the interpreter's lists per call, description values 316 MB, the name table 270 MB.

**The second count's rows need `LMX_KERNEL_TEST_ROOT`**: without it lexer, parser_set, reader_check and walk_check end
early with 1, and their times are no times of the rows.
