# Module map: selfbuild/src/l2src/p0_parser.lm2

Source: `selfbuild/src/l2src/p0_parser.lm2` (8705 lines; read only, nothing in the repository was edited).

Rows: one per `fn:` or `sub:` definition in source order (249 fn, 62 sub; 311 rows). `lines` runs from the definition's header line to its `end:` line. `†` marks the 35 definitions that have no `end:` line: their range ends at the last body line before the next definition. A `(parser.lm1:NNN)` after a name is the file's own `# Original:` comment directly above that definition. Purposes describe what each body does.

Sections: a section is the span from one of the file's own section comments (a `# Original: ...` line or a `# ----` banner) to the next such comment, or to the end of the file. The index at the end lists all 198 sections.

## Top-level blocks (not fn or sub)

| lines | kind | content |
|---|---|---|
| 1–3 | comment | File header: "Maintained P0 parser, originally ported from frozen224."; "Ordinary parser bodies are L2; no retained handwritten L1/C body fallback."; "The existing L3 ABI writer must provide the three activation scratch records." |
| 4–8 | predef | Five `predef:` lines: `l1src/p0.h.lm1`, `l2src/p0_own.h.lm1`, `l2src/p0_text.h.lm1`, `l2src/p0_scan.h.lm1`, `l2src/lmx_language_words.h.lm1`. |
| 9 | include | `include:` of `<stdio.h>`, `<stdlib.h>`, `<string.h>`, `<ctype.h>`, `<limits.h>`. |
| 10 | blank | Blank line. |

No record, constant-group or other top-level block exists in this file: every column-0 line was checked, and the only column-0 lines besides the lines above are the definitions, their `end:` lines and comments. The one column-0 body line that is not a header or closer is `return: 1` at line 7125 (see Notes).

## Part 0: lines 11–416 (before the first banner)

| lines | kind | name | purpose |
|---|---|---|---|
| 12–40 | fn | `lm_p0_document_init_owners` (parser.lm1:216) | Creates the four owner arenas (source, token, tree, diagnostic) of a document and allocates its diagnostic record; on failure destroys them and answers 1. |
| 43–45 | fn | `lm_p0_document_owners_belong_to_actor` (parser.lm1:245) | Stub: always answers 1. |
| 48–66 | sub | `lm_p0_document_destroy_owners` (parser.lm1:248) | Destroys and frees the four arenas and clears the owner, diagnostic and frozen fields. |
| 69–75 | sub | `lm_p0_document_freeze_tree` (parser.lm1:268) | Freezes the tree and source arenas and sets the frozen flag. |
| 78–82 | fn | `lm_p0_trailer_role` (parser.lm1:276) | Gives the trailer role of a line: a dash cutter when it is a valid dash fence line, else the legacy role. |
| 85–95 | fn | `lm_p0_node_kind_class_name` (parser.lm1:281) | Maps a node kind to its class name: structure, frame, atom, disabled, or unknown. |
| 98–103 | sub | `lm_p0_indent_stack_free` (parser.lm1:292) | Frees the column array of an indent stack and zeroes its count and capacity. |
| 106–110 | sub | `lm_p0_indent_stack_free_any` (parser.lm1:299) | Untyped wrapper that casts to an indent stack and frees it. |
| 113–133 | fn | `lm_p0_indent_stack_push` (parser.lm1:306) | Appends a column to an indent stack, growing its array from 8 entries by doubling; diagnostic 1 on memory failure. |
| 136–139 | fn | `lm_p0_indent_stack_init` (parser.lm1:326) | Zeroes an indent stack and pushes column 0 as its base level. |
| 142–144 | fn | `lm_p0_indent_stack_new_empty` (parser.lm1:330) | Allocates a zeroed indent stack with no levels. |
| 147–157 | fn | `lm_p0_indent_stack_new` (parser.lm1:333) | Allocates an indent stack and initializes it with the base level; 0 with a diagnostic on failure. |
| 160–162 | sub | `lm_p0_indent_stack_delete` (parser.lm1:345) | Deletes an indent stack through the owner-delete with its free_any destructor. |
| 165–184 | fn | `lm_p0_indent_stack_copy` (parser.lm1:349) | Copies the levels of a source indent stack into an empty target with a new column array. |
| 187–197 | fn | `lm_p0_indent_stack_clone` (parser.lm1:369) | Creates a new indent stack holding a copy of the source levels. |
| 200–202 | fn | `lm_p0_indent_tab_column` (parser.lm1:381) | Returns the next 8-column tab stop after a visual column. |
| 205–221 | sub | `lm_p0_scan_indent_column` (parser.lm1:384) | Scans spaces and tabs from a start, giving the end offset and the visual indent column. |
| 224–249 | fn | `lm_p0_visual_column_between` (parser.lm1:401) | Computes the visual column at a limit, restarting at each CR or LF and advancing tabs to stops. |
| 252–267 | fn | `lm_p0_count_line_breaks` (parser.lm1:427) | Counts the line breaks of a text range; CR, LF and CRLF each count once. |
| 274–282† | fn | `lm_p0_single_line_from` | Gives the offset after the last line break of a text, or 0 when it has none (the single-line sign). |
| 286–289† | fn | `lm_p0_single_line_known` | Returns the given single-line sign when it is known, else computes it with lm_p0_single_line_from. |
| 295–299† | fn | `lm_p0_body_spans_lines` | Answers whether the body of a bounded form, between its delimiters, holds a line break. |
| 302–325 | sub | `lm_p0_position_in_slice` (parser.lm1:445) | Converts a byte index of a text into a line and column, from a base line and column. |
| 328–341 | sub | `lm_p0_advance_layout_line` (parser.lm1:471) | Moves the offset past a line and its break, adding the counted breaks to the line number. |
| 344–348 | fn | `lm_p0_index_is_line_start` (parser.lm1:487) | Answers 1 when an index is at the start of the text or just after a line break. |
| 351–360 | fn | `lm_p0_line_rest_is_horizontal_space` (parser.lm1:492) | Answers 1 when every byte from start to limit is a space or a tab. |
| 363–370 | fn | `lm_p0_find_physical_line_end` (parser.lm1:504) | Returns the index of the first line break at or after start, or the byte count. |
| 373–385 | fn | `lm_p0_text_has_prefix_name` (parser.lm1:514) | Tests whether a text starts with a name followed by a colon (or, when bare names are allowed, a space, `#` or the end). |
| 388–396 | fn | `lm_p0_legacy_trailer_role` (parser.lm1:528) | Classifies a text as the legacy trailer role end, return, until, or none. |
| 399–401 | fn | `lm_p0_trailer_role_is_tail_cutter` (parser.lm1:537) | Answers 1 for any trailer role other than none. |
| 404–410 | fn | `lm_p0_node_head_is` (parser.lm1:540) | Answers 1 when the node is a Frame whose head text equals a given name. |

## Part 1: lines 417–7311 (banner `---- the common split of a head (step 23.3, G5; grammar §29: ...)`)

| lines | kind | name | purpose |
|---|---|---|---|
| 422–425† | fn | `lm_p0_is_word_byte` | Answers 1 for a byte that can be part of a word head: a letter, a digit, `_`, `.` or a UTF-8 letter byte. |
| 429–430† | fn | `lm_p0_byte_ends_operand` | Answers 1 when the byte before an `@` series ends a completed operand (name, number, backquote, `)` or `]`), which makes the series a postfix. |
| 433–444† | fn | `lm_p0_skip_exact` | Skips a backquoted exact name from its opening backquote (a doubled backquote counts as one) and gives the offset after it. |
| 447–479† | fn | `lm_p0_skip_bounded` | Skips a whole bracketed group from its opening bracket to its closer, counting both bracket kinds and skipping strings and exact names. |
| 482–499† | fn | `lm_p0_empty_square_at` | Recognizes a written empty square `[ trivia ]` at a position and gives the offset after its `]`. |
| 502–516† | fn | `lm_p0_scan_suffix_run` | Scans a run of suffixes (each `@` and each empty square) and counts them. |
| 519–570† | fn | `lm_p0_split_base` | Reads the base of a head and classifies it: 1 word, 2 word with a path or index, 3 exact name, 4 series of `@`, 5 bounded group; 0 when there is no base. |
| 573–579† | fn | `lm_p0_head_split` | Splits a head into its base and its run of suffixes; answers 1 when the whole text is one base and one run. |
| 583–589† | fn | `lm_p0_head_is_simple_word` | Answers 1 for a bare or exact name with no suffix, path or index. |
| 595–603 | fn | `lm_p0_head_is_call` | Classifies a Frame head: 1 call (any non-simple head, or a word of the language's call list), 0 declaration. |
| 608–618 | fn | `lm_p0_return_closes_declaration` | Says whether a `return` closes a Frame: a sub or fm head, or a non-call Frame with a vertical body that has fields. |
| 621–637 | fn | `lm_p0_trailer_role_accepts_target` (parser.lm1:569) | Decides whether a trailer role may attach to its target: `return` needs an fn head or a declaration, other tail cutters accept any target, an already-filled trailer refuses. |
| 640–644 | fn | `lm_p0_node_structure` (parser.lm1:591) | Returns the Structure view of a node of kind structure, else 0. |
| 647–651 | fn | `lm_p0_node_frame` (parser.lm1:598) | Returns the Frame view of a node of kind frame, else 0. |
| 654–658 | fn | `lm_p0_node_atom` (parser.lm1:605) | Returns the text view of an atom or disabled node, else 0. |
| 661–665 | fn | `lm_p0_structure_trailer` (parser.lm1:612) | Returns the trailer of a structure, or 0. |
| 668–672 | fn | `lm_p0_frame_head` (parser.lm1:619) | Returns the head text of a Frame, or 0. |
| 675–679 | fn | `lm_p0_frame_body` (parser.lm1:626) | Returns the body Structure of a Frame, or 0. |
| 682–686 | fn | `lm_p0_frame_trailer` (parser.lm1:633) | Returns the trailer of a Frame, or 0. |
| 689–693 | fn | `lm_p0_trailer_spelling` (parser.lm1:640) | Returns the spelling text of a trailer, or 0. |
| 696–700 | fn | `lm_p0_trailer_body` (parser.lm1:647) | Returns the body Structure of a trailer, or 0. |
| 703–705 | fn | `lm_p0_stream_event_is_tail_cutter` (parser.lm1:653) | Answers 1 for an ITEM event whose text has a tail-cutter trailer role. |
| 708–732 | fn | `lm_p0_find_python_string_end` (parser.lm1:656) | Finds the closing triple quote of a Python-style string; gives the offset after it, or 0 when there is none. |
| 735–740 | fn | `lm_p0_skip_python_string_unchecked` (parser.lm1:683) | Gives the offset after a Python-style string, or the byte count when it is unterminated. |
| 744–750 | fn | `lm_p0_level_dot_at` | Answers 1 when the dot at an index is a level dot (not the `.(` modifier). |
| 761–815 | fn | `lm_p0_prefix_scan_step` | One resumable step of the prefix scan of a layout line (indent and level dots); answers 3 when the source is incomplete. |
| 820–829 | fn | `lm_p0_layout_scan_prefix` | Starts or resumes the prefix scan of the line at `from` (restarting when the line changes), then runs one step. |
| 833–846 | sub | `lm_p0_scan_layout_prefix` (parser.lm1:690) | Measures the prefix of a complete input: content offset, indent column and dot level. |
| 850–854 | fn | `lm_p0_break_provisional` | Answers 1 for a CR that is the last byte of an incomplete source, whose line break is not yet known. |
| 857–861 | fn | `lm_p0_layout_prefix_is_deeper` (parser.lm1:709) | Answers 1 when a prefix is deeper than a base prefix: by dot level when either has dots, else by indent column. |
| 864–896 | fn | `lm_p0_dash_fence_status` (parser.lm1:714) | Classifies a line's dash run as none (under 3), too long (over 80), trailing text, or valid; reports the dash count. |
| 899–909 | fn | `lm_p0_validate_dash_fence_line` (parser.lm1:749) | Validates a dash fence line; diagnostic 25 for a fence over 80 and 26 for trailing text. |
| 912–931 | fn | `lm_p0_match_block_string_fence_line` (parser.lm1:761) | Matches a block-string fence line: 3 to 80 `=` followed only by spaces. |
| 934–947 | fn | `lm_p0_match_raw_comment_fence_line` (parser.lm1:785) | Matches a raw-comment fence line: 3 to 80 `*` followed only by spaces. |
| 950–963 | sub | `lm_p0_dump_append_size` (parser.lm1:801) | Appends a decimal number to the dump buffer. |
| 966–970 | sub | `lm_p0_dump_append_field_count_line` (parser.lm1:818) | Appends ` fields=N` and a newline to the dump. |
| 973–975 | fn | `lm_p0_text_ref_new_empty` (parser.lm1:824) | Allocates a zeroed text record in own memory. |
| 978–980 | sub | `lm_p0_text_ref_delete` (parser.lm1:828) | Frees a text record. |
| 983–995 | fn | `lm_p0_document_register_lazy_text` (parser.lm1:832) | Registers a lazy text edge (source bytes and patch slot) in the tree arena; an empty text gets an empty slot. |
| 998–1017 | fn | `lm_p0_new_text` (parser.lm1:845) | Allocates a text record in the tree arena with its data and length, and registers its lazy edge. |
| 1020–1027 | fn | `lm_p0_new_structure` (parser.lm1:864) | Allocates a zeroed Structure in the tree arena; diagnostic 1 on failure. |
| 1030–1043 | fn | `lm_p0_new_frame` (parser.lm1:873) | Allocates a zeroed Frame with an empty head text and an empty body Structure. |
| 1046–1059 | fn | `lm_p0_new_trailer` (parser.lm1:888) | Allocates a trailer with a spelling text and an empty body Structure. |
| 1062–1072 | sub | `lm_p0_set_diagnostic` (parser.lm1:903) | Records the first diagnostic of a document (code, line, column, message); later calls are ignored. |
| 1075–1079 | sub | `lm_p0_trim_right` (parser.lm1:914) | Trims trailing spaces, tabs and CRs from a byte count. |
| 1082–1145 | sub | `lm_p0_trim_trailing_line_comment` (parser.lm1:920) | Cuts a trailing `#` comment from a text, skipping strings, quotes and marks, then trims the trailing space. |
| 1148–1167 | fn | `lm_p0_indent_level_from_column` (parser.lm1:971) | Maps an indent column to a level: the top level, a push when deeper, pops when shallower; diagnostic 17 when no level matches. |
| 1170–1221 | fn | `lm_p0_skip_fence_block_unchecked` (parser.lm1:991) | Skips a fenced block (an opening and a closing fence line of 3 to 80 `=` or `*`) and gives the offset after it, or the start. |
| 1224–1226 | fn | `lm_p0_find_layout_line_end` (parser.lm1:1039) | Gives the end of the layout line that starts at a position, with no inherited prefix state. |
| 1236–1261 | sub | `lm_p0_layout_scan_start` | Resets a layout-scan record for a new line: position, depth, region, token, fence, mark and prefix state. |
| 1266–1275 | sub | `lm_p0_layout_c_quoted_ends` | Ends a character literal that is no token: a prefixed `"` opens a quoted token, otherwise the scan resumes after the quote. |
| 1294–1654 | fn | `lm_p0_layout_scan_run` | Byte-by-byte state machine over a scan record that finds the end of a logical line: strings, marks, fences, comments, bracket depth and the next line's depth; answers 3 when more bytes are needed. |
| 1662–1669 | fn | `lm_p0_find_layout_line_end_from` | Runs the layout scan on a whole text from a start and returns the end index of the line. |
| 1676–1731 | fn | `lm_p0_mark_skip_protected` | Gives the offset past a token protected inside a brace mark (fence, Python string, C quote, exact name, comment), or the index itself when none starts there. |
| 1734–1762 | fn | `lm_p0_scan_brace_mark_unchecked` (parser.lm1:1147) | Scans a brace mark from its `{` to the matching `}`, counting nested braces and skipping protected tokens. |
| 1765–1783 | fn | `lm_p0_skip_brace_mark_ex` (parser.lm1:1225) | Skips one brace mark at an index; diagnostic 31 when unterminated; optionally records it as a Mix mark. |
| 1786–1788 | fn | `lm_p0_skip_brace_mark` (parser.lm1:1245) | Skips a brace mark without recording it. |
| 1791–1793 | fn | `lm_p0_consume_brace_mark` (parser.lm1:1249) | Skips a brace mark and records it as a Mix mark. |
| 1796–1808 | fn | `lm_p0_skip_leading_brace_marks_ex` (parser.lm1:1253) | Skips consecutive leading brace marks, optionally recording each. |
| 1811–1813 | fn | `lm_p0_skip_leading_brace_marks` (parser.lm1:1265) | Skips leading brace marks without recording them. |
| 1816–1842 | fn | `lm_p0_line_is_standalone_mix_run` (parser.lm1:1269) | Answers whether a line holds only brace marks; records each mark as a probe row. |
| 1845–1884 | fn | `lm_p0_scan_leading_mix_prefix` (parser.lm1:1291) | Finds leading Mix marks followed by content on the same line; gives the prefix span and the anchor offset. |
| 1887–1894 | fn | `lm_p0_dash_fence_status_after_comment_trim` (parser.lm1:1323) | Trims a trailing line comment, then classifies the dash fence status of the text. |
| 1906–1917 | sub | `lm_p0_fence_scan_start` | Initializes a fence-scan record for a raw comment block or a block string at a line start. |
| 1919–2031 | fn | `lm_p0_fence_scan_run` | Resumable fence scanner: reads the opening fence line and then the closing one; diagnostics 20, 23, 24, 27, 29; answers 0 no fence, 1 block read, 2 diagnostic, 3 need more. |
| 2040–2050 | fn | `lm_p0_scan_raw_comment_block` (parser.lm1:1332) | Whole-text wrapper: reads a raw comment block at a line start and gives the offset after it, or 0. |
| 2057–2067 | fn | `lm_p0_scan_block_string_event` (parser.lm1:1380) | Whole-text wrapper: reads a block string at a line start into an event and gives the offset after it, or 0. |
| 2070–2105 | fn | `lm_p0_new_node` (parser.lm1:1440) | Allocates a node with its span and payload (Structure, Frame, or atom and disabled text) in the tree arena. |
| 2107–2115 | sub | `lm_p0_link_field` | Appends a field at the end of a structure's field list and counts it. |
| 2118–2139 | fn | `lm_p0_append_field` (parser.lm1:1477) | Allocates a field holding a node and links it at the end of a structure. |
| 2143–2148 | fn | `lm_p0_segment_standalone` | Answers 1 when a node stands alone as a segment: a positional skip, or a Frame closed by a separator. |
| 2152–2221 | fn | `lm_p0_group_segments` | Groups a structure's flat fields into semicolon-delimited segments, each becoming a new Structure node. |
| 2224–2235 | fn | `lm_p0_pointer_source_offset` (parser.lm1:1503) | Converts a pointer into the document source to a byte offset; 0 when it lies outside the source. |
| 2238–2264 | fn | `lm_p0_offset_from_line_column` (parser.lm1:1516) | Finds the byte offset of a line and column in a text (CR, LF and CRLF count as line breaks). |
| 2267–2274 | sub | `lm_p0_copy_payload_diagnostic` (parser.lm1:1543) | Copies a nested document's diagnostic into the outer document at the translated position. |
| 2282–2309 | sub | `lm_p0_adjust_node_span_to_document` (parser.lm1:1552) | Moves a node's span from nested to outer coordinates, walking the tree in source order and descending into marks, structures, bodies and trailers. |
| 2312–2318 | sub | `lm_p0_adjust_structure_spans_to_document` (parser.lm1:1572) | Applies the span adjustment to each field of a structure. |
| 2324–2333 | sub | `lm_p0_mark_document_fields` | Sets the DOCUMENT flag on the root fields of a nested document. |
| 2337–2362 | fn | `lm_p0_nested_chain` | Runs one nested document: stream parse, post-processing, closing by `end`, then moves its arena and spans into the outer document and marks its root fields. |
| 2374–2419 | fn | `lm_p0_parse_nested` | Creates a nested document over a source slice (a Mix mark, a string mark or a bracket group), runs the chain on it, and destroys it. |
| 2425–2441 | sub | `lm_p0_group_open_prefix` | Gives the indent and dot level of the line a bracket stands on. |
| 2449–2457 | fn | `lm_p0_parse_group` | Parses the content of a multi-line bracket group as a nested document with the open line's indent and dots. |
| 2460–2487 | fn | `lm_p0_record_mix_mark` (parser.lm1:1581) | Records a brace mark as a MIX Structure node appended to a structure; non-empty content is parsed as a nested document. |
| 2491–2502 | fn | `lm_p0_count_characters` | Counts the UTF-8 characters of a byte range. |
| 2511–2540 | fn | `lm_p0_record_string_mark` | Records a brace mark inside a string atom: if its content parses, appends a MIX STRING_MARK node with its span and character count to the atom's marks. |
| 2543–2560 | fn | `lm_p0_positions_push` | Appends a size value to a growable index array (the indent-stack record used as an array). |
| 2581–2658 | fn | `lm_p0_scan_string_marks` | Walks a string literal's content: the first pass pairs the braces, the second records each paired mark at its character position. |
| 2664–2681 | fn | `lm_p0_scan_quoted_atom_marks` | Routes a quoted atom to the string-mark scan: triple-quoted and double-quoted strings (with an optional C prefix) are scanned; backquoted names and character literals are skipped. |
| 2684–2695 | fn | `lm_p0_scan_c_char` (parser.lm1:1657) | Scans a C character literal at an index and advances it; diagnostic 4 when unterminated. |
| 2698–2709 | fn | `lm_p0_scan_c_prefixed_quote` (parser.lm1:1670) | Scans a C-prefixed quoted literal at an index and advances it; diagnostic 4 when unterminated. |
| 2712–2726 | fn | `lm_p0_append_atom_slice` (parser.lm1:1683) | Creates an ATOM node for a text slice with its span and lazy text, and appends it to a structure. |
| 2729–2742 | fn | `lm_p0_append_positional_skip` (parser.lm1:1699) | Creates an empty atom flagged as a positional skip and appends it to a structure. |
| 2748–2754 | fn | `lm_p0_surface_tail_refused` | Sets diagnostic 6 for a surface head (`c.` or `py.`) with no name after its prefix. |
| 2758–2766 | fn | `lm_p0_compact_piece` (parser.lm1:1714) | Reads one compact piece of a head: a backquoted name, a refused empty surface tail, or the piece end from the compact scanner. |
| 2772–2812 | fn | `lm_p0_index_has_deeper_event` | Answers 1 when a multi-line index has a content line deeper than its first content line. |
| 2815–2825 | sub | `lm_p0_append_field_chain` | Appends a source structure's field chain to a destination without copying nodes or changing spans. |
| 2828–2858 | fn | `lm_p0_group_index_fields` | Splits an index's fields at slice separators, groups each part through the segmenter, and re-links the parts and separators. |
| 2865–2963 | fn | `lm_p0_index_content` | Parses an index `[...]` after a head as a bounded level: spliced flat when it has no semicolon, question or slice separator and no trailer, else kept as a Structure between the `[` and `]` atoms; a third slice separator is refused. |
| 2966–2986 | fn | `lm_p0_append_prefix_group` | Parses a bounded group of a prefix type (counted group or square) with the group parser and appends it as one Structure node. |
| 2989–2997 | fn | `lm_p0_type_base_follows` | Answers whether the byte after a prefix square or counted group starts a base (word, `@`, `[`, `(` or backquote). |
| 2999–3111 | fn | `lm_p0_append_compact_atom_pieces` | Splits a compact head or type run into atoms, counted prefix groups, squares and postfix `@` marks, and appends them to a structure. |
| 3114–3116 | sub | `lm_p0_free_node` (parser.lm1:1749) | Does nothing but mark its argument unused (the arena owns the node). |
| 3119–3162 | fn | `lm_p0_relaxed_level_from_column` (parser.lm1:1753) | Maps an indent column to a level above a base level in relaxed mode; diagnostic 17 on mismatch. |
| 3165–3201 | fn | `lm_p0_source_level_after_line_break` (parser.lm1:1794) | Gives the level of the source line after a line break: its dot count when it starts with level dots, else the relaxed indent level. |
| 3204–3239 | fn | `lm_p0_skip_field_space` (parser.lm1:1829) | Skips spaces, comments, brace marks and line breaks between fields; at a line break computes the next source level and may stop there. |
| 3242–3252 | fn | `lm_p0_scan_python_string` (parser.lm1:1864) | Scans a Python-style triple-quoted string at an index and advances it; diagnostic 4 when unterminated. |
| 3255–3304 | fn | `lm_p0_scan_quoted` (parser.lm1:1876) | Scans a quoted token (double-quoted with escapes, backquoted name, or Python string); diagnostics 19, 30 and 4. |
| 3307–3315 | fn | `lm_p0_require_quoted_token_boundary` (parser.lm1:1924) | Requires a token boundary after a quoted token; diagnostic 18 when it is missing. |
| 3318–3369 | fn | `lm_p0_find_matching_paren` (parser.lm1:1934) | Finds the `)` matching the `(` at an index, skipping marks, comments, strings and quotes; diagnostic 5 when unclosed. |
| 3372–3432 | fn | `lm_p0_find_matching_bracket` (parser.lm1:1978) | Finds the `]` matching the `[` at an index, counting brackets and parentheses; diagnostic 5 when unclosed. |
| 3435–3505 | fn | `lm_p0_find_colon` (parser.lm1:2038) | Finds the first top-level `:` of a text outside brackets, strings, C atoms and marks; answers -1 on error. |
| 3509–3515 | fn | `lm_p0_dot_operator_at` | Answers 1 when the two-byte assignment-family atom `.:` starts at an index. |
| 3519–3521 | fn | `lm_p0_is_depth_operator_byte` | Answers 1 for a byte that starts an operator designator after a dot (`+ - * / % = ! < > & ^ ~` or a vertical bar). |
| 3529–3543 | fn | `lm_p0_dot_boundary_at` | Answers 1 when the dot at an index ends the text before it: a dot before `(`, `::`, a backquote, a word start, or an operator byte. |
| 3546–3557 | fn | `lm_p0_active_node` | Answers 1 when a node counts as a field of its level: not null, not disabled, not inactive. |
| 3560–3568 | fn | `lm_p0_node_is_mark` | Answers 1 when the node is an atom of exactly one byte equal to the given mark. |
| 3573–3595 | fn | `lm_p0_pending_conditionals` | Counts the open conditional `?` marks among a structure's active fields, less the `:` marks that closed them. |
| 3598–3600 | fn | `lm_p0_is_word_start_byte` | Answers 1 for a word byte that can start a designator or path segment (not a dot, not a digit). |
| 3605–3628 | fn | `lm_p0_dot_ends_piece` | Answers 1 when a dot at an index ends a piece of the head span from a start; protected atoms and numbers keep their dot. |
| 3633–3639 | fn | `lm_p0_depth_stop_at` | Answers 1 when a dot boundary stops a head: always before `.(`, otherwise unless the dot lies inside a piece. |
| 3645–3654† | fn | `lm_p0_joined_dot_refused` | Refuses a shortened `.op` dot boundary (diagnostic 6) and answers 1 when it does; 0 otherwise. |
| 3659–3711 | fn | `lm_p0_depth_designator` | Reads the operation designator after a depth decorator's dot: `:`, `:=`, `::`, a path of words or backquoted names, or one operator token; diagnostic 6 when there is none. |
| 3721–3755 | fn | `lm_p0_counter_after` | Checks whether a parenthesized counter after a prefix chain continues the head; gives the offset where it continues. |
| 3760–3867 | fn | `lm_p0_scan_head` (parser.lm1:2107; the comment names lm_p0_field_start_looks_explicit_frame) | Head reader: scans a field's head (quoted, surface, dot operator, prefix counters, pointer and square suffixes) up to its end; reports whether it is quoted or has an implicit address base. |
| 3869–3890 | fn | `lm_p0_field_start_looks_explicit_frame` | Lookahead: answers 1 when a field starts an explicit Frame (a group followed by `:`, or a head followed by `:` or `(`). |
| 3893–3902 | sub | `lm_p0_field_parse_loop_frame_delete_any` (parser.lm1:2154) | Destructor of a field-loop frame: deletes its owned indent stack and frees the frame. |
| 3905–3913 | fn | `lm_p0_field_parse_loop_stack_new` (parser.lm1:2164) | Allocates and initializes an own pointer stack for field-loop frames. |
| 3916–3921 | sub | `lm_p0_field_parse_loop_stack_delete` (parser.lm1:2174) | Destroys and frees a field-loop stack. |
| 3924–3957 | fn | `lm_p0_field_parse_loop_push` (parser.lm1:2181) | Saves the state of the field loop (structure, text, position, flags, levels, continuation kind and more) on the frame stack. |
| 3960–3971 | fn | `lm_p0_field_parse_fail` (parser.lm1:2214) | Failure cleanup of the field loop: deletes the owned indent stack and the frame stack; answers 0. |
| 3974–3985 | fn | `lm_p0_parse_append_node_and_update` (parser.lm1:2225) | Appends a parsed node as a field and updates the expect-field and headless-group flags. |
| 3989–3993 | fn | `lm_p0_field_expects_next` | Answers 1 when a node makes the list expect another field: separator-after, positional skip, or a separator-closed Frame. |
| 3996–4967 | fn | `lm_p0_parse_fields_until_with_layout` (parser.lm1:2236) | The field loop of one level (971 lines): reads a text's fields into a Structure on an explicit frame stack; handles separators, the depth form `.(E)op`, calls, bounded and square groups, colon and `:=` Frames, slice separators, `?` and `:` atoms, marks, fences and block strings; diagnostic 33 for an unmatched bracket. |
| 4970–4980 | fn | `lm_p0_parse_fields_until` (parser.lm1:2694) | Creates an indent stack, runs the field loop with the given flags and levels, and frees the stack. |
| 4983–4987 | fn | `lm_p0_parse_fields_into` (parser.lm1:2706) | Parses a text's fields into a structure at level 0 with the headless-after-separator flag. |
| 4992–4998 | fn | `lm_p0_parse_item_fields_into` | Parses one stream item's fields: level-0 items of a bracket group use the group's item flags, other items the ordinary parse. |
| 5003–5012 | fn | `lm_p0_stream_dot_level` | Gives a dotted line's level: its dot count in a file or Mix document; in a bracket-group document the dots beyond the group's own (diagnostic 13 when not deeper). |
| 5018–5034 | fn | `lm_p0_stream_indent_level` | Gives a line's level from its indent column: through the indent stack in a file or Mix document; in a bracket group the first indented line sets the base column. |
| 5037–5082 | fn | `lm_p0_stack_ensure` (parser.lm1:2712) | Grows the level stack (parents, owners, hard flags) so that a level exists, doubling its capacity. |
| 5085–5096 | sub | `lm_p0_stack_truncate_deeper` (parser.lm1:2756) | Clears the stack entries deeper than a level. |
| 5099–5109 | fn | `lm_p0_stack_top_level` (parser.lm1:2769) | Gives the highest level that holds a parent structure; 0 when none. |
| 5112–5124 | fn | `lm_p0_stack_level_is_trailer_body` (parser.lm1:2780) | Answers 1 when a level's parent is the trailer body of its owner. |
| 5127–5135 | fn | `lm_p0_stack_collapse_soft_to_event` (parser.lm1:2794) | Drops the soft (non-hard) levels deeper than an event's level; gives the top level kept. |
| 5138–5146 | sub | `lm_p0_stack_free` (parser.lm1:2803) | Frees the parents, owners and hard arrays of a level stack. |
| 5149–5151 | sub | `lm_p0_stack_free_any` (parser.lm1:2813) | Untyped wrapper that frees a level stack. |
| 5154–5156 | fn | `lm_p0_stack_new` (parser.lm1:2817) | Allocates a zeroed level stack record. |
| 5159–5161 | sub | `lm_p0_stack_delete` (parser.lm1:2821) | Deletes a level stack through the owner-delete. |
| 5164–5166 | fn | `lm_p0_pending_delimiter_new` (parser.lm1:2825) | Allocates a zeroed pending-delimiter record. |
| 5169–5171 | fn | `lm_p0_stream_event_new` (parser.lm1:2829) | Allocates a zeroed stream event. |
| 5174–5183 | fn | `lm_p0_stream_event_new_copy` (parser.lm1:2833) | Allocates a copy of a stream event; 0 for a null event. |
| 5186–5188 | sub | `lm_p0_stream_event_delete` (parser.lm1:2843) | Frees a stream event. |
| 5191–5197 | sub | `lm_p0_pending_delimiter_clear` (parser.lm1:2847) | Frees the event held by a pending delimiter and marks it inactive. |
| 5200–5222 | fn | `lm_p0_pending_delimiter_set` (parser.lm1:2855) | Stores a copy of an event as the active pending delimiter; diagnostic 1 on memory failure. |
| 5225–5230 | sub | `lm_p0_pending_delimiter_delete` (parser.lm1:2877) | Clears and frees a pending-delimiter record. |
| 5233–5235 | fn | `lm_p0_pending_mix_new` (parser.lm1:2884) | Allocates a zeroed pending-MIX record. |
| 5238–5245 | sub | `lm_p0_pending_mix_free` (parser.lm1:2888) | Frees the event array of a pending-MIX record and resets its counts. |
| 5248–5250 | sub | `lm_p0_pending_mix_free_any` (parser.lm1:2897) | Untyped wrapper that frees a pending-MIX array. |
| 5253–5255 | sub | `lm_p0_pending_mix_delete` (parser.lm1:2901) | Deletes a pending-MIX record through the owner-delete. |
| 5258–5279 | fn | `lm_p0_pending_mix_push` (parser.lm1:2905) | Appends a copy of a stream event to the pending-MIX list, growing it from 4 entries by doubling. |
| 5282–5292 | fn | `lm_p0_disabled_state_new` (parser.lm1:2926) | Allocates a disabled-block state with its base level and a pending first item. |
| 5295–5297 | sub | `lm_p0_disabled_state_delete` (parser.lm1:2937) | Frees a disabled-block state. |
| 5300–5304 | fn | `lm_p0_node_keeps_source_child_level` (parser.lm1:2941) | Answers 1 for an open colon Frame: its children keep the source child level. |
| 5307–5313 | fn | `lm_p0_node_child_structure` (parser.lm1:2947) | Gives the child Structure of a Frame (its body) or of a Structure node; 0 otherwise. |
| 5316–5324 | fn | `lm_p0_structure_last_colon_frame` (parser.lm1:2955) | Gives the last field's value when it is an open colon Frame; 0 otherwise. |
| 5327–5361 | fn | `lm_p0_stack_install_node_lineage` (parser.lm1:2965) | Installs a node's chain of open colon Frames into the level stack above a base level, each level holding its frame's body. |
| 5364–5373 | fn | `lm_p0_stack_ensure_root_level_alias` (parser.lm1:2999) | Makes level 1 an alias of the root level when level 1 has no parent. |
| 5376–5400 | fn | `lm_p0_stack_open_implicit_anonymous` (parser.lm1:3010) | Opens an anonymous Structure as a new field of the parent level and pushes it as the next level; diagnostic 8 when there is no parent. |
| 5403–5409 | fn | `lm_p0_node_trailer_slot` (parser.lm1:3036) | Gives the address of a Frame's or Structure's trailer pointer; 0 for other nodes. |
| 5412–5428 | fn | `lm_p0_attach_trailer` (parser.lm1:3044) | Creates a trailer with its spelling and flags and stores it in the target's slot; diagnostics 10 (no slot) and 11 (already has one). |
| 5431–5492 | fn | `lm_p0_parse_trailer_item` (parser.lm1:3062) | Parses a trailer item such as `end: name`: finds the colon, reads the spelling, attaches the trailer and parses its body; diagnostic 12 for an empty spelling. |
| 5495–5570 | fn | `lm_p0_stream_resolve_pending_delimiter` (parser.lm1:3121) | Applies a pending delimiter (`---`): marks empty colon bodies closed by it, collapses soft levels, opens an anonymous body when the next level is deeper, and clears it. |
| 5573–5695 | fn | `lm_p0_stream_apply_item_event` (parser.lm1:3193) | Applies an ITEM event at its level: validates a dash fence, decides the trailer target, attaches a tail-cutter trailer or parses the item into the parent (disabled and block-string nodes too), then installs its lineage. |
| 5698–5741 | fn | `lm_p0_stream_apply_mix_event` (parser.lm1:3310) | Applies a MIX event: collapses soft levels, opens an implicit level when needed, and parses the Mix item into the parent with the event flags. |
| 5744–5759 | fn | `lm_p0_stream_apply_event` (parser.lm1:3350) | Dispatches a stream event: DELIM sets the pending delimiter, MIX goes to the Mix apply, a valid dash fence becomes a pending delimiter, and other events go to the item apply. |
| 5762–5788 | fn | `lm_p0_pending_mix_flush` (parser.lm1:3367) | Replays the queued MIX events at a level through the stream apply, then clears the queue. |
| 5791–5802 | fn | `lm_p0_stream_block_string_level` (parser.lm1:3389) | Gives the level a block string attaches to: one above the pending delimiter, else the deepest open level that is not a trailer body. |
| 5805–5888 | fn | `lm_p0_validate_disabled_item_text` (parser.lm1:3401) | Validates the text of a disabled (`%`) item: dash fence rule, balanced parentheses and brackets, with strings, marks and comments skipped; diagnostic 33 for an unmatched closer. |
| 5898–6065 | fn | `lm_p0_disabled_scan_next` (parser.lm1:3447; the comment names lm_p0_disabled_scan_next_event) | Reads the next event of a disabled block from its record: fence blocks and layout lines are scanned, and levels come from dots or the indent stack. |
| 6068–6072 | fn | `lm_p0_disabled_event_is_tail_cutter` (parser.lm1:3551) | Answers 1 for a DELIM event or a tail-cutter ITEM event of a disabled block. |
| 6075–6138 | fn | `lm_p0_disabled_state_accept_event` (parser.lm1:3557) | Applies one event to a disabled-block state (levels, body start, pending item) and reports the events that end the block; diagnostics 8 and 13. |
| 6145–6192 | fn | `lm_p0_disabled_scan_run` | Runs disabled-block events until the block ends; diagnostic 22 when it does not end; answers 1, 0 or 3. |
| 6200–6240 | fn | `lm_p0_disabled_scan_open` | Opens the measurement of a disabled block at the line after its `%` line: clones the indent stack and makes the state and its event. |
| 6244–6258 | sub | `lm_p0_disabled_scan_close` | Frees the state, indent clone and event of a disabled-block measurement. |
| 6264–6271† | fn | `lm_p0_stream_apply_blank` | Applies a blank line: flushes queued MIX, resolves the pending delimiter at level -1, truncates the levels to the root and resets the indent stack to one level. |
| 6275–6306† | sub | `lm_p0_blank_after_open_pair` | When a bracket is left open (diagnostic 5) and the next physical line is blank, moves the diagnostic to that blank line and names the opening delimiter. |
| 6314–6325 | sub | `lm_p0_parse_stream_load` (parser.lm1:3677; the comment names lm_p0_parse_stream) | Copies the ten step values of the stream state into locals. |
| 6328–6340 | fn | `lm_p0_parse_stream_leave` | Stores the ten step values back into the stream state and answers the step's exit code. |
| 6342–6432 | fn | `lm_p0_stream_state_new` | Creates the stream state: layout and fence scan records, the root Structure, the indent, level, pending and pending-MIX records, and the first event. |
| 6434–6458 | sub | `lm_p0_stream_state_delete` | Frees the stream state with its disabled-block measurement, scan records and records. |
| 6463–6489 | fn | `lm_p0_stream_fence_finish` | Completes a fence step: runs the fence scanner on the state's record and applies a block string at its level; answers 0, 1, 3, or 4 when the line is no fence. |
| 6493–6506 | fn | `lm_p0_stream_disabled_open` | Creates the disabled-block measurement on the first disabled block and opens it with the state's scan records. |
| 6514–6543 | fn | `lm_p0_stream_disabled_finish` (parser.lm1:3616; the comment names lm_p0_validate_disabled_block) | Completes a disabled-block step: when the block ends, makes its DISABLED event from the header facts and applies it. |
| 6549–6820 | fn | `lm_p0_parse_stream_step` | One step of the stream automaton (271 lines): fence blocks, layout lines, blank lines, standalone and leading Mix lines, dot or indent levels, `%` items, then one ITEM or DELIM event with level-step checks; answers 1 to go on, 0 error, 2 end, 3 need more. |
| 6826–6851 | fn | `lm_p0_parse_stream_state` | Runs stream steps while they answer 1; at the end flushes queued MIX and resolves the pending delimiter. |
| 6858–6867 | fn | `lm_p0_parse_stream` (parser.lm1:3677) | Whole-stream wrapper: creates the state, runs it to the end and frees it; answers 1 when there is no diagnostic. |
| 6870–6880 | sub | `lm_p0_structure_recount` (parser.lm1:3964) | Recomputes a Structure's field count and last field from its field list. |
| 6883–6890 | fn | `lm_p0_postprocess_frame_new` (parser.lm1:3976) | Allocates a post-process frame of a given phase. |
| 6893–6901 | fn | `lm_p0_postprocess_push_frame` (parser.lm1:3984) | Pushes a post-process frame onto a stack (frees it when the stack or frame is missing). |
| 6904–6913 | fn | `lm_p0_postprocess_push_node` (parser.lm1:3994) | Pushes a NODE-phase post-process frame for a node. |
| 6916–6926 | fn | `lm_p0_postprocess_push_structure` (parser.lm1:4004) | Pushes a STRUCTURE-phase frame that walks a structure's fields. |
| 6929–6938 | fn | `lm_p0_postprocess_push_trailer` (parser.lm1:4015) | Pushes a TRAILER-phase frame. |
| 6941–6950 | fn | `lm_p0_postprocess_push_frame_wrap` (parser.lm1:4025) | Pushes a FRAME_WRAP-phase frame that groups a Frame's body after its own fields are processed. |
| 6953–6960 | fn | `lm_p0_postprocess_stack_new` (parser.lm1:4035) | Allocates and initializes the post-process stack. |
| 6963–6969 | sub | `lm_p0_postprocess_stack_delete` (parser.lm1:4043) | Destroys and frees the post-process stack. |
| 6972–7036 | fn | `lm_p0_postprocess_run` (parser.lm1:4051) | Runs the post-process walk over nodes, trailers, structure fields and frame wraps; regroups inline or vertical bodies; skips nodes a nested document already processed. |
| 7039–7050 | fn | `lm_p0_postprocess_node` (parser.lm1:4103) | Runs the post-process walk over one node with a fresh stack. |
| 7053–7100 | fn | `lm_p0_wrap_fields_from_line` (parser.lm1:4116) | For an inline-body Frame, moves the fields after its head line into one new Structure node and groups their segments. |
| 7103–7113 | fn | `lm_p0_colon_frame_empty` (parser.lm1:4227) | Answers 1 for a colon Frame with no body or an empty body. |
| 7116–7125† | fn | `lm_p0_colon_trailer_empty` | Answers 1 for a colon trailer with no body or an empty body; its final `return` is at column 0. |
| 7128–7143 | fn | `lm_p0_atom_names` (parser.lm1:4250) | Answers 1 when an atom's text equals a name text exactly. |
| 7146–7166 | fn | `lm_p0_end_closes_empty_colon` (parser.lm1:4266) | Answers 1 when an empty colon Frame's only trailer is an `end:` tail cutter that names the Frame. |
| 7169–7191 | sub | `lm_p0_close_empty_by_end_in_node` (parser.lm1:4287) | Marks empty colon Frames closed by `end:` (drops their trailer, sets the delimiter-closed flag) and recurses into bodies and trailers; skips nested document roots. |
| 7194–7203 | sub | `lm_p0_close_empty_by_end_in_structure` (parser.lm1:4308) | Applies the `end:` closure check to each field of a structure. |
| 7207–7217 | fn | `lm_p0_source_has_question` (parser.lm1:4367; the comment names lm_p0_parse_bytes) | Answers 1 when the source holds a `?` byte, so that the conditional check is needed. |
| 7223–7285 | fn | `lm_p0_check_conditionals_structure` | Checks the conditional `?` and `:` pairs among one level's active fields (a condition before `?`, both arms around `:`, no open `?` at the end); diagnostic 6 on failure. |
| 7288–7310 | fn | `lm_p0_check_conditionals_node` | Applies the conditional check to a node's structure, its Frame body and its trailer body. |

## Part 2: lines 7312–7810 (banner `---- The observation of the bounded forms of a parse`)

| lines | kind | name | purpose |
|---|---|---|---|
| 7323–7328 | fn | `lm_p0_probe_root_offset` | Converts a pointer into the document source to an offset in the root document; -1 when it lies outside. |
| 7333–7365 | fn | `lm_p0_probe_row` | Appends a row to the bounded-form observation (growing it by doubling) with kind, route, how, and the open, close and token offsets; gives the row index, or -1. |
| 7368–7385 | sub | `lm_p0_probe_resume` | Sets the resume offset of the last open row that has a given token. |
| 7389–7391 | fn | `lm_p0_probe_form` | Writes a row for a bounded form entered at its opening pointer. |
| 7396–7399† | fn | `lm_p0_probe_body` | Writes a row for a bounded body: route 2 when it spans lines, otherwise route 1. |
| 7402–7404 | sub | `lm_p0_probe_return` | Records where a form's owner resumes after its closing delimiter. |
| 7410–7411† | fn | `lm_p0_probe_returned_open` | Opens a row for a round form entered by return on one line, before its close is known. |
| 7415–7428† | sub | `lm_p0_probe_returned` | Completes a returned row, found by its index: close, token and next offsets. |
| 7433–7458 | sub | `lm_p0_probe_mark` | Writes one row for a Mix mark (route 0, or 5 inside a string atom) and resumes its owner after the mark. |
| 7462–7481 | sub | `lm_p0_probe_anchor` | Sets the anchor offset of the last Mix-mark row that has none. |
| 7485–7495 | fn | `lm_p0_document_new` | Allocates a document with its owners and an attached observation probe that the document does not own. |
| 7499–7522 | fn | `lm_p0_parse_end` | Finishes a reading: post-processing and `end` closure when the stream read the source, the conditional check when `?` is present, then cuts or freezes the tree. |
| 7526–7530 | fn | `lm_p0_parse_read` | Reads a whole source: the stream, then the end of the reading. |
| 7532–7534 | fn | `lm_p0_parse_bytes` | Parses a byte buffer without observation. |
| 7539–7562 | fn | `lm_p0_parse_bytes_observed` | Creates a document, copies the bytes into its source, reads it with the given probe, and gives the document and the status. |
| 7574–7599 | fn | `lm_p0_parse_begin` | Creates a document for a source that arrives in parts (empty and incomplete) with the stream state of the reading. |
| 7606–7640 | fn | `lm_p0_parse_append` | Appends bytes at the end of an incomplete source, growing its block by doubling; marks the source complete when asked. |
| 7644–7654 | fn | `lm_p0_parse_finish` | Completes a reading in parts: sets the root span to the source length and runs the end of the reading. |
| 7661–7677 | fn | `lm_p0_parse_continue` | Lets a reading in parts go on: answers NEED_MORE, or finishes the reading (deleting the state) and answers 0 or the diagnostic code. |
| 7685–7696 | fn | `lm_p0_stream_wait_place` | Reads the offset, line and phase where a waiting reading stands; 0 when no stream is active. |
| 7699–7704 | fn | `lm_p0_parse_string` (parser.lm1:4408) | Parses a NUL-terminated string. |
| 7707–7709 | fn | `lm_p0_parse_file` (parser.lm1:4416) | Parses a file without observation. |
| 7713–7748 | fn | `lm_p0_parse_file_observed` | Reads a whole file into memory and parses its bytes with the given probe. |
| 7751–7778 | fn | `lm_p0_path_has_extension` (parser.lm1:4454) | Answers 1 when a path ends with the given extension, compared case-insensitively. |
| 7782–7794 | sub | `lm_p0_document_destroy` (parser.lm1:4481) | Frees a document: deletes any stream state it still holds, destroys its owners and frees its record. |
| 7797–7801 | fn | `lm_p0_document_root` (parser.lm1:4492) | Returns the root node of a document as a const view; 0 when there is none. |
| 7804–7808 | fn | `lm_p0_document_mutable_root` (parser.lm1:4500) | Returns the root node of a document; 0 when there is none. |

## Part 3: lines 7811–8705 (banner `---- the lowering of the typed notation of a type (steps 23.6, 23.6b)`)

| lines | kind | name | purpose |
|---|---|---|---|
| 7820–7823† | fn | `lm_p0_lower_types_live` | Answers 1 for a node that takes part in the language: not disabled, not inactive, not a Mix mark. |
| 7826–7831† | fn | `lm_p0_lower_types_field_live` | Answers 1 when a field's value takes part in the language. |
| 7834–7838† | fn | `lm_p0_lower_types_first_live` | Gives the first field from a given field whose value takes part in the language; 0 if none. |
| 7842–7863† | fn | `lm_p0_lower_types_head` | Classifies a Frame head: 1 base followed by `@`, 2 the same with an empty square (array type), 0 otherwise; gives the base end and kind. |
| 7866–7875† | fn | `lm_p0_lower_types_part` | Classifies a path part atom: 1 word or exact name, 2 the separator `\`, 0 otherwise. |
| 7878–7896† | fn | `lm_p0_lower_types_atom` | Creates a new atom of a given byte count from the source, at the position of an existing node. |
| 7899–7922† | fn | `lm_p0_lower_types_reference` | Creates a colon Frame with an inline body whose head is a run of `@` and whose first field is the operand. |
| 7925–7941† | fn | `lm_p0_lower_types_insert` | Inserts a new field holding a node right after a given field of a structure. |
| 7944–7962† | fn | `lm_p0_lower_types_splice` | Splices the fields of one structure into another right after a given field. |
| 7966–7990† | fn | `lm_p0_lower_types_base` | Parses the base text of a typed head (a path or a group) into fields after the name, and moves the name's separator mark to the last of them. |
| 7994–8027† | fn | `lm_p0_lower_types_slot` | Finds the field that holds the type of a Frame whose head is `cast`, `sizeof`, `const` or `fn`; 0 for other Frames. |
| 8031–8060† | fn | `lm_p0_lower_types_bare` | Rewrites a bare run of `@` in a type slot into the reference to `void`. |
| 8064–8116 | fn | `lm_p0_lower_cast_pointer` | In the TYPE group of a `cast`, rewrites an attached `@T` (a prefix atom glued to a word) into the reference Frame `@: T`. |
| 8120–8211† | fn | `lm_p0_lower_types_frame` | Rewrites a typed declaration head (`@..T: name` or `T@..:`) of a colon Frame: the type goes before the name and the head becomes the `@` run; diagnostic 34 for an array type or a missing name. |
| 8215–8300† | fn | `lm_p0_lower_types_structure` | Turns a postfix `@` run after a word or path operand into a reference Frame that takes the operand's fields. |
| 8303–8359† | fn | `lm_p0_lower_types_node` | Lowers one node: walks structures and trailers, refuses slice-separator, `?`, `:=` and depth forms with diagnostic 6, and applies the bare, cast and declaration rules to a Frame. |
| 8362–8371† | fn | `lm_p0_lower_types` | Runs the typed-notation lowering over the root of a parsed document, opening and freezing the tree around the pass. |
| 8374–8378 | fn | `lm_p0_document_diagnostic` (parser.lm1:4508) | Gives the document's diagnostic when a code is set; 0 otherwise. |
| 8381–8383 | sub | `lm_p0_free` (parser.lm1:4516) | Frees a pointer through the owner-delete. |
| 8386–8408 | fn | `lm_p0_dump_reserve` (parser.lm1:4521) | Makes room in the dump buffer for more bytes, starting at 256 and doubling; sets failed on memory error. |
| 8411–8417 | sub | `lm_p0_dump_append` (parser.lm1:4543) | Appends bytes to the dump buffer and keeps it NUL-terminated. |
| 8420–8422 | sub | `lm_p0_dump_append_cstr` (parser.lm1:4551) | Appends a C string to the dump. |
| 8425–8432 | sub | `lm_p0_dump_indent` (parser.lm1:4555) | Appends two spaces per indent level. |
| 8435–8441 | sub | `lm_p0_dump_text` (parser.lm1:4564) | Appends a text in double quotes to the dump. |
| 8444–8452 | fn | `lm_p0_dump_frame_new` (parser.lm1:4571) | Allocates a dump frame with its phase and indent. |
| 8455–8463 | fn | `lm_p0_dump_push_frame` (parser.lm1:4580) | Pushes a dump frame onto a dump stack. |
| 8466–8475 | fn | `lm_p0_dump_push_node` (parser.lm1:4590) | Pushes a NODE-phase dump frame. |
| 8478–8488 | fn | `lm_p0_dump_push_structure` (parser.lm1:4600) | Pushes a STRUCTURE-phase dump frame. |
| 8491–8500 | fn | `lm_p0_dump_push_trailer` (parser.lm1:4611) | Pushes a TRAILER-phase dump frame. |
| 8503–8510 | fn | `lm_p0_dump_stack_new` (parser.lm1:4621) | Allocates and initializes a dump stack. |
| 8513–8519 | sub | `lm_p0_dump_stack_delete` (parser.lm1:4629) | Destroys and frees a dump stack. |
| 8522–8642 | sub | `lm_p0_dump_run` (parser.lm1:4637) | Walks the tree and writes an indented text dump of nodes (kind, Inactive, MIX, PositionalSkip, Square and Postfix flags, field counts, heads, texts), structures and trailers. |
| 8645–8659 | sub | `lm_p0_dump_node` (parser.lm1:4736) | Dumps one node tree into a dump: makes a dump stack, pushes the node and runs the walk. |
| 8662–8664 | fn | `lm_p0_dump_new` (parser.lm1:4751) | Allocates a zeroed dump record. |
| 8667–8676 | fn | `lm_p0_dump_take_data` (parser.lm1:4755) | Detaches the dump's text buffer and gives it to the caller. |
| 8679–8684 | sub | `lm_p0_dump_delete` (parser.lm1:4766) | Frees a dump record and its buffer. |
| 8687–8705 | fn | `lm_p0_dump_alloc` (parser.lm1:4774) | Dumps a document's root tree into a new text buffer; 0 on failure. |

## Sections (the file's own comments)

| lines | size | defs | section comment (the file's text, first line) |
|---|---|---|---|
| 11–41 | 31 | 1 | Original: parser.lm1:216 lm_p0_document_init_owners |
| 42–46 | 5 | 1 | Original: parser.lm1:245 lm_p0_document_owners_belong_to_actor |
| 47–67 | 21 | 1 | Original: parser.lm1:248 lm_p0_document_destroy_owners |
| 68–76 | 9 | 1 | Original: parser.lm1:268 lm_p0_document_freeze_tree |
| 77–83 | 7 | 1 | Original: parser.lm1:276 lm_p0_trailer_role |
| 84–96 | 13 | 1 | Original: parser.lm1:281 lm_p0_node_kind_class_name |
| 97–104 | 8 | 1 | Original: parser.lm1:292 lm_p0_indent_stack_free |
| 105–111 | 7 | 1 | Original: parser.lm1:299 lm_p0_indent_stack_free_any |
| 112–134 | 23 | 1 | Original: parser.lm1:306 lm_p0_indent_stack_push |
| 135–140 | 6 | 1 | Original: parser.lm1:326 lm_p0_indent_stack_init |
| 141–145 | 5 | 1 | Original: parser.lm1:330 lm_p0_indent_stack_new_empty |
| 146–158 | 13 | 1 | Original: parser.lm1:333 lm_p0_indent_stack_new |
| 159–163 | 5 | 1 | Original: parser.lm1:345 lm_p0_indent_stack_delete |
| 164–185 | 22 | 1 | Original: parser.lm1:349 lm_p0_indent_stack_copy |
| 186–198 | 13 | 1 | Original: parser.lm1:369 lm_p0_indent_stack_clone |
| 199–203 | 5 | 1 | Original: parser.lm1:381 lm_p0_indent_tab_column |
| 204–222 | 19 | 1 | Original: parser.lm1:384 lm_p0_scan_indent_column |
| 223–250 | 28 | 1 | Original: parser.lm1:401 lm_p0_visual_column_between |
| 251–300 | 50 | 4 | Original: parser.lm1:427 lm_p0_count_line_breaks |
| 301–326 | 26 | 1 | Original: parser.lm1:445 lm_p0_position_in_slice |
| 327–342 | 16 | 1 | Original: parser.lm1:471 lm_p0_advance_layout_line |
| 343–349 | 7 | 1 | Original: parser.lm1:487 lm_p0_index_is_line_start |
| 350–361 | 12 | 1 | Original: parser.lm1:492 lm_p0_line_rest_is_horizontal_space |
| 362–371 | 10 | 1 | Original: parser.lm1:504 lm_p0_find_physical_line_end |
| 372–386 | 15 | 1 | Original: parser.lm1:514 lm_p0_text_has_prefix_name |
| 387–397 | 11 | 1 | Original: parser.lm1:528 lm_p0_legacy_trailer_role |
| 398–402 | 5 | 1 | Original: parser.lm1:537 lm_p0_trailer_role_is_tail_cutter |
| 403–416 | 14 | 1 | Original: parser.lm1:540 lm_p0_node_head_is |
| 417–619 | 203 | 11 | ---- the common split of a head (step 23.3, G5; grammar §29: `head ::= head_base { type_suffix }`) |
| 620–638 | 19 | 1 | Original: parser.lm1:569 lm_p0_trailer_role_accepts_target |
| 639–645 | 7 | 1 | Original: parser.lm1:591 lm_p0_node_structure |
| 646–652 | 7 | 1 | Original: parser.lm1:598 lm_p0_node_frame |
| 653–659 | 7 | 1 | Original: parser.lm1:605 lm_p0_node_atom |
| 660–666 | 7 | 1 | Original: parser.lm1:612 lm_p0_structure_trailer |
| 667–673 | 7 | 1 | Original: parser.lm1:619 lm_p0_frame_head |
| 674–680 | 7 | 1 | Original: parser.lm1:626 lm_p0_frame_body |
| 681–687 | 7 | 1 | Original: parser.lm1:633 lm_p0_frame_trailer |
| 688–694 | 7 | 1 | Original: parser.lm1:640 lm_p0_trailer_spelling |
| 695–701 | 7 | 1 | Original: parser.lm1:647 lm_p0_trailer_body |
| 702–706 | 5 | 1 | Original: parser.lm1:653 lm_p0_stream_event_is_tail_cutter |
| 707–733 | 27 | 1 | Original: parser.lm1:656 lm_p0_find_python_string_end |
| 734–830 | 97 | 4 | Original: parser.lm1:683 lm_p0_skip_python_string_unchecked |
| 831–855 | 25 | 2 | Original: parser.lm1:690 lm_p0_scan_layout_prefix. The prefix of a whole input: the one step over a record of its |
| 856–862 | 7 | 1 | Original: parser.lm1:709 lm_p0_layout_prefix_is_deeper |
| 863–897 | 35 | 1 | Original: parser.lm1:714 lm_p0_dash_fence_status |
| 898–910 | 13 | 1 | Original: parser.lm1:749 lm_p0_validate_dash_fence_line |
| 911–932 | 22 | 1 | Original: parser.lm1:761 lm_p0_match_block_string_fence_line |
| 933–948 | 16 | 1 | Original: parser.lm1:785 lm_p0_match_raw_comment_fence_line |
| 949–964 | 16 | 1 | Original: parser.lm1:801 lm_p0_dump_append_size |
| 965–971 | 7 | 1 | Original: parser.lm1:818 lm_p0_dump_append_field_count_line |
| 972–976 | 5 | 1 | Original: parser.lm1:824 lm_p0_text_ref_new_empty |
| 977–981 | 5 | 1 | Original: parser.lm1:828 lm_p0_text_ref_delete |
| 982–996 | 15 | 1 | Original: parser.lm1:832 lm_p0_document_register_lazy_text |
| 997–1018 | 22 | 1 | Original: parser.lm1:845 lm_p0_new_text |
| 1019–1028 | 10 | 1 | Original: parser.lm1:864 lm_p0_new_structure |
| 1029–1044 | 16 | 1 | Original: parser.lm1:873 lm_p0_new_frame |
| 1045–1060 | 16 | 1 | Original: parser.lm1:888 lm_p0_new_trailer |
| 1061–1073 | 13 | 1 | Original: parser.lm1:903 lm_p0_set_diagnostic |
| 1074–1080 | 7 | 1 | Original: parser.lm1:914 lm_p0_trim_right |
| 1081–1146 | 66 | 1 | Original: parser.lm1:920 lm_p0_trim_trailing_line_comment |
| 1147–1168 | 22 | 1 | Original: parser.lm1:971 lm_p0_indent_level_from_column |
| 1169–1222 | 54 | 1 | Original: parser.lm1:991 lm_p0_skip_fence_block_unchecked |
| 1223–1732 | 510 | 6 | Original: parser.lm1:1039 lm_p0_find_layout_line_end |
| 1733–1763 | 31 | 1 | Original: parser.lm1:1147 lm_p0_scan_brace_mark_unchecked |
| 1764–1784 | 21 | 1 | Original: parser.lm1:1225 lm_p0_skip_brace_mark_ex |
| 1785–1789 | 5 | 1 | Original: parser.lm1:1245 lm_p0_skip_brace_mark |
| 1790–1794 | 5 | 1 | Original: parser.lm1:1249 lm_p0_consume_brace_mark |
| 1795–1809 | 15 | 1 | Original: parser.lm1:1253 lm_p0_skip_leading_brace_marks_ex |
| 1810–1814 | 5 | 1 | Original: parser.lm1:1265 lm_p0_skip_leading_brace_marks |
| 1815–1843 | 29 | 1 | Original: parser.lm1:1269 lm_p0_line_is_standalone_mix_run |
| 1844–1885 | 42 | 1 | Original: parser.lm1:1291 lm_p0_scan_leading_mix_prefix |
| 1886–2032 | 147 | 3 | Original: parser.lm1:1323 lm_p0_dash_fence_status_after_comment_trim |
| 2033–2051 | 19 | 1 | Original: parser.lm1:1332 lm_p0_scan_raw_comment_block |
| 2052–2068 | 17 | 1 | Original: parser.lm1:1380 lm_p0_scan_block_string_event |
| 2069–2116 | 48 | 2 | Original: parser.lm1:1440 lm_p0_new_node |
| 2117–2222 | 106 | 3 | Original: parser.lm1:1477 lm_p0_append_field |
| 2223–2236 | 14 | 1 | Original: parser.lm1:1503 lm_p0_pointer_source_offset |
| 2237–2265 | 29 | 1 | Original: parser.lm1:1516 lm_p0_offset_from_line_column |
| 2266–2280 | 15 | 1 | Original: parser.lm1:1543 lm_p0_copy_payload_diagnostic |
| 2281–2310 | 30 | 1 | Original: parser.lm1:1552 lm_p0_adjust_node_span_to_document |
| 2311–2458 | 148 | 6 | Original: parser.lm1:1572 lm_p0_adjust_structure_spans_to_document |
| 2459–2682 | 224 | 6 | Original: parser.lm1:1581 lm_p0_record_mix_mark |
| 2683–2696 | 14 | 1 | Original: parser.lm1:1657 lm_p0_scan_c_char |
| 2697–2710 | 14 | 1 | Original: parser.lm1:1670 lm_p0_scan_c_prefixed_quote |
| 2711–2727 | 17 | 1 | Original: parser.lm1:1683 lm_p0_append_atom_slice |
| 2728–2755 | 28 | 2 | Original: parser.lm1:1699 lm_p0_append_positional_skip |
| 2756–3112 | 357 | 8 | Original: parser.lm1:1714 lm_p0_append_compact_atom_pieces |
| 3113–3117 | 5 | 1 | Original: parser.lm1:1749 lm_p0_free_node |
| 3118–3163 | 46 | 1 | Original: parser.lm1:1753 lm_p0_relaxed_level_from_column |
| 3164–3202 | 39 | 1 | Original: parser.lm1:1794 lm_p0_source_level_after_line_break |
| 3203–3240 | 38 | 1 | Original: parser.lm1:1829 lm_p0_skip_field_space |
| 3241–3253 | 13 | 1 | Original: parser.lm1:1864 lm_p0_scan_python_string |
| 3254–3305 | 52 | 1 | Original: parser.lm1:1876 lm_p0_scan_quoted |
| 3306–3316 | 11 | 1 | Original: parser.lm1:1924 lm_p0_require_quoted_token_boundary |
| 3317–3370 | 54 | 1 | Original: parser.lm1:1934 lm_p0_find_matching_paren |
| 3371–3433 | 63 | 1 | Original: parser.lm1:1978 lm_p0_find_matching_bracket |
| 3434–3756 | 323 | 13 | Original: parser.lm1:2038 lm_p0_find_colon |
| 3757–3891 | 135 | 2 | Original: parser.lm1:2107 lm_p0_field_start_looks_explicit_frame |
| 3892–3903 | 12 | 1 | Original: parser.lm1:2154 lm_p0_field_parse_loop_frame_delete_any |
| 3904–3914 | 11 | 1 | Original: parser.lm1:2164 lm_p0_field_parse_loop_stack_new |
| 3915–3922 | 8 | 1 | Original: parser.lm1:2174 lm_p0_field_parse_loop_stack_delete |
| 3923–3958 | 36 | 1 | Original: parser.lm1:2181 lm_p0_field_parse_loop_push |
| 3959–3972 | 14 | 1 | Original: parser.lm1:2214 lm_p0_field_parse_fail |
| 3973–3994 | 22 | 2 | Original: parser.lm1:2225 lm_p0_parse_append_node_and_update |
| 3995–4968 | 974 | 1 | Original: parser.lm1:2236 lm_p0_parse_fields_until_with_layout |
| 4969–4981 | 13 | 1 | Original: parser.lm1:2694 lm_p0_parse_fields_until |
| 4982–5035 | 54 | 4 | Original: parser.lm1:2706 lm_p0_parse_fields_into |
| 5036–5083 | 48 | 1 | Original: parser.lm1:2712 lm_p0_stack_ensure |
| 5084–5097 | 14 | 1 | Original: parser.lm1:2756 lm_p0_stack_truncate_deeper |
| 5098–5110 | 13 | 1 | Original: parser.lm1:2769 lm_p0_stack_top_level |
| 5111–5125 | 15 | 1 | Original: parser.lm1:2780 lm_p0_stack_level_is_trailer_body |
| 5126–5136 | 11 | 1 | Original: parser.lm1:2794 lm_p0_stack_collapse_soft_to_event |
| 5137–5147 | 11 | 1 | Original: parser.lm1:2803 lm_p0_stack_free |
| 5148–5152 | 5 | 1 | Original: parser.lm1:2813 lm_p0_stack_free_any |
| 5153–5157 | 5 | 1 | Original: parser.lm1:2817 lm_p0_stack_new |
| 5158–5162 | 5 | 1 | Original: parser.lm1:2821 lm_p0_stack_delete |
| 5163–5167 | 5 | 1 | Original: parser.lm1:2825 lm_p0_pending_delimiter_new |
| 5168–5172 | 5 | 1 | Original: parser.lm1:2829 lm_p0_stream_event_new |
| 5173–5184 | 12 | 1 | Original: parser.lm1:2833 lm_p0_stream_event_new_copy |
| 5185–5189 | 5 | 1 | Original: parser.lm1:2843 lm_p0_stream_event_delete |
| 5190–5198 | 9 | 1 | Original: parser.lm1:2847 lm_p0_pending_delimiter_clear |
| 5199–5223 | 25 | 1 | Original: parser.lm1:2855 lm_p0_pending_delimiter_set |
| 5224–5231 | 8 | 1 | Original: parser.lm1:2877 lm_p0_pending_delimiter_delete |
| 5232–5236 | 5 | 1 | Original: parser.lm1:2884 lm_p0_pending_mix_new |
| 5237–5246 | 10 | 1 | Original: parser.lm1:2888 lm_p0_pending_mix_free |
| 5247–5251 | 5 | 1 | Original: parser.lm1:2897 lm_p0_pending_mix_free_any |
| 5252–5256 | 5 | 1 | Original: parser.lm1:2901 lm_p0_pending_mix_delete |
| 5257–5280 | 24 | 1 | Original: parser.lm1:2905 lm_p0_pending_mix_push |
| 5281–5293 | 13 | 1 | Original: parser.lm1:2926 lm_p0_disabled_state_new |
| 5294–5298 | 5 | 1 | Original: parser.lm1:2937 lm_p0_disabled_state_delete |
| 5299–5305 | 7 | 1 | Original: parser.lm1:2941 lm_p0_node_keeps_source_child_level |
| 5306–5314 | 9 | 1 | Original: parser.lm1:2947 lm_p0_node_child_structure |
| 5315–5325 | 11 | 1 | Original: parser.lm1:2955 lm_p0_structure_last_colon_frame |
| 5326–5362 | 37 | 1 | Original: parser.lm1:2965 lm_p0_stack_install_node_lineage |
| 5363–5374 | 12 | 1 | Original: parser.lm1:2999 lm_p0_stack_ensure_root_level_alias |
| 5375–5401 | 27 | 1 | Original: parser.lm1:3010 lm_p0_stack_open_implicit_anonymous |
| 5402–5410 | 9 | 1 | Original: parser.lm1:3036 lm_p0_node_trailer_slot |
| 5411–5429 | 19 | 1 | Original: parser.lm1:3044 lm_p0_attach_trailer |
| 5430–5493 | 64 | 1 | Original: parser.lm1:3062 lm_p0_parse_trailer_item |
| 5494–5571 | 78 | 1 | Original: parser.lm1:3121 lm_p0_stream_resolve_pending_delimiter |
| 5572–5696 | 125 | 1 | Original: parser.lm1:3193 lm_p0_stream_apply_item_event |
| 5697–5742 | 46 | 1 | Original: parser.lm1:3310 lm_p0_stream_apply_mix_event |
| 5743–5760 | 18 | 1 | Original: parser.lm1:3350 lm_p0_stream_apply_event |
| 5761–5789 | 29 | 1 | Original: parser.lm1:3367 lm_p0_pending_mix_flush |
| 5790–5803 | 14 | 1 | Original: parser.lm1:3389 lm_p0_stream_block_string_level |
| 5804–5889 | 86 | 1 | Original: parser.lm1:3401 lm_p0_validate_disabled_item_text |
| 5890–6066 | 177 | 1 | Original: parser.lm1:3447 lm_p0_disabled_scan_next_event |
| 6067–6073 | 7 | 1 | Original: parser.lm1:3551 lm_p0_disabled_event_is_tail_cutter |
| 6074–6307 | 234 | 6 | Original: parser.lm1:3557 lm_p0_disabled_state_accept_event |
| 6308–6507 | 200 | 6 | Original: parser.lm1:3677 lm_p0_parse_stream |
| 6508–6852 | 345 | 3 | Original: parser.lm1:3616 lm_p0_validate_disabled_block |
| 6853–6868 | 16 | 1 | Original: parser.lm1:3677 lm_p0_parse_stream |
| 6869–6881 | 13 | 1 | Original: parser.lm1:3964 lm_p0_structure_recount |
| 6882–6891 | 10 | 1 | Original: parser.lm1:3976 lm_p0_postprocess_frame_new |
| 6892–6902 | 11 | 1 | Original: parser.lm1:3984 lm_p0_postprocess_push_frame |
| 6903–6914 | 12 | 1 | Original: parser.lm1:3994 lm_p0_postprocess_push_node |
| 6915–6927 | 13 | 1 | Original: parser.lm1:4004 lm_p0_postprocess_push_structure |
| 6928–6939 | 12 | 1 | Original: parser.lm1:4015 lm_p0_postprocess_push_trailer |
| 6940–6951 | 12 | 1 | Original: parser.lm1:4025 lm_p0_postprocess_push_frame_wrap |
| 6952–6961 | 10 | 1 | Original: parser.lm1:4035 lm_p0_postprocess_stack_new |
| 6962–6970 | 9 | 1 | Original: parser.lm1:4043 lm_p0_postprocess_stack_delete |
| 6971–7037 | 67 | 1 | Original: parser.lm1:4051 lm_p0_postprocess_run |
| 7038–7051 | 14 | 1 | Original: parser.lm1:4103 lm_p0_postprocess_node |
| 7052–7101 | 50 | 1 | Original: parser.lm1:4116 lm_p0_wrap_fields_from_line |
| 7102–7126 | 25 | 2 | Original: parser.lm1:4227 lm_p0_colon_frame_empty |
| 7127–7144 | 18 | 1 | Original: parser.lm1:4250 lm_p0_atom_names |
| 7145–7167 | 23 | 1 | Original: parser.lm1:4266 lm_p0_end_closes_empty_colon |
| 7168–7192 | 25 | 1 | Original: parser.lm1:4287 lm_p0_close_empty_by_end_in_node |
| 7193–7204 | 12 | 1 | Original: parser.lm1:4308 lm_p0_close_empty_by_end_in_structure |
| 7205–7311 | 107 | 3 | Original: parser.lm1:4367 lm_p0_parse_bytes |
| 7312–7697 | 386 | 20 | ---- The observation of the bounded forms of a parse |
| 7698–7705 | 8 | 1 | Original: parser.lm1:4408 lm_p0_parse_string |
| 7706–7749 | 44 | 2 | Original: parser.lm1:4416 lm_p0_parse_file |
| 7750–7779 | 30 | 1 | Original: parser.lm1:4454 lm_p0_path_has_extension |
| 7780–7795 | 16 | 1 | Original: parser.lm1:4481 lm_p0_document_destroy |
| 7796–7802 | 7 | 1 | Original: parser.lm1:4492 lm_p0_document_root |
| 7803–7810 | 8 | 1 | Original: parser.lm1:4500 lm_p0_document_mutable_root |
| 7811–8372 | 562 | 17 | ---- the lowering of the typed notation of a type (steps 23.6, 23.6b) |
| 8373–8379 | 7 | 1 | Original: parser.lm1:4508 lm_p0_document_diagnostic |
| 8380–8384 | 5 | 1 | Original: parser.lm1:4516 lm_p0_free |
| 8385–8409 | 25 | 1 | Original: parser.lm1:4521 lm_p0_dump_reserve |
| 8410–8418 | 9 | 1 | Original: parser.lm1:4543 lm_p0_dump_append |
| 8419–8423 | 5 | 1 | Original: parser.lm1:4551 lm_p0_dump_append_cstr |
| 8424–8433 | 10 | 1 | Original: parser.lm1:4555 lm_p0_dump_indent |
| 8434–8442 | 9 | 1 | Original: parser.lm1:4564 lm_p0_dump_text |
| 8443–8453 | 11 | 1 | Original: parser.lm1:4571 lm_p0_dump_frame_new |
| 8454–8464 | 11 | 1 | Original: parser.lm1:4580 lm_p0_dump_push_frame |
| 8465–8476 | 12 | 1 | Original: parser.lm1:4590 lm_p0_dump_push_node |
| 8477–8489 | 13 | 1 | Original: parser.lm1:4600 lm_p0_dump_push_structure |
| 8490–8501 | 12 | 1 | Original: parser.lm1:4611 lm_p0_dump_push_trailer |
| 8502–8511 | 10 | 1 | Original: parser.lm1:4621 lm_p0_dump_stack_new |
| 8512–8520 | 9 | 1 | Original: parser.lm1:4629 lm_p0_dump_stack_delete |
| 8521–8643 | 123 | 1 | Original: parser.lm1:4637 lm_p0_dump_run |
| 8644–8660 | 17 | 1 | Original: parser.lm1:4736 lm_p0_dump_node |
| 8661–8665 | 5 | 1 | Original: parser.lm1:4751 lm_p0_dump_new |
| 8666–8677 | 12 | 1 | Original: parser.lm1:4755 lm_p0_dump_take_data |
| 8678–8685 | 8 | 1 | Original: parser.lm1:4766 lm_p0_dump_delete |
| 8686–8705 | 20 | 1 | Original: parser.lm1:4774 lm_p0_dump_alloc |

## Notes

- Largest sections by line count: 3995–4968 (974 lines; `Original: parser.lm1:2236 lm_p0_parse_fields_until_with_layout`); 7811–8372 (562 lines; the lowering banner); 1223–1732 (510 lines; `Original: parser.lm1:1039 lm_p0_find_layout_line_end`).
- Column-0 `return: 1` at line 7125 is the last body line of `lm_p0_colon_trailer_empty` (7116–7125); that definition has no `end:` line.
- Lines 7140–7142 (a comment about `lm_p0_end_closes_empty_colon`) lie inside the range of `lm_p0_atom_names` (7128–7143), before its `end:` line.
- The `# Original:` comment above these definitions names a different function; the table keeps the definition's own name and gives the comment's name in parentheses: `lm_p0_compact_piece` (comment at 2756 names `lm_p0_append_compact_atom_pieces`), `lm_p0_scan_head` (3757 names `lm_p0_field_start_looks_explicit_frame`), `lm_p0_disabled_scan_next` (5890 names `lm_p0_disabled_scan_next_event`), `lm_p0_parse_stream_load` (6308 names `lm_p0_parse_stream`), `lm_p0_stream_disabled_finish` (6508 names `lm_p0_validate_disabled_block`), `lm_p0_source_has_question` (7205 names `lm_p0_parse_bytes`).
- Two sections carry the origin `parser.lm1:3677`: 6308–6507 and 6853–6868.
- Body lines `---` (for example line 65) close inner blocks; they are not definitions and are not counted as `end:` lines.

---

## (1) Module maps

### p0_own.lm2 (25 rows)
Top level: comments 1–2; predef `l1src/p0.h.lm1`, `l1src/p0_own_state.lm1` (3–4); include `<stdlib.h>`, `<string.h>` (5); comment 293–297 before grow_bytes.

| lines | kind | name | purpose |
|---|---|---|---|
| 7–18 | fn | lm_own_should_fail | fault injection: 1 when an allocation must fail |
| 20–24 | fn | lm_own_new_zero | calloc one zeroed block; 0 on failure |
| 26–33 | fn | lm_own_resize | realloc; size 0 frees and returns 0 |
| 35–46 | fn | lm_own_copy_bytes | heap copy with NUL |
| 48–55 | sub | lm_own_delete | optional destroy_fields callback, then free |
| 57–59 | sub | lm_own_delete_plain | delete with no callback |
| 61–75 | sub | lm_own_pointer_array_delete | delete non-null items via callback, free array |
| 77–84 | sub | lm_own_ptr_stack_init | zero stack, store delete_item |
| 86–95 | sub | lm_own_ptr_stack_destroy | delete all items, reset |
| 97–103 | fn | lm_own_ptr_stack_new | allocate and init pointer stack |
| 105–110 | sub | lm_own_ptr_stack_delete | destroy and free stack |
| 112–133 | fn | lm_own_ptr_stack_push | append; capacity 8, then doubling; 0 ok, 1 fail |
| 135–143 | fn | lm_own_ptr_stack_pop | remove and return last item |
| 145–149 | fn | lm_own_ptr_stack_at | item at index, 0 if out of range |
| 151–155 | fn | lm_own_ptr_stack_top | last item, not removed |
| 157–168 | sub | lm_own_ptr_stack_truncate | pop and delete down to count |
| 170–178 | fn | lm_own_arena_init | zero arena, create allocation stack |
| 180–195 | sub | lm_own_arena_destroy | free all blocks, delete list, clear frozen |
| 197–201 | sub | lm_own_arena_freeze | set frozen |
| 203–214 | fn | lm_own_arena_new_zero | zeroed block owned by arena; refused when frozen |
| 216–224 | fn | lm_own_arena_copy_bytes | arena-owned NUL-terminated copy |
| 226–238 | fn | lm_own_arena_add_lazy_edge | arena copy stored in patch_slot[0] |
| 240–244 | fn | lm_own_tree_cut | stub: 1 for null arena, else 0 |
| 246–291 | fn | lm_own_arena_absorb | move source blocks into target list |
| 298–321 | fn | lm_own_arena_grow_bytes | move arena block to larger one |

### p0_scan.lm2 (16 rows)
Top level: comment 1; predef `l1src/p0.h.lm1`, `l2src/p0_text.h.lm1` (2–3); include `<ctype.h>` (4); comments 183–186, 201–204, 244–245.

| lines | kind | name | purpose |
|---|---|---|---|
| 6–50 | fn | lm_p0_scan_registry_compact_atom_piece | end index of the operator at start (2-byte, `**`, `**=`) |
| 52–54 | fn | lm_p0_is_bare_identifier_start | letter or `_` |
| 56–58 | fn | lm_p0_is_bare_identifier_rest | letter, digit or `_` |
| 60–62 | fn | lm_p0_is_hex_digit | hex digit |
| 64–136 | fn | lm_p0_scan_number_token | end of numeric token into out_end; 1 if a digit was seen |
| 138–161 | fn | lm_p0_scan_c_quoted_token | end of quoted token with escapes |
| 163–165 | fn | lm_p0_starts_c_prefixed_quote | 1 for `L"` or `L'` |
| 167–171 | fn | lm_p0_scan_c_char_token | end of character token |
| 173–181 | fn | lm_p0_scan_c_prefixed_quote_token | end of L-prefixed quote |
| 187–195 | fn | lm_p0_surface_prefix_length | 2 for `c.`, 3 for `py.`, else 0 |
| 197–199 | fn | lm_p0_starts_c_surface_atom | 1 when a surface prefix starts here |
| 205–215 | fn | lm_p0_surface_tail_is_empty | 1 when the prefix has no tail |
| 217–219 | fn | lm_p0_is_c_surface_top_boundary | byte that ends a surface atom |
| 221–242 | fn | lm_p0_scan_c_surface_atom | end of `c.`/`py.` atom, bracket-aware |
| 246–265 | fn | lm_p0_scan_c_surface_piece | surface atom cut before the `@` series outside brackets |
| 267–305 | fn | lm_p0_scan_compact_atom_piece | end of the next compact token piece |

### p0_text.lm2 (15 rows)
Top level: comments 1–2; predef `l1src/p0.h.lm1`, `l2src/p0_own.h.lm1` (3–4); include `<string.h>` (5); comment 62–65.

| lines | kind | name | purpose |
|---|---|---|---|
| 7–13 | fn | lm_p0_text_equals | 1 when the view equals a C string |
| 15–24 | fn | lm_p0_identifier_payload | payload of a backquoted identifier |
| 26–28 | fn | lm_p0_is_horizontal_space | space or tab |
| 30–32 | fn | lm_p0_is_line_break | LF or CR |
| 34–44 | fn | lm_p0_line_break_width_at | break width at an index (CRLF 2) |
| 46–48 | fn | lm_p0_is_field_space | horizontal space or break |
| 50–52 | fn | lm_p0_is_field_separator | comma or semicolon |
| 54–56 | fn | lm_p0_is_short_form_separator | semicolon |
| 58–60 | fn | lm_p0_is_quoted_token_boundary | field space, separator, `(`, `)`, `#` |
| 66–81 | fn | lm_p0_starts_python_string | opening quote run of 3 or more, else 0 |
| 83–85 | fn | lm_p0_is_decimal_digit | 0 to 9 |
| 87–89 | fn | lm_p0_copy_bytes | heap copy through lm_own_copy_bytes |
| 91–101 | fn | lm_p0_text_view_new_cstr | heap text view of a C string |
| 103–105 | sub | lm_p0_text_view_delete | free a text view |
| 107–109 | fn | lm_p0_text_from_cstr | wrapper of view_new_cstr |

