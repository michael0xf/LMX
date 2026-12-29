# immutable-address: a write through a pointer into an immutable value (233, with the sets of the modifiers)

Found 29 December on 232K, the same on 231 (opus): the interpreter gives the address of a primitive inside an immutable value and writes through it silently; the translator refuses the address itself, even for reading.

The book, html/LMX_semantics.en.md, 9.3.2: «The interpreter rejects an immutable write before changing the value. … Pointers are complete everywhere. In three cases, compiled L3, interpreted L3 and interpreted L2, a write
through a pointer goes through one and the same wrapper, which checks whether the write is valid. Compiled L2 adds no automatic check; such a write has undefined behavior if the compiler did not reject it.»

So (opus): the address is given and read on both roads; the interpreter refuses the WRITE by words before the value changes (elements, fields, an address handed to a method); the translator refuses a write it can prove.
The check asks the table of immutable places and finds the owner of an address inside an Array or a Structure; the price of one write is to be measured. The words name the section, never a line number.

A first mend of mine refused the address in the interpreter as the translator does (c1e40250e). It was against the book, was never built, and is taken out.

im_read 75; im_write, im_write_element: refused by words. Nothing is written yet.

## The price of one question (29 December, macOS arm64, -O1, kernel 232K with assign-array-field; measure/measure_lookup.lm2, a million rounds, the loop taken off)

| The question | Instructions |
| --- | --- |
| an address asked of a table of 1000 rows, found | 28 |
| the same, not found | 30 |
| the Array that owns an address inside its storage, 2000 Arrays in the arena | 155 |
| that, and the climb of four levels to a marked top, a level one question of the table | 301 |
| the climb of today: four levels, the word above the node looked up and compared | 856 |

The times in nanoseconds were noise and are not given. No interpreted write was measured as a whole, so no share of it is said here.

Places that take an address inside an immutable value (mac-finder, dev/k3-work/mac-finder/IMMUTABLE-ADDRESSES-20261229.tsv): in the acceptance 26 of a Structure, none of a primitive or of an element (the two it lists were
my own probes), 10 unclear; in translated code none is possible, the translator refuses them since 22 December.

## Step 2 stands (29 December, macOS, over base233 = 233D)

Laid in this order: modifier-tables/apply.py, lmx-dev/review/astra/mail/modifiers.patch, mac-sonnet/modifier-readers/apply.py, immutable-address/apply.py. Three generations equal, C 204fc8cc677e5bb9,
pointers clean; the answer of the tables is that of the climb on 503 507 addresses of 503 507; the 14 rows of ACCEPTANCE-ROWS.tsv, 14 right. The neighbours: 344 of 346, and the two
others are the rows that the copier of Astra changes (merge_retain_beside, merge_held_twice): with ../modifier-tables/ACCEPTANCE-ROWS-beside.tsv and its programs 3 of 3. The whole table and Linux are not run.

Two things base233 brought: the builder works in an arena of its own and the Emit makes the graph again in the owner's, so the marks are set by the Emit; and a path to an immutable number was written
as its literal, which has no address, so the operand of `@` stays a place (walk.lm2, `address_of`).

**The address that compiled code takes** (fable_pc's question, 29 December): the translator knows at `@(path)` that the path ends at a number under `immutable` (walk.lm2, `marked_address`, called by `prefix` before the
sign is written; the same walk of the path that refuses a store), and hands that address through `ModifierMarks\address_to_ref\given`, which marks it. Every other `@` is written as before. In the C of the
kernel there are 0 such places, so the method is not even in it. An address taken again is asked for
first and not put again: 97 instructions at -O2 (the question itself 29, the way of compiled code to the arena of its Thread 60), 404 at -O0; before that 148 and 439; the judge is
tests/im_compiled.lm2, exit 0: the write by the interpreter is refused through a field and through an element, and passes for a free value.

**The rows at the start** (tests/marks_count.lm2): `const` 130 and `immutable` 227, before step 2 and after it.

**What it does not catch, by the form chosen:** an address that compiled L2 computed itself, walking the cells, or got from C.

## sys.resize under `immutable` (29 December, a case of mac-haiku)

The translator refuses it by the words of a store where the path is written; the method itself asks the table, so a pointer is caught on both roads. sys.reserve changes neither the length nor the values and passes.
Rows: im_resize, im_resize_pointer (both roads), im_resize_free, im_resize_reserve. By a letter an Array given to sys.resize by a PATH is not interpreted at all, whatever it stands under: ROWS-WAITING.tsv.
