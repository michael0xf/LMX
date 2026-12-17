# The table of bare-number spellings and the types they are assigned (17 December 2026, sonnet)

A note before any more code, as Opus asked after the author's two rulings of 17 December (semantics «How the builder computes», 61be762fb and 71c443eef). It checks what is published against the author's model and says what changes. No code follows before Opus answers; (2b), the text of open numbers, waits for it, because it depends on which type a spelling gets.

## 1. The model

The author, 17 December: «Невозможно придумать универсальный тип для всех возможных числовых записей — надо сделать максимально полную коллекцию возможных записей голых чисел и группировщик будет те группы, которые вычисляются, считать по стандартным правилам приведения соответствующих примитивных типов, в дальнейшем уже при трансляции транслятор опять вызовет группировщик и проверит больше … по правилу "автоматически присвоенный тип автоматически же приводится к реально требуемому"». And before it: «просто используем весь ассортимент максимальноточных типов которые есть в языке (там куча либ подключается). Делайте общие решения и не сводите все к какому-то одному типу».

1. A TABLE of the spellings of bare numbers (written without a suffix), as complete as possible. Each row gives the automatically assigned type that holds the spelling EXACTLY: a machine integer or floating type, `bigint`, `decimal` or `real` (semantics #mathematics).
2. The grouper computes the groups that can be computed, by the standard conversion rules of those primitive types. The builder and the interpreter use the one grouper and the one set of operation rules; the result is the one the same expression gives compiled as C99.
3. At translation the translator calls the grouper again and checks more (variables, user methods): an automatically assigned type is automatically converted to the type actually required.

## 2. The table

The grammar (1.3) takes the C99 spellings: decimal, octal and hexadecimal integers, decimal and hexadecimal floating constants, suffixes and exponents, `08` `0x` `1e` stay spellings that are no number, a negative number is the prefix `-` over a number. A suffix names a machine type, so a spelling with a suffix is typed, not bare, and stays outside the table (a value that its suffix's type cannot hold stays an error, «outside the range of every numeric type»). Bare spellings:

| row | spelling | examples | assigned type: the first that holds the value exactly |
| --- | --- | --- | --- |
| N1 | decimal integer | `0` `123` `2147483648` | `int`, `long`, `longlong`, `ulonglong` (C99 6.4.4.1 for a decimal; above 2^63 the unsigned one), above 2^64 − 1: `bigint` |
| N2 | octal integer | `0` `0123` | `int`, `uint`, `long`, `ulong`, `longlong`, `ulonglong`, above 2^64 − 1: `bigint` |
| N3 | hexadecimal integer | `0x7B` `0xFFFFFFFF` | as N2 |
| N4 | decimal fraction | `0.5` `.25` `1.` `0.1` | `decimal` (the digits and the decimal exponent are exact), see Q1 |
| N5 | decimal exponent form | `1e9` `1.25e-3` `1e5000` | `decimal` while its coefficient and exponent are held, a power of ten beyond them: `real` (Q2) |
| N6 | hexadecimal floating | `0x1.8p+2` `0x1p-4` `0x1.fffffffffffffp1023` | `ldouble` where its mantissa and exponent fit, else `real` (it is a dyadic rational: `decimal` holds it too, with more digits; Q3) |
| N7 | character constant | `'a'` `'\n'` | `int` (C99 6.4.4.4), the code of the character; `wchar_t` for `L'w'` |
| N8 | a spelling that is no number | `08` `0x` `1e` | none: it stays a spelling, an error where a number is required |

The words «first that holds the value exactly» for N1 to N3 are the published integer rule: the value decides, not the digits.

## 3. What the published code is in these terms

| the table | published (OPEN-NUMBER-1217, FLOAT-FOLD-1217, S75 to S80) |
| --- | --- |
| N1 to N3, the machine rows | the first fit by VALUE: `Literal arena_radix_value_suffix target` and `Walk number`; the one rule of the TYPE walk, of the Builder and of the Printer. Equal to the rows up to 2^64 − 1. |
| the open integer as «no TYPE» | the same rows seen as arithmetic: an operation of bare integers is computed EXACTLY (sign and a 64-bit magnitude, `Static` exact), and its result is a bare integer again, named by its digits and given the first type that holds ITS value; a typed operand brings the usual arithmetic conversions and the low bits. This is the arithmetic of the rows N1 to N3 with `bigint` cut at 64 bits of magnitude. |
| N1 to N3 above 2^64 − 1 | not held: the reader keeps the spelling («a literal no TYPE can hold stays a spelling leaf»); a sum that leaves 64 bits of magnitude stays as written. This is the `bigint` row, not written. |
| N4, N5 inside 64 bits of coefficient | the exact-decimal fold: sign, a coefficient of at most 64 bits, a decimal exponent (`Fold text_count_value_to_int real`); `+ - * /` (a finite quotient), the comparisons and `! && \|\|` exact; the result is a record named by its exact decimal. This is the `decimal` row, with the 64-bit coefficient as the size it holds. |
| N4, N5 beyond it | stays as written: a coefficient or sum beyond 64 bits, `1 / 3.0`, `1e5000`. These are the `decimal` and `real` rows, not written. |
| N6 | not folded; the TYPE walk reads the digits at ldouble precision (`Literal text_count_precision_value`). The `ldouble` row without the fold. |
| N7 | a narrow character constant is open (S76a), its value exact; a wide one is typed `wchar_t`. The `int` row. |
| the walk's «open floating number stands as ldouble, the operation chooses» (`decide`, `placed`) | the translator's step 3, the automatic conversion of the assigned type to the type required, written for floating numbers only: `double` beside any operand but an ldouble (C99 6.4.4.2), `ldouble` beside an ldouble or alone, the TYPE of a floating place at `:=`. |
| `digits_to_int` (a place reads the digits of the name at its own precision) | the same step 3: the conversion from `decimal` to the place's type is ONE rounding from the exact digits. |

So the published folds are the machine-size cases of three rows, `bigint`, `decimal` and the integer rows, and the code is not wrong in kind; what is missing is the rest of the table.

## 4. What changes

1. **The table as data, in one place.** Now the classification of a spelling lives in four places: `Literal arena_literal typed` (the Builder), `Walk number` (the TYPE walk), `Fold known` (the fold) and `Printer`. One module (`Numbers`, L2) holds the rows: a function from a spelling to its row and to the assigned type, used by all four. This changes no result by itself (the rows N1 to N7 are what the four places do), so it can be done first and checked by the natives that exist (reader_check, walk_check, typing, static, printer, the census).
2. **The rows beyond 64 bits.** `bigint` for N1 to N3 above 2^64 − 1 and for the sum of two bare integers that leaves 64 bits; `decimal` for N4 and N5 beyond a 64-bit coefficient and for a quotient that is no finite decimal at the precision of the context; `real` for a power of ten beyond the decimal's exponent and for N6 beyond an ldouble. They need the libraries of the language (`bigint`, `decimal`, `real`); I found none in the kernel, only their names in the conversion table (P1-TYPES `int_bigint`, `decimal_double`, `double_real` …). The kernel cannot call a library that is not built before it (CORE §8: operators and libraries registered and compiled before the graph that uses them), so the first step is to say which of them the kernel itself carries as C99 (the 64-bit rows it has), and which are reached through the library the program includes.
3. **The conversion rules of the assigned types.** The grouper computes by «the standard conversion rules of the corresponding primitive types»: for the machine rows they are C99's (published). For `decimal` and `real` against a typed machine operand the rule is not in the semantics yet: Q4.
4. **The step 3 in the translator.** Today the walk decides the TYPE of an open floating number (`decide`) and the text carries the result (2b). In the model that decision is the translator's second call of the grouper, converting the assigned type to the required one. (2b) is that step for floating numbers; it does not change under the table, but its rule for `a + 0.5` depends on Q4.

## 5. Questions for Opus

Q1. A decimal fraction exactly held by a machine floating type (`0.5`, `0.25`) is `decimal` like `0.1`, or the first machine type that holds it (`float`) while `0.1` is `decimal`? I propose `decimal` for the whole row N4: one row, one rule, the exactness is the same, and the published fold already treats them alike.
Q2. `1e5000` and the like: `real` (an exponent range no decimal profile carries), or an error where no numeric type holds it («outside the range of every numeric type», grammar 1.3)? With `real` there is no such value.
Q3. N6: `ldouble` where it fits and `real` beyond, or `decimal` (a hexadecimal float is a finite decimal)? I propose `ldouble` / `real`: its operands are binary, so are its natural results.
Q4. A bare `decimal` beside a typed machine operand (`f + 0.5`, `ld + 0.1`, `x := 0.1` for a float place): the published rule is C99's, the constant is `double` beside a non-ldouble operand and `ldouble` beside an ldouble. In the author's model the assigned type is converted «to the type really required», which can mean the TYPE of the other operand (`0.5` read as a float beside a float: float arithmetic, where C99 computes in double). Which is it? The first keeps what is published and what the C text of an old translation computes; the second changes the value of `f + 0.1`.
Q5. The grouper's second call, in the translator: is a bare number converted at the place that needs it, or kept as its assigned type through the whole expression and converted once at the end (`x := a + 0.1 * 3` computes `0.1 * 3` as `decimal` (`0.3`) exactly, then `a + 0.3` at a's type)? The fold of the reader already does the second.
