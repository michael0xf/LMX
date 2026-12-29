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
