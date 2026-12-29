# structure-assign: what an assignment of a Structure does not write yet, it says (kernel 232)

In 230, 231 and the tree of 232 `First := Second`, `xs[0] := Other`, `(xs[0] xs[1]) := …` copied the header of a nested Structure or Array and so shared its storage, silently (the probe of opus: after
`First := Second`, `First\detail\n := 30` changes Second); `(xs ys) := (ys xs)` of Arrays of Structures held the same Structures, not their values. The author, 29 December 2026: the form stays, and the grouper
writes it, not a copier in the assignment: «Нечего чинить костылями, надо просто группировщик дописать» (plan 65, examples).

`python3 apply.py KERNEL` over ../instance-own: until then these stop by words, with the name of the field. A flat Structure is assigned as before. A method standing among the fields is written by no assignment
(its header was copied too, and with it the parent of the source).
`copier/`: the mend this folder held for an hour, a copier in the assignment: not to be laid; its four rows are judges for plan 65.

State (29 December, 04:10, macOS: the four parts together (merge-carry, instance-own, structure-assign, merge-used, over base232 232bac907): three generations equal, C abd91835a43b882f, 48, pointers clean). The words stand on both roads.
