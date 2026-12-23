# The rows that `decimal` brings (content; the kernel has no place for them yet)

Source: [fable_pc's sheet, 3](../../k3-actors/fable/NUMBERS-LIBRARY-20261223.md) and the author, 23 December («устраивает
первый вариант», to: no row for `decimal` with `double`, the programmer writes the conversion; relayed by fable_pc).

## What the kernel lacks (for opus)

1. **The conversion table takes no row for a TYPE outside today's closed set.**
   [probes/table_decimal_row.lm2](probes/table_decimal_row.lm2) returns what `ConversionTable\add\row(arena "int"
   "decimal")` answers: run on the Mac, **1**. From the root of the checkout:

   ```sh
   python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 1 "mac-numbers: table row" -- \
       sh dev/k3-work/mac-numbers/lmx-dev/libraries/numbers/tests/run.sh \
       dev/k3-work/mac-numbers/probes/table_decimal_row.lm2 NumbersTableDecimal build/mac-numbers/table
   ```
2. **A table of common TYPEs** is not in `kernel/` (coder's slice 1, not begun, says opus); `sys.operators` is not
   there either.

### Rows by descriptor (opus's question)

[probes/table_rows_by_type.lm2](probes/table_rows_by_type.lm2), run on the Mac on e6216bb1b, **exit 0**, ten checks: a
program makes a TYPE of its own (`Types\arena_bytes_alignment\primary(arena 16U 8U)`), lays four rows with
`ConversionTable\arena_source_target_forbidden_to_int\stored`, and the table then admits those pairs and no other. The
admission (`Admission\arena_into_from_to_int\admitted`) asks the table only where the TYPE has a numeric class: without
one it takes a `long` into the new TYPE though no row names the pair.

**Enough at run time, not enough for the translator** (read, not proven by a run):

- *What descriptor:* one the program makes in its own arena. The translator knows nothing of it, and a `c.decQuad` place
  has no TYPE in the walk, so the table is never asked about it. The kernel's own `decimal` descriptor
  (`Types\arena_to_ref_lmx\decimal`) is another thing: the record of a written number, 16 bytes of sign, 64-bit
  coefficient and exponent, not the 34 digits of `decQuad`.
- *When:* before the first expression of the program is translated.
- *Who calls it:* only the kernel. The tool makes its arena and TYPEs (`Message\chunk_size\open` →
  `Types\arena_to_int\start` → `ConversionTable\build`) and runs no code of the program it translates.

## The form (fable_pc, marked D, his)

Ordinary LMX data, one record a row: conversion «from TYPE, to TYPE, the converter»; common TYPE «left TYPE, right TYPE,
the common TYPE», where an absent row is the answer «no common type in the table». A sign has no table of its own: the
record the sign names has a `case` branch headed by the TYPE, found by mac-opus's `branch`.

## 1. Conversion rows

| from | to | the converter | a case, known beforehand |
| --- | --- | --- | --- |
| `int` | `decimal` | `decQuadFromInt32` | `1` gives `1` |
| `decimal` | `double` | through text | `0.5` gives `0.5` |
| `double` | `decimal` | through text | `0.25` gives `0.25` |
| `decimal` | `int` | as the row `double` → `int` behaves, out of range too | `2.9` gives `2`, `-2.9` gives `-2` |

No behaviour of its own for `decimal` → `int`: a conversion from a TYPE that is not an integer to an integer has one
behaviour.

## 2. Rows of the common TYPE

| left | right | common TYPE |
| --- | --- | --- |
| `decimal` | `decimal` | `decimal` |
| `decimal` | `int` | `decimal` |
| `int` | `decimal` | `decimal` |
| `decimal` | `double` | **no row** |
| `double` | `decimal` | **no row** |

A case, once the operators' question stands: `d + x` with `d :decimal`, `x :double` is refused «no common type in the
table»; with the conversion written it gives the value.

## 3. The `case` branches of the signs, for `decimal`

`+` add, `-` two-sided subtract, `*` multiply, `/` divide, `=` `!=` `<` `<=` `>` `>=` compare, `-` prefix negate. They
are the library's methods, which return `decimal`: not writable until the kernel takes a C TYPE as a result.
