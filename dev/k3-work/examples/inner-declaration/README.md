# inner-declaration: a declaration inside an expression (LMX_semantics :1221)

`apply.py KERNELFOLDER` over 229 (96304a03b). «A declaration executed inside an expression follows ordinary declaration and type-checking rules and yields its assigned value»: `1 + (v :int 2) + 3` is 6 and `v` is seen after it.

The statement is read through copies (the graph is not changed): before it each such place is declared with 0, and in the expression `name := value` stands in the declaration's cell, so the order, the lazy branches, a `while:` condition and the conversion are those of an assignment. A declaration inside the operand of an operator only; one that is a whole actual stays data, as before.

- A declaration whose value is a literal is settled by the builder into a record (field code 4), not a declaration (14); both are lifted.
- The interpreter runs the bare record as a statement. The translator writes the line `name :TYPE 0` itself and keeps the lifted declarations of the method (`state_lifted_to_int`), so that the block shows the name to a later look for it.

Not written: a TYPE other than `int` and `double`; a declaration in an operand of a call statement `f(…)` that is not a path, for a call and a block are written alike there; more than 64 such declarations in a method.

Programs: programs/ (s0599/01a, 01b and five made by mac-haiku). Rows: ACCEPTANCE-ROWS-230.tsv, `inner_declaration_*`.
