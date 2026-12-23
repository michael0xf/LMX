# Reference changes of coder (22 December): one writer, the least signed values

## walk-own-reference.txt

- The two records `fold_the_least_int_…` and `fold_the_complement_that_is_the_least_int_…`: the walk's text of the computed number is its numeral `-2147483648`,
  not `(-2147483647 - 1)`. html/LMX_semantics.en.md: «For a standalone number obtained by computation the canonical spelling of the result supplies the name»,
  and the numeral read back builds the same record `{int -2147483648}`. The two names say "by its numeral"; their byte counts are recomputed by script.
- `fold_the_least_long_long_…` is unchanged: `(-9223372036854775807LL - 1)`. The least value of long and of long long is written so on every machine, by
  TYPE: its numeral builds no such record (below), and a text is carried to other machines.

## Facts the rule stands on (measured 22 December on a standalone source line)

- `-2147483648` builds `<int>` (on every target: int is 32 bits on both).
- `2147483648` builds `<long>`; `-9223372036854775808` builds `<long>` — these two are LP64.
- `-9223372036854775808LL` and `…808L` are refused («an operation whose operands only a conversion joins -»), by the former tool too: not mended here.
  `int32_t` / `int64_t` numerals answer «not written in this slice», former tool too.

## A fault found and mended

The former tool wrote into C, for the folded initial values, `long least_long = -9223372036854775808L;` and `long long least_longlong =
-9223372036854775808LL;` (C99 6.4.4 types neither). The writer of C now gives `(-9223372036854775807L - 1)` and `(-9223372036854775807LL - 1)`.
