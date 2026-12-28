# M5 on kernel 227, both roads (27 December 2026)

Rows: rows-227-27dec.tsv (the run_store.py output; kernel 227 copy, tool and runner of mac-haiku, LMX_TESTS_COMMIT=7098bae00).
A repeat of f5_t104 and f5_t508 gave the same answers. A translator value above 255 is only checked modulo 256 (the exit code).

| program | expected | translator (verdict) | interpreter (verdict) |
|---|---|---|---|
| f5_01 | 5 | ok: 5 | ok: 5 |
| f5_02 | 79 | ok: 79 | ok: 79 |
| f5_03 | 5 | ok: 5 | ok: 5 |
| f5_04 | refusal | ok: the Array does not take that shape: its written extents and the source's differ q / in F5_04\run / L1Unit p... | ok: a failure that no caller handles left the method that was started |
| f5_05 | refusal | ok: A square that is not an index, here the extent [2] before a TYPE (as in xs :[2]Model), is not written in th... | ok: the Array does not take that shape: its written extents and the source's differ |
| f5_06 | refusal | not run: compiled road not run: out of range by the book, LMX_semantics.en.md:3574 | ok: the Array does not take that shape: its written extents and the source's differ |
| f5_07 | 1 | ok: 1 | ok: 1 |
| f5_07a | 4 | ok: 4 | ok: 4 |
| f5_07b | 3 | ok: 3 | ok: 3 |
| f5_08 | 2 | ok: 2 | ok: 2 |
| f5_09 | 6 | ok: 6 | ok: 6 |
| f5_10 | 22 | ok: 22 | ok: 22 |
| f5_t022 | 30 | ok: 30 | ok: 30 |
| f5_t032 | 1010 | ok (exit code mod 256): 242 | ok: 1010 |
| f5_t043 | 0 | ok: 0 | ok: 0 |
| f5_t104 | 17 | C не собрался: incompatible integer to pointer conversion assigning to 'int *' from 'int' [-Wint-conversion] | no answer (words): the conversion table has no route from the TYPE of the value to the TYPE of the result |
| f5_t115 | 81 | ok: 81 | ok: 81 |
| f5_t139 | 64 | ok: 64 | ok: 64 |
| f5_t150 | 7 | ok: 7 | ok: 7 |
| f5_t166 | 5 | no answer (words): an operation whose operands only a conversion joins \ / in F5_t166\run / tool: exit 15 / | ok: 5 |
| f5_t180 | 9 | ok: 9 | ok: 9 |
| f5_t188 | 5 | no answer (words): an operation whose operands only a conversion joins \ / in F5_t188\run / tool: exit 15 / | no answer (words): an assignment between Arrays of different TYPEs is not interpreted yet |
| f5_t214 | 3 | ok: 3 | ok: 3 |
| f5_t221a | refusal | not run: compiled road not run: out of range by the book, LMX_semantics.en.md:3574 | ok: a failure that no caller handles left the method that was started |
| f5_t221b | refusal | not run: compiled road not run: out of range by the book, LMX_semantics.en.md:3574 | ok: a failure that no caller handles left the method that was started |
| f5_t221c | refusal | not run: compiled road not run: out of range by the book, LMX_semantics.en.md:3574 | ok: an index of this form is not interpreted yet |
| f5_t249 | 66 | ok: 66 | ok: 66 |
| f5_t259 | 943 | ok (exit code mod 256): 175 | ok: 943 |
| f5_t313 | 21 | no answer (words): A square that is not an index, here the extent [2] before a TYPE (as in xs :[2]Model), is not written in th... | no answer (words): an index of this form is not interpreted yet |
| f5_t370 | 66 | ok: 66 | ok: 66 |
| f5_t384 | 34 | ok: 34 | ok: 34 |
| f5_t394 | 4 | ok: 4 | ok: 4 |
| f5_t405 | 0 | ok: 0 | ok: 0 |
| f5_t435 | refusal | not run: compiled road not run: out of range by the book, LMX_semantics.en.md:3574 | ok: a list of lists as the value of an Array is not interpreted yet |
| f5_t441 | 12 | ok: 12 | ok: 12 |
| f5_t449 | 423 | ok (exit code mod 256): 167 | ok: 423 |
| f5_t469a | 4 | ok: 4 | ok: 4 |
| f5_t469b | 3 | ok: 3 | ok: 3 |
| f5_t469c | refusal | ok: A square that is not an index, here the extent [2] before a TYPE (as in xs :[2]Model), is not written in th... | ok: the Array does not take that shape: its written extents and the source's differ |
| f5_t475 | 9 | no answer (words): an operation whose operands only a conversion joins \ / in F5_t475\run / tool: exit 15 / | ok: 9 |
| f5_t488 | 1 | no answer (words): the conversion table has no route from the TYPE of the initial value to the declared TYPE raw / in F5_t488\... | no answer (words): a value that is no Array where an Array is wanted is not interpreted yet |
| f5_t508 | 21 | WRONG: 20 | CRASH: no output, exit -10 |
| f5_t522 | 13 | ok: 13 | ok: 13 |
| f5_t538 | 358 | ok (exit code mod 256): 102 | ok: 358 |

## Counts

- interpreter: CRASH = 1
- interpreter: no answer (words) = 4
- interpreter: ok = 39
- translator: C не собрался = 1
- translator: WRONG = 1
- translator: no answer (words) = 5
- translator: not run = 5
- translator: ok = 28
- translator: ok (exit code mod 256) = 4
