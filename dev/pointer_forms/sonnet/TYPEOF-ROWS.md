# Graph-set rows that read `typeof` as a number (by norm, Opus 1 December)

A typeof is the canonical TypeRef (book `#get-type`), never an integer code; where a number is required it takes the
ordinary admission refusal, after its operand is read. Sources under `selfbuild/tests/graph/`. Expectations written
before any run of s5; found by the `typeof` lines of the 665 rows of `dev/structural_call/opus/s1-set`.

| row | first number read | new expectation |
|---|---|---|
| `bind_place_type` | `return: typeof(@x)` in `fn: own (int: x) int`, reached by `int: a own()` | the run is refused there (admission) |
| `typeof` | line 14 `int: t_cell typeof(@i)` | refused at that line (admission) |
| `struct_index` | `t_cell := typeof(S[0])` | refused at that line (admission); earlier lines as today |
| `uninit_reference_visibility` | `data\before_write := typeof(D[0])` in `build` | refused at that line (admission) |
| `uninit_reference_merge` | `int: before_type typeof(Mixed[0])` | refused at that line (admission) |
| `uninit_reference_places` | `int: before_type typeof(S[2])` | refused at that line (admission) |
| `received_structure_values` | `int: group_type typeof((missing))` | refused at that line (its operand's refusal or admission) |
| `checks_index_read_negative` | `t := typeof(S[0 - 1])` | unchanged: the index read refuses first (7) |
| `checks_index_read_past` | `t := typeof(S[2])` | unchanged: the index read refuses first (7) |
