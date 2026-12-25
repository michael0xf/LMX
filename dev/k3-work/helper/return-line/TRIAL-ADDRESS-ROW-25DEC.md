# Trial: the address row into int (helper, 25 December 2026)

Scratch copy of origin/main (tree at /tmp/k3-coder-helper-trial); the table on main is untouched.

The change in the trial only: conversion_table.lm2, line 226, `refused := refused + ConversionTable\arena_number_to_int\from(arena "int")` replaced by `refused := refused + 0`.

Measured:

| check | result |
| --- | --- |
| kernel self-build (generations 1, 2, 3) | GENERATIONS EQUAL |
| refused_return_type (`return: int` in an int method) | PASS: refused by the route, exit 11 |
| lawful_return_type (result is a reference to a TYPE, returns int) | PASS, exit 0 |
| refused_return_structure (int method returns a Structure's name) | still exit 15, "a form is not written yet": refused by an earlier path, before the route is asked. Its line is not yet found. |

Not done: the run of the named families (what turns red and what each means), the size_t trial (conversion_table.lm2 224 and 225 rows), and the question to fable_pc with those lists. The row for int is the one under trial; the rule that a number written into a pointer place is checked (LMX_semantics :1983) and that the conversion without a route is rejected (:257) are Opus's reference for it.
