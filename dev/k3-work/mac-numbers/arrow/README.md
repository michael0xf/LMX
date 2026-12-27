# `->` in an expression (opus and mac-opus; LMX_semantics :1778, :4067, :4103)

`apply.py TREE` over release 224 (`walk`, `interpreter`); it applies beside `groupval` in either order (different places).

- `A0 -> (A1 R)`, `A -> R`, `A -> (B -> C)` and `` `->`(tokens := (A0 A1 R)) `` are a value of TYPE `lmx`, one for one sequence of TYPEs; `=` and `!=` compare it, a `lmx` input, place and result take it. Both roads.
- What the value is: the canonical name of the text `->(A0 A1)R` (each TYPE by its canonical name) interned on the Thread's arena. No new store; it is NOT yet the Types row that `:@(int int)` makes (that one is keyed by the written node, so two written signatures there are two rows today). Calling through such a value and `satisfies` against it are not in this mend.
- `required: a b` in DATA marks the inputs it names, as `required: a :int` marks the one it declares; wherever the declaration stands; a call that leaves one out is refused on both roads (s1140/04b). A name that is no input of the group is refused at the call with words; the interpreter refuses with words a name it has not bound yet (a mark before the declaration).
- Rows: `arrow_values`, `arrow_values_interpreted`, `required_named`, `required_before`, `required_strange`. On the Mac over 224: generations 2 and 3 equal, the rows pass.
