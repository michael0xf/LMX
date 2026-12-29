# A DATA value that names a constant is ready in the graph

Rule: LMX_semantics (#primitive-graph-values), «A numeric constant under `const` with a finished record is also known to the builder. A variable, user call or user operator leaves the part of the expression
that depends on it in the graph». Confirmed by fable_pc, 29 December. No draft was found (mac-finder, CONST-FOLD-20261229.tsv). Today `const: B :int 5` and `Inner: a :int B` leave `a` a declaration, and the path `Inner\a` is refused.

## What is made

In the Builder (kernel/builder.lm2, beside `arena_structure_at_to_int\aimed`, in the same loop of the pass) a declaration `name :T value` of DATA, T a system numeric TYPE, whose value holds a name:

1. Only DATA, by the same climb that `made` does (`is_method` and `holds_method`): the code of a method is not touched in this step.
2. The value is computed from its leaves: a finished number is itself; a name, or a path `a\b`, is looked for by the one lexical method (own level in every direction, then the level above); it counts only
   where the NEAREST declaration of that name stands directly under `const` and holds a number, or an expression that is computed by this same rule. A variable, a call, a user operator, a name not found, or two
   declarations of the name on one level: the whole declaration stays as it is written.
3. The operations are those of the fold, by the one method there is (`Static\arena_sign_left_right_result_to_int\applied`, with the check `agreed` for the platforms of a product); no second table of the signs.
4. The result is converted to T as a written number is, and put into the cell as `literal` and `owed` put it: `Records…`, the name of the field by `Names\arena_slot_record\rename`.
5. A constant that names itself round a circle is left as it is written: the depth of the walk is bounded by the number of constants met.
6. The constant may stand below, and in another `const` block: the whole text is read before the pass, so nothing waits. A text appended to a graph (`arena\shadow`) must be tried too.
7. The address table of the names, the marks of the modifiers and the Emit need nothing new: the record is made before the graph is copied.

What is NOT made: a partial replacement (`x + B` keeps `B`), constants of other TYPEs than numbers, the values in the code of methods, `[B]int` (ask whether it works today, and write the row).

## What proves it

- the rows field_path_const*, field_path_const_sum*, field_path_const_below* of ACCEPTANCE-ROWS.tsv, both roads; new rows: a constant of a constant, two `const` blocks, a nearer VARIABLE of the same name (stays an
  expression), `const: B :double 2.5` with `a :int B`, a conversion that a written number would be refused for, a circle;
- three generations equal; the C of the kernel before and after compared: which of its own fields changed, by a list;
- the price: instructions of a start with the graph of the kernel, before and after;
- `sys.toLmx` of such a field prints the number, as for `(2 + 2)`.

---

# Owed beside it (29 December): `Xs\row[0]\n`

`Xs: row :[2]Box`, the path `Xs\row[0]\n`: the translator writes `Xs->row[0]->n`, C that does not compile, on 233D and on 233M alike. With brackets, `(Xs\row[0])\n`, it refuses: «the place has no value to be read: it is
declared without one». The right answer is 5: a fixed Array of a Structure's TYPE
holds new instances, each filled as by `merge(@Model, ())` (LMX_semantics, Arrays of Structures, `arr :[2]Model`: two new instances; mac-finder, ARRAY-OF-STRUCTURES-20261229.tsv). So the refusal in brackets is wrong too.
mac-haiku shortens it (dev/k3-work/mac-haiku/named-row).
