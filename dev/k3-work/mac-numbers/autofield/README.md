# autofield: a call through a field that holds a method with an automatic TYPE input

`first :@ @(of\first)`, `of` with `T :lmx`, `A :T`, then `g\first(a)`: the translator gave «a declaration spells a type word that is no system TYPE» (`lm_field_shape_0`).
`fable_pc`, WALK-NOTES section 79, (2): the call is written by the method named in the field's declaration, so `T` is filled as at a direct call.

    python3 -B autofield/apply.py TREE        (over release 228, after arrayq/, strides/, autoarray/)

Such a method has one function for each TYPE and no one machine address, so the field keeps the method's node, and the call through it is the **direct call** of the declared
method. A store into such a field would not be heard: it is refused by words («a field that holds a method with an automatic TYPE input is not stored into»). Fields of other
methods are as before: read at the call, and stored into. What stores without naming the field (a pointer cast of the place) is not looked for.

Proved over 228 with arrayq, strides, autoarray, mathlinear on macOS, 28 December: generations 2 = 3; 227 of 227 rows (23 of my folders, 53 `field_*`, 4 `start:`, the rest a sample with automatic TYPEs and Arrays). The full table was not run.
