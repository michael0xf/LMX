# `quantize` and `round` of a decimal (B07; opus agreed to points 1 and 2 of PROPOSAL.md, 27 December)

`apply.py TREE` (`number.lm2`, `interpreter_numbers.lm2`), after `decpow`.

- `number.decimal\quantize\run(x like)`: `x` rounded to the exponent of `like`, half even. `number.decimal\round\<half_even | half_up | down | up | floor | ceiling>(x like)`: the same by the named rounding. `like` is a value; no context object, no state. A result past 34 digits, a NaN, one infinity alone give NaN (`decQuadQuantize`).
- Library code. One line of the kernel's besides: the interpreter calls a method of a library natively only where the product holds it, so the list of the methods of decimal takes these seven (a program that writes `decimal` translates them; a program without the library translates nothing more).
- Rows: `decimal_round`, `decimal_round_interpreted` (`packages: number`); the values are those of the General Decimal Arithmetic (Python's `decimal` at 34 digits gives the same).
- The context object, traps, status and anything for `real` stay "the fixed profile" (promise table).
