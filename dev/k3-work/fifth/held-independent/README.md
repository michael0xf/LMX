# `independent` in the builder: HELD, not for merge (fifth, 23 December)

The files here are the builder's cut (parent := 0 on a block declared under `independent`, a modifier between them passing it on), its step's field `cutting :int` (to add to
`BuilderStep` in layout.lm2), and two cases. `independent_cut` passes. A name above the block is refused from inside («the name is not declared shared», exit 11).

**Why held:** the translator climbs `parent` for HOLDING as much as for names (walk.lm2 117 uses, unit.lm2 30). With the cut, a method or a data group under `independent` no
longer translates at all: «a member of a unit group has no name» (a method that returns 0, or reads its own field), «a form is not written yet: name signs» (a data group
read by `@`). All three translate with the tool of main, which does not cut. The climbs must first be sorted into holding and naming.
