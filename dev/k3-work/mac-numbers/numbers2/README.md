# Two silent wrong answers with numbers (opus; books s0056/01d, s0221/01b; for 225)

`apply.py TREE` over release 224 (`conversion_table`, `literal`, `walk`, `interpreter`, `reader`, and six tests).

- The initial table has no route from a floating value into an integer place (LMX_semantics 2.6): refused on both roads, naming both TYPEs. A written fraction too (`x :int 1.5`, `x := 1.5`, `return: 1.5`); a whole one (`1.0`, `1e3`, `-2.0`) keeps its value; a `bool` asks only whether it is 0; `cast:` or a row of the program's own has its value.
- A number that is none (`08`, `0x`, `1e`, `12abc`, `5uu`, `1.5.5`) in a declaration of a system TYPE stops the reading with words that name it; an operand is refused by the translator with the same words; a suffix that no TYPE holds: «fits no numeric TYPE». Free numbers in data stay names (g0193/03a).
- Tests that leaned on the silent way say the loss now: `conversion_table`, `conversion_rule`, `call_result` (`cast:`), `array_other_type` (int into double), `family_types` and its control (64 cells, `cast:`).
- On the Mac: generations 2 and 3 equal, the six tests and seven new rows pass; neighbours (376 rows with numbers) running.
