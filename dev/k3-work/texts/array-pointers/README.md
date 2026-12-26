# array-pointers: an Array that is a field, assigned whole; a field that points to an Array (mac-opus / texts, 26 December; over 222, 80b4601155, after ../front-observer, ../signature-call, ../array-places)

It began as the rest of haiku's bare-step (va_y3 `length(bytes\units@)`, va_y4 `u :@[]@int bytes\units`, and the two copies of the base without a dereference). The neighbours of those forms were wrong in silence.

## What was wrong on 222, with no word
1. `S\xs := x`: the ADDRESS of x was written over the first word of the header of the field.
2. `x := S\xs`, `a :[]int S\xs` and the field as an actual or a result: the first word of the header was read as the address of the source.
3. `p\xs := x`: the bytes of the whole source were copied whatever the length of the place, past its end; the length stayed.
4. `p\units := with`, `units :@[]int`: the elements were copied over the pointer.
5. `u :@[]double @a` where `a :[]int`, by a declaration, an assignment and an actual: accepted, foreign bytes read.

## What it does
- ONE ROAD. The value of a field that is an Array is its header, wherever it stands; a whole assignment hands both headers to `Arrays\elements_destination_source_to_int\copy`, as that of a local Array does. So the lengths go by the one rule (ARRAY_STORAGE, array-lengths; LMX_semantics :1968): `[]int` takes the length and storage of the source, `[3]int` takes only three: by words where both are written, checked once while running where not.
- A pointer field takes an address (stored) or an Array value (its elements go into the target; a null target is the failure `interpreter`).
- `u :@[]int S\units`, `u := S\units`, `S\units[i]`, `length(S\units@)`, `length(u@)`, and the field as an actual for `@[]int`.
- Unequal elements are refused with both TYPEs: «u: elements double, given int».
- A Structure that a C layout declares keeps the members of its struct: the question is whether the Structure has a layout, not whose method asks (a file of tests/ is code of the kernel).
- The interpreter had 1 to 5 right but for a field as the source, `length(S\units@)`, and a field as an actual: written.

## Rows
Fifteen; ten of them hold a field on each side of the Array whose value must stay. admit_same_layout (coder's) is right with it.

## Open, refused by words
`@(S\xs)`; `S\xs := [7 8 9]`; `S\xs := 0`; `S\units = 0`; elements of another TYPE converted into a field; a whole assignment to a field under a guard of the same method where the length is known only while running.
`state_held_field_copy_to_int\assigned` has nothing left to do and can go when this is in.

## Checks
Generations equal (RP52, macOS, C 854e2b334a08601e), all four parts over 222. The ten running rows and array_field_value under Guard Malloc of macOS: the same answers, no fault. AddressSanitizer does not run on this Mac at all (an empty program hangs), so an ASan run belongs to Linux; the arena takes memory by chunks, so the neighbour fields say more than either.
