# sliceonly: an operation of slices alone stored into a slice

`c[0:2] := (a[0:2] * b[2:4])`, `q[1:3] := q[0:2] + 1`: no operand writes a length, so the operation is computed in place in the copy that the first slice operand is
read into (each element from the same index alone), and that copy is stored. The source is read before the first write, so an overlap reads the old elements.
The lengths are compared as the program runs: between the operands with the interpreter's words; against the slice on the left by the store routine, whose words
are «a slice and its source do not have the same count of elements» (the interpreter says «does not take that shape»; so it was for every store into a slice before).
Refused by words: open Arrays alone (no copy to write into), a comparison stored into a slice of `bool`, `[*]` stored into a slice.

    python3 -B sliceonly/apply.py TREE      (walk.lm2, layout.lm2; after openoperand)

черновик: нет (искали для sliceoperand); си-библиотека: не нужна. Тесты и строки — mac-haiku.

**Проверено** (`../check235.sh`, вся цепочка над окончательным 231, `build/mac/final5`, C 4428bd932a7302d9): поколения 2=3, 213 из 217; `lexer` и `parser_set` так же
падают на самом 231 без этих частей; `array_deref_operand_field` и `array_deref_operand_open` — часть `examples` до их починки `1b0bddc10`.
