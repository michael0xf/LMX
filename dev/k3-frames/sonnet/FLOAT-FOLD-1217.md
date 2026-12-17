# The fold of floating numbers and of the known conditional (17 December 2026, sonnet)

A design note first, as OPEN-NUMBER-1217 was; it is now the record of what was decided and built. Opus asked for it on 17 December, after the first two windows of the open number were published (d1f0d8dc3 to 5677179e8), answered the questions F1 to F6 of §8 the same day, and the code followed in the commits `ae6ca4309` (the fold) and `13aff8d60` (the notation of 17 reference records), run in windows S79 and S80.

## 1. The rule and its sources

The open-number rule, said for integers in [OPEN-NUMBER-1217](OPEN-NUMBER-1217.md), holds for floating numbers too: a floating number written without a suffix binds to no TYPE until a role gives it one, and an operation of such numbers is computed in the most exact representation there is, whose result is again open.

- The author, 14 December, on `f(0.1 + 0.2)`, where no place gives a TYPE: «просто брать самое большое и точное чтобы вычислять» ([blog](../../../LMX_blog/2026-12-14-native-l2-checks-nothing.md)); 22 November «Никаких привзок ни к какому int!»; 17 December the same for integers ([blog](../../../LMX_blog/2026-12-17-author-numbers-table-overflow.md)).
- `html/LMX_semantics.en.md:172`: «A source numeral retains its typed spelling until the representation of its value is selected. In `x :ldouble 0.1`, the declaration supplies the representation, so the initializer is read directly at `ldouble` precision. A suffix such as `f` or `L` specifies the precision of the literal itself.»
- `03-KERNEL-3-ARCHITECTURE` («Числовой операнд и заполнение места»): the digits of a number that waits for its operation stay as written; a place reads them at its own precision; a ready `double` has lost what it lost.
- CORE 2.1 and `#primitive-graph-values`: the builder folds every subexpression whose operands are known and whose built-in operation gives a defined result; an undefined result is not given an invented value.
- `docs/spec/TERNARY_AND_SLICES.en.md`: «The method obtains the condition and only the selected arm».
- Opus, 17 December: the operation is computed EXACTLY as a decimal, not in the `long double` of the host (it is 64 bits of mantissa on x87 under gcc, 53 under MSVC and tcc and on arm64 macOS, 113 on aarch64 Linux, so a result in it would differ between the hosts that build the kernel); the place reads the exact digits at its own precision, one rounding.

## 2. Which numbers are known

- A floating number written without a suffix (`0.5`, `1e3`, `12.5e-2`), and an integer that is open (written without a suffix, or the result of a fold): a number that no TYPE has chosen. A floating number is read EXACTLY as a sign, a coefficient of at most 64 bits whose last digit is no zero, and a decimal exponent (the value is ± coefficient × 10 to the exponent; zero is coefficient 0, exponent 0): `Fold text_count_value_to_int real`. An open integer is the same with exponent 0 (`Fold value_to_int decimal`).
- Not known: a floating number with a suffix `f`, `F`, `l`, `L`, a hexadecimal floating number, a word, a call, a result that a typed operand made, a coefficient that needs more than 64 bits (`12345678901234567890.5`), an exponent of more than six digits. They stay as read, and so does every operation that holds one of them (the operations inside it that are known are folded all the same, as for integers).

## 3. Which operations fold

When every operand is known and open, and at least one of them is floating:

| operation | result |
| --- | --- |
| `+` `-` `*` | an open floating number: the coefficients added, taken from one another or multiplied, the exponents scaled to the smaller one or added (`Fold code_left_right_result_to_int real`: `sum`, `product`) |
| `/` | an open floating number where the quotient is a finite decimal: the common factor of the coefficients is gone, and what is left of the divisor is made of 2 and 5 only (`1 / 4.0` is `0.25`, `1e3 / 8` is `125.0`); the digits are those of the dividend times 2 and 5 to the powers that make the divisor a power of 10 (`quotient`) |
| prefix `+` `-` | an open floating number (`-0.5` is one number) |
| `<` `<=` `>` `>=` `=` `!=` | an open integer, 0 or 1, exact: the coefficients are scaled to one exponent (`ordered`), so `0.1 + 0.2 = 0.3` is 1 |
| `!` `&&` `\|\|` | an open integer, 0 or 1 (a floating operand is true where it is not zero) |

Not folded, and left as read: a division by zero, a quotient that is no finite decimal (`1 / 3.0`), a coefficient or a sum that needs more than 64 bits, a result that no `ldouble` holds (`1e5000 * 1`), the minus of a floating zero (`-0.0` keeps its sign), `%`, `<<`, `>>`, `& ^ |` and `~` with a floating operand (the walk refuses them as the operations C does not allow), a typed operand (`0.1f + 0.2`, `0.5L * 2`: C evaluates `float` and `double` in the precision of the target, FLT_EVAL_METHOD, which the host cannot assume), and everything of §2 that is not known.

## 4. The record and its name

An open floating result is a record of the decimal family over `ldouble`, as an open integer is one over its carrier. Its NAME is its exact decimal, the digits of the coefficient with a point where the exponent puts one or with an exponent where the number is very large or very small (`Fold arena_value_to_ref_lmx real_spelled`): `0.3`, `3.0`, `12.5`, `125.0`, `0.0000125`, `1e21`, `1.25e-7`, `-0.5`, zero `0.0`; the point form while the point stays within 21 digits to the right and 5 zeros to the left, the exponent form beyond. Its value is the NAME read at `ldouble` precision (`Fold arena_value_to_ref_byte finished`, then `real`: 0 where the number does not fit an `ldouble`). The TYPE of the record says only how much the host holds of the number; the name says what it is.

The role takes the digits, not the `ldouble`: a floating place that takes such a record reads the digits of its name at its own precision (`Types arena_type_record_negate digits_to_int`, one rounding), so `x :float 0.1 + 0.2` is the float nearest to `0.3`, not the float nearest to an `ldouble` that was itself rounded. The method acts only where all of these hold: the place is a floating TYPE; the record's TYPE descriptor is of the decimal family with the carrier `ldouble`; the record has a bound name; the last character of the name is a digit. The old path makes no such record (a written literal is `double` unless it has a suffix, `widest` has no name and goes to non-floating places only), so nothing of it changed; the physical check holds the case in which the cast and the digits differ (`1.0000000596046447753906251` is above the middle between 1 and the next float, the nearest `ldouble` is the middle itself, and the float is `1.00000012`).

The Printer does not write the name yet: it writes a floating number record by its value (the fewest digits that read back, a point where none is written, the exponent as printf gives it, no suffix), so the reader check shows `4.` for `1.5 + 2.5`, `1e+21` for `1e20 * 10`, and `0.1` for `0.1f`. That is the open number in the Printer, the next item; until then the references hold that notation (their content was checked against the rule, and a model of the arithmetic in Python agrees with every record).

## 5. The known conditional

A conditional of three positions whose condition is a known number is its SELECTED ARM, as it is, with its own value and TYPE, whether the other arm is known or not: nothing is converted to a common number, and the arm that is not selected is not read (`Fold list_values_slot_operand_to_int chosen`; CORE 2.1, TERNARY_AND_SLICES.en.md). The condition is true where it is not zero, an open floating zero included. A condition that is not known keeps the conditional. (`1 ? 2 : f(x)` is `2`; `1 ? 2 : 0.5` is `2`, not `2.0`; the reference that said the call arm keeps the conditional whole is superseded.)

## 6. The walk

`Walk state_slot_out_to_int literal` reads a record of the decimal family over a floating TYPE as the open floating number it is (`open := 1`, TYPE ldouble), as `number` reads a floating spelling without a suffix, so that `decide` and `placed` give it its precision from the operation or the place as they do now. Nothing else changes in the walk: the text of an open number belongs to the next step.

## 7. References and the windows

- `reader-numbers-reference.txt`: 139 records (42 new, 2 renamed in S78, 2 added after the first run); the operations of §3 and what stays, the known conditional with a true, a false and a floating condition, an arm that is a number as written, a word, an operation, a folded operation, a call; `0.1 + 0.2` is `0.3`, `0.1 * 3` is `0.3`, `1 / 3.0` stays.
- `walk-own-reference.txt`: 146 records: `0.5 + 0.25` reads `0.75<ldouble>`; `a + -0.5` reads `(+ a<int> -0.5<double>)<double>`; new: `g := 0.5 + 0.25` is `(:= g<float> 0.75<float>)<float>`, `a + 0.5 * 2` is `(+ a<int> 1.0<double>)<double>`, and the two known conditionals take their arm with its own TYPE.
- `physical.lm2`: codes 108 to 110, the one rounding of the digits (§4).
- Window S79 (tree `ae6ca4309`, the fix `13aff8d60` is data only): reader_check twice, walk_check, physical, kernel_lines, walk_shadow, the census with the trace: equal to the S77 outputs except the 14 new methods; the first run of the reader check showed 17 records wrong in their notation only. Window S80: the old natives (binding, typing, expression, static, lower_run, conversion, builder_pair, printer) of the same tree compared byte-wise with the S77 outputs, because `Types arena_type_record_negate admitted` and the layout of `StaticValue` are old things that changed.

## 8. Questions for Opus, and the answers of 17 December

F1. Only operations whose operands are all open fold; a suffix, a word and a typed result keep the operation as read. **Yes**: a typed floating operation stays as written, C99 and the target's evaluation method decide it.
F2. The result is an open floating number named by the fewest digits that read back at `ldouble` precision. **Changed**: computed exactly as a decimal, not in the host's `long double`; the result is open, its NAME is the exact decimal, the record stays the decimal family over `ldouble` with the value read from that name, and the place reads the digits at its own precision (§4). A result that does not fit (a coefficient beyond 64 bits) or a quotient that is not a finite decimal stays as written, as for integers.
F3. Not folded: division by zero, a non-finite result, `%`, shifts and bit operations with a floating operand. **Yes**.
F4. Comparisons and logical operations give open 0 or 1. **Yes**, the comparisons exact in decimal.
F5. The known conditional folds only where the condition and both arms are known. **No**: it folds to the selected arm as it is, whether or not the other arm is known (§5).
F6. References use only values that every host holds exactly. **Changed with F2**: with exact decimals the references hold `0.1 + 0.2` is `0.3` and `0.1 * 3` is `0.3`, the same on every host; `1 / 3.0` stays; the unit test on the host is not needed.

## 9. What is left

The open number in the Printer: the name with the suffix of the place's precision, so that `0.1f` keeps its `f` and `1.0` stays `1.0` (the reference notation of §4 changes with it). Nothing else of this note is open.
