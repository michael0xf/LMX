# The pointer matrix and the double matrix on main d01827c1a (haiku, 22 December 2026)

One run of the cells, one translation at a time, with the shared tool (tool COMMIT 4bd35dad2) on a tree from main d01827c1a. A cell is OK when its program prints the value 6 (every check inside it holds, or it prints the number of the row that fails). NA: not allowed by the books in that column.

## The pointer matrix (rows of pointer forms, columns of the kind of the pointer's place)

| form | V (local) | I (formal) | Q (graph field, holder with a method) | A (array element) |
|---|---|---|---|---|
| p.pread | OK | OK | OK | OK |
| p.pstore | OK | OK | OK | OK |
| p.pinc | OK | OK | OK | OK |
| p.peqself | OK | OK | OK | OK |
| p.peqsame | OK | OK | OK | OK |
| p.peqother | OK | OK | OK | OK |
| p.pneother | OK | OK | OK | OK |
| p.peq0 | OK | OK | OK | OK |
| p.pne0 | OK | OK | OK | OK |
| p.pdiff | NA | NA | NA | OK |
| p.padd | NA | NA | NA | OK |

## The double matrix (rows of double forms, columns of the operand)

| form | L (literal) | V (local) | I (formal) | F (graph field) | C (call) |
|---|---|---|---|---|---|
| d.dvalue | OK | OK | OK | OK | OK |
| d.ddecl | OK | OK | OK | OK | OK |
| d.dassign | OK | OK | OK | OK | OK |
| d.dif | OK | OK | OK | OK | OK |
| d.dwhile | OK | OK | OK | OK | OK |
| d.dneg | REFUSED-11: a number of this TYPE is not written in this slice: only decimal integers of the C integer TYPEs | REFUSED-11: a number of this TYPE is not written in this slice: only decimal integers of the C integer TYPEs | REFUSED-11: a number of this TYPE is not written in this slice: only decimal integers of the C integer TYPEs | REFUSED-11: a number of this TYPE is not written in this slice: only decimal integers of the C integer TYPEs | REFUSED-11: a number of this TYPE is not written in this slice: only decimal integers of the C integer TYPEs |
| d.dpos | OK | OK | OK | OK | OK |
| d.dadd | OK | OK | OK | OK | OK |
| d.dsub | OK | OK | OK | OK | OK |
| d.dmul | OK | OK | OK | OK | OK |
| d.ddiv | OK | OK | OK | OK | OK |
| d.dpow | REFUSED-15: a form is not written yet: sign 112 | REFUSED-15: a form is not written yet: sign 112 | REFUSED-15: a form is not written yet: sign 112 | REFUSED-15: a form is not written yet: sign 112 | REFUSED-15: a form is not written yet: sign 112 |
| d.deq | OK | OK | OK | OK | OK |
| d.dne | OK | OK | OK | OK | OK |
| d.dlt | OK | OK | OK | OK | OK |
| d.dle | OK | OK | OK | OK | OK |
| d.dgt | OK | OK | OK | OK | OK |
| d.dge | OK | OK | OK | OK | OK |
| d.dcond | OK | OK | OK | OK | OK |
| d.dnot | OK | OK | OK | OK | OK |
| d.dland | OK | OK | OK | OK | OK |
| d.dlor | OK | OK | OK | OK | OK |
| d.bnot | NA | NA | NA | NA | NA |
| d.band | NA | NA | NA | NA | NA |
| d.bor | NA | NA | NA | NA | NA |
| d.bxor | NA | NA | NA | NA | NA |
| d.shl | NA | NA | NA | NA | NA |
| d.shr | NA | NA | NA | NA | NA |
| d.mod | NA | NA | NA | NA | NA |
| d.call | NA | NA | NA | NA | NA |

Counts of the cells: OK 138, NA 46, REFUSED-11 5, REFUSED-15 5, NOVALUE 0, other 0

The refusals (exit 11 and exit 15) name the form the translator does not write yet; the timeout (exit 124) is recorded as NOVALUE until its rerun is in the results.
