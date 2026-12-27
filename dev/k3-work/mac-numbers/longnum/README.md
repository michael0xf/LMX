# A long fraction beside a `decimal` or a `real` in the interpreter (opus, 27 December: a numeral takes the TYPE of its neighbour from its TEXT on both roads)

`apply.py TREE` over release 225 (`interpreter`, `interpreter_numbers`), alone or after `realsigns` and `decpow`.

- A fraction of more digits than a machine value holds has no exact carrier and was read as C's `double`; beside a `decimal` or a `real` there is no route from `double`, so `y := 1.000000000000000000000001` and `y < 1.414213562373095048801688724209697` said "no row of the conversion table". The translator read the text.
- The value now keeps the cell it was written in (`StaticValue slot`, a field nothing else read); it is kept by one `-` over the numeral, forgotten by every other writer of a floating value. Where such a value is put into a `decimal` or a `real`, the text is read. Beside a `double` it is the `double` it was.
- `-(-x)` stays refused, on both roads: the translator reads a numeral or one `-` over it, a second minus is a computed `double`.
- Rows: `long_numeral_decimal`, `long_numeral_decimal_interpreted` (`packages: number`): the number is 1 as a `double`, and every check tells the two apart.
