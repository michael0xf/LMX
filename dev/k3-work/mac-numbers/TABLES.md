# The rows that `decimal` brings (content only; no form yet)

Source: [fable_pc's sheet, 3](../../k3-actors/fable/NUMBERS-LIBRARY-20261223.md) and the author, 23 December («устраивает
первый вариант», to: no row for `decimal` with `double`, the programmer writes the conversion; relayed by fable_pc).

**Why no code yet.** `decimal` is not in the closed set of TYPEs: `ConversionTable\add\row(arena "int" "decimal")` of
`kernel/conversion_table.lm2` would answer 1, the error that stops the table. A table of common TYPEs and `sys.operators`
are not in the kernel (a text search of `kernel/`). I do not make a form of data of my own for them.

## 1. Conversion rows (the form of `conversion_table.lm2`: a pair, admitted)

| from | to | the library's function | a case, known beforehand |
| --- | --- | --- | --- |
| `int` | `decimal` | `decQuadFromInt32` | `1` gives `1` |
| `decimal` | `double` | through text | `0.5` gives `0.5` |
| `double` | `decimal` | through text | `0.25` gives `0.25` |
| `decimal` | `int` | `decQuadToInt32`, towards zero | `2.9` gives `2`, `-2.9` gives `-2` |

The last two are narrowings; the kernel's table holds narrowings as ordinary admitted rows (`double` → `int`).
Towards zero is what `double` → `int` does in C.

## 2. Rows of the common TYPE of a pair

| left | right | common TYPE |
| --- | --- | --- |
| `decimal` | `decimal` | `decimal` |
| `decimal` | `int` | `decimal` |
| `int` | `decimal` | `decimal` |
| `decimal` | `double` | **no row** |
| `double` | `decimal` | **no row** |

A case, once the operators' question stands: `d + x` with `d :decimal`, `x :double` is refused «no common type in the
table»; with the conversion written it gives the value.

## 3. Sign → implementation, for `decimal`

`+` add, `-` two-sided subtract, `*` multiply, `/` divide, `=` `!=` `<` `<=` `>` `>=` compare, `-` prefix negate. They
name the library's methods, which return `decimal`: not writable until the kernel takes a C TYPE as a result (examples
has that piece).
