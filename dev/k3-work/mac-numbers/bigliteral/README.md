# A whole number past 2^64 - 1 with no suffix is a `bigint` (LMX_semantics :666, :667: the table of TYPEs of a number written without a suffix)

`apply.py TREE` over release 225 (`literal`, `walk`).

- The record of such a numeral stays its spelling (no carrier holds it); the word `bigint` is now met as where it is written, so a program that does not write it gets the TYPE and the library (`packages: number`, `number.bigint`). A sign with such a literal reads it from the spelling, as a written number beside a bigint is read: `123456789012345678901234567890 % 1000` was refused even where the program wrote `bigint` ("an operator stands where its operand is missing").
- Not in it: `n := …` declares nothing in this kernel for any value (`n := 5` is refused too), so a huge literal declares no name by `:=`.
- Rows: `big_literal`, `big_literal_interpreted` (`packages: number`). On the Mac over 225: both pass, and the promise programs P02, P02b, P02c.
- `big_numeral_without_place` asked for the old words ("a TYPE only as a bigint, in a program that writes `bigint`"); the literal is a bigint by itself now, so its refusal is the missing library (`packages: number`, exit 11 as before). `apply.py` changes the row.
