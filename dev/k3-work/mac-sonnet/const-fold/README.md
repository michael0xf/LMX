# A named constant is ready in the graph (mac-sonnet, for 234; mac-opus, 29 December)

`apply.py KERNELFOLDER` over `build/texts/mc/f41`, `builder.lm2` only. The form: [CONST-FORM](../../texts/field-by-path/CONST-FORM.md).

**Why the lookup is its own walk and not the one method.** `lexical` and `scanned` answer «name → Structure»: of a declared place they say only that the level has one, not at
which cell it is declared nor whether it stands directly in a block of `const`, and that is all a constant is asked for. The walk here keeps their rules of a level (modifier
blocks count with their Structure, `independent` bounds, a `copy`, a `merge`, an `os` or an import that brings the name make it not static) and asks `scanned` for them.

**Where it departs from the letter of the form.** A `const` block that stands below is read into its declarations when it is looked in (the pass would do the same later). Where
the TYPE does not take the constant, its record stands in the value in place of the name, so the declaration is refused as one with a written number is.

**Price** (the start with the kernel graph, the long way, unoptimized; 29 December, mac-opus asked). Tree f50 12,132 M instructions; with this share 12,235 M (+0,85 %), of which 72 M
is the building of the graph of the added source (measured with the call never made) and 31 M (+0,26 %) is the running of the step. The step is called by `aimed` for a
declaration that is no pointer, looks at the shape of the value first (a call, a number and the like end there), then climbs to see that the Structure is DATA, and only then looks
the names up: a lookup reads the modifier blocks of each level anew (`settle`), so it comes last.

**Fixed the same day** (mac-opus's run over f44: the step never fired). The TYPE is read from its cell, not by `pointed`, which answers 0 for a TYPE with no `@`; and the record of
a constant is named by its field, not by digits, so its value is read from the record. A floating constant named alone is copied into a place of its own TYPE; into another it
stands as the number written with a fraction, and the conversion table refuses it as `a :int 2.5`. Results: `RESULTS.txt`.


A rare case (mac-opus, 29 December): a `double` constant into a `float` place goes through its 17 digits, and at an exact midpoint of two floats may round otherwise than a direct
cast would. Not checked.

**With the receiver of a conversion row** (coder, plan 74). Where the tree has `ConversionTable\arena_from_to_to_ref\receiver`, no number is put for a pair of TYPEs that the
table of the READING actor gives a receiver: the record stays as written. The builder's arena has the standard tables, so the actor's is asked (as coder does for operators).
Order: coder's `apply_receiver.py` first, then this `apply.py`; run again over a tree that already has the constant, it lays that step alone. Test `const_receiver`.

