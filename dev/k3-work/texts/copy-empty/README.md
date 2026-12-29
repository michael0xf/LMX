# copy-empty (232): `copy(())`, the TYPE of a merge with an empty group, `sys.resize` of a Structure

Asked by opus for the library of operations (`FxTwo\make`, foldl). Rule: LMX_semantics 14.3, «one empty Structure is still one source for copy»; «`sys.resize` can change a variable Structure's
length/storage while preserving its descriptor» (edit-api-placement). Draft: dev/k3-actors/fable/INSTANCE-IN-ONE-PIECE-20261226.md, point 2: the table of fields moves whole, the header and the values stay.

`python3 apply.py KERNEL`, over 231 (c2409cf9d, C 4428bd932a7302d9). Both roads:
1. `copy(())` and a merge of empty groups alone give an empty Structure of their own, with no parent.
2. `copy(f())` is no empty group: a call without inputs has a head.
3. The TYPE of `merge((), @S)` is that of the first source that supplies something; of empty groups alone, `lmx`.
4. `sys.resize(S, n)` of a Structure: an added field is empty; the room beyond the length is kept in the table of reserves.

5. An empty slot (a cell of 0) is a kind of cell of its own in kernel 232, `Printer\field\empty`: it is what `sys.resize` adds and what a field moved to another parent leaves; a path by a name fell on it
   in the interpreter. `sys.toLmx` of a Structure with one answers 0, in 231 too (rows null_slot_moved, null_slot_saved).
   By the book it is ONE with the skipped position of the grammar 2.3 (fable_pc, 29 December, after finder's EMPTY-SLOT-WORDS-20261229): that the kernel tells them apart is its debt, not the language's.
   For 233: the reader leaves 0 at a skipped position instead of a record of absence (operations.lm2 `list_node_index_to_int\skipped`), the printer writes an empty cell as a skip, this kind and the record
   become one, and the two rows turn into rows of the round trip `sys.fromLmx(sys.toLmx(S))`. A declaration without a value, `x :int`, is another thing and stays a record.

State (29 December, 00:42, macOS, over 231, c2409cf9d, import-inside laid first): three generations equal, C 6a5c96e81fc0ca3e, 48, pointers clean; own rows 19 of 19 of both parts; the interpreter's
twins give the same numbers, and structure_fixed_refused is refused there by other words («a place of this TYPE is not interpreted yet»). Neighbours (481 rows, mac-haiku) are being asked.
Owed: `copy((4 5 6))`, a group with values written in code (refused by both roads); `sys.reserve` and `sys.capacity` of a Structure.
Decided by fable_pc (28 December): storage is fixed only where the TYPE writes every extent (`[2]int`); every other Structure may be resized, one written in the program's text and one
admitted as a Model too, longer and shorter; no new stop. Rows: structure_written_resized, structure_fixed_refused.
The sentence, laid in one commit with kernel 232 (html by opus, docs/spec by mac-opus):
- RU: «`sys.resize` может менять длину и хранилище Структуры с динамическим хранилищем, сохраняя дескриптор; фиксировано хранилище только там, где в TYPE записаны все размеры. Присваивание элемента не добавляет поле.»
- EN: “`sys.resize` can change the length and storage of a Structure whose storage is dynamic, preserving its descriptor; storage is fixed only where the TYPE writes every extent. An element assignment does not append.”
