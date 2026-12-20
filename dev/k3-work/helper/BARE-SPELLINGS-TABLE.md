# The one table of bare spellings — numbers.lm2 and the rows that change (for fable_pc, second edition)

Corrected by your first reading: the kernel already holds the table — `lmx-dev/kernel-3/kernel/numbers.lm2:3–17`,
rows 0–7, made on 17 December from the same words of the author. This page is no second list of rows: it
says which of those rows change, and why, and what the record of an automatic number is. The one place
stays numbers.lm2; the builder, the TYPE walk, the fold and the Printer ask it and no longer look at the
digits themselves — that sentence of its header is the rule the work implements.

Opus's ruling, 20 December: a spelling without a suffix gets an AUTOMATIC type from the ONE table; ONE
constructor makes the record of an automatic number, (family, exact value) in, record out, and both the
Reader's reading of a numeral and the fold call it; an automatic operand beside a typed one, or in a
typed place, is converted to that TYPE at its precision from the exact value, with no double between; a
value no carrier holds exactly is not rounded — the operation stays as read; typed operands follow C's
usual conversions with wrapped overflow; the exact computation of the fold stays, nothing of it goes.

## What the record of an automatic number is

The author, 30 November (LMX_blog/2026-11-30-data-and-assignment.md:133): «кладите их в
`{typeDecimal value}` (или `typeHex value`)» and «только не путать с `{int value}` `{long value}` первое
это КАК написано число в тексте а второе -- какой тип переменной объявлен ресивером». So:

- The TYPE of the record of an automatic number says **how the number is written** — the row's family:
  `{typeDecimal value}`, `{typeHex value}`, `{typeOctal value}`, … The record of an automatic `4` is
  **not** `{int 4}`.
- The **carrier** of the record is only the width of its value — the row's walk, the first TYPE of the
  row that holds the value exactly. It is storage, not a binding: no place inherits it; the conversion
  at reception gives the place's TYPE.
- The **value** of the record holds the exact number itself. For rows 4–6 that is the fold's own form —
  a sign, a coefficient of at most 64 bits, a decimal exponent. The architecture forbids the other way:
  lmx-dev/redesign/astra/03-KERNEL-3-ARCHITECTURE.ru.md:44 «получение цифр из таблицы имён исключены» —
  nothing reads the digits back from the name. The record's name stays the spelling (:199: the written
  spelling at a reading, the canonical spelling of the result at a computation); it names the record, it
  does not carry the value.

## The rows as numbers.lm2 has them, and what changes

| row | spelling | assigned type (the carrier walk, as it stands) | change |
| --- | --- | --- | --- |
| 1 | decimal integer `0 123 2147483648` | int, long, longlong, ulonglong; above 2^64 − 1 bigint (not written) | none |
| 2 | octal integer `0123` | int, uint, long, ulong, longlong, ulonglong; above → bigint | none |
| 3 | hexadecimal integer `0x7B 0xFFFFFFFF` | as row 2 | none |
| 4 | decimal fraction `0.5 .25 1. 0.1` | decimal (the exact fold, 64 bits of coefficient; beyond it not written) | the row stands; the VALUE FORM of its record changes: the exact number itself — sign, coefficient, exponent — not an ldouble read back from the name |
| 5 | decimal exponent form `1e9 1.25e-3` | decimal as row 4; a power of ten beyond its exponent: real (not written) | the same value-form change |
| 6 | hexadecimal floating `0x1.8p+2 0x1p-4` | ldouble where it is exact, else real (not written) | the same value-form change |
| 7 | character constant `'a' '\n' L'w'` | int (a character constant of C99), wchar_t for L'w' | none — my draft's char carrier withdraws; the table's int stands |
| 0 | anything else `08 0x 1e abc` | none: it stays a spelling | none |

Withdrawn from my first edition: the ONE carrier walk for every row and radix. Rows 2–3 keep the
unsigned mid-ranks — each row's walk is the walk of that row, and numbers.lm2 is the one place. What the
correction changes is not the walks but what the walk produces: a carrier width, over a TYPE that says
how the number is written, and a value that holds the number exactly.

The header wording of numbers.lm2 changes with the same edit: the column «assigned type (the first that
holds the value exactly)» becomes the carrier of the value; the assigned TYPE is the row's family, per
«только не путать с {int value} {long value} …». No row's walk changes.

## The ldouble the rows lean on

The pinned TinyCC on WSL Ubuntu (`/home/mtk/.local/opt/lmx-tcc-jammy`, checked today): sizeof(long
double) = 16, LDBL_MANT_DIG = 64 (x87 80-bit extended; `0.1L` prints
0.1000000000000000000013553, LDBL_MAX = 1.18973e+4932). The Windows tcc is not in the checkout — its
long double is still to be measured before anything relies on 16 bytes there. The value-form above makes
the carrier less critical: the exact number lives in the record's value; the carrier holds the working
value and its width.

## The standard conversions of the automatic types

| operands | result |
| --- | --- |
| automatic integer × automatic integer | automatic integer, exact |
| automatic decimal × automatic decimal | automatic decimal, exact |
| automatic integer × automatic decimal | automatic decimal, exact |
| a comparison, `!`, `&&`, `\|\|` | automatic integer, `0` or `1` |

An automatic operand beside a typed one, or in a typed place, is converted to that operation's TYPE at
its precision, from the exact value, with no double between; the operation is C's, with the wrapped
overflow of the kernel. What no carrier holds exactly is not rounded — the operation stays as read.

## What gives way in the callers (one constructor, both callers)

| caller today | change |
| --- | --- |
| the builder's settling of a bare numeral (`Literal\arena_literal\typed` → `arena_literal_text_count`), suffixless floats → real/double 8 bytes, integers by the C99 radix walk | asks numbers.lm2's row and the ONE constructor: an automatic record of the row's family, the row's carrier, the exact value; the suffixless-double and the C99 refusal beyond longlong go |
| the fold's `known` (the C99 radix walk for suffixed numerals, exact floats refused beside a suffix) | asks the same row and constructor; suffixed spellings stay typed by their suffix |
| the fold's result records (decimal-family over the carrier, the exact decimal only in the NAME; floats stored as an ldouble) | the record's value holds the exact number itself (rows 4–6: sign, coefficient, exponent); the name only names |
| the declared-place read (`Literal\arena_type_text_count_negate\written`) | stays as it is — the rule about places, not the table |

## The seams, said the corrected way

- R (corpus 1431, 1432, 1465–1479): the result of `1.5 + 2.5` and the numeral `4.0` are one record by
  construction — the same constructor call, the same row, the same value form.
- I (corpus 1447, 1450): `1 << 63` → the automatic integer of row 1 over ulonglong named
  `9223372036854775808`; the numeral `9223372036854775808` reads into the same record.
- What must be one record is the result and the numeral of **its own canonical name**: `0xFFFFFFFF + 0`
  computes to written-as-decimal `4294967295` (row 1, carrier long), and the numeral `4294967295` reads
  into the same record; the numeral `0xFFFFFFFF` is written-as-hex (row 3, carrier uint) and is its own
  cell.
- S (corpus 1444, 1456) is not a table row: its operands are typed (`LL`, `1`); the typed path gives the
  TYPE C gives. The name `-9223372036854775808LL` reading back as a negation over a numeral no TYPE
  holds stays the Reader's known difference, counted by the comparer as today.
