# The checked write through a pointer: how an address tells that it is immutable (mac-opus, 29 December 2026; a question to fable_pc, nothing is written)

The rule (semantics 9.3.2, :1679 ru): pointers are complete everywhere; the interpreter refuses the write before the value changes, by one wrapper; compiled L2 checks nothing by itself,
and the translator refuses the write it can prove. The author, 29 December: «это язык а не песочница»; «проверки должны быть дешевы».

**The difficulty.** The table of `immutable` marks the block and its direct children, and a Structure or an Array below them is answered by the climb over `parent`. A primitive (`n :int 7`)
has no parent. Three levels below the block its address says nothing: neither the table nor a climb knows it.

An address inside the storage of an Array is no difficulty: its Array is found among the reserves (155 instructions), and the Array has a parent.

| | How | Price | What it misses |
| --- | --- | --- | --- |
| **A** | every value under `immutable` is a row of the table, primitives at every depth | the kernel's graph: about 493 000 rows in place of 104 + 118; at 8 bytes and a hashed table half full near 8 MB on 132 MB at the start (reckoned, not measured), and the time to lay them. A write: one question, 28–30 instructions | nothing |
| **B** | the address is marked when it is TAKEN: `@(Top\immutable\Data\n)` in the interpreter knows the Structure it was found in; the builder knows it for a static address, the translator for a written path | nothing at the start; one row for each immutable primitive whose address was ever taken. A write: the same one question | an address that compiled code computes itself, walking the cells of an immutable Structure in L2, and hands to the interpreter |
| **C** | a pointer carries where it came from | every pointer grows | — |

**Mine: B.** It costs nothing where nobody takes an address, and what it misses is made by compiled L2, whose writes the book leaves unchecked anyway. The copier: a pointer to a primitive
inside a copied immutable branch gets its row at the destination where the pointer is redirected, one more call in Astra's part.

**With A or B alike:** the interpreter asks at the three stores by a pointer (`p@ := v`, a compound sign, `++`), at a group assignment and at a write of an Array's elements; the translator gives
the address that it refuses today (walk.lm2, `immutable_address`) and keeps the refusal of a store by a written path.

Judges: im_read 75 and im_write, im_write_element refused by words on the interpreter's road; im_read 75 compiled; no write by a pointer slower than by one question of the table and, for an
address in an Array, one search of the owner; the start as before.
