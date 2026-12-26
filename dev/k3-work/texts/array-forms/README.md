# array-forms: what a beginner writes first of an Array field (Opus's wish for 224; mac-opus / texts, 26 December; over 222, after ../owner-active)

../array-pointers refused these by words:
- `S\xs := [7 8 9]`, `p\xs := [..]`, `S\xs := []`, and a list into a field that points to an Array. The list goes to the one writer of lists (`state_array_list_to_int`), which holds the values first, so a list of the field's own elements is right.
- `@(S\xs)`: as a value of a pointer place, stored into a pointer field, and as an actual for `@[]T`. The address of an Array is its header, for a field as for a local.
- `S\units = 0`, `!= 0`, `= @a`, and the same of a local pointer place `u :@[]int`: there the place is a pointer, though its value is read as the Array's.

Fourteen rows, eleven of them asked in the interpreter too, which had them all.

Refused by words still: `S\xs := 0` (it has no meaning by LMX_semantics :1968), `S\xs = T\ys` (two whole Arrays), a list of rows inside a list.

Generations equal (RP54, macOS), six parts over 222.

Rows by a kernel of one step holding all six parts: 88 asked, 88 right (the rows of owner-active, array-forms and array-pointers, and the neighbours: context, own_, owner, entry, plain_, percall, stale_, callback, hidden, shadow, signature, running, nested).
