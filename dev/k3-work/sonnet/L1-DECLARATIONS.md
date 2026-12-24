# The declarations in the L1 of a selected Structure (sys.translate)

sonnet, 23 December 2026, on opus's order. The first way (a filter over the printed text) was not taken: it was a
second parser of text beside the graph. This is the second way: the walk notes what it spells.

## What L1Unit asks of the declarations

Read from `l1_emit_header.lm2` and `l1_headers.lm2`:

- every word of a TYPE that a kept item names is declared in the unit (the closed set of the system words and the unit's
  own `struct:`, `fnptr:` and alias names); the check runs after all items are registered, so order is free;
- a `struct:` item gives both the forward declaration and the definition; definitions are ordered by their by-value
  dependencies, and a cycle by value is refused.

So a subset is a lawful unit if it is closed over the words its items name. Nothing new is asked of L1Unit.

## How the records are chosen

The arena of the translation holds a list of names (`spelled_names` in `KernelArena`) while a selected Structure is
translated, and none for a whole program.

- **Where a name is noted:** where the walk writes a record's name (`WalkText\arena_type_text_to_int`, and the copy of a
  declared head word in `arena_slot_to_int\type_text`), and where a field of a record being written names a shape. The
  walk writes `KernelLmx` and `KernelArena` as plain words in many places, so these two are noted from the start.
- **Where the records are written** (`unit_declarations.lm2`): a record is written once, and only if its name is noted.
  Writing it notes the names its fields spell, so the registries are gone over again until a round notes nothing new.
  A foreign scalar is written in any case. The closure is over the graph; no printed text is read back.
- Function-pointer aliases, `include:`, `os:`, the atomic `prototype:` group, `tls:` and the prototype lines of the
  program's methods are written as before.

For a whole program nothing is noted and every record is written: with both tools walking everything, main's and this
one write the same C byte for byte.

A name the walk spelled by some other road and did not note would make L1Unit refuse the unit: `sys.translate` runs
L1Unit on its own `l1`, so it would be a refusal of a lawful source, not a wrong text.

## Numbers

One source (an Array of two, `return: xs[0]`):

| | whole | narrowed |
| --- | --- | --- |
| L1 | 1488 lines, 37 594 bytes | 668 lines, 19 688 bytes |
| `struct:` | 90 | 13 |

The call was measured with the first way (10 records): about 0.39 s of user time for a lawful call against a start of
1.38 s. It was not measured again.

## Not narrowed

- the `tls:` block still defines data of the running program in a second unit (a unit compiled apart would define it
  twice);
- the function-pointer aliases (8) and the atomic prototypes.

The guard: `translate_asked` asks that the L1 of a lawful source declare no `struct: P0Document`.
