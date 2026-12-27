Kernel d52cb02c7 (released 226); tool c5, build C 8ab0279c55e10c36 (the tool's lmx.c, first 16 hex); LM3 runner built by a macOS build of the same commit's sources (LM3_TREE=1).

| program | expected | translator | verdict | interpreter | verdict |
|---|---|---|---|---|---|
| G1_read_damage | 2 | refusal: tool: exit 4 /  | no answer (words) | 2 | ok |
| G1_read_value | 3 | refusal: tool: exit 4 /  | no answer (words) | 3 | ok |
| G1_read_x | 4 | refusal: tool: exit 4 /  | no answer (words) | 4 | ok |
| G1_write_v | 7 | refusal: tool: exit 4 /  | no answer (words) | 7 | ok |
| G1_write_value | 21 | refusal: tool: exit 4 /  | no answer (words) | 21 | ok |
| G1_write_x | 14 | refusal: tool: exit 4 /  | no answer (words) | 14 | ok |
| G2_retarget_read_damage | 7 | refusal: tool: exit 4 /  | no answer (words) | 7 | ok |
| G2_retarget_read_v | 6 | refusal: tool: exit 4 /  | no answer (words) | 6 | ok |
| G2_retarget_read_value | 5 | refusal: tool: exit 4 /  | no answer (words) | 5 | ok |
| G2_retarget_read_x | 8 | refusal: tool: exit 4 /  | no answer (words) | 8 | ok |
| G2_retarget_write_value | 50 | refusal: tool: exit 4 /  | no answer (words) | 50 | ok |
| G3_foreign_reader_after_retarget | 5 | refusal: tool: exit 4 /  | no answer (words) | 5 | ok |
| G3_same_method_retarget_read | 5 | refusal: tool: exit 4 /  | no answer (words) | 5 | ok |
| G4_non_structure_field | stop | refusal: tool: exit 4 /  | ok | words: a path whose Structure is not found is not interpreted yet | ok |
| G4_null_field | stop | refusal: tool: exit 4 /  | ok | words: a path whose Structure is not found is not interpreted yet | ok |
| G5_long_path_two_bare | 6 | refusal: tool: exit 4 /  | no answer (words) | 6 | ok |
| G6_head_S_left_value | 5 | refusal: tool: exit 4 /  | no answer (words) | 5 | ok |
| G6_head_bare_name_in_group | 3 | refusal: tool: exit 4 /  | no answer (words) | words: a path that names no one value is not interpreted yet | no answer (words) |
| G6_head_input | 3 | refusal: tool: exit 4 /  | no answer (words) | 3 | ok |
| G6_head_structure_by_name | 3 | refusal: tool: exit 4 /  | no answer (words) | 3 | ok |
| G6_head_typed_local | 3 | refusal: tool: exit 4 /  | no answer (words) | 3 | ok |
| G7_typed_read_value | 3 | refusal: tool: exit 4 /  | no answer (words) | 3 | ok |
| G7_typed_retarget_read | record | refusal: tool: exit 4 /  | record | words: a pointer place takes a pointer of its TYPE or 0 | record |
| G7_typed_write_value | 21 | refusal: tool: exit 4 /  | no answer (words) | 21 | ok |
| G8_call_after_retarget | 51 | refusal: tool: exit 4 /  | no answer (words) | 51 | ok |
| G8_call_through_field | 4 | refusal: tool: exit 4 /  | no answer (words) | 4 | ok |
| G8_call_typed_field | 4 | refusal: tool: exit 4 /  | no answer (words) | 4 | ok |
