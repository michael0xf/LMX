Released kernel 226 (commit d52cb02c7), tool c5 (C 8ab0279c55e10c36), the LM3 runner built from the same commit; the fixed case runner (the preparation gets the given tool). Run on 27 December 2026.

| program | expected | translator | verdict | interpreter | verdict |
|---|---|---|---|---|---|
| G1_read_damage | 2 | 2 | ok | 2 | ok |
| G1_read_value | 3 | 3 | ok | 3 | ok |
| G1_read_x | 4 | 4 | ok | 4 | ok |
| G1_write_v | 7 | 7 | ok | 7 | ok |
| G1_write_value | 21 | 21 | ok | 21 | ok |
| G1_write_x | 14 | 14 | ok | 14 | ok |
| G2_retarget_read_damage | 7 | refusal: the conversion table has no route from the TYPE of the value to the TYPE of the p | no answer (words) | 7 | ok |
| G2_retarget_read_v | 6 | refusal: the conversion table has no route from the TYPE of the value to the TYPE of the p | no answer (words) | 6 | ok |
| G2_retarget_read_value | 5 | refusal: the conversion table has no route from the TYPE of the value to the TYPE of the p | no answer (words) | 5 | ok |
| G2_retarget_read_x | 8 | refusal: the conversion table has no route from the TYPE of the value to the TYPE of the p | no answer (words) | 8 | ok |
| G2_retarget_write_value | 50 | refusal: the conversion table has no route from the TYPE of the value to the TYPE of the p | no answer (words) | 50 | ok |
| G3_foreign_reader_after_retarget | 5 | refusal: the local is read before anything gives it a value p / in the root of the file: t | no answer (words) | 5 | ok |
| G3_same_method_retarget_read | 5 | refusal: the conversion table has no route from the TYPE of the value to the TYPE of the p | no answer (words) | 5 | ok |
| G4_non_structure_field | stop | refusal: the conversion table has no route from the TYPE of the value to the TYPE of the p | ok | words: a path whose Structure is not found is not interpreted yet | ok |
| G4_null_field | stop | stop: a dereference of a null pointer | ok | words: a path whose Structure is not found is not interpreted yet | ok |
| G5_long_path_two_bare | 6 | refusal: a step through a bare `@` with no written value of a known model: declare the pla | no answer (words) | 6 | ok |
| G6_head_S_left_value | 5 | 5 | ok | 5 | ok |
| G6_head_bare_name_in_group | 3 | refusal: the place has no value to be written: it is declared without one (LMX_semantics,  | no answer (words) | words: a path that names no one value is not interpreted yet | no answer (words) |
| G6_head_input | 3 | 3 | ok | 3 | ok |
| G6_head_structure_by_name | 3 | 3 | ok | 3 | ok |
| G6_head_typed_local | 3 | 3 | ok | 3 | ok |
| G7_typed_read_value | 3 | 3 | ok | 3 | ok |
| G7_typed_retarget_read | record | refusal: the conversion table has no route from the TYPE of the value to the TYPE of the p | record | words: a pointer place takes a pointer of its TYPE or 0 | record |
| G7_typed_write_value | 21 | 21 | ok | 21 | ok |
| G8_call_after_retarget | 51 | refusal: the conversion table has no route from the TYPE of the value to the TYPE of the p | no answer (words) | 51 | ok |
| G8_call_through_field | 4 | refusal: This kind of path step is not written yet. plus / in Probe\run / tool: exit 15 /  | no answer (words) | 4 | ok |
| G8_call_typed_field | 4 | refusal: This kind of path step is not written yet. plus / in Probe\run / tool: exit 15 /  | no answer (words) | 4 | ok |
| M0a_method_only | 3 | refusal: a form that is not written, and the walk names no rule of it / in Probe\run / too | no answer (words) | 3 | ok |
| M0b_input_only | 3 | 3 | ok | 3 | ok |
| M0c_method_with_input | 3 | refusal: a form that is not written, and the walk names no rule of it / in Probe\run / too | no answer (words) | 3 | ok |
| M0d_method_no_input | 3 | refusal: a form that is not written, and the walk names no rule of it / in Probe\run / too | no answer (words) | 3 | ok |
| M0e_method_global_head | 3 | refusal: a path through a pointer field of the graph left / in Probe\run / tool: exit 15 / | no answer (words) | 3 | ok |
| M0f_method_no_input_global_head | 3 | refusal: a path through a pointer field of the graph left / in Probe\run / tool: exit 15 / | no answer (words) | 3 | ok |
| M0g_shortest_copy_method | 3 | refusal: a form that is not written, and the walk names no rule of it / in Probe\run / too | no answer (words) | 3 | ok |
| P0_plain_read_value | 3 | 3 | ok | 3 | ok |
| P0_plain_retarget_read | 5 | refusal: the conversion table has no route from the TYPE of the value to the TYPE of the p | no answer (words) | 5 | ok |
| P0_plain_write_value | 21 | 21 | ok | 21 | ok |
