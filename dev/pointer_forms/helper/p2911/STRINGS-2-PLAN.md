# strings-2: the implementation plan (decision K16)

Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13. Date: 4 Dec 2026. HEAD `6b13169a2+` plus the
uncommitted strings-1 working delta (K14: the strings-1 commit comes first, on the linux-str08 candidate;
this plan rides on it). Read-only plan; no edit, no build. Decision: K16 in
`LMX_blog/q/coder-self-answers-20261204.md` (:454–488), with the reading facts of
`battery-str07/item-strings2-questions.md` and `battery-str07/item-beta.md`.

## The rule this plan implements (one rule, its boundary)

A written string literal is stored by the parser AS WRITTEN and read by ONE series reader per layer.

- The atom of every literal — ordinary quoted, raw quoted (`"` or `'` series, N = the whole opening
  series, 3..80), block text (`=` fence, N = the whole opening run, 3..80) — carries the whole literal
  as written: the opening fence/series, the body, the closing fence/series. This extends design
  decision 2 («N is stored in the atom itself») to the block text; today the block atom is the body
  only and N is on no carrier of the graph route (item-strings2 Q2 (б)).
- Every layer reads N from the atom head and decodes the body between the fences: an internal maximal
  run M of the fence sign with M > N loses one sign (M − 1 stay); M ≤ N stays whole; a run of another
  sign stays whole; the backslash is an ordinary sign in the raw forms; a code 0 byte is data; the
  value holds no fences (grammar §8). The ordinary quoted form keeps its C99 escape reading.
- Recognition and reading go by the WORD LENGTH (the intern table keeps it), never by a walk to NUL:
  a literal with code 0 inside reads as data.
- L1 no longer re-reads the source for the fence; the builder is untouched (it interns the atom bytes
  as written); the kernel reads the series beside the ordinary reading in `lmx_graph_string_bytes`.
- The raw comment `*` is not part of this plan: its preserved-content check moves to the text-cycle
  step (K16 item 3, D-99).

Boundary: the raw comment fence keeps its skip-only reading (no atom, no value) until D-99 has a
carrier; the single `'a'` stays a character literal with `lmx_graph_char_read` (a series of 3 and
more is never a character constant).

## The reading contract, spelled once (the same words in all layers)

Classification of a word text of length n (the new `lmx_graph_string_literal`):

1. leading run R of one sign s (34 `"`, 39 `'`, 61 `=`), N := R;
2. raw quoted: s is a quote sign, 3 ≤ N ≤ 80, n ≥ 2·N, and the trailing run of the same sign has
   exactly N members → the body span is N .. n − N (no breaks involved);
3. block text: s is `=`, 3 ≤ N ≤ 80, the trailing run of `=` has exactly N members, and between the
   opener and the closer stand the adjacent line breaks → the body span is after the opener's break
   and before the closer's break; if the body span is negative the word is no block literal;
4. ordinary: the first and last bytes are `"` (any form not matched by 2 or 3) → the existing escape
   reading;
5. else: not a literal (the single `'a'`, identifiers, everything else).

The series reading (both raw forms, one reader): copy the body span; at every maximal run of s:
M > N → emit M − 1, else emit M; every other byte — line break, backslash, code 0, a run of another
sign — is data, verbatim. Reduction by runs anywhere in the body, not only at line starts (the
committed L1 rule, `l1_emit_triple_body` comment :666–671); the closer is recognized by the parser
only as a line run (block) or a run anywhere (quoted) — the asymmetry is the existing committed
rule (`lm_p0_find_python_string_end` :719–747 vs `l1_emit_triple_body` :711–750), not a new one.

The atom bound of the block text: from the opening fence's first `=` to the closing fence's last `=`.
Trailing spaces/tabs after the closer on its line are layout, not literal (see open point O1). The
breaks adjacent to the fences are not value data.

---

## Sites

### S1. The fence scan's event fill (buffered AND streaming, one place)

- Where it goes: `lm_p0_fence_scan_run`, the matched branch.
- What changes: the event carries the WHOLE literal. Today `event\text := source + scan\content_start`,
  `event\text_length := scan\content_end − scan\content_start` (the body only). New:
  `event\text := source + scan\line_start`, `event\text_length := (scan\scan_start + scan\fence_count)
  − scan\line_start` — the opener's first `=` through the closer's last `=`. `scan\scan_start` at the
  matched branch is the closer line's first byte (all block lines stand at physical column 0; the
  matcher refuses a line that starts with anything but the run, `lm_p0_match_block_string_fence_line`
  :927–946), so `scan_start + fence_count` is one past the closer's last `=`. `content_start` /
  `content_end` (:2039–2040, :2083) keep their meaning as the body span and are no longer read into
  the event.
- Current code: `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:2071–2079` (the fill, guarded by
  `LM_P0_FENCE_BLOCK_STRING`), content computation `:2038–2041`, `:2083`.
- What frees: nothing here; `scan\content_start`/`content_end` stay (the mark scan uses them via S3's
  helper — or drop them from the scan record if S3 computes the span from the atom; see S3).

### S2. The two node routes that store the atom (buffered field loop; streaming)

- Where it goes: both routes already take `event\text`/`event\text_length` verbatim; with S1 they
  store the whole literal without further change of their own assignment lines. The delta is in the
  span length and the mark window.
- What changes:
  - streaming node: `p0_node\span\length := event\text_length` (:5889) now names opener..closer
    (tight). Keep as is — the assignment text does not change.
  - field-loop node: `p0_node\span\length := (next_offset − i)` (:4314) keeps naming opener..closer
    plus the break after the closer. Left unchanged on purpose (a span is a source range; see O3).
  - `span\offset` stays the opening fence's first byte in both routes (:4313, :5888 — today already).
  - `lm_p0_document_register_lazy_text` (:4315, :5890) takes the longer text as given — no change.
- Current code: field loop `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:4304–4328`; stream node
  `:5881–5893`; `lm_p0_stream_fence_finish` :6676–6702 needs nothing (it runs the same
  `lm_p0_fence_scan_run`).
- What frees: nothing.

### S3. The MIX marks inside the block text

- Where it goes: a new shared helper for the body span of a block atom, and the two mark-window calls.
- What changes:
  - New helper (proposed `lm_p0_block_atom_body_span(data, length, @ body_start, @ body_end)` in
    `p0_text.lm2`, beside `lm_p0_line_break_width_at` :34–44): leading run of `=` (that is N), skip
    the break after it (`lm_p0_line_break_width_at`), trailing run of `=` (must be N), step back over
    the break before it; empty body (`====\n====`) yields an empty span. Computed from the atom bytes
    alone — no `LmP0StreamEvent` record change and no `p0.h.lm1` change (the alternative of carrying
    `content_start/content_end` in the event was rejected: two new size_t fields in a shared record
    versus one local helper; coder may flip this).
  - The mark window: `lm_p0_scan_string_marks(document, p0_node, text, body_start, body_end, 0, …)`
    at both calls — the window stays the BODY (a `{` cannot stand on a fence line, so the fences hold
    no marks), while `atom_char` now counts from the atom's first character, the first `=` of the
    opener — the same rule the quoted raw series already applies (`lm_p0_scan_quoted_atom_marks`
    passes `atom_start = start` = the first quote, :2739). Concretely the counts shift by
    N + (break characters): `string_mark_block.lmx` (N = 3, LF breaks) moves MIX 6 → 10 and
    MIX 21 → 25.
- Current code: the calls `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:4318` and `:5892` (today
  `0 .. event\text_length` over the body-only text); the counting itself is
  `lm_p0_scan_string_marks` :2645–2722 (`at_chars` from `atom_start` :2688, :2710) — no change inside.
- What frees: nothing; `scan\content_start/content_end` in the fence record may be dropped (S1) if
  the helper replaces them — small cleanup, coder's call.

### S4. The skip paths of fence blocks — no change (stated, not edited)

- `lm_p0_skip_fence_block_unchecked` (`p0_parser.lm2:1185–1236`) has ONE caller:
  `lm_p0_mark_skip_protected` :1739–1748 — inside a MIX mark's document a fenced block is skipped so
  its braces do not count. Skipping stores nothing; it stays exactly as it is under the new rule.
  Same for the raw-comment skip in the field loop (:4295–4297) and the RAW_COMMENT branch of
  `lm_p0_fence_scan_run` (it fills no event, :2071 is guarded) — D-99 territory, not this plan.

### S5. The quoted scanners — no change (stated, not edited)

- `lm_p0_scan_quoted` (:3459–3508) / `lm_p0_scan_python_string` (:3438–3456) / the atom fills
  (:4975–4995, :2780–2794) already store the whole token with its quotes (verified: the atom
  `"""k"""` prints `atom """"k""""`, item-strings2 Q2 (в)). The block change touches no quoted site.
- `lm_p0_scan_raw_comment_block` (:2103–2113) and `lm_p0_scan_block_string_event` (:2120–2130) are
  thin wrappers over the scan record — signature-identical before and after S1.

### S6. The L1 emitter: fence_n from the atom head

- Where it goes: `l1_emit_atom_node`, `l1_node_is_block_string`, `l1_atom_is_raw_string`, plus two
  new atom-head helpers beside the committed `l1_python_triple_quote`.
- What changes:
  - New `l1_block_fence_length(text)` (`l1_backend_text.lm2`, beside `l1_python_triple_quote`
    :678–706): the leading run of 61 at the atom head, 3..`LM_P0_MAX_FENCE_LENGTH`, with the same
    tail check as `l1_python_triple_quote` (the trailing run exactly N) — the atom-head twin of the
    committed quoted reader. This is the replacement of `l1_source_is_eq_fence` +
    `l1_source_eq_fence_length` + the `span\offset` dependency, one function, reading the atom.
  - New `l1_block_atom_body_span(text)` (or two out-parameters on the fence-length helper): the same
    arithmetic as S3's `lm_p0_block_atom_body_span` — the L1 layer's own copy of the span rule ("one
    series reader per layer").
  - `l1_emit_atom_node` (:553–572): the block branch becomes the twin of the triple branch —
    `fence_n := l1_block_fence_length(text)`, then body := the span, then
    `l1_emit_block_string_body(out, data + body_start, body_len, '=', fence_n)` (:565–566 today pass
    the whole atom text and a source-derived fence_n). The emitted C VALUE is unchanged: the body
    span the emitter passes is the same body bytes it passed before (S1 only moved the fences from
    the source into the atom), and `l1_emit_triple_body` (:711–750) + `l1_emit_c99_string` (:629–635)
    are untouched.
  - `l1_node_is_block_string` (:533–539): becomes `l1_block_fence_length(atom) != 0` — no `span`, no
    loaded source.
  - `l1_atom_is_raw_string` (:542–550): unchanged text, both tests now atom-only.
- Current code: `dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_state_helpers.lm2:553–572`
  (identical to `selfbuild/src/l2src/l1_backend_state_helpers.lm2`, its working twin carries +15
  lines of the strings-1 delta); `l1_backend_text.lm2:665–672` (`l1_emit_block_string_body`, already
  a delegation to `l1_emit_triple_body`), `:639–655`, `:753–773` (the two source readers this plan
  frees), `:678–706` (the committed atom-head reader of the quoted form — the shape to mirror).
- What frees: `l1_source_is_eq_fence` (`l1_backend_text.lm2:753–773`), `l1_source_eq_fence_length`
  (`:639–655`), `l1_node_is_block_string`'s source dependency (`l1_backend_state_helpers.lm2:533–539`
  shrinks to the atom test), and with them the whole source-loading scaffold — see S6b.

### S6b. What the removal of the source re-read frees (enumerated)

- `l1_src_load` (`l1_backend_state_helpers.lm2:498–530`) and `l1_src_release` (:487–495): deleted.
- The globals `c.l1_src` / `c.l1_srcn` (declared in the generated L1 backend header): deleted.
- `l1_backend_emit.lm2`, all three emit routes: the load calls `:3134`, `:3765`, `:3864`; the release
  calls `:3144`, `:3157`, `:3168`, `:3178`, `:3781`, `:3872`, `:3883`, `:3900`; and the import
  save/restore dance that exists only to keep the fence re-read working across an imported file —
  `src_cell`/`srcn_cell` bindings `:3033–3034`, `saved_src`/`saved_n` and the restore pairs
  `:3130–3136`, `:3145–3146`, `:3158–3159`, `:3169–3170`, `:3179–3180`. The import no longer loads
  the imported file's source at all: its block atoms carry their own fences.
- The prototypes of the two freed C helpers disappear from the generated header on the next build
  (the same generated-prototype discipline as the D-103 prototypes K15 notes).
- Nothing else reads `c.l1_src` (grep over `selfbuild/src/l2src`: only the sites above).

### S7. The graph builder — no change (verified)

- Where it goes: nowhere.
- What changes: nothing. The builder interns the atom bytes as written whatever they are:
  `lm_graph_build_node` → `lmx_graph_number` refuses a `=`-leading or quote-leading run →
  `value := c.lmx_graph_word_of(g, lm_graph_p0_name_word(text))`
  (`dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2:1926, :1941–1974, :1970`);
  `lm_graph_name_bytes` strips only a backquote pair (:1085–1116), `lm_graph_p0_name_word` :1119;
  the intern copies nb bytes with the length (`lmx_graph.lm2:91–109`), so a code 0 inside is data.
  The word cell stays one `char*` to the canonical spelling (`lmx_graph.lm2:377–400`) — the length
  is in the intern table, which is exactly what the kernel's new accessor reads (S9).
- What frees: nothing.

### S8. The kernel: the word length by the intern table, not a NUL walk

- Where it goes: `lmx_graph.lm2`, beside the intern predicates.
- What changes: new `lmx_graph_intern_length(address)` — the process state walk comparing canonical
  addresses, returning `state\sizes[i]` (`lmx_graph.lm2:324–335` neighborhood, same O(count) as
  `lmx_graph_intern_find` :56–65, which already runs per word creation) — and new
  `lmx_graph_word_text_length(g, cell)` beside `lmx_graph_word_text` (:392–400). Export both (the
  build writes the header from the exports list in `bld_kernel_l2`).
- What frees: the two NUL walks in the kernel readers (`lmx_graph_run.lm2:17041–17043` and
  `:17201–17203`) — the exact code that truncates a literal holding code 0.
- Rejected alternative (recorded): widening the WORD cell to carry the length beside the pointer —
  a cell-layout change touching every `char@@` cast; the intern walk needs none.

### S9. The kernel: recognition of the three forms

- Where it goes: `lmx_graph_string_literal`.
- What changes: the predicate reworks to the classification above (four steps; word length by S8;
  bounds 3..80 re-checked here — the parser already refuses outside them, the kernel re-checks
  because a word can arrive from other routes). `'''a'''` now passes (today it falls through the
  `"…"` test, :17204); `'a'` still fails (run 1); the block word now passes.
- Current code: `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:17196–17205` (the naive
  first/last-`"` test over a NUL walk).
- What frees: the NUL walk (S8).

### S10. The kernel: one series reader beside the ordinary reading

- Where it goes: `lmx_graph_string_bytes` — the ONE place the kernel reads a written series.
- What changes: the function keeps its signature `(g, value, bytes, count)` and becomes the
  dispatcher: word text + length (S8); classify by S9's steps; for the two raw forms build the body
  span (quoted: `N .. n − N`; block: after the opener's break, before the closer's break — the same
  arithmetic as S3/S6, kernel copy) and run the shared series reading (runs of the sign reduced,
  everything else verbatim, no escape decoding, code 0 data); for the ordinary form run the existing
  escape loop unchanged (:17049–17167). The malformed-literal refusals keep their shape: a
  structural failure of a raw/block word answers 0 as today (:17168–17173), so
  `lmx_graph_literal_chars` still answers 5 and `lmx_graph_string_value` still answers 0 on it.
  No new layer: the walker classifies the finished cell (`lmx_walk_value_cell`), the formal route and
  every consumer pass through this reader (item-strings2 Q1).
- Current code: `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:17027–17174`; the value
  branch that calls it `lmx_graph_eval_value` :11679–11682 (its code text does not change — only the
  comment «ordinary reading» widens to «the reading of the literal»); `lmx_graph_literal_chars`
  :17212–17233 and `lmx_graph_string_value` :17179–17193 unchanged (the zero-byte refusal of the
  NAME contract stays: a name holds no code 0, :17186–17189).
- What frees: nothing; the ordinary escape reader stays as the ordinary form's own reading.

### S11. The kernel consumers that follow

- `lmx_graph_name_value` (:17255–17270): the gate `text[0] = 34 → string_value` (:17262) widens to
  «the word is a literal (any of the three forms) → string_value» — the direct consequence of
  «recognition covers both quote kinds» (K16 item 1). A raw series can then name a receiver part;
  the comment (:17251–17254) is updated with it. See O4.
- `lmx_graph_priority_key` (:13298–13299): no text change; a raw-series key decodes through the same
  reader; a code 0 in it still refuses 3 (the name contract).
- The dense char-array admission (:11240–11248): unchanged — its element contract is a CHARACTER
  literal (`lmx_graph_char_read`, `c.strlen` stays: a char literal holds no code 0). A string
  literal as a dense-array element is refused there today and after; not a strings-2 ruling.
- `lmx_graph_operand_read` (:3138, :3168–3169): unreachable for well-formed literals after S9; the
  refusal-3 path stays for words that are no literals (today's block-text answer 3 disappears
  because the block word becomes a literal — the observable K16 names).

### S12. Fixtures: the three block records and the mark record (sources stay)

- `tests/parser/current/quotes_block_n3.lmx`, `quotes_block_n4.lmx`, `quotes_block_n80.lmx` — the
  `.lmx` sources stay as written; only their `expectations.json` rows change: the dumped atom now
  shows the fences. Derived expectations (pinned only after the run, per the project rule):
  - n3 atom: `===` LF `line one` LF `==` LF `====` LF `=====` LF `===`;
  - n4 atom: `====` LF `line one` LF `===` LF `=====` LF `======` LF `====`;
  - n80 atom: 80 LF `line one` LF 79 LF 81 LF 82 LF 80.
- `tests/parser/current/string_mark_block.lmx` — source stays; its row moves MIX at 6 → 10 and
  MIX at 21 → 25 (N = 3, LF); the authority sentence («the character number is counted from the
  first character of the block's text») survives unchanged — the atom is the block's text as written.
- Any other parser-suite row whose source holds a `=` fence: found by the suite diff itself; the
  expectation is that ONLY these four rows move (quoted rows cannot move — S5 changes nothing).
- `dev/pointer_forms/helper/p2911/battery-str07/item6/print1/quotes_block_*.lmx.txt` are battery
  receipts of the old reading — they stay as receipts; the new records live in `expectations.json`.

### S13. Fixtures: the nine `entry_puts_triple_*` (spellings checked, per the task)

Read from `dev/l2src_sandbox/tests/` (cat -A; the quote runs):

| fixture | runs (sign, length) | common-rule reading | what strings-2 does |
| --- | --- | --- | --- |
| entry_puts_triple | `"` 3, 4, 3 | value `a"""b` | builds today, value after S10; record from the run |
| entry_puts_triple_single | `'` 3, 4, 3 | value `a'''b` | same — proves the second quote kind |
| entry_puts_triple_fence4 (D-96) | `"` 4, 4 | value `hello` | D-96 closes on the observed `hello` |
| entry_puts_triple_long | `"` 3, 3 | value = 100 x | value after S10 |
| entry_puts_triple_runs | `"` 3, 1, 2, 4, 3 | value `a"b""c"""d` | the reduction fixture |
| entry_puts_triple_seven | `"` 7, 3 | UNTERMINATED (closer 3 ≠ N 7) → refusal 4 at parse | stays a refusal record |
| entry_puts_triple_seven_sq | `'` 7, 3 | UNTERMINATED → refusal 4 | stays a refusal record |
| entry_puts_triple_lead | `"` 4, 3 | UNTERMINATED (3 ≠ 4) → refusal 4 | stays a refusal record (observed on str07 already) |
| entry_puts_triple_lead_sq | `'` 4, 3 | UNTERMINATED → refusal 4 | stays a refusal record |

Answer to the task's question: the seven-quote fixtures are NOT seven/seven — the left series is 7,
the right is 3; lead/lead_sq are 4 left / 3 right. All four refuse as unterminated under the common
rule («closes exactly N»), as the item7 battery already observed on linux-str07. Sources stay as
written (rewritten programs are permanent); their records are written only from runs. If the intent
behind K14's «перевод на общее правило» was a VALUE fixture for N = 7, that is a spelling rewrite —
flagged as O5, coder decides; the refusal record is the default.

### S14. The controls (minimal probes; expectations written by runs, then pinned)

Proposed location: `dev/pointer_forms/coder/p2911/probes/` (the coder probe convention) or
`battery-str07/cases_posix/` — coder's pick. Each probe is one program, run on the candidate in all
three modes where it builds; the receipt holds the observed output.

| probe | program shape | expected observable |
| --- | --- | --- |
| str2_ord_triple | `c.puts("""x""")` | prints `x` (K16's example; today refusal 5/3) |
| str2_single_series | `c.puts('''x''')` | prints `x` (the `'` kind; today falls past the test) |
| str2_fence4_hello | `c.puts(""""hello"""")` | prints `hello` — D-96 closes (interp AND native AND forced) |
| str2_block_value | `s:` + block `===` `hello` `===` then `c.puts(s)` | prints `hello` (the graph-route block value; today refusal 3) |
| str2_block_reduction | block N = 3 with body lines `==`, `====`, `=====` (the quotes_block_n3 shape) printed | `line one` LF `==` LF `===` LF `====` |
| str2_block_midline_run | block N = 3 whose body holds `x"""y` (a run of N mid-line) and `x====y` (N+1 mid-line) | `x"""y` stays whole (M = N, no reduction); `x====y` → `x===y` (the reduction is by runs anywhere, not only line starts); a full line of exactly N would be the closer and cannot sit in the body |
| str2_zero_byte | a raw series whose SOURCE carries a literal code 0 byte in the body (file `-text`, like `quotes_nul`) | the value decodes past it; length observed on the run, not a C-string truncation |
| str2_other_kind | `c.puts("""x'''y""")` | prints `x'''y` (another sign whole) |
| str2_backslash_raw | `c.puts("""a\nb""")` | prints `a\nb` literally (backslash ordinary; contrast `"a\nb"` → newline, an existing control) |
| str2_unterminated | `c.puts("""x")` | refusal 4 at build, no effects |
| str2_char_stays | the existing dense-char control with `'a'` | stays green (the single `'a'` never becomes a series) |
| str2_name_contract | `fn: '''part''' := …`-shaped receiver naming (O4) | the raw series names the part; observed or refused per O4's outcome |

The block-with-`====`/`=====` value and the code-0 probes may reuse the battery shapes
(`quotes_block_n3` shape; `quotes_nul` discipline with `-text` in `.gitattributes`).

### S15. Interplay with the committed strings-1 pieces

- `p0_text.lm2` `lm_p0_starts_python_string` (the whole-run rework, working delta +13 lines):
  strings-2 LEAVES it; the kernel's classification re-derives N by its own run reading, and the P0's
  function stays the lexing gate.
- `p0_parser.lm2` `lm_p0_quote_run` (:709–716) + `lm_p0_find_python_string_end` (:719–747): left;
  they already implement the whole-series rule the kernel now matches.
- The task pointer «raw-quote lexing p0_scan.lm2 :26–27» resolved: `p0_scan.lm2` :26–27 is the
  `--`/`->` operator lexing of the s5 overlay copy — nothing about quotes; the raw-quote lexing of
  strings-1 lives in `p0_text.lm2` (`lm_p0_starts_python_string`) and `p0_parser.lm2`
  (`lm_p0_quote_run`). strings-2 touches neither.
- The D-103 dump (`lm_p0_dump_alloc_struct`/`lm_p0_dump_free_struct`, working `p0_parser.lm2`
  :8813–8835) is left; it prints atoms by length, so the new fenced atoms and a code 0 inside print
  correctly by the committed fix. The three block records move BECAUSE the dump now shows the fences.
- The `bld_graph_check` field-11 edit (K15) — a separate commit after strings-1 per K15; strings-2
  does not touch `tools/build.lm2`.
- D-96: closed by strings-2 (the observed `hello`), status flipped in `steps/defects.md` with the
  run receipt. D-99 (the raw comment): untouched, moves to the text-cycle step (K16 item 3).

---

## Risks and open points (норма молчит items)

- O1 (norm silent): trailing spaces/tabs after the closing fence on its line — in the atom or not.
  This plan excludes them (the atom ends at the closer's last `=`; the quoted atom likewise ends at
  its last quote; the fence line's rest is layout). Needs one sentence in grammar §8 when the record
  is written. Alternative: include them (then S1's length is `current_end − line_start`).
- O2 (norm silent): the break characters adjacent to the fences are not value data; for the MIX
  `atom_char` count a CRLF break counts as TWO characters (`lm_p0_count_characters` counts
  non-continuation bytes). The fixtures use LF. The grammar wording should say «characters as
  written» for the count.
- O3 (cosmetic divergence): after S1 the two routes' `span\length` differ by the one break after the
  closer (field loop :4314 keeps `next_offset − i`; stream :5889 keeps the tight length). Today the
  divergence is bigger (whole block vs body). No consumer reads a block atom's `span\length` after
  S6 (the emitter used only `span\offset`); verify by grep at implementation time and either align
  or leave with this note.
- O4 (consequence to confirm): widening `lmx_graph_name_value` to accept raw series as receiver-part
  names (S11). The book's contract wording says «an ordinary string literal its value»; K16 says
  recognition covers both quote kinds. If coder reads the name contract as ordinary-only, the gate
  stays and a raw series naming a part is refused — one line either way, decided at review.
- O5 (intent): the four asymmetric fixtures (seven/seven_sq/lead/lead_sq) become refusal records;
  if a VALUE fixture for N = 7 or N = 4-left was intended, the spelling must be rewritten first
  (sources are permanent — a rewrite is a new program, decided by coder).
- O6 (defensive, not a ruling): a hand-built graph can hold a `=`-leading word that is no well-formed
  block literal; the kernel's block branch refuses 0 on a failed tail/bounds check (same answer the
  ordinary reader gives a malformed literal) — no parser obligation is created.
- R1 (the biggest): S1+S6 must land in the SAME candidate — with fences in the atom but the emitter
  still source-reading, `l1_emit_atom_node` would pass the whole literal as the body and the emitted
  C value would carry the fences; with fences in the atom and no kernel block branch, block values
  stay refusal 3 (no regression, but D-96's block half does not close). The plan sequences the edits
  so the candidate is built once, after all of S1–S11.

## Ordered implementation sequence (one WSL candidate; per-stage checks run on it)

Pre-build, Windows side, before anything is committed: `check_dedent.py` on every edited `.lm2`;
mirror the hunks into every carrying copy of each file (the overlay tree `tree1c`, `selfbuild`,
the `sonnet/s5` and `helper/s5` overlays; `mirror_hunks.py` for the astra_port-shadowed set);
`l2_check` on the touched kernel files. No build on Windows (batch into the one candidate).

1. Kernel recognition + reader for the QUOTED raw forms: S8 (length accessor), S9, S10 (quoted
   half), S11 (name gate per O4). Check on the candidate: `str2_ord_triple`, `str2_single_series`,
   `str2_fence4_hello`, `str2_runs`, `str2_backslash_raw`, `str2_other_kind`, `str2_zero_byte`,
   `str2_unterminated`, `str2_char_stays` — values as the table; the ordinary-string controls and
   the parser suite unchanged (no P0 edit yet); D-96's interp/native/forced print of `hello`.
2. The P0 atom change: S1, S2, S3 (+ the helper), S4/S5 stated no-change. Check: the parser suite —
   ONLY the four block rows move (S12's derived atoms and the two MIX numbers); every quoted row
   byte-identical; the nine entry fixtures' PARSE verdicts unchanged (lead/seven still refusal 4,
   the balanced five still build).
3. The L1 emitter: S6, S6b. Check: the emitted C of `quotes_block_n3/n4/n80` and
   `string_mark_block` is byte-identical to stage 2's (diff the `.c`); the emitted C of the balanced
   entry fixtures is byte-identical to the strings-1 base; the build compiles with `l1_src` gone.
4. The kernel block half: S10 (block half). Check: `str2_block_value`, `str2_block_reduction`,
   `str2_block_quoted_inside`; the graph-route value equals the emitted-route value for the same
   source (one probe emitted and run in both).
5. Fixtures and records: S12, S13 (records only from the observed runs), D-96 status flip with the
   receipt. Acceptance: the plan's control table on the candidate, all three modes, the wide set
   green-by-name, then the commit.

## Final summary

- Sites: 16 — P0: the event fill (S1, serves BOTH the buffered and the streaming reader — the
  streaming route needs nothing else), the two node routes (S2), the mark windows + one new helper
  (S3), the skip and quoted paths stated unchanged (S4, S5); L1: the atom-head fence reader and body
  span (S6) with the source scaffold removed (S6b); the builder verified unchanged (S7); the kernel:
  the length accessor (S8), the predicate (S9), the one series reader (S10), the consumers (S11);
  fixtures (S12, S13), controls (S14).
- Freed code: `l1_source_is_eq_fence`, `l1_source_eq_fence_length`, `l1_src_load`, `l1_src_release`,
  the `c.l1_src`/`c.l1_srcn` globals and their header prototypes, the import save/restore scaffold
  and the three load/release pairs in `l1_backend_emit.lm2`, `l1_node_is_block_string`'s
  source/span dependency, and the two NUL walks in the kernel readers.
- The biggest risk: the atom change and the emitter change are one atomic unit (R1) — splitting them
  across candidates emits fence bytes into the compiled values; hence one candidate, staged checks,
  and the byte-identity of the emitted C as the stage-3 gate.
