# The record of a dense type group (examples, 23 December 2026)

The form that the Builder will make and the three readers must take, by fable_pc's word (rule (2): every type group whose members all have
fully determined values, in DATA and in CODE) and opus's order: share (1) the readers, share (2) the Builder is switched on; each with the
kernel's C and `lmx.lmx` byte for byte. Read, not run: the calls named below were read in `lmx-dev/kernel-3/kernel/` at 88cadc805.

## The record

`int: a := 7, b := 8` today: a slot named `int` whose value is a Structure (the tree), two `:=` Frames in it.

After share (2), the same slot, same name `int`, its value a **dense Array record** of the TYPE of the head:

- made by `Arrays\arena_description_parent_count_source\create(arena description parent count source)`: the description is the Array TYPE
  of the element TYPE with one axis of `count` elements, `parent` the Structure that holds the slot, `source` the values of the literals in
  their order, converted to the element TYPE as a declaration converts them;
- element k lies at `record\storage + k * item_size` (`Types\item\bytes`); its name is bound to that ADDRESS in the common table,
  `Names\arena_address_record\bind(arena element_address name)` (the author: «его элементы именованы в address->name для транслятора и
  интерпретатора»);
- the slot keeps the name it has (`Names\arena_slot_record\rename` as the tree's slot was named).

A group with a member without a value, or whose value is a computation, stays the tree it is today.

## What a reader asks

1. Is this slot's value a dense Array record under a TYPE word? (The record's TYPE is an Array TYPE, not `structure`; `Walk
   lmx_text_to_int type_word` says the name heads a group.)
2. The element TYPE: the description's target (`Arrays\arena_description\dense`).
3. The count: `length(record)`; the name of element k: `Names\arena_address\lookup(arena storage + k * item_size)`.
4. The value of element k: the bytes there, of the element TYPE; a reader that prints a literal writes it as the Printer writes a value of
   that TYPE.

## Cases built by hand, for share (1)

One method in the Builder, `arena_holder_name_to_int dense_group(arena holder name element_type values count names)`, makes the record
and binds the names; nothing calls it in share (1) but the cases. Share (2) calls it from `arena_structure settle`, from the tree's `:=`
Frames. The method is mine; it is not written yet.

## Open (mine to settle before share (2))

- Text back: Printer and Writer must write the record as `int: a := 7, b := 8` again, or `lmx.lmx` moves. They are readers of share (1).
- `ownership` and `GraphTransfer` walk the record: an Array of a machine TYPE has its own family, so its cells are not taken for pointers;
  an Array of `@KernelLmx` or other pointers is walked as pointers, which is right.
- A group of a TYPE of C (`c.timespec: a := …`): no literal gives a struct value; it stays the tree.
