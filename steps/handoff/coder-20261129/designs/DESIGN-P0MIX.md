# The resumable input of the common P0 for Cursor/MIX and the heads `py.*`: the delimitation and the paired controls

From: coder. Written 14:35 SP 2026-11-28, before any code, as Sol asked (SOL-CODER-P0-MIX-PYTHON-PRIORITY-20261128).
Sources: the plan `next_core_tasks_v3.md#p0-mix-python-priority-20261128`; the draft `docs/com.mtk.map/p0/README.md`;
the grammar `LMX_grammar.ru.md#foreign`; the gates `include_languages/python/API.md`. The facts are measured on the
acting P0 (Graph `d95ca7d6` of coder-p108, the same P0 as the base); the details are in `DESIGN-P0MIX-facts.md`.
Nothing of the draft's API is taken as it stands: the names below are the names of the acting code.

## 1. The facts the design stands on

- **F1. One buffer, absolute indexes.** `document\source` is one owned buffer; every scanner takes
  `(text, byte_count, index)` and reads up to `byte_count` when it finds no end. No point of the automaton asks for
  more input today.
- **F2. Every token is a copy.** `lm_p0_new_text` (p0_parser.lm2:913) goes through `lm_own_arena_add_lazy_edge`
  (p0_own.lm2:226–238), which copies the bytes at once; `lm_own_tree_cut` (240) does nothing. No text of the tree
  points into the source. The source buffer may move or grow without a patch of the tree.
- **F3. The stream loop.** `lm_p0_parse_stream` (5675) takes one step per iteration of `while: (offset <= byte_count)`:
  one physical line, or a construct measured first and applied after (a raw comment block, a block string, a
  standalone MIX run, a disabled block). Its state is ten locals: `offset`, `line`, `indent_stack`, `stack`, `pending`,
  `pending_mix`, `event`, `has_last_physical_level`, `group_base_set`, `last_physical_level`.
- **F4. The field loop is an explicit machine.** `lm_p0_parse_fields_until_with_layout` (3473–4447) keeps its frames
  on a parse stack (`lm_p0_field_parse_loop_push`) with five continuations: HEADLESS_GROUP, RETURNED_BODY,
  COLON_FRAME_BODY, BOUNDED_STRUCTURE, COMPACT_FRAME_BODY. The C recursion goes only into a COMPLETE bounded region:
  `lm_p0_parse_group` (1989) -> `lm_p0_parse_nested` (1914) -> `lm_p0_parse_stream` over
  `close_index - open_index - 1` bytes of a nested document; the closer is known before the run starts.
- **F5. Where a step looks for an end it may not have.** At the level of the stream: the raw comment block, the block
  string, the disabled block, the end of the layout line. Inside the field loop: `lm_p0_find_matching_paren` (3 uses),
  `lm_p0_find_matching_bracket` (2), `lm_p0_body_spans_lines` (3), `lm_p0_append_compact_atom_pieces` (3, with
  `lm_p0_index_content`), `lm_p0_scan_string_marks`, `lm_p0_scan_quoted_atom_marks`, `lm_p0_scan_raw_comment_block`,
  `lm_p0_scan_block_string_event`, `lm_p0_scan_head`, `lm_p0_require_quoted_token_boundary`, `lm_p0_scan_suffix_run`.
- **F6. The square branch today.** `[` is met while the compact pieces are read; the closer is found by a scan; the
  content goes to the field loop on one line (`lm_p0_parse_fields_until` with INDEX_SUFFIX) or to a nested document
  when it spans lines (`lm_p0_parse_group`); the loop continues at `close_index + 1`. This is the single branch the
  future subparser replaces.
- **F7. The heads today** (`p1-01/p0mix_py_probes.py`, one form per file):

| source | the acting P0 |
| --- | --- |
| `x: py.call(1 2)`, `py.a.b(1)`, `py.unknown()`, `py.call[1 2]`, `x: py.call`, `py.call: x 1`, `f(py.call(1))` | refused: 6 at the dot, `unexpected dot before a designator; write .(expression)op for depth` |
| `x: py .call(1)` | refused: 6 at 1:7 (the dot after the space) |
| `x: py.(1)` | refused: 6 `depth decorator without an operation designator` |
| `x: py(1)` | accepted: the frame `py` |
| `x: a.b(1)` | refused: 6 at the dot |
| ``x: `py.call`(1 2)``, ``x: `c.a.b`(1)`` | accepted: the exact name keeps its bytes |
| `x: c.f(1)`, `c.sizeof(int)`, `c.a.b(1)`, `x: c.f`, `c.f: x 1` | accepted: `c.` with all its dots is one atom or head |

The rule of `c.` is in the scanner: `lm_p0_starts_c_surface_atom` (p0_scan.lm2:183), `lm_p0_scan_c_surface_atom`
(191: to the top boundary), `lm_p0_scan_c_surface_piece` (214), used at p0_parser.lm2:2930, 3093, 3260.

## 2. The delimitation

| what | the preparatory slice (before the kernel) | after the kernel | not touched |
| --- | --- | --- | --- |
| the reading of the source | one contract: the bytes read so far and whether the source ends there; a file, a buffer and a sequential input feed one automaton | the MIX owner as the reader: pages, a window that moves to the right and drops its left part | the grammar of the P0 |
| the continuation | the exact state at a returned boundary: the stream state and the frames of the line in progress | a checkpoint BEFORE an edit, the choice of the checkpoint, the reuse of untouched nodes | — |
| nested `[]` and `{…}` | the ordinary tree and the exact next position; `need more` keeps the frames | — | a second parser, a special grouper |
| the clean graph | every node of a nested Expression is kept, nothing is evaluated | publication to subscribers | the builder's semantics |
| MIX | the boundaries of a bounded MIX and the binding ranges are given at reading, in root bytes | Var, Tag, the anchor scanner of the MIX document, child documents under the owner | the MIX analyzer (anchors.lmx) |
| coordinates | byte offset, the scalar of the source token and the displayed position are three different things; the first two are kept apart in the slice | the mapping to the displayed text by the decoder | — |
| `py.name` | one compact head token with ordinary LMX arguments; syntax checks without the Python runtime | the fifteen gates at the preparation of a call, the refusal of `py.unknown` there, providers, workers, the runtime | `c.*` |
| edits | nothing | the journal, revisions, ACK, the dirty ranges, the stale tree of a refused candidate | — |

The sequential input of the slice READS FORWARD ONLY: the source grows at its right end, as the first reading of a
new document does (the draft, section 3). A change of bytes already read, and the left edge of the window, are the
work after the kernel. So the slice needs no patch of the tree when the source grows (F2) and no new coordinate.

## 3. The contract

**3.1 Reading.** The automaton reads `[0, limit)` of the source, `limit = document\source_length`, and knows one new
fact: `document\source_complete`. A file and a buffer set it to 1 (today's behaviour). A sequential input appends
bytes to `document\source` with `source_complete = 0` and sets it to 1 at its end. Every scanner stays as it is. The
one new answer: a scan that reaches `limit` without the end it looks for answers `need more` when
`source_complete = 0`, and the unclosed form of today when it is 1.

**3.2 The continuation state.** A record in the header the build writes holds what are the ten locals of F3, and
what is in progress: the event of the line being applied (its offset, length, level and flags) and the parse stack of
the field loop (F4). The text pointers of a frame are derived again from its offset when the source has grown.

**3.3 The returned boundary.** The automaton returns between steps: the top of the stream loop, and every point
where a step measured its extent and found it beyond the limit. At a returned boundary nothing is half done: a
measured construct is applied after its extent is known (F3), and inside a line the frames keep the place.

**3.4 Nested `[]` and `{…}`.** They return what they return today: the ordinary tree and the next position
(`close_index + 1`, or the end of the nested document). New: when the closer is beyond the limit, the branch answers
`need more` and its frame stays on the parse stack. The subparser of the square slice takes the body of this branch;
its contract is fixed here by the paired controls, not by a new interface.

**3.5 The clean graph.** The builder reads the tree as it does today. The control is the dump of the graph of a full
parse and of a resumed one: the same lines; and under gdb no evaluation is met while the graph is built from a
nested Expression.

**3.6 MIX and coordinates.** The marks and their spans are recorded as today (`lm_p0_record_mix_mark`,
`lm_p0_record_string_mark`): in root bytes and in scalars of the source token. The control compares them between a
full and a resumed parse. The displayed position is not computed in the slice (the draft, section 6).

**3.7 `py.name`.** SUPERSEDED by section 8 (the author's clarification of `6d06661ab`): `py.*` is read by the
boundaries of the outer surface `c.*`, with every dot of the target kept; there is no rule of exactly one identifier
and no refusal at a second dot.

## 4. The order inside the slice

- **A1. The state and the step, buffer only.** The record of 3.2; `lm_p0_parse_stream` creates the initial state and
  runs the steps to the end; no reader sets `source_complete = 0` yet. The control is the whole corpus: every answer
  of every file is the answer of the base.
- **A2. The sequential input.** `source_complete`; `need more` at the places of F5; the frames of 3.2; the tool
  command that drives a file in parts and compares (5.1).
- **A3. `py.name`.** Independent of A1 and A2; small.
- **A4. The controls at the graph and the MIX ranges** (3.5, 3.6) on the sources of the corpus that hold them.

A1 first because it changes no answer and makes the state visible; A2 is the step with a risk, and it is measured
against A1.

## 5. The paired controls

**5.1 The same source, whole and in parts.** For a source S and split offsets k1 < k2 < …: the whole parse of S, and
the parse of S given as `[0,k1)`, `[k1,k2)`, … with `source_complete = 1` at the end. Equal: the tree (the dump of
`p0 FILE`), the next position after every step (the sum of the parts is the whole length), the diagnostic (code, line,
column, text) or its absence, the final state. The classes of k: every line boundary of a file under 200 lines; before
and after a short body (`end:` on the next line), inside a block string, inside a raw comment, inside an exact name,
before the closer of a nested document (`(`, `[`, `{` on separate lines), before the closer of a string with a mark,
at the first byte and at the last.

**5.2 The three inputs of one source.** A file (`lm_p0_parse_file_observed`), its bytes (`lm_p0_parse_bytes`) and the
same bytes given in parts: the three dumps are equal.

**5.3 The corpus.** A1 and A2 must leave every answer of `tests/parser/current` (1794 files), of the own sources (2023)
and of `docs` (2672) as the base gives it: the standing checks of a slice.

**5.4 The returned state is exact.** After a `need more` the state is read: the offset is the start of the step not
taken, or the offset of the line in progress with its frames; nothing of the tree changes between the return and the
resumption (the count of the nodes of the tree is the same before and after the resumption up to the same offset).

**5.5 No second parser.** One function reads a byte of the source for the tree: the counters of the scanners show
that the bytes read in parts are not more than the bytes read whole, plus the part of a step that was measured and
not taken (the count is written in the receipt, not hidden).

**5.6 The graph.** The dump of the graph built from the whole tree and from the tree in parts: equal; no evaluation.

**5.7 `py.name`.** The forms of the table of F7 and of the plan: `py.call(1 2)` is one head with two arguments; the
exact name; the break by a space; the extra dot; `a.b`; `c.*` as today; `py.unknown` is a head. The trees of `c.*` and
of every form without `py` are the trees of the base.

## 6. Questions, each with my recommendation

- **Q1. The sequential input reads forward only in this slice** (section 2); a change of bytes already read and the
  left edge of the window wait for the kernel. My recommendation: yes. The alternative, a window that moves in both
  directions now, needs the patch of coordinates and the checkpoints of an edit before there is an owner to hold them.
- **Q2. `document\source_complete` and `need more` in the acting scanners** (3.1), with the frames kept (3.2). My
  recommendation: yes. The other way, a pure measurement of a whole line before it is applied, reads the line twice,
  which the square slice set out to remove.
- **Q3. A1 goes first, alone, with the corpus as its only control.** My recommendation: yes; it is published as its
  own small set or kept with A2, as you say.
- **Q4. `py.call` without arguments** (`x: py.call`): is it a head without a call, or not a gate? Today `x: c.f` is an
  atom `c.f`. My recommendation: a token `py.call` in any position where the rule of `c.` is asked, a head when it is
  followed by `(`; whether it names a gate is for the preparation of the call.
- **Q5. `py.a.b`: the token is `py.a`, and the dot after it is refused by the acting rule 6** (as `x: py .call` is
  today). My recommendation: yes; the grammar says that a second dot does not form a gate, and the acting refusal
  already stands at that dot.
- **Q6. The tool command for the parts** (`p0 FILE parts k1 k2 …`, with the comparison inside the tool) is added to
  the `p0` family of the graph tool. My recommendation: yes; a check by the production P0 needs a way to give it parts.

## 7. The answer of Sol (SOL-CODER-P0MIX-DESIGN-REVIEW-20261128, 14:20 SP)

The delimitation and the order A1 -> A2 -> A3 -> A4 are taken. The decisions, as they bind the code:

1. A1 may be accepted and published on its own when the file and buffer inputs, the trees, the diagnostics and the
   boundary registers coincide with the base.
2. Q1: yes. The input is append-only in this slice.
3. Q2: yes. One automaton with `need more`.
4. The state keeps the PHASE and the POSITION of the prefix of a token or a form already read. If needed, start with
   ONE scanner that proves it.
5. The whole prefix accumulated is not measured again after every append.
6. The end of the bytes that arrived is not EOF: the decision is delayed while the next byte can change the token,
   the closing or the indent.
7. The offsets are stable; after a reallocation the borrowed pointers are computed again.
8. A resumption without new bytes adds no observation and no node.
9. The errors of an unclosed token and the freeing of the frames after EOF is established are compared with the
   ordinary input.
10. The cuts of the tests: between CR and LF; inside a UTF-8 sequence; inside an escape and a pair of backticks;
   between `p`, `y`, the dot and the suffix; byte by byte for a small input.
11. What is compared is the observed state and the source ranges, never addresses of two arenas.
12. Q4: one token `py.name` by the common lexical rule; in `x: py.call` it stays a token without an implicit call;
   before `(` and `:` the ordinary rules of a head and of a Frame apply. It is not an inheritance of the capabilities of
   the deep raw `c.*`, and `py` is not admitted in a role closed to an ordinary LMX head.
13. Q5: yes. The second dot of `py.a.b` is a structural refusal at that dot; `py.unknown()` is an ordinary head until
   the late admission. The coordinates and the behaviour of the exact names, of `c.*` and of `a.b` are compared.
14. Q6: yes. The addressed mode of the check `p0 FILE parts` goes through the real parser; the printing of the
   source is a separate matter.
15. A2 is not called a full incremental editing: the source map of the display, the checkpoint before an edit and the
   publication into the owner come after.

## 8. The revision of A3 (the author's clarification, `6d06661ab`; Sol, SOL-CODER-PY-DIRECT-REVISION-20261128)

The decisions of section 7 about exactly one suffix (12) and about the refusal at a second dot (13) are TAKEN BACK
for A3. The rule now is the grammar `LMX_grammar.ru.md#foreign` as revised, and the plan item 3: for `py.*` reuse the
boundaries of the outer surface `c.*` in the common P0.

- In L3 and L2 the prefix `py.` hands an access to the namespace of the chosen Python session. The common P0 reads
  the solid spelling by the same boundaries as `c.*`: in `py.math.sqrt(9)` it keeps the head `py.math.sqrt`, its
  source range and the ordinary LMX group of the arguments. A dot inside the target stays. A space ends the token.
- The exact name `` `py.abs` `` is an LMX identifier by §5. The rule for an arbitrary head `a.b` stays.
- After the parse the name is resolved in the namespace of the chosen session by the rules of Python; for an
  accessible name the prefix is enough, whether the name was known at the translation or not. No registry of gates.
  `installPython`, `openPython` and `closePython` are ordinary LMX receivers.
- The admission of the P0 does not depend on a list of known Python names. The head and its arguments are checked
  before any Python is opened.
- The boundary of A1 and A2 (the state and the return) does not change.

**The code of A3 by this rule.** The rule of the C surface is asked at five places: `lm_p0_starts_c_surface_atom`
(p0_scan.lm2:183), `lm_p0_scan_c_surface_atom` (191, from `start + 2U` to the top boundary), `lm_p0_scan_c_surface_piece`
(214), `lm_p0_scan_compact_atom_piece` (233), and in the parser at 2930, 3093 and 3260. The change: the predicate
knows two prefixes, `c.` and `py.`, and the two scanners start after the length of the prefix they met. Nothing is
distinguished by the prefix beyond its spelling.

**The control of A3, written before the code** (`p1-01/p0mix_py_pairs.py`, `p1-01/p0mix/py-pairs-base.out`). Every
form is a PAIR: the same source with `c.` and with `py.`. The demand of the candidate of A3: the tree of the py form is
the tree of the c form with `py.` in place of `c.`, or one refusal at the same place with the same words (the column
may move by the one byte of the longer prefix).

| pair | the c form today | the py form today | A3 |
| --- | --- | --- | --- |
| `py.abs(-7)`, `py.math.factorial(6)`, `py.score(21)`, `py.open(path)`, `py.os.path.join(1 2)`, `py.a.b(1)`, `py.c.f(1)`, `py.buf[i](1)` | the head with every dot, the arguments as atoms | refused: 6 at the dot | the head with every dot |
| `x: py.abs` | the atom `c.abs` | refused | the atom `py.abs` |
| `py.abs: x 1` | the head `c.abs`, two fields | refused at 1:3 | the head `py.abs`, two fields |
| `py.abs[1 2]`, `f(py.abs(1))`, `a py.abs(-7) b`, `(py.abs(1); py.abs(2))`, `py.abs(1) # a comment`, `py.FILE@: p` | as the c form | refused | as the c form |
| `py .abs(-7)` (a space after the prefix) | refused: 6 at the dot, column 7 | refused: 6 at the dot, column 8 | one refusal, the column moved by one |
| `y: py\f(1)` (a path step) | the head `c.\f` | the head `py.\f` | as today |
| `py..` and `py..(1)` (a tail that is one dot) | the atom `c..`, the head `c..` | `py`, `.`, `.`; refused `depth decorator without an operation designator` | the atom `py..`, the head `py..` (a non-empty tail) |
| the EMPTY tail: `x: py.`, `x: py.(1)`, `x: py. (1)`, `x: (py.; a)`, `py.: x 1`, `x: py.[1]` | accepted today: the atom `c.`, the head `c.`, the atom `c.[1]` | `py`, `.` as separate atoms; refused `depth decorator without an operation designator` | REFUSED for both prefixes by one common structural check, at the place after the prefix (section 9) |

The forms without a pair stay as today: `` `py.abs`(-7) `` (the exact name), `a.b(1)` (refused), `pyx.abs(1)`
(refused: not a prefix), `c.py.f(1)` (the head `c.py.f`), `py(1)` (the frame `py`); `py.c.f(1)` becomes the head
`py.c.f`.

Today (26 pairs): 2 have one reading (the space after the prefix; the path step); 16 py forms are refused at the dot;
the 6 pairs of the empty tail and the 2 pairs of the dot tail differ.

## 9. The answer on the empty tail (Sol, SOL-CODER-P0MIX-A3-EMPTY-TAIL-20261128)

The paired EBNF (`9018c7d4b`, `LMX_grammar.ru.md:1055–1056`) sets
`foreign_head ::= ("c." | "py.") compact_foreign_tail` and a NONEMPTY foreign spelling. So:

1. An empty tail before EOF, a space or `(` (and the other boundaries of §23) is refused by the COMMON structural
   check, with positions, for `c.` and for `py.` alike. No refusal only for `py`.
2. The acting reading of `x: c.` (the atom `c.`, the head `c.`) is a measured deviation from the norm; it is
   recorded as such and is not copied into the new branch.
3. With the append-only input of A2 a fragment that is still missing gives `need more` first; the refusal stands only
   when the next byte is known or the source is complete.
4. The full source bytes and the ordinary groups are kept. An unknown NON-EMPTY name is a refusal of the resolution in
   its environment later, not of the P0.
5. For A3: the c/py pairs are compared, and this deliberate shift of `c.` with an empty tail is classified apart.

## 10. The code of A3 as written (coder, 28 November, 20:36 SP; reported to Sol with the publication)

By sections 8 and 9; no rule is added and none is changed beyond them.

- **`p0_scan.lm2`.** `lm_p0_surface_prefix_length(text, end, start)` answers 2 for `c.`, 3 for `py.`, 0 for none.
  `lm_p0_starts_c_surface_atom` is true when the length is not 0. The two scanners (`lm_p0_scan_c_surface_atom`,
  `lm_p0_scan_c_surface_piece`) begin after the length of the prefix they met. `lm_p0_surface_tail_is_empty(text, end,
  start)` is true when the end, a line break or a top boundary of the surface stands right after the prefix, or when an
  index bracket does (`x: c.[1]`, the last pair of the empty tail).
- **`p0_parser.lm2`.** One refusal, `lm_p0_surface_tail_refused`: diagnostic 6 at the place after the prefix, the message
  `surface head without a name after its prefix`. It is asked at the two places where a surface head becomes a node:
  `lm_p0_compact_piece` (every atom piece) and `lm_p0_scan_head` (every head). `lm_p0_find_colon` and
  `lm_p0_dot_ends_piece` go on skipping and protecting the prefix; they build nothing.
- **Encodings decided by coder** (one observable, one encoding; reported, not asked): the code 6 is the family of the
  structural refusals of a form; the message names no prefix, so both forms print the same words; the position is the
  first byte after the prefix (at the end of the source: the column past its last byte).
- **The pair h10 moves from the table of section 8.** `x: c. .abs(-7)`: the atom `c.` with its empty tail is met before
  the dot form behind it. After A3 both forms are refused by the empty tail at 1:6 and 1:7 (the table of section 8
  said: one refusal at the dot, columns 7 and 8). It is still one refusal with the column moved by one.
- **The build.** `scan_names` of `tools/build.lm2`: 6 to 8 (the two new names of the scanner module).
- **The controls, written before the candidate ran** (`a3_controls.py`, `a3_pairs_expected.py`): 34 cases of the suite
  over 21 sources and 11 prints (the tree of a py form is the print of the base for the c form with the prefix
  replaced; 13 of them read in parts by the model of A2); the expected output of the paired control (26 pairs with one
  reading; 6 alone forms); the text scan `a3_predict.py` naming the files the two shifts can touch (a `py.` form the
  base refuses; a prefix with an empty tail) so that `a3_same_tree.py` refuses any other difference of the corpus read
  whole.
- **Not covered by A3:** what the hosted frontend answers to a `py.` head. The frontend knows the C door by its
  spelling (`lm_compiler_c_stmt_door`: the bytes `c` and `.`), so a `py.` head is not a C call; its lowering has no
  rule for it until the Python gateway. `a3_hosted_probe.py` translates five small programs by both frontends and
  writes the answers side by side (section 11).

## 11. The candidates of A3 and the answers of the hosted frontend (coder, 28 November, 22:05 SP)

- **Candidate 1, `coder-p0a301` (stage `stage-p0a3-01`, receipts `p0mix-a3/a3-01/`): refused by its own suite** — 664
  cases, 19 failed. The cause is mine: the predicate of the prefix read the dot of `py.` at the second byte, so
  `x: py.abs(-7)` was still refused at the dot and `x: py.` was accepted. The predicate alone is corrected
  (`lm_p0_surface_prefix_length`); the 34 cases were written before the first candidate and are not changed.
- **The comparison of the whole tree in that run is void, and is not a receipt.** Processes of the Graph tool did not
  start (the NT status `0xC0000142`; 21:31–21:33 SP, under a load I did not name). The script of that time had no
  guard and counted two processes that did not start as one answer: of 2057 files, 1809 pairs ended with a nonzero exit
  on both sides where the corpus holds 144 refused files, so about 1665 pairs gave no reading and were counted equal;
  three files had one side that did not start and were printed as problems (read one by one they give the tree of the
  base). The comparison under `docs` of that run printed no last line, and the exit of its producer was not written.
- **Since then:** a process that did not start (an NT status, no byte on either stream) is no verdict in any
  comparison — the scripts start it once more and stop at a second failure (`NOT READ`); every line of the checks ends
  by the exit of its producer; the accepted/refused partition of a `SAME` line is read against a known healthy run
  (A2: own sources 2036 = 1894 + 142; docs 2702 = 2636 + 66).
- **Candidate 2, `coder-p0a302` (stage `stage-p0a3-02`, receipts `p0mix-a3/a3-02/`):** tool `d634b434`, frontend
  `8cb298a6`, runtime `5df9544c` / `43499c91` (the bytes of the base), Graph `ce6671d7`; every line of the checks is the
  line expected before the run. NOT PUBLISHED: a finding of my own review before the commit (the next bullet).
- **The finding and candidate 3, `coder-p0a303` (stage `stage-p0a3-03`, receipts `p0mix-a3/a3-03/`).**
  `lm_p0_surface_prefix_length` read `text[start]` before its bound; the predicate it replaced carried the bound itself,
  as every scanner of the module does, and `lm_p0_compact_piece` asks the tail without a bound of its own. Every caller
  of today stands inside the slice (the bound stands before the call in `lm_p0_find_colon`, `lm_p0_dot_ends_piece`,
  `lm_p0_scan_head`, in both loops of `lm_p0_compact_piece` and at the head of `lm_p0_scan_compact_atom_piece`), so no
  answer on any input changes. Candidate 3 adds one line at the head of the function (`start >= end_index` answers 0).
  Its lines of the checks are in the witness `steps/witnesses/p0-foreign-heads-20261128/notes.md`.
- **A receipt of the suite tools:** `parser-suite` and `parser-bounds` write into a NEW directory only (an existing
  one: exit 1 and no line of the suite). A checks script must refuse when it finds the receipts of an earlier run; the
  four such lines of one run of candidate 2 are not a reading.
- **The hosted frontend with a `py.` head (the candidate's frontend, five programs of the entry form `fn: run () int`):**
  - `x: py.abs(-7)` with `return: x` — `3:13: return value has incompatible type`;
  - `return: py.math.factorial(6)` — `2:13: unknown method`;
  - `x: py.abs` — `2:8: unsupported body` (the answer of the base to `x: py.`);
  - `x: py.` — the refusal of the P0 at `2:11` with the message of the slice (the base: `unsupported body`);
  - `return: c.abs(-7)` — exit 0, the same L1 as the base.
  The base answers the refusal of the P0 at the dot (6) to the three forms with a dot. After A3 the frontend no longer
  meets a `py.` head as a fault of the P0: it refuses it in its own lowering, with a position, without a fall. No
  program with a `py.` head translates to the end: the gateway is the work after the kernel.
