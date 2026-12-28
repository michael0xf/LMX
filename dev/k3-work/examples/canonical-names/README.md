# canonical-names: `` `+`(a, b) ``, `` `var++`(x) ``, `` `?:`(a, b, c) `` (DEPTH-AND-RECEIVER-NAMES, part 2)

Over depth-call (`apply.py KERNELFOLDER`). A call whose head is a sign in backticks, with no declaration of the program under that name, is read as the occurrence of the sign (a copy of the call's node; the cell is not rewritten). The two analyses of an Array that is only read know such a write too: without that the Array became a constant table and the program died writing it.

Rows: ACCEPTANCE-ROWS-229.tsv, `canonical_*`. Not written yet: `` `:=`(x, v) `` as a statement is refused by the translator («The program has no method of this name»), the interpreter does it; in the interpreter an occurrence that is a declaration's value without brackets is not met.
