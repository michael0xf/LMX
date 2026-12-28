# One turn of the interpreted loop on 231 (28 December; fifth's programs and road; `turn.sh`, `cgturn.py`, `cgarcs.py`)

`s := s + k; k := k + 1; while k < N`, asked by a letter; per turn = (instr(20000) − instr(2000)) / 18000, gcc -O1, tool of j231b: **42 476**.

| self, per turn | calls | from |
| --- | --- | --- |
| `arena_place field` 6 924 | 108 | subscript 22, list place cell 14, composed 11, literal list 9, computed 9 |
| `arena_slot lookup` 5 696 | 128 | frame name→place 36, computed 18, name asked 16, list place cell 14 |
| `name_word equals` 2 128 | 139 | statement head tests 58, operated 27, static operator 22 |
| `list_name sign row` 1 938 | 13 | list place cell 7, operated 3, native compare 3 |
| `type system_name` (with its `offset description`) about 2 200 | 2 | a written value in `computed` |

Tried: keeping the last system TYPE found (`apply.py`): 42 476 → 42 310, dropped.
The rest is the same work asked again on the same cells at every turn: the kind of a cell, the name of a cell, the head's word, the sign of a head. A few per cent can be had one by one; the order below ten thousand wants a step
prepared once and kept in the frame (the kind, the word and the sign of each cell of the code), which is a form of its own and a design.
