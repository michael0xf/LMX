# Census: programs translated while running, run by machine code (26 December 2026, on 222)

What is asked of each program: the running product calls `sys.translate` on the program's Structure, compiles its entry method with SLJIT
(`tests/sljit_emit.lm2`), runs it and compares the answer with the number the program is expected to end with. Judge and harness:
[`census/run_whole.py`](census/run_whole.py).

Tool: 222 (`/tmp/k3-opus-t222`, `lmx.c` `d06e0231f630`), its tree `/tmp/k3-tree-opus-j222`, two cases at a time.

## Result

192 programs sampled; 33 give no number to compare (26) or have no method entry (7). Of the 159 asked:

| outcome | programs |
| --- | ---: |
| right by machine code | 60 |
| refused by sys.translate | 48 |
| refused by the emitter (fault 15) | 39 |
| over 120 s in the run | 11 |
| the static build refused | 1 |
| **wrong answer** | **0** |

The 60 are the same number as on 220.

## Refused by sys.translate, 48

| cause, in the translator's words | programs |
| --- | ---: |
| a declaration spells a type word that is no system TYPE and no type of the unit | 27 |
| a place above the translated Structure is read, and its parent is only lent (`count` 3, `root` 2, `source` 2, `10`, `grammar_size`, `run`) | 10 |
| the translator stopped without a reason and wrote no unit | 8 |
| a pointer place takes a target of its Model's own layout | 1 |
| duplicate type name in header unit | 1 |
| the TYPE of the place names nothing (`SumSignature`) | 1 |

The 8 silent stops are all programs with the package `number`: `bigint_divide`, `bigint_power`, `decimal_fold_quantum`, `decimal_places`,
`decimal_int_sign`, `decimal_signs`, `power_real`, `type_from_actual`.

## Over 120 s, 11

Built, then over the limit of the run (the translation is made while running): `c_call_compare_strstr`, `c_call_strstr`, `catalogue_text`,
`keep_bare`, `post_graphs`, `refused_rows_d`, `interpreter_number`, `interpreter_random_s3`, `post_timeout`, `root_turns_three`,
`translate_asked`.

## Refused by the emitter, 39

Fault 15 names no form yet: `array_fill`, `arrays`, `c_type_result`, `conditional`, `control_calls_c23`, `decimal_add`,
`decimal_type_keep`, `double_control`, `endturn_deep`, `family_types_control`, `int_pow`, `layout_import`, `names_index`,
`path_through_root`, `root_slot`, `sized_literals`, `unset_locals_96`, `walk_random_c1_branch_control`, `walk_random_s3`,
`arrays_growth_pointer_m14`, `base`, `book_e105`, `child`, `conversion_memory`, `decimal_compare`, `dot_call`, `iterate_named`,
`losses_return_local`, `mail_admit_takes`, `name_identity`, `number_in_record`, `point_numerals`, `pointer_part`, `repair_graph`,
`running_endless`, `splice_check`, `type_of_primitive`, `walk_random_c2_negative_control`, `walk_random_s1_negative_control`.
