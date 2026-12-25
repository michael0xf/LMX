# Calls per turn of the interpreter (speed, 25 December; kernel 215; calls.py, calls.sh)

A loop of 1010 turns less one of 10, so the start is out. `before` main, `after` with printlevels.

- a turn with one store into a field: **2174 calls, the same both ways**;
- a turn with a store and a machine-code call: 10 272 before, 10 144 after (the print is dear only where the root is large).

| calls per store turn | method |
| ---: | --- |
| 363 | Records value type_of |
| 177 | Types arena_to_ref_lmx characters |
| 160 | Printer arena_name_word equals |
| 160 | Memory text measure |
| 139 | Types arena_to_ref_lmx structure |
| 116 | Printer arena_place field |
| 107 | Names arena_slot lookup |
| 82 | Types item_to_ref_lmx numeric |
| 47 | Memory left_right_count compare |
| 35 | Types arena_to_ref_lmx written_decimal |

367 of 2174 are a name compared by its letters (equals, measure, compare): the next mend, by the interned address.
