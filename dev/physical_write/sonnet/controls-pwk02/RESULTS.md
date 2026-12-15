# Controls of the physical write on the candidate pwk02

Graph tool `build2/opus-pw/stage-pwk02/opus-pwk02-graph02/graph_trans-prod.exe`, sha256 `77bc1629399996e57ec46888afd525a5f2b1f34d1c9a840896d697ae70d68b3b`.
Command: `python -I -B dev/physical_write/sonnet/controls-pwk02/run_pwk02.py`. Interp, sandbox slot.
Expected values: `../controls-pwk01/EXPECTED.tsv` (`f092e5ef2`), unchanged (Fable 9.14).

**Result: 43 of 43 as expected, 0 differ.**

| set | name | expected | actual | graph verdict | |
| --- | --- | --- | --- | --- | --- |
| controls | bare_name_frame | run 3, graph unchanged | run 3 | graph unchanged | ok |
| controls | bound_array_twin | run 7 | run 7 |  | ok |
| controls | bound_past | run 7 | run 7 |  | ok |
| controls | emitted_store | exit 47 | exit 47 |  | ok |
| controls | emitted_store_zero | exit 40 | exit 40 |  | ok |
| controls | immutable_record | exit 47 | exit 47 |  | ok |
| controls | index_form | exit 47 | exit 47 |  | ok |
| controls | index_form_zero | exit 40 | exit 40 |  | ok |
| controls | name_over_fn | exit 47 | exit 47 |  | ok |
| controls | occurrence_last | exit 57 | exit 57 |  | ok |
| controls | pointer_field_int | exit 47, after ok | exit 47 | after ok | ok |
| controls | pointer_field_zero | exit 40, after ok | exit 40 | after ok | ok |
| controls | record_element | exit 47, after ok | exit 47 | after ok | ok |
| controls | scalar_copy | exit 43 | exit 43 |  | ok |
| controls | through_record | exit 47 | exit 47 |  | ok |
| controls | through_record_zero | exit 40 | exit 40 |  | ok |
| twins | array_declared_only | exit 40 | exit 40 |  | ok |
| twins | array_int_inside | run 4 | run 4 |  | ok |
| twins | array_length | run 5 | run 5 |  | ok |
| twins | array_pointer_initializer | build answered 2 | build answered 2 |  | ok |
| twins | array_root | run 5 | run 5 |  | ok |
| twins | bare_name_calls_inner | exit 47 | exit 47 |  | ok |
| twins | bare_name_replaced | exit 40 | exit 40 |  | ok |
| twins | bare_name_unknown | run 3 | run 3 |  | ok |
| twins | emitted_chain_read | exit 41 | exit 41 |  | ok |
| twins | emitted_int_write | exit 47 | exit 47 |  | ok |
| twins | name_int_write | exit 47 | exit 47 |  | ok |
| twins | occurrence_read_only | exit 52 | exit 52 |  | ok |
| twins | past_removed | exit 40 | exit 40 |  | ok |
| twins | pointer_field_read_int | exit 45 | exit 45 |  | ok |
| twins | pointer_field_read_only | run 4 | run 4 |  | ok |
| twins | pointer_int_write_only | exit 41 | exit 41 |  | ok |
| twins | pointer_zero_write_only | exit 41 | exit 41 |  | ok |
| twins | record_read | exit 41 | exit 41 |  | ok |
| twins | root_alias_named_structure | run 4 | run 4 |  | ok |
| twins | scalar_index_by_local | exit 43 | exit 43 |  | ok |
| twins | scalar_nowrite | exit 41 | exit 41 |  | ok |
| twins | scalar_size_add | run 4 | run 4 |  | ok |
| twins | scalar_size_assign | exit 41 | exit 41 |  | ok |
| twins | scalar_size_compare | run 4 | run 4 |  | ok |
| twins | scalar_u8_assign | run 4 | run 4 |  | ok |
| twins | scalar_u8_body | run 3 | run 3 |  | ok |
| twins | scalar_u8_data | exit 41 | exit 41 |  | ok |
