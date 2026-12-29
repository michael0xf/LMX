# The address in a step of a written path (fable_pc's four questions, 29 December; by reading, no runs)

**1. A step today** (reader.lm2 :3602): a cell of the `\` Structure points to a record of its own, TYPE `name`, zero payload (`Records arena_description fresh`, 8 B), bound in the name table to the spelling (16 B an entry, `Names arena_address_record bind`); the spelling is interned once per distinct word. So a step costs 8 (the cell) + 8 (the atom) + 16 (its entry) = **32 B**.
With the target's address IN the cell instead: 8 B, the atom and its entry go: **24 B less a step**. Over 70 437 paths / 110 599 steps of the kernel (19d133154): **about 2.65 MB less** of the graph, the upper bound if every step were static; the +2.26 MB was for a resolved step beside the name, it does not apply.
Two things the address does not carry by itself: a step written through an alias or `import` of another name (the target's table name is the target's), and a step that names a field one record is bound under twice.

**2. Readers of a step's name**: finder, to follow (PATH-STEP-READERS-20261229.md).
**3. Steps that cannot hold an address at the building** (computed `\(…)`, through import/include, a local or input of the frame, an index step): finder, to follow; so far: index 1 213 paths, computed lines 9 `\(…)`, through import/include kernel 231, libraries 473, Commander 339.

**4. Compiled code, one outer read in a copy** (ESTIMATE): the method's own Structure, given positions inside its body to the `\` record (two loads a level of the statement: storage, cell), then the step's pointer (storage, cell) and the value: about 2·depth + 3 loads, depth typically 2-4: 7-11 loads. The climb today: per level up `parent`, then per index `storage` and cell: for 3 up and 3 down about 9-12 loads. So not clearly cheaper by loads; it is a form without cell numbers of an ancestor. Keeping the record's address in the frame after the first access would make it 2 loads after the first.
