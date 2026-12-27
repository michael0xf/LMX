# Book statements: 710 rows, by class against expected, and the rows that differ from 227 (helper, 28 December 2026)

out.tsv: DIRECT = the translator (the root calls Probe\run()), LETTER = the interpreter (the on-demand interpreter gets the message).
227 = the columns translator (DIRECT) and interpreter (LETTER) of STATEMENTS.tsv. "right" = the new answer agrees with expected.

## DIRECT, all rows (710)

- right: value = expected: 446
- FAULT: refused where a value is expected: 125
- right: refused as expected: 97
- FAULT: tool-error where a refusal is expected: 18
- FAULT: built where a refusal is expected: 13
- FAULT: no value where a value is expected (tool-error): 3
- FAULT: signal where a value is expected: 2
- by hand: text expectation: 2
- FAULT: value differs from expected: 2
- FAULT: timeout where a value is expected: 1
- FAULT: timeout where a refusal is expected: 1

## LETTER, all rows (710)

- right: value = expected: 454
- FAULT: refused where a value is expected: 119
- right: refused as expected: 101
- FAULT: tool-error where a refusal is expected: 18
- FAULT: a value where a refusal is expected: 9
- FAULT: no value where a value is expected (tool-error): 4
- by hand: text expectation: 2
- FAULT: value differs from expected: 2
- FAULT: timeout where a refusal is expected: 1

## Rows that differ from 227 (288 of 1420 road answers)

- right: value = expected: 245
- right: refused as expected: 23
- REGRESSION: 227 was right, now a fault: 4
- by hand: text expectation: 4
- FAULT: refused where a value is expected: 3
- FAULT: signal where a value is expected: 2
- FAULT: value differs from expected: 2
- FAULT: built where a refusal is expected: 2
- FAULT: a value where a refusal is expected: 1
- FAULT: timeout where a value is expected: 1
- FAULT: timeout where a refusal is expected: 1

| name | road | expected | 227 | new | verdict |
|---|---|---|---|---|---|
| s2370/03b.lm2 | DIRECT | отказ несколько вхождений одной ссылки | Tool 11 the sys operations are not written in this slice ( | собран без запуска | REGRESSION: 227 was right, now a fault |
| s2113/03b.lm2 | DIRECT | отказ interpreter при выходе за границы массива | Tool 11 the sys operations are not written in this slice ( | собран без запуска | REGRESSION: 227 was right, now a fault |
| s2113/03b.lm2 | LETTER | отказ interpreter при выходе за границы массива | нет ответа a call of a post was not made: a call of what i | 0 a Thread stops: Probe\run, called by a letter, failed, a | REGRESSION: 227 was right, now a fault |
| s2148/01b.lm2 | LETTER | отказ interpreter при выходе линейного индекса за границы массива | 19 | 0 a Thread stops: Probe\run, called by a letter, failed, a | FAULT: a value where a refusal is expected |
| s2560/01a.lm2 | DIRECT | 1 | Tool 15 A call of a method reached through a path is not w | LMX signal 6 lmx: merge: a branch qualified `independent`  | FAULT: signal where a value is expected |
| s2560/01c.lm2 | DIRECT | 1 | Tool 15 A call of a method reached through a path is not w | LMX signal 6 lmx: merge: a branch qualified `independent`  | FAULT: signal where a value is expected |
| s2575/01b.lm2 | DIRECT | 9 | TinyCC 1 bin/lmx.c:101577: error: too few arguments to fun | Tool 15 an input left out of a call through a pointer to a | FAULT: refused where a value is expected |
| s3020/01a.lm2 | DIRECT | неверная программа (нет canonical_chunk_size), см. 01c | 0 | 11 | by hand: text expectation |
| s3020/01a.lm2 | LETTER | неверная программа (нет canonical_chunk_size), см. 01c | 0 | 11 | by hand: text expectation |
| s3020/01b.lm2 | DIRECT | неверная программа (нет canonical_chunk_size), см. 01d | 0 | 10 | by hand: text expectation |
| s3020/01b.lm2 | LETTER | неверная программа (нет canonical_chunk_size), см. 01d | 0 | 10 | by hand: text expectation |
| s0911/01a.lm2 | DIRECT | 2 | TinyCC 1 bin/lmx.c:101577: error: too few arguments to fun | Tool 15 an input left out of a call through a pointer to a | FAULT: refused where a value is expected |
| s0911/01b.lm2 | DIRECT | 3 | TinyCC 1 bin/lmx.c:101577: error: too few arguments to fun | Tool 15 an input left out of a call through a pointer to a | FAULT: refused where a value is expected |
| g0596/01b.lm2 | DIRECT | 2 | TinyCC 1 bin/lmx.c:101558: error: struct or union expected | 3 | FAULT: value differs from expected |
| g0690/01a.lm2 | DIRECT | 1 | TinyCC 1 bin/lmx.c:101558: error: struct or union expected | 2 | FAULT: value differs from expected |
| g1138/01a.lm2 | DIRECT | 8 | Tool 13 every method is walked, for: the graph has no text | Tool timeout | FAULT: timeout where a value is expected |
| g1138/01b.lm2 | DIRECT | отказ для продолжения пути нужен указатель | Tool 15 every method is walked, for: the graph has no text | Tool timeout | REGRESSION: 227 was right, now a fault |
| g1138/01b.lm2 | LETTER | отказ для продолжения пути нужен указатель | Tool 13 every method is walked, for: the graph has no text | Tool timeout | FAULT: timeout where a refusal is expected |
| s0056/03b.lm2 | DIRECT | отказ 08 нельзя записать как готовое целое | TinyCC 1 bin/lmx.c:101558: error: struct or union expected | собран без запуска | FAULT: built where a refusal is expected |
| s0056/01d.lm2 | DIRECT | отказ 08 нельзя записать как готовое целое | TinyCC 1 bin/lmx.c:101558: error: struct or union expected | собран без запуска | FAULT: built where a refusal is expected |
