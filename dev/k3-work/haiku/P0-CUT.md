# P0 cut: the list (WIP, written by a script at main 301a07c66)

Source: `lmx-dev/kernel-3/kernel/source_document.lm2` (group Parser: leaves = methods), and the ten records of `layout.lm2`. The callers are `git grep` over kernel/ and tests/ of main at 301a07c66 (source_document excluded). The callers column is the count of files, then the first names.

Methods: 87 leaves; stay 7; leave 76; portions 4; with any caller 27.

| method (path) | line | status | callers (files) |
|---|---|---|---|
| `arena_source_count\open` | 14 | STAYS | 2 parser_output.lm2, reader.lm2 |
| `arena_source_count\parse` | 39 | leaves | 2 parser_parallel.lm2, parser_set.lm2 |
| `arena_source_count\parse_borrowed` | 54 | leaves | 0 |
| `document\close` | 74 | STAYS | 30 builder_pair.lm2, definition_collision_check.lm2, fold.lm2, form_gate.lm2 |
| `document_code_line_column_message\set_diagnostic` | 84 | STAYS | 2 reader.lm2, scan.lm2 |
| `document_pointer_out_offset\pointer_source_offset` | 105 | leaves | 1 fields.lm2 |
| `document_position_to_int\comment_at` | 119 | leaves | 1 fields.lm2 |
| `document_slice_start_stop_body_to_int\quote_marks\else` | 176 | leaves | 0 |
| `document_start_past_to_int\quoted_mark` | 190 | leaves | 0 |
| `document_value_chars_body_to_int\attach` | 230 | leaves | 0 |
| `document_payload_document_payload_offset\copy_payload_diagnostic` | 255 | leaves | 0 |
| `document_to_ref_P0Body\body` | 267 | leaves | 2 fields.lm2, parser_output.lm2 |
| `document_body_value_name\field` | 283 | leaves | 1 fields.lm2 |
| `document_body_value_name\append` | 288 | leaves | 1 fields.lm2 |
| `document_body_text_count\word\else` | 321 | leaves | 0 |
| `document_body_text_count\atom` | 343 | leaves | 1 fields.lm2 |
| `document_body_text_count\comment` | 350 | leaves | 2 fields.lm2, parser_output.lm2 |
| `document_body\skip` | 364 | leaves | 2 fields.lm2, parser_output.lm2 |
| `document_body_to_ref_lmx\close` | 373 | leaves | 2 fields.lm2, parser_output.lm2 |
| `document_body_to_ref_lmx\made` | 379 | leaves | 1 fields.lm2 |
| `document_body_inner\group` | 404 | leaves | 1 parser_output.lm2 |
| `document_body_inner\composite` | 410 | leaves | 2 fields.lm2, parser_output.lm2 |
| `document_body_head_inner\frame` | 425 | leaves | 2 fields.lm2, parser_output.lm2 |
| `document_head_to_ref_lmx\disabled` | 439 | leaves | 1 fields.lm2 |
| `document_head_to_ref_lmx\square` | 451 | leaves | 1 fields.lm2 |
| `document_bytes_alignment\zeroed` | 465 | STAYS | 2 fields.lm2, reader.lm2 |
| `document_block_used_bytes_alignment\grown` | 477 | leaves | 0 |
| `document_to_ref_P0Stream\state_new` | 487 | leaves | 0 |
| `arena_to_ref_P0Document\parse_begin` | 518 | PORTIONS (waits for the author) | 1 p0_colon.lm2 |
| `arena_path_to_ref_P0Document\parse_file` | 539 | leaves | 0 |
| `document_offset_line_phase_to_int\stream_wait_place` | 566 | PORTIONS (waits for the author) | 0 |
| `document_bytes_count_complete\parse_append` | 582 | PORTIONS (waits for the author) | 1 p0_colon.lm2 |
| `document_to_int\parse_continue` | 609 | PORTIONS (waits for the author) | 1 p0_colon.lm2 |
| `document_to_int\advance` | 629 | leaves | 0 |
| `document_to_int\forgive` | 644 | leaves | 0 |
| `document_to_int\next_quoted` | 657 | leaves | 0 |
| `document_to_int\descend\else\else` | 717 | leaves | 0 |
| `document_to_int\ascend` | 726 | leaves | 0 |
| `document_to_int\quoted_ascend` | 749 | leaves | 0 |
| `document_to_int\read_line\else` | 785 | leaves | 0 |
| `document_to_int\next_mark` | 814 | leaves | 0 |
| `document_to_int\line_event` | 842 | leaves | 0 |
| `document_to_int\refused_line` | 849 | leaves | 0 |
| `document_to_int\fence_finish\else\size_t` | 882 | leaves | 0 |
| `document_to_int\raw_comment\size_t` | 895 | leaves | 0 |
| `document_to_int\refused_block` | 907 | leaves | 0 |
| `document_to_int\apply_blank` | 923 | leaves | 0 |
| `document_to_int\finish` | 933 | leaves | 0 |
| `document_to_int\boundary` | 943 | leaves | 0 |
| `document_to_int\close_top\else` | 974 | leaves | 0 |
| `document_to_int\out_of_memory` | 988 | STAYS | 2 fields.lm2, reader.lm2 |
| `document_to_size_t\limit` | 996 | leaves | 0 |
| `document_to_size_t\top_level` | 1001 | leaves | 0 |
| `document_to_size_t\block_string_level` | 1004 | leaves | 0 |
| `document_level_to_size_t\open_level_at_most` | 1014 | leaves | 0 |
| `document_column_to_size_t\comment_level` | 1031 | leaves | 0 |
| `document_column_source_column_out_level\line_level` | 1050 | leaves | 0 |
| `document_column_source_column_out_level\indent_level_from_column` | 1065 | leaves | 0 |
| `document_line_start_line_end_to_int\layout_line\else\else\else` | 1175 | leaves | 0 |
| `document_line_start_line_end_to_int\layout_line\else\else\else` | 1184 | leaves | 0 |
| `document_line_start_line_end_to_int\blank` | 1210 | leaves | 0 |
| `document_line_start_line_end_to_int\last` | 1216 | leaves | 0 |
| `document_line_start_line_end_to_int\next` | 1220 | leaves | 0 |
| `document_line_start_line_end_to_int\content\comment_line` | 1230 | leaves | 0 |
| `document_line_start_line_end_to_int\content\item_line\size_t` | 1254 | leaves | 0 |
| `document_line_start_line_end\blank_after_open_pair\size_t` | 1290 | leaves | 0 |
| `document_written\append` | 1307 | STAYS | 1 reader.lm2 |
| `document_number\append` | 1318 | STAYS | 1 reader.lm2 |
| `document_text_count_level_to_int\queue_comment` | 1335 | leaves | 0 |
| `document_record_level_name_to_int\queue` | 1347 | leaves | 0 |
| `document_body_first_limit_to_int\place_comments` | 1370 | leaves | 0 |
| `document_count\drop_comments` | 1385 | leaves | 0 |
| `document_level_limit_to_size_t\place_deeper` | 1403 | leaves | 0 |
| `document_level_to_ref_P0Body\items_body` | 1422 | leaves | 0 |
| `document_level_to_ref_P0Body\comment_body` | 1438 | leaves | 0 |
| `document_level_head_owner_to_ref_P0Body\open_level` | 1451 | leaves | 0 |
| `document_level_entry_to_int\installed` | 1480 | leaves | 1 fields.lm2 |
| `document_level_to_int\ensure_level` | 1504 | leaves | 0 |
| `document_level_to_int\truncate_deeper` | 1518 | leaves | 0 |
| `document_level_to_int\join` | 1527 | leaves | 0 |
| `document_next_level_to_int\resolve_pending_delimiter\size_t` | 1554 | leaves | 0 |
| `document_next_level_to_int\resolve_pending_delimiter\else` | 1569 | leaves | 0 |
| `document_level_kind_text_count_line_column_to_int\apply_event` | 1591 | leaves | 0 |
| `document_level_kind_text_count_line_column_to_int\delimiter_line` | 1607 | leaves | 0 |
| `document_level_kind_text_count_line_column_to_int\pend` | 1613 | leaves | 0 |
| `document_level_kind_text_count_line_column_to_int\apply_item\size_t` | 1624 | leaves | 0 |
| `document_level_kind_text_count_line_column_to_int\code_message\refused` | 1656 | leaves | 0 |
| layout record `P0Body` | - | leaves (layout.lm2) | 4 fields.lm2, layout.lm2, parser_output.lm2, source_document.lm2 |
| layout record `P0Comment` | - | leaves (layout.lm2) | 2 layout.lm2, source_document.lm2 |
| layout record `P0Context` | - | leaves (layout.lm2) | 3 fields.lm2, layout.lm2, source_document.lm2 |
| layout record `P0Delimiter` | - | leaves (layout.lm2) | 2 layout.lm2, scan.lm2 |
| layout record `P0Fence` | - | leaves (layout.lm2) | 3 layout.lm2, scan.lm2, source_document.lm2 |
| layout record `P0Field` | - | leaves (layout.lm2) | 7 fields.lm2, header-p0-expected.txt, header-p0-input.txt, l1_emit_header.lm2 |
| layout record `P0Layout` | - | leaves (layout.lm2) | 3 layout.lm2, scan.lm2, source_document.lm2 |
| layout record `P0Level` | - | leaves (layout.lm2) | 3 fields.lm2, layout.lm2, source_document.lm2 |
| layout record `P0Quoted` | - | leaves (layout.lm2) | 2 layout.lm2, source_document.lm2 |
| layout record `P0Stream` | - | leaves (layout.lm2) | 5 fields.lm2, header-p0-expected.txt, header-p0-input.txt, layout.lm2 |

Not yet done: the fields.lm2 and parser.lm2 rows (step 4), position_in_slice (step 3). The callers of the other files are in the table where a file names them.
