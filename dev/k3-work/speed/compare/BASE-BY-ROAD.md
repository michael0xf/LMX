# Which argument carries the base to a compiled method (72, step c; by reading hn234, 2 January; no code)

1. Today a method gets one thing as its base: its first actual `lm0_graph`, the Structure that OWNS the method (`G` in the shape); a method that takes no graph gets none.
2. Plain compiled call: the CALLER writes that actual at translation, as a path to `callee\parent` (walk.lm2 :43409 `graph_owner(callee\parent)`): by cells from the ROOT, or by climbing from the caller's own `lm0_graph` (`based`). The callee is the one the translator resolved.
3. Interpreter → compiled: `graph := method\parent` of the method it holds (interpreter.lm2 :13447): the instance's own, if the cell it read is the instance's.
4. A stored row with takes bit 1 (it takes the graph) is not kept as a direct entry (native_rows.lm2 :367); the thunk takes the graph as an actual (`G`) from whoever calls it.
5. Call through a pointer of a signature (compiled → compiled): NOT established here which Structure is passed.
6. A made actor, a clone, a merge: their graph is a deep copy, so their method cells have the copy as parent; road 3 carries it. Road 2 carries it only where the caller reaches the callee THROUGH the instance.
7. A method of an instance called from compiled code as `a\m()`, where `callee` is the Model's method: whether `graph_owner` then names `a` or the Model is the question; there is a special form for a viewed group (`view_group`, `viewed`), not read through. CANDIDATE FINDING.
8. An Array of Structures, `a[i]\m()`: the element is known only at run; no argument of road 2 names it. CANDIDATE FINDING.
9. A callback (callback.lm2) carries a packet, not a graph: a method that takes the graph cannot be a callback by this reading; not tried.
10. So: 5, 7 and 8 must be answered by two-line programs (the compared build says which base arrived) before code for program places.

11. **The instance road (corrected by opus, 2 January):** compiled code does call a method on an instance: the caller reads `instance → method cell → its parent (the instance) → field cell` (`Records owner_index_method_input_to_ref`) and hands the FIELD's address. The base in hand there is the instance.
12. **Do the copies keep the Model's offsets?** Measured on `compare/layout.lm2` (`layout.sh`, `layout2.sh`, product of hn234): the record of field `n` lies 48 bytes after its Structure in the MODEL and in each of `xs[0]`, `xs[1]`, `xs[2]` of `[3]Model` (24 after its storage). Same for all four. Only this shape (one int, one method, Array elements): not merge, not a Model with more or referenced fields, and no contract says the copier keeps the order.
13. **mac-opus asked what to hand the callee: as now, the field addresses** (speed, 2 January): correct whatever the layout; handing the instance and reading by offsets only when the row above holds for merge and the other copies too.
