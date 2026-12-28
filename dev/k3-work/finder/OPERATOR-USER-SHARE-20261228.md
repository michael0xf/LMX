# OPERATOR-USER-SHARE-20261228 (finder, for coder; working tree kernel-3/kernel, read-only)

1. Reader puts an operand path `a\b` into a grouping list
- reader.lm2:307 `Operations\list_item_to_int\note(below\ops (cast: (@) made))` in state_list_to_int (281) — the item is noted on the list.
- reader.lm2:314 `Operations\list_group_to_int\modifier(below\ops made)` — the group's modifier, same method.
- reader.lm2:373 `list\ops := Operations\list_to_ref_list\fresh(state\template)` and :376 `Operations\list_item_to_int\value(list\ops (cast: (@) made))` in state_list_index_to_int (351).
- reader.lm2:931 `Operations\list_item_to_int\value(list\ops (cast: (@) value))` in state_list_value_to_int (923).
- reader.lm2:3997 `Operations\list_item_to_int\value(list\ops value)` in state_at_past_to_int (3918).
- Not confirmed: a call that places the path itself (`\` path form) — I did not find a `place` name in reader.lm2; the nearest are the `note`/`value` calls above. Needs a closer read of 281–340.

2. Where the question "is this a sign, not a value?" is asked by name
- reader.lm2:1740 `return: (key != 0 && Operations\list_name_to_ref_sign\row(list\ops key) = 0)`.
- reader.lm2:1781 `if: key = 0 || Operations\list_name_to_ref_sign\row(state\open\ops key) = 0`.
- reader.lm2:2019 `if: Operations\list_name_to_ref_sign\row(state\open\ops key) != 0`.
- reader.lm2:2867 `row :@ExpressionSign Operations\list_name_to_ref_sign\row(state\open\ops name)`.
- reader.lm2:2962 `if: ops != 0 && Operations\list_name_to_ref_sign\row(ops name) != 0`.
- The table lookup itself: operations.lm2:718 `list_name_to_ref_sign:` (the method; returns the ExpressionSign row for a name, 0 if none). The decision "sign, not value" is the `row = 0` / `row != 0` test at these lines.
- operations.lm2 callers of the same method: :878 (in list_named_to_int, 857), :975 (list_slot_to_size_t, 953), :1071 and :1098 (list_name_to_int, 1065).

3. Writer prints a sign node infix
- writer.lm2:6 header: «the table of the signs (Operations) says where a cell written plainly would be read back as another tree: there, and only there, the cell gets a bracket of one element».
- writer.lm2:22–23 role `operation :int 5`.
- Table source: writer.lm2:89 `signs :@ExpressionSign Operations\arena_to_ref_sign\table(arena @signs_count)` in arena_name_colon_to_ref_lmx (79); :158 `Operations\arena_to_ref_sign\table(read @signs_count)` in arena_structure_to_int (131). Then `Operations\arena_signs_count_to_ref_list\open` (:92, :161) builds the OperationList from it; the table is operations.lm2:119 `arena_to_ref_sign:`.
- The printing branch that decides "infix" itself (which cell gets the operation role) — not isolated; the role comes from `Operations\list_node_to_int\usage` (writer.lm2:32, 590, 600). usage: 1 two-sided, 2 before, 3 after, 4 conditional (operations.lm2:259).

4. walk and interpreter: a two-operand sign node → action
- walk.lm2:8380 `row :@ExpressionSign Operations\list_name_to_ref_sign\row(state\ops name)` in state_name_left_right_to_ref_lmx (8373).
- walk.lm2:10084 valued_row (sign lookup), :11348 valued_row_w; :19152 and :19296 `row := Operations\list_name_to_ref_sign\row(state\ops name)` in state_slot_to_int (18658).
- interpreter.lm2:6174 `sign :@ExpressionSign Operations\list_name_to_ref_sign\row(state\list name)` in state_slot_to_int (4805); :7875 `sign :@ExpressionSign Operations\list_name_to_ref_sign\row(state\list base)` in the same method (4805).
- interpreter.lm2:2206 `sign :@ExpressionSign` and `@StaticValue: left right result` — the two-operand record shape (declaration, not the call).
- interpreter.lm2:11634 `signs :@ExpressionSign Operations\arena_to_ref_sign\table(arena @signed)` in arena_group_method_arguments_result_rule_to_int (11612).
- The mapping from a table row to the action (the method name it calls) — not read in this pass; the row's fields are in ExpressionSign (operations.lm2 table rows).
