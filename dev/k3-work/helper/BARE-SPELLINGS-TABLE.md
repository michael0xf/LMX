# The one table of bare spellings — the rows (for fable_pc; then the semantics beside :654)

Opus's ruling, 20 December: a spelling without a suffix gets an AUTOMATIC type from ONE table — the
exact family of its kind of spelling, never int → long → longlong, never double. ONE constructor makes
the record of an automatic number, (family, exact value) in, record out; both the Reader's reading of a
numeral and the fold call it, so `1.5 + 2.5` and `4.0` are one record by construction. An automatic
operand beside a typed one, or in a typed place, is converted to that TYPE at its precision from the
exact value, with no double between; a value no carrier holds exactly is not rounded — the operation
stays as read. Typed operands follow C's usual conversions with wrapped overflow. The exact computation
of the fold stays; nothing of it goes.

The author's words the rows serve: «надо сделать максимально полную коллекцию возможных записей голых
чисел и группировщик будет те группы, которые вычисляются, считать по стандартным правилам приведения
соответствующих примитивных типов»; «просто используем весь ассортимент максимальноточных типов которые
есть в языке … Делайте общие решения и не сводите все к какому-то одному типу»; «Никаких привзок ни к
какому int!»; «просто брать самое большое и точное чтобы вычислять».

## The rows

A row gives the kind of spelling, the automatic family (how the number is written), the exact value the
record keeps, the carrier (the storage TYPE of the record — not a binding), and the name. The carrier
walk is ONE walk for every row and every radix: the first of int → long → longlong → ulonglong, by the
widths of the target, that holds the exact value (Static `holding` today, static.lm2:236).

| # | spelling, no suffix | family | exact value kept as | carrier | name |
| --- | --- | --- | --- | --- | --- |
| 1 | decimal integer (`2147483648`, `4`) | decimal | sign + 64-bit magnitude | the first of int → long → longlong → ulonglong that holds it; above: no record while the kernel has no bigint — the spelling stays a spelling | the written spelling at a reading; the canonical digits at a computation |
| 2 | octal integer (`010`) | octal | the same | the same walk | the same |
| 3 | hex integer (`0x10`) | hex | the same | the same walk | the same |
| 4 | character constant (`'a'`) | quoted | the code point, an exact integer | char (a value of one byte) | the written constant |
| 5 | decimal fraction (`12.5`, `.5`, `0.000125`) | decimal | sign + coefficient (≤ 64 bits, last digit no zero) + decimal exponent | ldouble: the record's value is the exact spelling read at ldouble precision; the exactness lives in the name, and a place reads the digits at its own precision | the exact decimal at a computation; the written spelling at a reading |
| 6 | decimal with exponent (`1e21`, `1.25e-7`) | decimal | the same | the same | the same |
| 7 | hex floating (`0x1.8p3`) | hex | a binary fraction — exact in an ldouble | ldouble | the written spelling at a reading; the exact decimal at a computation |
| 8 | no carrier holds the exact value (a coefficient above 64 bits, an exponent beyond the limits, an integer above ulonglong) | — | — | none: no record; an operation of it stays as read, nothing is rounded | — |

Suffixed spellings are not rows of this table: the suffix names the TYPE, as it does today — `u/U` and
`l/ll` the integer ranks (the reader's `Literal\arena_radix_value_suffix\target`, from the suffix's rank
up), `f` float, `l/L` ldouble (`Literal\arena_literal_text_count\floating`). A wide character constant
(`L'a'`) keeps its `wchar_t` record. The declared-place read stays as it is: suffixless digits are read
at the place's precision («no double stands between the digits and a float or an ldouble»).

## The automatic families and their standard conversions

The automatic type of a row is its family: an automatic integer (rows 1–4), an automatic decimal (rows
5–7). The grouper computes a group of automatic operands exactly and the result is automatic, of the
family the standard conversion of the two families gives:

| operands | result family |
| --- | --- |
| automatic integer × automatic integer | automatic integer, exact |
| automatic decimal × automatic decimal | automatic decimal, exact |
| automatic integer × automatic decimal | automatic decimal, exact |
| a comparison, `!`, `&&`, `\|\|` | automatic integer, `0` or `1` |

An automatic operand beside a typed one, or in a typed place, is converted to that operation's TYPE at
its precision, from the exact value, with no double between; the operation is C's, with the wrapped
overflow of the kernel (Static `wrapped`). Where the conversion cannot keep the exact value in the
TYPE (a decimal that no precision of the TYPE holds is read at the TYPE's precision — one rounding,
the same on every host), the record's name carries the exact digits and the place reads them.

## What each table that stands today gives way to

| stands today | gives way to |
| --- | --- |
| the reader's no-suffix integer walk, decimal int → long → longlong, beyond it no record (`Literal\arena_radix_value_suffix\target` by suffix 0) | rows 1–3: the ONE carrier walk (holding) — the numeral `9223372036854775808` gets the record the fold's result has |
| the reader's no-suffix float: real/double, 8 bytes, value rounded at the read (`Literal\arena_literal_text_count\floating`) | rows 5–7: the ONE constructor — the numeral `4.0` is the automatic decimal record the fold's result is |
| the reader's hex walk through the unsigned ranks (`0xFFFFFFFF` → uint) | row 3: the ONE carrier walk (long for 2^32−1 on a 4-byte-int target) |
| the fold's carrier of an open side beside a typed one (holding) and the exact float machinery | they STAY — item 5 of the ruling: the exact computation stays, the typed path follows C with wrapped overflow |
| Static `holding` as the fold's result carrier | it stays, as the ONE carrier walk of rows 1–3 |

## The seams this closes

- R (corpus 1431, 1432, 1465–1479): the result of `1.5 + 2.5` and the numeral `4.0` are one record by
  construction — the constructor is the same call on both sides.
- I (corpus 1447, 1450): `1 << 63` → the automatic integer over ulonglong named `9223372036854775808`;
  the numeral `9223372036854775808` reads into the same record (row 1, the one walk).
- `0xFFFFFFFF + 0` (automatic integer over long named `4294967295`) and the numeral `0xFFFFFFFF`
  (today decimal-over-uint): one record by rows 3 and the one walk.
- S (corpus 1444, 1456) is not a table row: its operands are typed (`LL`, `1`); the typed path gives
  the TYPE C gives (long long). The name `-9223372036854775808LL` reading back as a negation over a
  numeral no TYPE holds stays the Reader's known difference, counted by the comparer as today.
