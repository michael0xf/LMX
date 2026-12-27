# `%`, `%=` of `decimal` and `real`, `**`, `**=` of `real` (opus, plan item 12; B08 :2464)

`apply.py TREE` over release 225 (`lmx-dev/libraries/number/number.lm2`, `third_party/.../libbf/lmx_real.c`, `walk`, `operations`, `interpreter_numbers`).

- `%` cuts the quotient toward zero, as C's `%` and `fmod`: the sign is the dividend's. decNumber `decQuadRemainder`, LibBF `bf_rem` with `BF_RNDZ`. Both roads.
- `**` of a real takes a whole exponent (the product of n factors, `number.power`); a floating exponent stays refused, as `decimal ** fraction`.
- Still refused after this: a number past 2^64 without a TYPE; `decimal ** fraction`; context methods of `real` and `decimal` (B07). The old names `Decimal\`, `Real\` in the promise programs P14 are gone since 211; the value checks are the two rows.
- Rows: `real_decimal_signs`, `real_decimal_signs_interpreted` (`packages: number`). On the Mac over 225: generations 2 and 3 equal, both pass.
