# The resumable input of the common P0 for Cursor/MIX: the facts read before the design (coder, 14:15 SP 2026-11-28)

Not a design. The order: Sol, SOL-CODER-P0-MIX-PYTHON-PRIORITY-20261128 (the author raised the priority of the
preparatory common P0); the plan `next_core_tasks_v3.md#p0-mix-python-priority-20261128`; the draft contract
`docs/com.mtk.map/p0/README.md` (a DRAFT: its API is not to be invented into the acting P0).

## 1. Where the P0 lives

| what | where |
| --- | --- |
| the automaton and the tree | `selfbuild/src/l2src/p0_parser.lm2` (7660 lines) |
| the scanner helpers | `p0_scan.lm2` (271), `p0_text.lm2` (98), `p0_own.lm2` (291: the arenas and the pointer stacks of the P0) |
| the records | the L1 header `l1src/p0.h.lm1` is WRITTEN BY THE BUILD: `selfbuild/tools/build.lm2:4201` holds its text and line 6855 names it among the generated files. The copies at `l1src/p0.h.lm1` and `l2src/l1src/p0.h.lm1` (259 lines) are older: they have no group fields and no boundary probe |
| the observation of boundaries | `lm_p0_probe_*` (6452–6612), the record `LmP0BoundaryProbe` |

## 2. The document today (the header the build writes)

- `LmP0Document`: `source` (one owned buffer), `source_length`, `root`, `diagnostic`, four arenas (`source_owner`,
  `token_arena`, `tree_arena`, `diagnostic_arena`), `owners_initialized`, `frozen`; `group`, `group_item_flags`,
  `group_indent`, `group_dots` (a nested document holds the content of a multi-line bracket group, made by
  `lm_p0_parse_group`), and the place of this document's source in the source of the root document.
- `LmP0Text`: `data` (a pointer), `length`. A token points into the source; `lm_p0_document_register_lazy_text`
  (898) registers the pointer with a patch slot so that it can be re-pointed.
- `LmP0Span`: line, column, offset, length (offset in bytes).
- `LmP0StreamEvent`: kind (ITEM, DELIM, BLOCK_STRING, DISABLED_BLOCK, MIX), node_flags, level, text, text_length,
  line, column, offset.
- The state of the stream: `LmP0IndentStack` (columns), `LmP0Stack` (parents, owners, a `hard` flag per level),
  `LmP0PendingDelimiter`, `LmP0PendingMix` (events), `LmP0DisabledState`.
- The field loop has an explicit frame: `LmP0FieldParseLoopFrame` (indent stack, structure, text, length, line,
  column, offset, flags, levels, `i`, the state flags, the continuation, node, start, close_index).

## 3. The entries

- `lm_p0_parse_bytes` (6612) -> `lm_p0_parse_bytes_observed` (6618): copies the whole buffer, makes a new document
  and freezes the tree. `lm_p0_parse_file_observed` (6674) reads the file and calls the same.
- `lm_p0_parse_stream` (5675): the automaton. Its locals are the state: `offset`, `line`, `indent_stack`, `stack`,
  `pending`, `pending_mix`, `event`, `has_last_physical_level`, `group_base_set`, `last_physical_level`.
- One iteration of `while: (offset <= byte_count)` takes ONE PHYSICAL LINE, or a construct that spans lines and is
  measured first: a raw comment block (`lm_p0_scan_raw_comment_block`), a block string
  (`lm_p0_scan_block_string_event`), a standalone MIX run, a disabled block (`%`, `lm_p0_validate_disabled_block`),
  a multi-line bracket group (`lm_p0_parse_group` -> a nested document by `lm_p0_parse_nested`, 1914).
- An event is applied by `lm_p0_stream_apply_event` (5221) -> `lm_p0_stream_apply_item_event` (5050) ->
  `lm_p0_parse_item_fields_into` -> the field loop `lm_p0_parse_fields_until_with_layout` (3473–4447).
- Texts are pointers into `document\source`; `event\offset := text - source`.

## 4. What reads forward without a bound (the look-ahead of one step)

Every one of them takes `(text, byte_count, index)` and reads up to `byte_count` when it finds no end:
`lm_p0_find_layout_line_end_from`, `lm_p0_skip_fence_block_unchecked`, `lm_p0_match_block_string_fence_line`,
`lm_p0_match_raw_comment_fence_line`, `lm_p0_skip_bounded`, `lm_p0_skip_exact`, `lm_p0_scan_brace_mark_unchecked`,
`lm_p0_scan_quoted`, `lm_p0_scan_c_char`, `lm_p0_scan_c_prefixed_quote`, `lm_p0_scan_python_string`,
`lm_p0_skip_python_string_unchecked`, `lm_p0_body_spans_lines`, `lm_p0_index_has_deeper_event`,
`lm_p0_scan_raw_comment_block`, `lm_p0_scan_block_string_event`, `lm_p0_validate_disabled_block`.

So the automaton is random access over one contiguous buffer. It has no point today where it asks for more input.

## 5. What the order asks of the preparatory slice, and what it leaves after the kernel

In the slice (plan, items 1–4): the contract of reading and of continuation; a direct buffer input and a sequential
Cursor input to one automaton; the state at a returned boundary (the lexical mode, the stacks of forms, indents and
bounded documents, unclosed delimiters, the place of the result, the source range); nested `[]` and `{…}` return the
ordinary tree and the exact position; the nodes of a nested Expression stay in the clean graph without evaluation;
the boundaries of a bounded MIX and the binding ranges at reading; `py.name` as one compact head; the checks on a
file, a buffer and a resumed input.

After the kernel (plan, `#mix-python-message-after-kernel`): the owner of the mutable MIX document, the reuse of
untouched nodes, the edit journal, the binding of the fifteen gates, external calls, the Python runtime.

## 6. Open before the design

1. The exact rule that makes a step restartable: which iterations of the stream loop change nothing before the
   first apply, and which change the tree while a line is parsed (a group whose closer is not in the input yet).
2. The way a token survives a change of the buffer: the lazy text and its patch slot (898), used today for nested
   documents; whether it can serve a window that moves.
3. The coordinates: `event\offset` and `span\offset` are differences from `document\source`; with a window they need
   the place of the window in the root source (the draft, section 6).
4. `py.name`: how a compact head with a dot is read today (`lm_p0_head_split`, `lm_p0_split_base`), and how `c.*`
   is recognised (`lm_p0_head_is_call`); the grammar rule `LMX_grammar.ru.md#foreign`; the gates
   `include_languages/python/API.md`.
5. The square branch: where `[` is read today (`lm_p0_index_content`, 2345) and what it returns; the future
   subparser owns `]` and returns the exact position (the plan `#square-bracket-receiver-20261128`).
