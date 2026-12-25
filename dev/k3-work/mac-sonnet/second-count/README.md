# second-count: rows of mac-opus's second count, first share (25 December)

`apply.py KERNELFOLDER`, `interpreter.lm2`; lays over 213 (`6487dcdc4`). It keeps the line ends.

## What it does

- A floating value goes into an integer place, or comes back from a method of an integer TYPE, toward zero where the conversion table admits the pair, as the compiled program casts it (C99 6.3.1.4); a `bool` takes 1 where it is not 0.
- `!x` of a floating value is 0 or 1. It was computed as `-x`; the refusal of a floating value into an integer place had hidden that, and `double_family` showed it once the refusal was gone.
- An input left out whose place holds an Array takes the Array, not the address of its first element.
- A declaration too large to make is a failure of memory.
- `held :@Model Held\falls()`, a call that ends without a return value, is lawful (LMX_semantics :1367): the place holds no value, and reading it is refused.

## Rows

| Row | Now |
| --- | --- |
| `double_control` | 1, as the table |
| `double_family` | 0 |
| `family_types` | 0 |
| `family_types_control` | 1, as the table |
| `array_input` | 0 |
| `end_without_value` | 0 |
| `at_limit_declared` | a failure of memory, where the compiled program stops with 134: a right refusal |

## Proof

macOS, over 212 (`222390610`) with the parts of 213 (wide-operands, address-row, called-pointer, named-blocks-2, iterate-return): three generations equal, `interpreter_check` without a failure, the C and text of main the same, 168 rows of the count with no wrong value (140 the table's answer), kernel-method calls 2502184786 → 2506218918 (+0.16 %, Mac tcc).
