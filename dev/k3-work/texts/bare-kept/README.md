# A step by name keeps its find (mac-opus, 26 December 2026)

Slice D of [the design](../bare-value/DESIGN.md), over `../bare-operand` on the released 224. `LMX_semantics` 9.1.4; the conditions are those of `fable_pc`, «A kept find», in COMPILED-CODE-AND-THE-GRAPH-20261224.md.

- A place in the code keeps, in the frame, the Structure it last found in, the number of the field and the field's record. The find is used again only where all three still agree; else the search is made anew. The number is kept and not an address, because the storage of a Structure moves.
- A read whose field has the stated TYPE is then a load. A field of another TYPE asks the table of the running actor every time, because a program may change it.
- `@(p\field)` of a Structure found by name was C that did not compile, in the release too; it is the address found.

One thing the proof does not see: a second field of the same name added after the find. The first one is still read, where a search would refuse.

Price, macOS M1, clang -O2, two steps and an `int`, less the start: 194 ns a read before, 12 ns now; 1324 instructions and 117.

Not in it: inputs declared as a group, `@: item other`, whose places the step by name does not know yet; the comparison with a literal still converts both sides at each turn.
