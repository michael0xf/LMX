# Part C: return, end, closing and `---` in the P0 scope

Update, 7 December (author, blog 7c1d2081c): `until` has no trailer role; its rows are marked as decided.

Rule checked: the author's clarification of 6 December 2026, `work_plan.md` lines 207-236 (rules 1-4 at lines 223-230; the example at lines 212-218; acceptance at lines 240-244).
Read-only audit. No repository file was changed. The audited files are clean against HEAD (`git status` empty), so line numbers are HEAD line numbers.
"Grammar line N" means line N of `docs/spec/LMX_grammar.en.md` (HEAD = working tree).
Short paths in the text below are inside `selfbuild/src/l2src/` unless the full path is given.

## Modules that the four P0 files call (listed first)

- `selfbuild/src/l2src/p0_own.lm2` (25 fn/sub): `c.lm_own_*` (delete, new_zero, arena_new_zero, arena_init, arena_destroy, arena_freeze, arena_absorb, ptr_stack_*, resize, tree_cut, ...). 165 call sites.
- `selfbuild/src/l2src/p0_text.lm2` (15 fn/sub): `c.lm_p0_is_*`, `lm_p0_line_break_width_at`, `lm_p0_starts_python_string`. 123 call sites.
- `selfbuild/src/l2src/p0_scan.lm2` (16 fn/sub): `c.lm_p0_starts_c_*`, `lm_p0_scan_c_*`, `lm_p0_scan_compact_atom_piece`, `lm_p0_surface_*`. 30 call sites.
- `selfbuild/src/l2src/lmx_language_words.lm2` (3 fn): `c.lmx_language_call_word`, one call site, inside `lm_p0_head_is_call` (`selfbuild/src/l2src/p0_parser.lm2:602`).
- Declarations only, outside l2src (predef headers): `seed/base/src/l1src/p0.h.lm1` (trailer and fence constants; line numbers below use this copy), `seed/base/src/l2src/p0_own.h.lm1`, `p0_text.h.lm1`, `p0_scan.h.lm1`, `lmx_language_words.h.lm1`. The root copy `l1src/p0.h.lm1` differs from the seed copy and is not used here.
- Not modules: C library calls (memset, strlen, memcmp, memcpy, calloc, realloc, free, snprintf, fopen, fread, fseek, ftell, fclose, isalpha, isalnum, isxdigit, memchr).

Every call from the four files into another LMX module carries the `c.` prefix; a grep for bare calls found no cross-module function.

Keyword hits: `p0_parser.lm2` has 1002 `return:` statements (normal control flow), 14 comment lines with the word, and the quoted word at line 391. The word `end` as a special case appears only at lines 389 and 7156; the other `end` hits are `end:` closers and names. `p0_own.lm2`, `p0_scan.lm2` and `p0_text.lm2` contain only `return:` statements and `end:` closers.

## Findings

| file:line | class | what the code does | rule | required change and reason |
|---|---|---|---|---|
| [1] selfbuild/src/l2src/p0_parser.lm2:388-396 | a | `lm_p0_legacy_trailer_role` returns ROLE_RETURN for `return:` (and for a bare `return`, allow_bare=1) at lines 391-392; the role makes `return` a tail cutter that attaches to the previous Frame or Structure. | 3 | change: delete the RETURN branch (391-392); `return` becomes an ordinary item at its written level. The trailer is what moves it into the previous body. |
| [2] selfbuild/src/l2src/p0_parser.lm2:393-394 | a | `until` gets ROLE_UNTIL, so a written `until` is a trailer accepted by any Frame or Structure (see 636). | author, 7 Dec (blog 7c1d2081c): `until` has no trailer role in the parser; it is an ordinary node at its written level, and the loop's semantic consumer attaches the preceding block, as the consumer of `end` does. Grammar lines 45 and 543 already say so. | change: delete the UNTIL branch (393-394); the written form and its level stay. Decided by the author. |
| [3] selfbuild/src/l2src/p0_parser.lm2:582-603 | a | `lm_p0_head_is_simple_word` tests the form of a head; `lm_p0_head_is_call` returns 1 for a call and 0 for a declaration. `lm_p0_head_is_call` has one caller, `lm_p0_return_closes_declaration` (613). | 3 | remove both: only the return rule needs the call/declaration split; after a call a sibling `return` is an ordinary item by rule 3. |
| [4] selfbuild/src/l2src/p0_parser.lm2:605-618 | a | `lm_p0_return_closes_declaration`: true for sub and fm heads, and for a non-call Frame with no inline body and a non-empty body. Comment 605-607 says the terminal return is appended to that body and closes it. | 3 | remove the function and its comment: a `return` is not moved into a previous Structure and is not an extra action of it. |
| [5] selfbuild/src/l2src/p0_parser.lm2:629-635 | a | In `lm_p0_trailer_role_accepts_target`, RETURN is accepted for an `fn` head (632-634) or through line 635. Comment 629-631 describes the same rule. | 3 | remove the RETURN branch and its comment; after the change no RETURN role reaches this function. |
| [6] selfbuild/src/l2src/p0_parser.lm2:412-415 | a | Comment before the trailer section: a `return` closes an fn or a named declaration, and "the terminal return is appended to its body and closes it". | 3 | remove: the comment documents the behaviour that rule 3 forbids. |
| [7] selfbuild/src/l2src/p0_parser.lm2:398-401 and 702-705 | a | `lm_p0_trailer_role_is_tail_cutter` (role not NONE) and `lm_p0_stream_event_is_tail_cutter` (ITEM with such a role): true for return, end, until and dash. | 3, 4; until: author, 7 Dec | change (keep the predicates): once [1], [2] and [22] change they are true only for dash. They feed line 6071 (disabled block) and line 6787 (main decrease). |
| [8] selfbuild/src/l2src/p0_parser.lm2:5585-5619 | a | Stream item path: computes the trailer role of every ITEM (5585); when the owner at level+1 accepts the tail cutter, it truncates the stack and attaches the trailer (5603-5619). This is how `return`, `end` and `until` enter the previous Structure. | 3, 4; until: author, 7 Dec | change: no attach for return, end or until (follows from the classifier change in [1], [2] and [22]). For until the preceding block is attached by the loop's semantic consumer, not by the parser. The diagnostic at 5600-5602 is row [35]. |
| [9] selfbuild/src/l2src/p0_parser.lm2:1046-1059, 5403-5492, 661-700 | a | Trailer creation, slot, attach and parse (`lm_p0_new_trailer`, `lm_p0_node_trailer_slot`, `lm_p0_attach_trailer`, `lm_p0_parse_trailer_item`) and accessors (`lm_p0_structure_trailer`, `lm_p0_frame_trailer`, `lm_p0_trailer_spelling`, `lm_p0_trailer_body`). `lm_p0_parse_trailer_item` is reached only from 5610. | 3, 4; until: author, 7 Dec | remove: no role survives once `until` (author, 7 Dec), `end` and `return` have none. The slot accessor is also read by the `---` closure (5518), which then finds no trailer. |
| [10] selfbuild/src/l2src/p0_parser.lm2:5112-5124 | a | `lm_p0_stack_level_is_trailer_body` tests whether a level is a trailer body; read by the `---` closure (5516) and by the block-string level (5797). | 3, 4 | keep until row [9] is removed, then remove its trailer branches: it matters only for trailers. |
| [11] selfbuild/src/l2src/p0_parser.lm2:6929-6938 and 6993-6996 | a | Post-processing pushes TRAILER frames for frame and structure trailers. | 3, 4 | remove with row [9]: no producer is left (`end`, `until` and `return` have no trailer role). |
| [12] selfbuild/src/l2src/p0_parser.lm2:8629-8635 | a | The tree dump prints "Tail cutter trailer spelling=" for TAIL_CUTTER trailers. | none (debug output) | change with row [9]: the dump names return and end roles that no longer exist. |
| [13] selfbuild/src/l2src/p0_parser.lm2:2445 | a | Comment: "the levels, the tail cutters and the fences work inside round and square brackets". | 3, 4 | change the wording: drop "the tail cutters" (no tail cutter for return or end); the bracket rule stays. |
| [14] selfbuild/src/l2src/p0_parser.lm2:6262 | a | Comment on blank lines: "It adds no field, no empty Structure, no call and no return." | 3 | keep: still true; a blank line adds no return statement. |
| [15] selfbuild/src/l2src/p0_parser.lm2:7116-7125 | a | `lm_p0_colon_trailer_empty` ends with a column-0 `return: 1` (line 7125) and has no `end:` closer. Today that return is attached to the function as its terminal return. | 3 | change the source: indent `return: 1` into the body (four spaces). After the classifier change it becomes a sibling and the function loses its final return. It is the only column-0 return in the four files. |
| [16] selfbuild/src/l2src/lmx_language_words.lm2:2 and 19-21 | a | Header and call-word comments: P0 (`lm_p0_head_is_call`) asks `lmx_language_call_word` by the bytes of a head. | 3 | change: drop the P0 sentences together with rows [3] and [18] (P0 no longer asks). |
| [17] selfbuild/src/l2src/lmx_language_words.lm2:9 | a | Comment: a Frame headed by a declaring word is a declaration "which its `return` closes". | 3 | change: drop "which its `return` closes". The declaring list stays for the kernel (`selfbuild/src/l2src/lmx_graph.lm2:151`). |
| [18] selfbuild/src/l2src/lmx_language_words.lm2:22-67 | a | `lmx_language_call_word`: 1 if a head word is a receiver, a C name or a primitive name. Its only caller is `lm_p0_head_is_call` (selfbuild/src/l2src/p0_parser.lm2:602). | 3 | remove after row [3]: dead code once P0 stops asking; no other caller in selfbuild/src/l2src. |
| [19] selfbuild/src/l2src/lmx_language_words.lm2:16 | a | Receiver word list contains return, until and end; the kernel interns this list. | none (word list, not a trailer rule) | keep: the kernel's list; P0 no longer takes roles from it. |
| [20] seed/base/src/l1src/p0.h.lm1:47 | a | Declaration LM_P0_TRAILER_ROLE_RETURN 3. | 3 | remove with [1]: no producer or consumer is left. |
| [21] seed/base/src/l1src/p0.h.lm1:48 | a | Declaration LM_P0_TRAILER_ROLE_UNTIL 4. | author, 7 Dec: `until` has no trailer role | remove with [2]: no parser role is left to declare. The seed copy changes only with the seed refresh. |
| [22] selfbuild/src/l2src/p0_parser.lm2:389-390 | b | `lm_p0_legacy_trailer_role` maps `end:` (not a bare `end`) to ROLE_END: a tail cutter accepted by any Frame or Structure without a trailer. | 4 | remove: `end` is an ordinary node in P0; its completion meaning belongs to the consumer (grammar line 732). |
| [23] selfbuild/src/l2src/p0_parser.lm2:621-628 and 636 | b | Acceptance guard 623-628 refuses a target that already has a trailer; comment 622 names `end:`. Line 636 accepts END (and UNTIL) for any target. | 4 | change: reword 622; END and UNTIL no longer reach 636 after rows [2] and [22]. The guard then refuses nothing: remove it with rows [9]-[12]. |
| [24] selfbuild/src/l2src/p0_parser.lm2:6105-6107 | b | Disabled block: an END or RETURN (any tail cutter) at the base level is consumed as the block's closer (`done_after_event`). | 3, 4 | change: `end` and `return` at the base level are ordinary items that end the block before them; only `---` closes by consumption. |
| [25] selfbuild/src/l2src/p0_parser.lm2:2345 | b | `lm_p0_nested_chain` runs the end closure on the root of a nested document (multi-line bracket groups, 2443-2448). | 4 | remove the call: the Mix or context consumer owns `end` (rule 4; grammar line 745). |
| [26] selfbuild/src/l2src/p0_parser.lm2:7140-7166 | b | `lm_p0_end_closes_empty_colon`: an `end: head` naming an empty colon Frame marks it DELIMITER_CLOSED and drops its trailer. Spelling check 7152-7157; comments 7140-7142 and 7164-7165. | 4 | remove: the closure is semantic (grammar line 732); P0 keeps `end: f` as a sibling Frame. |
| [27] selfbuild/src/l2src/p0_parser.lm2:7169-7191 | b | `lm_p0_close_empty_by_end_in_node` walks frames and structures and applies row [26]; it exempts a nested document root (7172-7174). | 4 | remove with row [26]. |
| [28] selfbuild/src/l2src/p0_parser.lm2:7194-7203 | b | `lm_p0_close_empty_by_end_in_structure` walks the fields and calls row [27]. | 4 | remove with row [26]. |
| [29] selfbuild/src/l2src/p0_parser.lm2:7506 | b | `lm_p0_parse_end` (the end-of-parse step; the name is not the word) calls row [27] on the document root. | 4 | remove the call (rule 4). |
| [30] seed/base/src/l1src/p0.h.lm1:46 | b | Declaration LM_P0_TRAILER_ROLE_END 2. | 4 | remove with [22]. |
| [31] selfbuild/src/l2src/ (`end: name` lines: p0_parser.lm2 276, p0_own.lm2 25, p0_scan.lm2 16, p0_text.lm2 15, lmx_language_words.lm2 3; 335 in all) | b | Fn and sub closers written in the sources; today each is an END trailer of its declaration. | 4 | keep the lines: after the change they are ordinary sibling Frames at level 0, and the semantic consumer must accept them as closers (outside the four files). |
| [32] selfbuild/src/l2src/p0_parser.lm2:6785-6789 | c | Main stream: a decrease that leaves two or more levels is refused ("source level decrease must be one step unless a tail cutter is used") unless the event is a tail cutter. | 1 | remove the refusal: a decrease through several levels completes the blocks (rule 1; grammar lines 538, 575, 652). Keep the increase check at 6785-6786 (not a close). |
| [33] selfbuild/src/l2src/p0_parser.lm2:6120-6122 | c | Disabled block: the same refusal ("disabled block source level decrease must be one step unless a tail cutter is used"). | 1 | remove (same reason as row [32]). |
| [34] selfbuild/src/l2src/p0_parser.lm2:6168-6173 | c | At EOF, a disabled block with open nested levels (body started, top_level above base_level) reports diagnostic 22 "unterminated disabled block". | 1 | remove the diagnostic: EOF completes open blocks, as the main stream does (`lm_p0_parse_stream_state` resolves the pending delimiter at EOF, line 6847; grammar lines 575 and 697). |
| [35] selfbuild/src/l2src/p0_parser.lm2:5600-5602 | c | Diagnostic 13 "tail-cutter target is not valid for this receiver": a return or end that would leave several levels with no accepting target is refused. | 1, 3, 4 | remove for return and end (rows [1] and [8]); `until` never reaches it any more (author, 7 Dec). |
| [36] selfbuild/src/l2src/p0_parser.lm2:1148-1167 | c | `lm_p0_indent_level_from_column`: a dedent pops any number of levels (1159-1161); diagnostic 17 (1163) only when the column matches no outer level. | 1 | keep: already multi-level; diagnostic 17 is the Python-style indentation error. |
| [37] selfbuild/src/l2src/p0_parser.lm2:3119-3162 | c | `lm_p0_relaxed_level_from_column` (levels of lines in a bounded form, called from line 3200): the same pop (3147-3149); diagnostic 17 at 3160 when no outer level matches. | 1 | keep (same reason as row [36]). |
| [38] selfbuild/src/l2src/p0_parser.lm2:1606-1625 | c | Layout scan counts open brackets against LM_P0_LAYOUT_DELIMITER_STACK_LIMIT (256; `seed/base/src/l1src/p0.h.lm1:60`, fixed arrays at 297-299). Beyond the limit the delimiter is not pushed and the matching-closer check is skipped. | none in 1-4 (brackets keep their own structural action, work_plan lines 234-235) | keep for this rule. Flag to the lead: a fixed ceiling conflicts with the "no fixed limits" rule, which is outside 1-4. |
| [39] selfbuild/src/l2src/p0_parser.lm2:3367, 3430, 4905-4913 | c | Unclosed `(` or `[`: diagnostic 5 "unclosed parenthesized form" (3367, 4912) and "unclosed index bracket form" (3430). | none (paired delimiters; grammar line 575) | keep: explicit brackets are required by the rule for brackets, not by indentation. |
| [40] selfbuild/src/l2src/p0_parser.lm2:5008-5009 and 5031-5032 | c | Diagnostic 13 "bounded form continuation must stay inside the form": a line of a bracket group left of its base column is refused. | none (paired delimiters) | keep. |
| [41] selfbuild/src/l2src/p0_parser.lm2:6260-6306 | c | A blank physical line closes every open form back to the root (6264-6271). A blank line inside an unclosed bracket is refused, diagnostic 5 (6273-6306). | none (blank lines keep their structural action, work_plan lines 234-235) | keep. |
| [42] selfbuild/src/l2src/p0_parser.lm2:4752-4760, 4806, 5863-5883 | c | Unmatched closing bracket, brace and parenthesis (diagnostic 33). | none (paired delimiters) | keep. |
| [43] selfbuild/src/l2src/p0_parser.lm2:78-82 | d | Trailer-role dispatcher: a valid dash line gets DASH_CUTTER (79-80); other lines go to the word classifier (81). | 2 | keep the dash branch (the fence is a structural boundary); the word fallthrough changes with row [1]. |
| [44] selfbuild/src/l2src/p0_parser.lm2:864-896 | d | `lm_p0_dash_fence_status`: VALID for 3-80 dashes followed only by spaces, a `#` comment or `{...}` marks; TOO_LONG above 80; TRAILING_TEXT otherwise. | 2 | keep (definition, not a close): it matches the 3-80 range (LM_P0_MAX_FENCE_LENGTH 80, `seed/base/src/l1src/p0.h.lm1:59`). |
| [45] selfbuild/src/l2src/p0_parser.lm2:899-909 | d | `lm_p0_validate_dash_fence_line`: diagnostics 25 (too long) and 26 (trailing text). | 2 | keep (definition, not a close). |
| [46] selfbuild/src/l2src/p0_parser.lm2:1887-1894 | d | The status after trimming a trailing `#` comment. | 2 | keep (definition, not a close). |
| [47] selfbuild/src/l2src/p0_parser.lm2:5495-5533 | d | `lm_p0_stream_resolve_pending_delimiter`: a pending `---` closes the levels from event level +1 upward: it marks empty colon bodies (5516-5528) and collapses the stack. | 2 | keep (structural close). |
| [48] selfbuild/src/l2src/p0_parser.lm2:5582-5583 | d | Stream item: an invalid dash line is refused before the trailer path. | 2 | keep (definition, not a close). |
| [49] selfbuild/src/l2src/p0_parser.lm2:5744-5757 | d | A valid dash ITEM becomes the pending DELIM event (5753-5757): the `---` boundary. | 2 | keep (structural close). |
| [50] selfbuild/src/l2src/p0_parser.lm2:5805-5813 | d | `lm_p0_validate_disabled_item_text` runs the dash validation first (5812). | 2 | keep (definition, not a close). |
| [51] selfbuild/src/l2src/p0_parser.lm2:6068-6071 | d | Disabled tail-cutter predicate: a DELIM event (a `---` line) is a cutter; ITEM events go to 703-705. | 2 | keep the DELIM branch (structural close); the ITEM part follows row [7]. |
| [52] selfbuild/src/l2src/p0_parser.lm2:6113-6119 | d | Disabled block: a cutter at or below the top level cuts the levels to the event level (6114). | 2 | keep for `---`; return and end stop using this branch once [1] and [22] change. |
| [53] selfbuild/src/l2src/p0_parser.lm2:7103-7113 | d | `lm_p0_colon_frame_empty`: an empty colon body; used by the `---` closure (5526) and by the end closure (7149, removed with rows [26]-[27]). | 2 | keep (used by `---`). |
| [54] selfbuild/src/l2src/ (`---` closer lines: p0_parser.lm2 561, p0_own.lm2 20, p0_scan.lm2 15, p0_text.lm2 1, lmx_language_words.lm2 6; 603 in all) | d | Explicit closers written in the sources. | 2 | keep: rule 2 keeps the fence's structural role. |
| [55] seed/base/src/l1src/p0.h.lm1:49-52 and 59 | d | Declarations LM_P0_DASH_FENCE_NONE, VALID, TOO_LONG, TRAILING_TEXT and LM_P0_MAX_FENCE_LENGTH 80. | 2 | keep (definitions). |

## Counts per class

- a (return, trailer roles, until, their comments): 21
- b (end): 10
- c (multi-level close, refusals, counters): 11
- d (`---`): 13
- total: 55

Verdicts: change, remove or decide 31 (a 18, b 9, c 4); keep 24 (a 3, b 1, c 7, d 13).

## Excluded hits (checked, not entries)

- `selfbuild/src/l2src/p0_parser.lm2:7499, 7529, 7653`: `lm_p0_parse_end` and its callers. These are the end-of-parse step; the word `end` is not handled.
- `selfbuild/src/l2src/p0_parser.lm2:7402-7480` and the call sites 3033-4937: `lm_p0_probe_return`, `lm_p0_probe_returned`, `LM_P0_FIELD_PARSE_LOOP_RETURNED_BODY`. An internal "the body returns to its owner" protocol, not the keyword.
- `selfbuild/src/l2src/p0_parser.lm2:6785-6786, 5626, 5715, 6097`: "increase must be one step" and "jumps too deep". Increase checks, not closes; keep.
- `selfbuild/src/l2src/p0_parser.lm2:5381, 5547, 5635, 5724, 6111, 6130`: "no open parent structure". Ownership checks; keep.
- `selfbuild/src/l2src/p0_parser.lm2:7219-7281`: conditional `?` boundaries per level (grammar section 30). An expression rule, not a close requirement; keep.
- `selfbuild/src/l2src/p0_parser.lm2:6778-6782`: a blank line becomes a DELIM event. Not a dash line; covered by row [41].
- `selfbuild/src/l2src/p0_parser.lm2:1896-2060`: `*` and `=` fences (raw comment and block string). Not `---`.
- `selfbuild/src/l2src/p0_parser.lm2:2026-2028, 2691-2705, 3248-3302, 3313, 3850`: token-level diagnostics (unterminated literal or comment, missing separator). Not block closes.
- `selfbuild/src/l2src/p0_parser.lm2:3989-3993, 4036-4040`: list continuation after a separator. Not a close.
- `selfbuild/src/l2src/p0_own.lm2` and `selfbuild/src/l2src/p0_text.lm2`: no special handling of return, end or `---` (their `end:` and `---` lines are closers, counted in rows [31] and [54]).
- `selfbuild/src/l2src/p0_scan.lm2:24`: the `--` decrement token, not a fence.

## Outside the four files (not classified)

- `selfbuild/src/l2src/l2_graph_tool.lm2:3155` reads LM_P0_TRAILER_TAIL_CUTTER. It is a consumer of trailers; it must follow rows [1], [2] and [9]-[12].
- Other modules that mention trailers (word matches), all in `selfbuild/src/l2src/`: `l2_frontend_emit.lm2`, `l2_graph_tool.lm2`, `l2_frontend_core.lm2`, `l2_graph_build.lm2`, `l2_frontend_helpers.lm2`, `l2_frontend_lower.lm2`, `l2_frontend_values.lm2`, `l2_frontend_resolve.lm2`. They need review once return and end are no longer trailers.
- LM_P0_FRAME_DELIMITER_CLOSED (set at p0_parser.lm2:5528 and 7178) and LM_P0_TRAILER_DELIMITER_CLOSED (set at 5522) have no reader in `selfbuild/src/l2src/`. Removing rows [26]-[29] changes no reader.

## Points for the lead

1. Order of change: the classifier first (rows [1], [2] and [22]), then the stream path (row [8]), the accept functions (rows [3]-[5] and [23]), the source fix at line 7125 (row [15]), the rule-1 refusals (rows [32]-[34]) and the tail-cutter refusal (row [35]), then the end closure (rows [25]-[29]).
2. `until` is decided by the author (7 Dec, blog 7c1d2081c): ordinary, no trailer role, the written form stays; the loop's semantic consumer attaches the preceding block (rows [2] and [21]). Rows [9]-[12] have no producer and are removed with the `end` and `return` rows.
3. Acceptance example (work_plan lines 212-218): after rows [1] and [3]-[5], the final `return: 0` at level 0 is an ordinary sibling of `if:` and `else:`. No trailer or call check is involved.
4. Not run: the translator and the test suites (read-only audit). Verdicts come from reading the code, grep counts and the grammar text.
