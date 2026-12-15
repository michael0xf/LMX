# item strings-2 pre-work: the walker (Q1), the block text route (Q2), the raw comment (Q3)

Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13. Date: 4 Dec 2026. HEAD 6b13169a2+.
Sources read (paths under the repo root `C:\Nyasha_Planet\LMX`):

- kernel (interpreter): `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2` — shadow_check vs `build2/opus-lw/strings-check/tree-win`: SAME; also byte-identical to the ready binary's stage source `build2/opus-lw/stage-coder-ptrfix01/src/l2src/lmx_graph_run.lm2` (line numbers below hold for both).
- graph core: `dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2` — SAME vs tree-win (stage copy identical in the cited regions).
- builder: `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2` — SAME vs tree-win.
- helpers: `dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2` — SAME vs tree-win.
- parser: `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2` — NEWER than the tree baseline: the working copy adds `lm_p0_dump_alloc_struct` / `lm_p0_dump_free_struct` (:8813–8835, the D-103 fix of 3f12d46fa). Nothing this item cites is touched; the tree-linux copy equals tree-win.
- L1 emitter: `dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_state_helpers.lm2` — SAME vs tree-win; `l1_backend_text.lm2` (tree1c, identical to `selfbuild/src/l2src/l1_backend_text.lm2`) — NEWER than the tree baseline: `l1_emit_block_string_body` (:665) was rewritten to the series rule (one delegation to `l1_emit_triple_body`, :666–672); the tree baseline still holds the older per-line body (:666–712). `l1_node_is_block_string` (:533) and `l1_emit_atom_node` (:553) live in the SAME state file, so every line cited for them holds for both generations; the body-rule change is flagged where it matters (it changes only the emitted C value, not where fence_n comes from).
- walker: `build2/opus-lw/stage-coder-ptrfix01/src/l2src/lmx_walk_values.lm2` (the L2 source of the runtime the ready binary links; the tracked `dev/l2src_sandbox/lmx_walk_values.lm2` is far older and NOT the walker of this build — 2138 vs 8570 changed lines).

Light runs: only `p0` mode of `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe` (allowed); one probe input written outside the repo (`%TEMP%\str07-probe\block_text_probe.lm2`).

---

## Q1 — the walker: where a WORD-ACTUAL becomes `[]char`; does the walker decode?

Verdict: **the walker has no literal decoder of any kind.** No series reader, no escape reader, no `lmx_graph_word_text` call in the whole walker module. The word→`[]char` materialization happens in the KERNEL's eval layer, before the walker sees anything; the walker then only classifies the finished cell.

Chain of a word actual (graph kind 2) bound for a formal:

| факт | файл:строка | чем проверено |
|---|---|---|
| `lmx_graph_read_formal_value_in` takes the formal, and for a raw that is no form/kind-10 declaration/group it calls `lmx_graph_eval_record` | `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:9003` (fn), `:9078` (the call), `:9082` (`lmx_graph_admit_value_in`) | read; file SAME vs tree-win and vs the ready binary's stage |
| `lmx_graph_eval_record` for kind 2 first resolves the word as a binding (`lmx_graph_select_binding`); a literal word binds nothing (status 0, row 0) and falls through | `lmx_graph_run.lm2:10853` (kind = 2), `:10855` (select_binding), `:10859–10871` (no-binding fall-through) | read |
| the fall-through calls `lmx_graph_eval_value` | `lmx_graph_run.lm2:10895` | read |
| **THE decode branch**: kind 2 and `lmx_graph_string_literal` (first and last byte are `"`, `:17196`) → `lmx_graph_literal_chars` builds the owned `Array<Char>` of the ordinary reading — quotes stripped, C99 escapes decoded | `lmx_graph_run.lm2:11679–11682` (branch), `:17212` (`lmx_graph_literal_chars`), `:17027` (`lmx_graph_string_bytes`, the only escape reader: simple escapes, octal, `\x`, `\u`/`\U`; `bad → 0` at `:17166–17173`) | read; `bad` path read |
| the walker is handed only the finished cell: `lmx_walk_value_cell` classifies — leaf → `lmx_walk_leaf_take` (ABI copy), STRUCT → `LMX_TYPE_LMX` ref, ARRAY → `LMX_TYPE_DESC` ref, PRIMITIVE → `lmx_walk_value_load` | walker `build2/opus-lw/stage-coder-ptrfix01/src/l2src/lmx_walk_values.lm2:1515` (`lmx_walk_value_cell`), `:490` (`lmx_walk_leaf_take`), `:1444` (`lmx_walk_value_load`); called from `lmx_graph_run.lm2:10906` (eval_record tail) | read; grep of the walker module: 0 hits for `word_text`, quote (34), backslash-escape or series reading — its «literal» lines are numeric contextual literals only (`:976`, `:1004`, `:1180`) |
| the graph-side leaf wrapper `lmx_graph_leaf_walk_value` also decodes nothing: leaf payload kind 2 = pointer (address out), otherwise primitive/foreign by the row ABI; a word node is not a leaf here (its `lmx_graph_leaf_read` refuses 4) | `dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:2492` (stage copy `build2/opus-lw/stage-coder-ptrfix01/src/l2src/lmx_graph.lm2:2465`, region identical) | read; diff of the 66-line region between stage and sonnet/s5: empty |

The second decoder in the kernel is for CHARACTER literals, not strings: `lmx_graph_char_read` reads `'a'`-style words during a dense char-array admission (kernel `lmx_graph_run.lm2:11241–11250`; `lmx_graph_char_read` at `dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:1685`). Also kernel-only; the walker has none.

So: «where does a WORD-ACTUAL become `[]char`» — at `lmx_graph_literal_chars` (`lmx_graph_run.lm2:17212`), invoked from `lmx_graph_eval_value:11679`; the walker (`lmx_walk_value_cell:1515`, reached at `:10906`) receives an `LMX_KIND_ARRAY` cell and answers a DESC reference, nothing more. For a LEAF actual the direct walker route exists (`lmx_graph_read_formal_value_in:9031/9040/9063/9073`), but a word is never that leaf.

---

## Q2 — the block text `=` on the graph route, line by line

Premise confirmed first (the task's premise is right, with one correction): the P0 atom of a block text carries the body WITHOUT the fence and WITHOUT N — the p0 dump of a probe prints `atom "line one\n==\n====\n====="`. Correction: there is **no trailing line break** — the body ends at the last byte of the last body line (the break before the closer is excluded), see (б) row 2.

### (а) where the L1 emitter gets `fence_n`

Not from the node. The P0 node contributes only `span\offset` (the byte offset of the OPENING fence's first sign in the source file); fence_n is re-read from the source bytes.

| факт | файл:строка | чем проверено |
|---|---|---|
| the source file is kept whole in the emitter: `l1_src_load` fills `c.l1_src` / `c.l1_srcn` | `dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_state_helpers.lm2:498` | read; file SAME vs tree-win |
| `l1_node_is_block_string` = the source at `source_node\span\offset` starts an eq fence (`l1_source_is_eq_fence(c.l1_src, c.l1_srcn, span\offset)`); needs `span != 0` and the loaded source | `l1_backend_state_helpers.lm2:533–542` | read |
| fence line test: the run of `=` (61) at `off` must start at a line start (previous byte 10/13), be 3..`LM_P0_MAX_FENCE_LENGTH` long, and the rest of the line only spaces/tabs | `dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_text.lm2:753–782` (`l1_source_is_eq_fence`; tree baseline numbers — dev equals it here) | read |
| `fence_n` = `c.l1_source_eq_fence_length(src, srcn, span\offset)`: the LENGTH of that `=` run, same line-start and 3..80 bounds | `l1_backend_text.lm2:639–663` | read |
| the call chain: `l1_emit_atom_node` → text := `source_node\as\atom` (the body only) → `l1_node_is_block_string` → `fence_n := l1_source_eq_fence_length(...)` → `l1_emit_block_string_body(out, text\data, text\length, '=', fence_n)` | `l1_backend_state_helpers.lm2:553–577` (chain at :562–573) | read |
| the body emission applies the N rule and ONE C string literal goes out | dev `l1_backend_text.lm2:665–672` (`l1_emit_block_string_body` → `l1_emit_triple_body`), `:724–782` (`l1_emit_triple_body`: every maximal run M of the fence sign longer than N keeps M−1), `:629` (`l1_emit_c99_string`) | read; the tree baseline (:665–712) still has the older per-line variant — flagged in the header |

### (б) what is WRITTEN INTO THE GRAPH for a block-text literal

| факт | файл:строка | чем проверено |
|---|---|---|
| the parser builds the atom as the body only: the fence scan sets `event\text := source + content_start`, `event\text_length := content_end − content_start`, where `content_start` is the first byte after the opener's break and `content_end` is the physical end of the LAST NON-MATCHING body line (so the closer and even its preceding break are out) | `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:2071–2079` (event fill), `:2083` (`content_end := current_end`), `:2038–2039` (`content_start/content_end` set after the opener) | read + p0 run (probe: body printed without fence and without the trailing break) |
| the node is an ordinary `LM_P0_NODE_ATOM` with that text; nothing marks it as a block string | `p0_parser.lm2:4304–4325` (field-loop route; `span\offset := offset + i` = the fence's first byte, `span\length := next_offset − i` covers opener..closer), `:5864–5896` (stream route; here `span\length := event\text_length` = the body only — both routes keep `span\offset` at the fence's first byte) | read; p0 dump shows a plain atom |
| the atom's only extras are the `{}` MIX marks (`atom_node\marks`, flag `LM_P0_NODE_STRING_MARK`, `atom_char`) — no fence mark, no literal-kind mark; the node record has exactly `kind, flags, span, as, marks, atom_char` | `p0_parser.lm2:2575–2604` (`lm_p0_record_string_mark`), `:2645` (`lm_p0_scan_string_marks`, called for the block event at `:5892` and `:4318`); node record `build2/opus-lw/stage-coder-ptrfix01/src/l1src/p0.h.lm1:169–180` | read |
| the builder turns the atom into a WORD CELL of the graph, text interned AS WRITTEN: `lm_graph_build_node` → `lmx_graph_number` refuses it (no number) → `value := c.lmx_graph_word_of(g, lm_graph_p0_name_word(text))` | `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2:1926` (`lm_graph_build_node`), `:1941–1974` (the atom branch), `:1970` (word_of), `:1119` (`lm_graph_p0_name_word`), `:1085–1116` (`lm_graph_name_bytes`: only `` ` ``-quoted names are stripped; every other byte run is interned whole) | read; file SAME vs tree-win |
| the word cell: `LMX_KIND_PRIMITIVE` / `LMX_TYPE_WORD`, payload one `char*` to the canonical spelling — nothing beside it (no kind mark, no N) | `dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:6048` (`lmx_graph_word_of`), `:377` (`lmx_graph_word`), `:392` (`lmx_graph_word_text`) | read |
| the intern table copies the bytes with their length (a zero byte inside is data) — the SIZE stored is the body's byte length, never a fence N | `lmx_graph.lm2:91–107` (`lmx_graph_intern_in`: memcpy nb bytes, terminator, `state\sizes[count] := nb`), `:317` (`lmx_graph_intern`) | read |
| the graph route knows nothing of fences or raw strings at all: grep over `lmx_graph.lm2`, `l2_graph_build.lm2`, `l2_graph_emit.lm2`, kernel `lmx_graph_run.lm2` for fence/triple/raw-string handling — zero code hits | — | grep (code lines only; hits are prose) |

**No leaf kind and no mark exist for a block text**: it is one `LMX_TYPE_WORD` cell whose text is the body; N exists NOWHERE on the graph route.

### (в) raw `"""x"""` and ordinary `"x"` — stored as written?

Yes — both keep their quotes.

| факт | файл:строка | чем проверено |
|---|---|---|
| the ordinary token scan spans quote..quote (`lm_p0_scan_c_quoted_token` returns past the closing quote); the value-position scan `lm_p0_scan_head` → `lm_p0_scan_quoted` (a `"` token or a python string) advances the index past the closing series | `dev/pointer_forms/sonnet/src/l2src/p0_scan.lm2:138–161`; `p0_parser.lm2:3970` (`lm_p0_scan_head`), `:4000–4002` (quoted branch), `:3459–3512` (`lm_p0_scan_quoted`, index past the quote at :3504–3506) | read |
| the raw string scan: `lm_p0_starts_python_string` = the whole opening run of one quote sign, run >= 3 (its length IS N); `lm_p0_scan_python_string` ends at the matching closing run | `dev/leaf_writer/opus/l1/tree1c/src/l2src/p0_text.lm2:66–85` (`lm_p0_starts_python_string`); `p0_parser.lm2:709` (`lm_p0_quote_run`), `:719` (`lm_p0_find_python_string_end`), `:3438–3456` (`lm_p0_scan_python_string`) | read |
| the atom keeps the whole token: `as\atom\data := text + start`, `length := head_end − start` (quotes included), then `lm_p0_scan_quoted_atom_marks` reads the marks in the body | `p0_parser.lm2:4975–4995` (field-loop atom; marks :4994), `:2735–2748` (`lm_p0_scan_quoted_atom_marks`), `:2780–2797` (`lm_p0_append_atom_slice`, the same as-written rule on the group route) | read + p0 run: `string_raw_comment.lm2` prints `atom """"k""""` — the text is `"""k"""` with all six quotes |
| the builder interns it as written (same `:1970` word_of route); the kernel comment states the same: «the P0 gives a word whole» | `l2_graph_build.lm2:1970`; kernel `lmx_graph_run.lm2:17197` | read |

### (г) what the kernel answers TODAY when such a leaf is demanded as a value

The kind-2 branch of `lmx_graph_eval_value` (`lmx_graph_run.lm2:11604`, branch `:11679–11684`; the leaf kind-10 arm above it at `:11655–11658`):

| written value | what happens | файл:строка | чем проверено |
|---|---|---|---|
| ordinary `"x"` | `lmx_graph_string_literal` answers 1 → `lmx_graph_literal_chars` → an `Array<Char>` of the decoded bytes (a zero byte among them is data); admission of the formal receives that array | `lmx_graph_run.lm2:11679–11682`, `:17212–17233`, decode `:17027–17173` | read |
| raw `"""x"""` | `lmx_graph_string_literal` answers 1 (first/last byte is a quote — it looks at nothing else), but `lmx_graph_string_bytes` meets the inner quote at i = 1, sets `bad`, frees the buffer and answers 0 → `lmx_graph_literal_chars` answers **5** (refusal). There is NO raw-string branch anywhere in the eval | `lmx_graph_run.lm2:11679–11682`, `:17179–17188` (quote inside → bad), `:17166–17173` (0 on bad), `:17222–17224` (5 on 0) | read; grep: no triple/raw branch in the kernel |
| block text (the body word, no quotes) | `lmx_graph_string_literal` answers 0 → the word's TEXT (the body bytes) goes to `lmx_graph_operand_read` as a NAME (`lmx_graph_eval_record`'s own binding try at `:10853–10855` fails the same way first) → nothing binds → refusal **3** | `lmx_graph_run.lm2:11683–11684`, `:3138` (`lmx_graph_operand_read`), `:3168–3169` (`value = 0 → 3`) | read |

(The `lmx_graph_read_formal_value_in` route reaches this through `:9078 → :10895`; a word FORMAL, as against a `[]char` one, receives the word as written by `lmx_graph_receiver_admit`, `lmx_graph_run.lm2:17277`, kind-2 formal takes kind 2/4 — the decode never happens there.)

**Where N could live (facts, no design):** today N lives only in the source bytes at the atom's `span\offset`, and the only reader of that is the L1 EMITTER (`(а)` above) — the compiled route gets its decoded value at emit time (`l1_emit_triple_body` + `l1_emit_c99_string`, `l1_backend_text.lm2:724/:629`). The graph route has neither the source nor the span at eval time: a word cell carries one interned `char*` (`lmx_graph.lm2:6048`), the intern table keeps only the byte length (`:91–107`), and no mark/leaf-kind field exists for a literal kind. «N is in the atom itself» holds for quotes because the quote RUN is part of the atom (`lm_p0_starts_python_string` reads N from the atom, `p0_text.lm2:66`); for block text the atom is the body alone, so N is in no atom — it is either carried beside the word in the graph (no carrier exists today, (б)) or the block text keeps having no value on the graph route (today's behavior, (г)).

---

## Q3 — the raw comment `*`: no saved comment content, confirmed per layer

**(1) The P0 tree — the bytes are dropped at parse.**

| факт | файл:строка | чем проверено |
|---|---|---|
| field loop: a raw comment block is scanned and SKIPPED — `lm_p0_scan_raw_comment_block(...)` then `i := next_offset; continue`; no node is made, no field of the tree receives the bytes | `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:4294–4297` (call + skip), `:2103–2114` (`lm_p0_scan_raw_comment_block`) | read |
| stream route: the fence scan fills an EVENT only for `LM_P0_FENCE_BLOCK_STRING`; for `LM_P0_FENCE_RAW_COMMENT` the matching branch sets only `next_offset`/`next_line` and returns — no event, no text | `p0_parser.lm2:2071–2079` (event fill guarded by `scan\kind = LM_P0_FENCE_BLOCK_STRING`), `:2026–2036`/`:2027` (the RAW_COMMENT path answers next_offset/next_line only) | read |
| the raw comment's body never closes a fence line: `lm_p0_match_raw_comment_fence_line` needs a PURE star line of exactly N; `lm_p0_skip_fence_block_unchecked` walks the same way on the layout side | `p0_parser.lm2:949–962`, `:1185–1236` | read |
| `#` line comments are dropped the same way (skipped to the line break in the field scanner; trimmed by the whole-line status reader) | `p0_parser.lm2:3400–3405` (`lm_p0_skip_field_space`), `:1097–1160` (`lm_p0_trim_trailing_line_comment`) | read |
| the node record has NO comment field: `LmP0Node = { kind, flags, span, as, marks, atom_char }` — `marks` is the `{}` MIX-mark list of a STRING atom, not comments | `build2/opus-lw/stage-coder-ptrfix01/src/l1src/p0.h.lm1:169–180` | read |
| EMPIRICAL: `graph_trans-prod.exe ... -- p0 dev/pointer_forms/codex/p2911/string_raw_comment.lm2` — the dump has no comment node and no «comment text»: only `Case / int: seen 0 / run / const / @ / char / s / """k""" / if / ...` | run of the ready binary, p0 mode | run (this session) |

**(2) The graph — no comment carrier (S5-E re-verified).**

| факт | файл:строка | чем проверено |
|---|---|---|
| the builder's only input is the P0 tree (`lm_graph_build_sources` → the parse → `lm_graph_build_node`/`..._expression`/`..._sequence`); since P0 makes no comment node, nothing can carry it in | `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2:1926` and the build entry (`lm_graph_build_sources`, `build2/.../l2_graph_tool.lm2:216–253` region) | read |
| the graph's text carriers are WORD cells (`LMX_TYPE_WORD`, `lmx_graph_word`/`word_of`) and leaf rows; grep for comment-content accessors over `lmx_graph.lm2`, `l2_graph_build.lm2`, `l2_graph_emit.lm2`, `l2_graph_tool.lm2` (s5 copies): ZERO code hits — every «comment» line is prose | — | grep (code lines only) |
| the graph record and its accessors (kind, name, word_text, count, get_in, leaf_*) have no comment field or comment read | `lmx_graph.lm2:377/:392/:815` and the accessor block | read |

**(3) The consumers — none read comment bytes.**

| факт | файл:строка | чем проверено |
|---|---|---|
| kernel: grep «comment» over `lmx_graph_run.lm2` — prose and diagnostics only (`:17026`, `:17254–17265` name-contract prose about quotes); no function reads comment content | — | grep |
| the L1 emitter ignores only `LM_P0_NODE_DISABLED` / `INACTIVE` / `MIX` nodes — comment nodes do not exist to ignore | `dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_text.lm2:258–268` (`l1_node_ignored`) | read |
| the emitter's own note says the same: «the raw comment carries no value decode today (the atom travels as written …)» | `dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_text.lm2:659–663` (prose above `l1_emit_block_string_body`) | read |

**(4) The known exception, checked — it is a script heuristic, not a carrier.**

- The «comment text» mark is a SUBSTRING TEST in the check script, not in any tool: `dev/pointer_forms/codex/p2911/check_string_delimiters.py:107–111` — for the twin pair (`string_raw_comment.lm2` vs its twin without the comment, `:8` of the program is the body line `comment text`) the script searches the literal string `"comment text"` inside the `GRAPH-AFTER` block of the run log (`AFTER` regex at `:34`; the block is printed by `lmx_graph_dump_marked`, `build2/opus-lw/stage-coder-ptrfix01/src/l2src/lmx_graph.lm2:5985–6003`, called from `lm_graph_run_file`, `l2_graph_tool.lm2:216–253`) and appends the observation mark ` comment-in-graph` to the TSV row.
- The script's own docstring: «whether the printed graph carries the comment itself is recorded, not judged» (`check_string_delimiters.py:10–12`).
- `l2_graph_tool` has NO twin mode: grep «twin» over the s5 and src copies — zero hits; the twin comparison (same-graph / fields-differ / twin-not-ok) lives entirely in the script (`:104–113`).
- By code the mark cannot fire: the comment bytes exist in no P0 node (layer 1, verified empirically) and the graph dump prints graph cells only (words/leaves/structures), so no «comment text» can appear below the parser. No recorded `results.tsv` of this script exists in the repo (searched; only the script and its `__pycache__` are present) — the mark is an absence-check waiting for a first run, not evidence of a carrier.

---

## Corrections to the premises of the request

1. The block-text atom has NO trailing line break after the last body line: the scan's `content_end` is the physical end of the last non-matching line, so the break before the closer is out (`p0_parser.lm2:2083` + the p0 run). The body-with-breaks inside is otherwise as the request stated, and N is in no atom.
2. The two P0 routes differ in the node's span LENGTH (field loop: opener..closer, `:4304–4325`; stream route: opener..opener+body, `:5864–5896`), but both keep `span\offset` at the opening fence's first byte — that offset alone is what the L1 emitter reads (`(а)`), so the difference does not touch fence_n.
3. `dev/l2src_sandbox/lmx_walk_values.lm2` (the tracked walker copy) is NOT the walker of the current build; the readable current walker is the stage source `build2/opus-lw/stage-coder-ptrfix01/src/l2src/lmx_walk_values.lm2` (compiled into `opus-coder-ptrfix01-rt02/driver.c`, `lmx_walk_value_cell` there at `:130124` of the seed equivalent). The verdict of Q1 was checked against the stage copy.
