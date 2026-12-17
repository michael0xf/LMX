# The fold of floating numbers and of the known conditional (17 December 2026, sonnet)

A design note before the code, as OPEN-NUMBER-1217 was: Opus asked for it on 17 December, after the first two windows of the open number were published (d1f0d8dc3 to 5677179e8). The code does not exist yet; the questions are at the end.

## 1. The rule and its sources

The open-number rule, said for integers in [OPEN-NUMBER-1217](OPEN-NUMBER-1217.md), holds for floating numbers too: a floating number written without a suffix binds to no TYPE until a role gives it one, and an operation of such numbers is computed in the widest and most exact representation, whose result is again open.

- The author, 14 December, on `f(0.1 + 0.2)`, where no place gives a TYPE: «просто брать самое большое и точное чтобы вычислять» ([blog](../../../LMX_blog/2026-12-14-native-l2-checks-nothing.md)); 22 November «Никаких привзок ни к какому int!»; 17 December the same for integers ([blog](../../../LMX_blog/2026-12-17-author-numbers-table-overflow.md)).
- `html/LMX_semantics.en.md:172`: «A source numeral retains its typed spelling until the representation of its value is selected. In `x :ldouble 0.1`, the declaration supplies the representation, so the initializer is read directly at `ldouble` precision. A suffix such as `f` or `L` specifies the precision of the literal itself.»
- `03-KERNEL-3-ARCHITECTURE` («Числовой операнд и заполнение места»): the digits of a number that waits for its operation stay as written; a place reads them at its own precision; a ready `double` has lost what it lost.
- CORE 2.1 and `#primitive-graph-values`: the builder folds every subexpression whose operands are known and whose built-in operation gives a defined result; an undefined result is not given an invented value.
- Opus, 17 December: «an operation of open floating numbers is computed in ldouble, and its result takes its role's TYPE».

## 2. Which numbers are known

- A floating number written without a suffix (`0.5`, `1e3`, `.25`), and an integer that is open (written without a suffix, or the result of a fold): a number that no TYPE has chosen. Its value is read at ldouble precision, the digits of the written number by `Literal text_count_precision_value floating` (rank 2); an open integer is converted to ldouble.
- Not known in this step: a floating number with a suffix `f`, `F`, `l`, `L`, a hexadecimal floating number, a word, a call, a floating result that a typed operand made. They stay as read, and so does every operation that holds one of them (the operations inside it that are known are folded all the same, as for integers).

## 3. Which operations fold

When every operand is known and open, and at least one of them is floating:

| operation | result |
| --- | --- |
| `+` `-` `*` `/` | an open floating number, the value computed in ldouble |
| prefix `+` `-` | an open floating number (`-0.5` is one number; `-0.0` keeps its sign) |
| `<` `<=` `>` `>=` `=` `!=` | an open integer, 0 or 1 (the comparisons of integers are open since Q5) |
| `!` `&&` `||` | an open integer, 0 or 1 (a floating operand is true where it is not zero) |

Not folded, and left as read: a division by a zero (`1.0 / 0` is infinity in IEEE, but a record that holds infinity has no spelling that reads back as a number), a result that is not finite (infinity, NaN), `%`, `<<`, `>>`, `& ^ |` and `~` with a floating operand (the walk refuses them as the operations C does not allow), and everything of §2 that is not known.

## 4. The record and its name

An open floating result is a record of the decimal family over `ldouble`, as an open integer is one over its carrier: the value is the ldouble in the bytes of the record (`Types arena_type_record_negate floating written`, the one writer of a floating record), the name is the canonical spelling, the fewest digits that read back as the same ldouble (the search that the Printer makes, `Memory buffer_count_precision_value digits` and `Memory text_end_to_ldouble parse`, from 1 to 36 digits), with a point or an exponent so that it stays floating, and without a suffix: `0.75`, `3.0`, `-0.5`, `1e+301`. The name says how the number is written; the TYPE of the record says only how much the host holds of it.

The role takes the TYPE by the conversion that the place already makes of a floating record (`Admission record`, `number written`: ldouble to float or double by the cast, finite only), so `x :float (0.1 + 0.2)` holds the float nearest to the ldouble sum, a single rounding, and `x :ldouble (0.1 + 0.2)` holds the sum itself.

What the references can say: the digits of a sum that is not exact in ldouble (`0.1 + 0.2`, `1 / 3.0`) depend on the host's `long double` (64 bits of mantissa on x87, 53 on MSVC and on arm64 macOS, 113 on aarch64 Linux), so the references use values that every host holds exactly (`0.5 + 0.25`, `1.5 * 2`, `1 / 4.0`, `0.5 < 1`), and the sums that are not exact are checked by a unit test that computes its expectation on the host (a sum of two open numbers equals the sum of the same digits read at ldouble).

## 5. The known conditional

A conditional of three positions folds when the condition and both arms are known and open: the result is the chosen arm, converted to the common number of the two arms (an open integer and an open floating number give an open floating number; two open integers an open integer). The arm that is not chosen is not read for its value, as in C, but must be known, because the common TYPE of the conditional is that of both. A known condition with an arm that is not known (a word, a call) stays as read: the TYPE of the conditional then needs the TYPE of that arm, which only the walk finds. The condition is true where it is not zero, an open floating zero included.

## 6. The walk

`Walk state_slot_out_to_int literal` reads a record of the decimal family over a floating TYPE as the open floating number it is (`open := 1`, TYPE ldouble), as `number` reads a floating spelling without a suffix, so that `decide` and `placed` give it its precision from the operation or the place as they do now. Nothing else changes in the walk: the text of an open number belongs to the next step.

## 7. References and the window

- `reader-numbers-reference.txt`: `0.5 + 0.25` → `0.75`; `1.5 * 2` → `3.0`; `1 / 4.0` → `0.25`; `-0.5`; `1 + 0.5`; `0.5 < 1` → 0; `!0.5` → 0; `0.5 && 1` → 1; `1 ? 2 : 0.5` → `2.0`; `0 ? 1 : 2` → `2`; `(0.5 + 0.25) * 4` → `3.0` (nested); stays as read: `1.0 / 0`, `0.0 / 0.0`, `0.5 % 2`, `0.5 << 1`, `0.1f + 0.2`, `0.5L * 2`, `1 ? 2 : x`.
- `walk-own-reference.txt`: `floating_two_open_are_the_widest` (`0.5 + 0.25`) and `fold_a_floating_operation_stays_for_the_next_step` now read `0.75<ldouble>`; `floating_under_a_sign_stays_open` (`a + -0.5`) reads `(+ a<int> -0.5<double>)<double>`; new: `g := 0.5 + 0.25` is `(:= g<float> 0.75<float>)<float>`.
- Window 3 as window 1 of the open number: no old native (Static, Admission, Printer are not touched, the old path is not touched): reader_check twice, walk_check, kernel_lines, walk_shadow, and the census with the trace; the kernel's own sources are scanned first for the floating operations of known numbers that the fold will take.

## 8. Questions for Opus

F1. Only operations whose operands are all open fold in this step; a suffix `f` `F` `l` `L`, a word and a typed result keep the operation as read. The reason: C evaluates `float` and `double` operations in the precision of the target (FLT_EVAL_METHOD), which the host cannot assume, and the author's words are about the case with no TYPE. The sum `0.1f + 0.2`, which the decision check E5b calls an ldouble, would stay as read for now: yes?
F2. The result is an open floating number (family decimal over ldouble, named by the fewest digits that read back at ldouble precision, no suffix): yes?
F3. Not folded: division by zero, a non-finite result, `%`, shifts and bit operations with a floating operand: yes?
F4. Comparisons and logical operations on floating operands give open 0 or 1: yes?
F5. The known conditional folds only where the condition and both arms are known: yes? (The alternative, to fold to the chosen arm whenever the condition is known, changes the TYPE of the conditional when the other arm is a variable.)
F6. References use only values that every host holds exactly; a sum that is not exact gets a unit test that computes its expectation on the host: yes?
