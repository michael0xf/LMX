# bool numbers and `-(-N)` (cloud-fable-1's finds 7, 8, 12; for 225)

`apply.py TREE` (over kernel 223: conversion_table.lm2, interpreter.lm2, writer.lm2).

- `bool` has a route to every integer TYPE, those of no rank too (schar, uchar, ushort, longlong, ulonglong).
- In the interpreter a number that is not 0 made a `bool` is 1: a method's result, a write into a place, a value kept in a record (was: the low byte, 256 gave 0).
- A sign before a number that carries its own is written with brackets, `-(-2147483648L)`: `--N` read back as the step of a variable.
- Proof on the Mac: generations 2 and 3 equal; the three finds right; 44 neighbour rows PASS. Rows: ACCEPTANCE-ROWS.tsv.
