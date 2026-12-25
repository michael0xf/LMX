# interp (speed, 25 December): the interpreter's slow rows and a loop that does not end

`row.sh` builds a row of the second count on Linux; `whole.sh` profiles a whole run or counts its memory;
`steps/gen.py`, `one.sh` make and run ten-line programs.

**Withdrawn: there is no loop that does not end.** I had built with a tool of 214 and the sources and wrapper of 212; with both of
94b9d978d the four programs of 3 turns end and give 0. Take the tool and the tree of ONE kernel (`one214.sh`).

**parser_random, whole run** (tool 213, 1324 s user): `Names arena_slot lookup` 45.9 %, of it the print of a method's
code (`code_deep_named`) 36 %; `Tables head_key_find` 10.5 %. Peak 1.36 GB: names rows 528 MB of asked bytes
(6.0 M names bound at run), the interpreter's lists per call, description values 316 MB, the name table 270 MB.

**The second count's rows need `LMX_KERNEL_TEST_ROOT`**: without it lexer, parser_set, reader_check and walk_check end
early with 1, and their times are no times of the rows.
