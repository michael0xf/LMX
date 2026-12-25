# What the book promises about `decimal`, `bigint`, `real` and `**`: the cases to run (mac-numbers for opus, 25 December)

The sentences: `dev/k3-work/mac-finder/number-promises.tsv` (B.., S..), and three of the conversion table (html/LMX_semantics.en.md:233, :257, :649).
One tiny program per case, one check, exit 0 where the value is the expected one, 1 where it is another. Verdict of a case: **holds** (exit 0), **refused** (the tool's exit and its
first line, verbatim), **wrong** (exit 1, or a fall), and for a wrong one what it gave. Run compiled; then the same method called by a letter (the interpreter) for the cases marked i.

| id | sentence | case (the program's text is yours) | expected by the book |
|----|----------|------------------------------------|----------------------|
| P01 | B03 | `x :bigint 123456789012345678901234567890` then `x - 123456789012345678901234567889 = 1` | true |
| P02 | B03 | no typed place: `n := 123456789012345678901234567890` then `n % 1000 = 890` | true (bigint chosen) |
| P03 | B03 | no typed place: `v := 0.1 + 0.2` then `v = 0.3` | true (a type that holds 0.1 exactly) |
| P04 | B03 | `d :decimal 0.1` `d + 0.2 = 0.3` | true |  i
| P05 | B03 | `r :real 0.1` : `r + 0.2 != 0.3` or `= 0.3`? record which; 113 bits is not exact for 0.1 | record |  i
| P06 | S03 | `a :double 0.1` `b :float 0.1f`: `a != b` | true |
| P07 | B05 | `2 ** 3 ** 2` | 512 |  i
| P08 | B05 | `-2 ** 2` | -4 |  i
| P09 | B05 | `2 ** 3 * 2` | 16 |  i
| P10 | B08 | `x :int 3` ; `x **= 2` | 9 |  i
| P11 | B08 | `x :decimal 1.5` ; `x **= 2` | 2.25 |  i
| P12 | B08 | `x :bigint 3` ; `x **= 40` then `x % 100 = 1` | true |  i
| P13 | B08 | `x :real 1.5` ; `x **= 2` | 2.25 |  i
| P14 | B08 | `%=` on decimal, on bigint, on real (three programs) | decimal/bigint: record; real: record |  i
| P15 | B09 | int `2 ** -1` | record (the numeric contract) |  i
| P16 | B09 | int `0 ** 0` | 1 (C pow) |
| P17 | B09 | `x :decimal 2` ; `x ** 0.5` | record |  i
| P18 | B09 | `x :bigint 2` ; `x ** -1` | record |  i
| P19 | S04 | `x :decimal 2` ; `x ** 3 ** 2 = 512` | true |  i
| P20 | B07 | does a `real` context exist: `number.real` has any method naming precision or rounding? (by name, grep the library) | record |
| P21 | B07 | does a `decimal` context exist (exponent limits, quantize) | record |
| P22 | :257 | a method with input `d :decimal` called with the int `3`, result `d + 1 = 4` | true |  i
| P23 | :257 | a method with input `d :decimal` called with the double `2.5` | refused (no route) or true: record |  i
| P24 | :257 | a method with input `b :bigint` called with an int 5, `b + 1 = 6` | true |  i
| P25 | :257 | a method with input `n :int` called with a bigint holding 7, `n + 1 = 8` | refused or true: record |  i
| P26 | :257 | a method `return: int` that returns a decimal 2.5 | record (what value, or refused) |  i
| P27 | :649 | `d :decimal 1.5` ; `d + 1 = 2.5` | true |  i
| P28 | :649 | `b :bigint 5` ; `b + 1.5` | refused (no common TYPE) |  i
| P29 | :649 | `d :decimal 1` ; `b :bigint 2` ; `d + b` | refused or 3: record |  i
| P30 | :649 | `r :real 1.5` ; `r + 1` | 2.5 or refused: record |  i
| P31 | :649 | `r :real 1` ; `d :decimal 2` ; `r + d` | refused (no common TYPE) |  i
| P32 | :649 | `x :double 0.5` ; `d :decimal 1` ; `x + d` | refused: record |  i
| P33 | B08 | `a :[2]decimal` ; `a[0] := 1.5` ; `a[0] += 2` ; `a[0] = 3.5` | true |  i
| P34 | B08 | `a :[2]bigint` ; `a[1] := 10` ; `a[1] **= 30` ; `a[1] % 7 = 1` | true (10**30 mod 7) |  i
| P35 | S06 | `number.decimal\…` `number.bigint\…` `number.real\…` `number.power\…` called by name each once (after 211; until then `Decimal\`, …) | holds |
