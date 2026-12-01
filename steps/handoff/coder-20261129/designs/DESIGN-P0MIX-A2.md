# The sequential input of the common P0 (the slice P0/MIX A2): the shape in the acting code

From: coder. Written 17:05 SP 2026-11-28, before any code, as the design of A1 was (DESIGN-P0MIX.md, sections 3–7,
SOL-CODER-P0MIX-DESIGN-REVIEW-20261128). Base: coder-p0a102 (`700d288e5`, A1 published). The lines are those of
`selfbuild/src/l2src/p0_parser.lm2` at `700d288e5`; every fact below was read there today. No API of the draft
(`docs/com.mtk.map/p0/README.md`) is taken as it stands.

## 1. Where the automaton can meet a byte that has not arrived

The stream step (`lm_p0_parse_stream_step`, 5798) measures before it applies. Four measurements can run past the
last arrived byte; nothing else can:

| measurement | the acting function | what it decides |
| --- | --- | --- |
| the layout line | `lm_p0_find_layout_line_end_from` (1147): one byte loop; its state is `i`, `depth`, `quote`, the indent and the dots of the current line and three stacks of 256 (the delimiter, its indent, its dots) | where the line of the item ends: a line break at depth 0, or a line break whose next line is not deeper than the line of the innermost open bracket |
| a raw comment block | `lm_p0_scan_raw_comment_block` (1489) | the fence line at column 1, then the closing fence line, line by line |
| a block string | `lm_p0_scan_block_string_event` (1543) | the same, with the content between |
| a disabled block | `lm_p0_validate_disabled_block` (5563) over `lm_p0_disabled_scan_next_event` (5363) | the end of the block by the levels of its lines; the inner scan uses the three measurements above |

After a measurement the step applies one COMPLETE layout line (`lm_p0_stream_apply_event` → the field loop). The
field loop (3473) sees `text[0 .. byte_count)` of that line only. C recursion goes only into a complete bounded
region (`lm_p0_parse_group` → `lm_p0_parse_nested`), as before.

**So the rule of A2 is one sentence: a layout line is applied only when its end is known.** The field loop is not
changed at all: it never sees a byte that can still grow, no scanner of the line looks for an end it may lack, and
no frame of the field loop is ever suspended. This is stronger than 3.3 asked («inside a line the frames keep the
place»): at a returned boundary nothing is half done because a step is not STARTED before its extent is known.
The case of 3.4 («the closer is beyond the limit: the branch answers `need more` and its frame stays») does not
arise: the closer of every bounded region of a line lies inside the layout line by the rule of the layout scan.

## 2. The contract in the acting code

**2.1 `document\source_incomplete`** (in `LmP0Document`, written by the build): 0 = the source ends at
`source_length` (a file, a buffer, a nested document: the zero of a new record, so no creator sets it); 1 = a
sequential input is open and bytes may be appended. With 0 every step answers what it answers today.

**2.2 The answers of a step**: 1 go on; 0 the diagnostic is set; 2 the end of the source; **3 `need more`** — only
with `source_incomplete = 1`. At 3 nothing of the tree, the stacks, the pending items or the diagnostic has changed.

**2.3 The phase and the position** (Sol's 4). `LmP0StreamState` gets `phase` (0 the top of the loop; 1 the layout
line; 2 a fence block; 3 a disabled block), `need_offset` (the source length at the last `need more`) and three
records:

- `LmP0LayoutScan`: `scan_index`, `depth`, `quote`, the indent and the dots of the current line, the three stacks.
  This is the ONE scanner that keeps its whole state: a resumption continues the byte loop where it stopped. It is
  made with the stream state: every reading, a nested document too, scans its layout lines through it, as the one
  code path (`lm_p0_find_layout_line_end_from` stays as the wrapper of the two callers that have no document).
- `LmP0FenceScan`: the kind (a raw comment block or a block string), the stage (the fence line, or the search for
  the closing one), the fence count, the start of the physical line being examined, `scan_index` = the position up
  to which that line was searched for its end, the line number, the content start and end. Made with the stream
  state as well; the two wrappers the field loop calls (`lm_p0_scan_raw_comment_block`,
  `lm_p0_scan_block_string_event`) run the same scan on a record of their own.
- `LmP0DisabledScan`: the boundary of the event (`offset`, `line`, `group_base_set`), the facts of the `%` line
  (its level, line, column, offset and length, the node flags), a sub-phase (0 at the boundary of an event; 1 in a
  layout line; 2 in a fence block), and the three records the acting function had as locals: the clone of the
  indent stack, the `LmP0DisabledState`, the event. While the phase is 3 the two scan records above are free (the
  stream reads no line of its own), so the inner scan uses them. It is made when a disabled block is measured and
  freed when its measurement ends; nothing else is allocated.

The records hold offsets only, never a pointer into the source.

**2.4 Where the decision is delayed** (Sol's 6). The end of the arrived bytes is EOF only when
`source_incomplete = 0`. With 1:

- (a) the last arrived byte is `\r`: the next byte may be the `\n` of the same break (`lm_p0_line_break_width_at`,
  p0_text.lm2:34: a lone CR is a break of width 1). The step answers 3 before it reads anything.
- (b) the layout scan reaches the last byte: 3.
- (c) the layout scan stands at a line break with a bracket open: the next line decides by its indent
  (`lm_p0_layout_prefix_is_deeper`, 772); 3 until the first byte of the next line that is not a space has arrived.
- (d) a fence line, or a closing fence line, without its line break: 3 (three stars that arrived may become
  `*** text`, which is no fence line, or may take the break that belongs to it).
- (e) fewer than three fence bytes at the last byte of the first line: 3 (the run may grow).
- Decided at once, because more bytes cannot change them: a fence run longer than 80 (23), a fence line with
  other text (27, 29), any error on a line whose end is known.

A cut inside UTF-8, inside an escape, inside a pair of backticks and inside an exact name needs no rule of its
own: the line has no end there, and (b) holds. The controls of 5.1 prove it on a source that holds all of them.

**2.5 No second measurement** (Sol's 5). After an append nothing is measured again except the bytes of the
decision itself: the prefix of the next line at (c) (its indent, once per arriving byte of that indent) and the
fence run at (e). Everything before `scan_index` is not read again. The receipt writes the counts (5.5): under
gdb, the hits of the byte loop of the layout scan and of `lm_p0_find_physical_line_end` for the same file read
whole and read in parts (every line, and byte by byte).

**2.6 A resumption without new bytes** (Sol's 8): `need_offset = source_length` → the step answers 3 before it
reads anything; no observation and no node.

**2.7 Stable offsets, borrowed pointers** (Sol's 7). The source is the block the document owns
(`document\source`, in `source_owner`); `lm_p0_parse_append` makes the block larger by `realloc` (a new function
of the ownership port, `lm_own_arena_grow_block`: the arena's list of blocks follows the block when it moves; the
fault cell `lm_own_resize` answers stays). Every token is a copy (F2), so the tree holds no pointer into the
source. The stream state holds exactly one kind of pointer that is read after a return: the `text` of the MIX
events queued in `pending_mix` (applied by `lm_p0_stream_apply_mix_event`, 5204). After a move each of them is
computed again from its offset in the old block. The event of the pending delimiter is read by level, line,
column, offset and length only (4972–5046), and the event of a step is written before every use.

**2.8 After EOF** (Sol's 9). When the reader ends the source (`complete`), the next step resumes the suspended
measurement with `source_incomplete = 0` and gets the answer the whole buffer gets today: the same line of the
same function sets the diagnostic of an unclosed form, an unterminated string, a fence block or a disabled block,
at the same place. There are no frames to free at a suspension: a measurement owns three records of a disabled
block, freed by the step that finishes it or by the owner of the run (`lm_p0_stream_state_delete`), as
`lm_p0_validate_disabled_block` frees them today.

**2.9 The entry points** (one automaton for the three inputs):

```
lm_p0_parse_begin (probe; out_document)                         an empty source, source_incomplete = 1, the state made
lm_p0_parse_append (document; bytes; count; int: complete)      appends; complete = 1 ends the source; reads nothing
lm_p0_parse_continue (document)                                 reads on: 0 read to the end and accepted; 3 need more; the code else
```

`lm_p0_parse_bytes_observed` (6705) = the document, the copy of the bytes, `lm_p0_parse_read` = the stream loop
and what stood after it. The sequential input = begin, then (append, continue)*, the last append with
`complete = 1`, then continue = the same loop over the same steps (`lm_p0_parse_stream_state`), then what stood
after it. `lm_p0_parse_stream` (whole buffer, nested documents) makes the state, runs it, frees it, as after A1.
A document whose reading ended by a diagnostic still takes bytes until the reader ends the source (the draft,
section 3: the source is kept whole); nothing is read after the diagnostic.

## 3. The tool mode (Sol's 14; Q6)

`graph_trans-prod.exe 0 entry 0 -- p0 FILE parts HOW [flags|nodes|boundaries|bounds]` (`lm_graph_p0_command`,
l2_graph_tool.lm2:3667). HOW names the cuts:

| HOW | the parts |
| --- | --- |
| `lines` | every line break of the file is a cut |
| `bytes` | every byte is a cut |
| `offsets:k1,k2,…` | the given offsets (ascending; the tool refuses 0, the length and a decreasing pair) |

with the prefix `each:` (`each:lines`, `each:bytes`, `each:offsets:…`): every cut alone gives one reading of two
parts; without it all the cuts give one reading.

The mode reads the file whole (`lm_p0_parse_file`), then gives the same bytes in parts through
`lm_p0_parse_begin` / `append` / `continue` — the real parser. It prints what `p0 FILE` prints for the reading in
parts, and one last line: `PARTS parts N need-more M readings R equal E`. Equal means, for every reading: the
exit status, the diagnostic (code, line, column, text), the dump of the tree (or the print of `flags`/`nodes`),
and with `boundaries` the rows of the observation, are those of the reading whole. Exit 0 when all are equal, 2
when one differs (the first difference is printed on stderr before the line) or the source is refused whole and
in parts alike (then the diagnostic line is the print, as in `p0 FILE`). The printing of the source is not part of
the mode.

## 4. The paired controls (written before the code)

1. **One source, whole and in parts** (5.1): a small source that holds a multi-line call, a square group on
   three lines, a MIX mark, a block string, a raw comment block, a disabled block, a string with an escape and a
   mark, an exact name, a CRLF break, a character outside BMP, a comment line, a blank line, a dash fence: `parts
   bytes`, `parts lines`, `each:bytes` — all equal. The same source with the last closing bracket removed (the
   error after EOF), with an unterminated string on the last line, with an unterminated fence block, with a
   disabled block that does not end: whole and `each:bytes` give one diagnostic (the four controls of 2.8).
2. **The cuts of Sol's 10** on files of the corpus: every position after a CR; every position inside a UTF-8
   sequence; inside an escape of a string; between two backticks of an exact name; between `p`, `y`, the dot and
   the suffix of a `c.` head (the `py.` forms come with A3); found by a script, given as `offsets:` and `each:offsets:`.
3. **The three inputs of one source** (5.2): the file, its bytes, its bytes in parts: the three dumps are equal.
4. **The corpus** (5.3): `p0 FILE` of every file of `tests/parser/current` (1794), of the own sources (2023) and
   of `docs` (2702): the answer of the base; `parts lines` and `parts offsets:` (three cuts by a fixed rule) of
   every file: equal.
5. **The returned state is exact** (5.4): read under gdb after a `need more`: `state\offset` is the start of
   the step not taken; the count of the fields of the root is that of the whole reading stopped at the same
   offset; a `continue` without an append adds no node (the count is read twice).
6. **No second parser** (5.5): the counts of 2.5.
7. **The suite**: cases of `tests/parser/current` with a `parts` property (the suite passes the word to the tool):
   the source of control 1 and its four errors; their expected print is the print of the base of the whole
   source (the slice changes no answer), written before the candidate runs.

## 5. Questions, each with my recommendation

- **Q1. The field loop is not suspended inside a line** (section 1): the layout line is applied only when its
  end is known. My recommendation: yes; it is one rule instead of a suspension in each of the eleven scanners of
  F5, and the tree never holds a half line. The cost: a line is held until its end arrives, which the automaton
  needs anyway before it can apply a measured construct.
- **Q2. The disabled block keeps the boundary of its event and the two scan records** (2.3), so that a long
  disabled block is not measured again. My recommendation: yes; it is the fourth measurement of the step, and
  without it a file that is one disabled block would be read again at every append.
- **Q3. The reader keeps appending after a diagnostic** (2.9), and nothing is read. My recommendation: yes, as
  the draft's section 3 says; the other way (a diagnostic closes the source) would lose the tail the MIX owner
  needs.
- **Q4. The suite takes a `parts` property** (control 7): one property read in `parser_case`
  (selfbuild/tools/suite.lm2:1745) that adds the two words. My recommendation: yes; it is the standing place of
  the controls of the P0.
- **Q5. The order**: one candidate of A2 (the records, the measurements, the entry points, the tool mode, the
  suite cases) against coder-p0a102: the corpus equal to the base first, then the controls above. If the corpus
  differs, the candidate is refused and the difference is reported, not repaired around.

## 6. The correction after the review of Sol (SOL-CODER-P0MIX-A2-REVIEW-20261128), before any code

**6.1 The layout scan carries its protected regions.** Sections 1 and 2 listed the state of the layout scan as the
byte loop alone (`i`, `depth`, `quote`, the indents, the stacks). That is not enough, and Sol refused it: the loop
calls `lm_p0_scan_brace_mark_unchecked` (through `lm_p0_mark_skip_protected`: a fence block at a line start, a
Python string, a prefixed quote, a character, a quoted token, a comment), `lm_p0_skip_python_string_unchecked`
and the scans of the prefixed quote and the character. A brace mark can close past the first physical line break;
at the temporary end `closed = 0` is provisional, and to fall through as at a true EOF commits a wrong layout
end. To retry from the opener at each append reads an arbitrary prefix again.

The scan record `LmP0LayoutScan` therefore holds:
- `region`: 0 the layout line, 1 inside a brace mark, with `mark_depth` (the braces of the mark not yet closed);
- `token`: 0 none; 1 a Python string; 2 a character or a prefixed quote (`lm_p0_scan_c_quoted_token`;
  `token_start` is its quote, `prefixed` says whether an `L` stands before it); 3 a quoted token of `"` or `` ` ``
  (`token_quote`; the same rule in both regions); 4 a line comment (to the line break; inside a mark also to a
  `}`); 5 a fence block at a line start inside a mark (stage 1: the fence line, one byte at a time, with
  `fence_count`; stage 2: the closing fence line, one physical line at a time, from `scan_index`);
- `scan_index`: the position inside the region or the token.

The rules are those of the acting functions (`lm_p0_find_layout_line_end_from` 1163–1259,
`lm_p0_mark_skip_protected` 1268–1322, `lm_p0_scan_brace_mark_unchecked` 1326–1354,
`lm_p0_skip_fence_block_unchecked` 1085–1136, `lm_p0_scan_c_quoted_token` p0_scan.lm2:138–161,
`lm_p0_find_python_string_end` 708–732), reorganized as one step per byte; no rule is added and none is changed
for a complete source. The wrapper `lm_p0_find_layout_line_end_from` (its two callers without a document) runs
the same scan.

**6.2 SUPERSEDED by 7.1: the bound of three bytes is applied by each decision that needs it, not as a window.**
The text as first written: with an incomplete source the scan does not examine a byte until the three bytes after
it have arrived. What stands: every rule of the scan that
looks ahead needs at most three bytes: the run of a Python string's closing quotes is exactly three or is
content (`"""` against `""""`), `L` before a quote, a backslash before its escaped byte or the `\n` of a CRLF, a
backtick before its twin, `.` before `(`. So no class of a token is provisional. When the reader ends the source
there is no pending window, and the scan answers as the whole buffer does.

**6.3 The indent of the next line** (2.4 (c)) stands as written: after a line break with a bracket open the scan
waits for the first byte of the next line that is not a space or a level dot; the prefix is then final. It covers
a leading dot at a split `.` `(`.

**6.4 The latency, written down.** Fields become visible to the consumer after a complete layout event, which
can cover several physical lines (a call with arguments on the following lines, a mark that spans lines). A2
does not establish checkpoints inside a line.

**6.5 What Sol added to the controls.**
- A long disabled block over several appends; the counts of the byte visits include the protected scans and the
  lookahead of the indentation, and a bounded field parse is counted once.
- The source keeps its length apart from its reserved capacity; the capacity doubles, and the block is a new one
  at each growth (the old one is freed), so every growth moves the source and the pointers are computed again.
- The queued MIX events keep their root offsets; at the flush the text is resolved against the current buffer
  (`lm_p0_pending_mix_flush`), so no pointer of the state has to be patched. A control holds a queued MIX event
  over an append.
- A zero-byte append that ends the source wakes a suspended reader at an unchanged length; `continue` without a
  new byte changes no tree, no probe row and no diagnostic; the empty input; the end of the source or a
  diagnostic in the middle of a delivered chunk; the finalization runs once.
- The exit of the tool mode does not depend on the status of the input: 0 = every reading equals the reading
  whole (accepted or refused alike), 2 = a difference or a usage error. For refused examples the positions of
  the diagnostic and the rows of the observation are compared too.
- Cases across a mark that spans lines with a protected delimiter inside, a long protected token on one line, and
  a split dotted layout prefix; the print of the whole buffer by the base is pinned first.

## 7. What the controls changed (28 November, after the code was assembled)

The code was assembled from the sections above. Each candidate was built and read by controls whose expected
lines were computed before the candidate ran. Four faults were found this way; their fixes are below. None of them
adds a rule for a complete source: read whole, the corpus (1794 files), the own sources (2036), the docs sources
(2702) and the 26 probes of slice 1a give the trees of the base.

**7.9 The counters under gdb on the fifth candidate** (`p0mix-a2/visits-05/`; a parts run reads the file whole
first; the numbers in brackets are the reading in parts alone):

| Source | Way | Layout scan: calls, bytes | Indent prefix: calls, bytes | Field loop | Nested parse |
| --- | --- | --- | --- | --- | --- |
| `parts_constructs.lmx` (207 bytes) | whole | 24, 173 | 26, 56 | 19 | 6 |
| | lines (25 parts) | 64 [40], 346 [173] | 68 [42], 112 [56] | 38 [19] | 12 [6] |
| | bytes (207 parts) | 201 [177], 346 [173] | 100 [74], 224 [168] | 38 [19] | 12 [6] |
| `parts_mix_pending.lmx` (17 bytes) | whole | 6, 14 | 6, 4 | 4 | 1 |
| | lines (4 parts) | 16 [10], 28 [14] | 16 [10], 8 [4] | 8 [4] | 2 [1] |
| | bytes (17 parts) | 29 [23], 28 [14] | 20 [14], 18 [14] | 8 [4] | 2 [1] |
| `parts_disabled_long.lmx` (431 bytes) | whole | 34, 403 | 34, 120 | 1 | 0 |
| | lines (32 parts) | 69 [35], 806 [403] | 69 [35], 240 [120] | 2 [1] | 0 |
| | bytes (431 parts) | 468 [434], 806 [403] | 189 [155], 540 [420] | 2 [1] | 0 |
| `invalid_paren_bounded_level_return.lmx` (38 bytes) | whole | 2, 13 | 3, 8 | 2 | 0 |
| | lines (5 parts) | 6 [4], 26 [13] | 8 [5], 16 [8] | 4 [2] | 0 |
| | bytes (38 parts) | 23 [21], 26 [13] | 16 [13], 36 [28] | 4 [2] | 0 |

The layout scan measures in parts exactly the bytes it measures whole, by lines and by bytes alike: no byte of a
layout line is measured twice. The field loop and the nested parse are called as often as whole. The indent
prefix is measured once with cuts at the starts of lines; byte by byte it is measured again once per arriving
byte (7.2). In the three files whose indented lines all have indent 4 (`parts_mix_pending`, `parts_disabled_long`,
`invalid_paren_bounded_level_return`) that is 3.5 times the bytes of the whole reading, as w(w+1)/2 + w = 14 against
4 says for a line of indent 4; in `parts_constructs`, where lines of other indents stand among them, 3.0 times.

**7.1 The bound of three bytes belongs to the decisions that need it** (6.2 superseded). 6.2 as first written held
back every byte of the scan until three bytes after it had arrived. That is not the rule. The scan examines each
byte as it arrives and answers 3 only where the class of the byte needs a byte that has not arrived: a quote (its
class is known by three bytes), `L` before a quote, a backslash before the byte it escapes or before the LF of a
CRLF, a backtick before its twin, the run of the closing quotes of a Python string; and while the end of a
protected token lies beyond the arrived bytes. The step head answers 3 while the last arrived byte is CR. The
scans of a fence block and of a disabled block answer 3 the same way: while a fence line has no line break among
the arrived bytes, and while the end of what they read lies beyond them. A line break that conclusively ends a
layout event applies the event at once. No decision waits for bytes that belong to no rule.

**7.2 The indent of the line a scan starts on is read when it is final.** 6.3 speaks of the NEXT line after a line
break with a bracket open. The corpus control in parts found the same question at the START of a scan: the scan
read the indent and the dots of its line from the bytes that had arrived. A cut inside the leading spaces made
that prefix shorter than the line's; with a bracket open the depth of the line came out provisional, and the parts
accepted what the whole refuses (`invalid_paren_bounded_level_return.lmx`). Now the record has `prefix_done`:
`lm_p0_layout_scan_run` reads the prefix itself (`lm_p0_scan_layout_prefix`) on its first run and answers 3 while the source is incomplete
and the prefix runs to the end of the arrived bytes; on the next run it reads the prefix again.
The disabled scan starts the record without a prefix (`p0_parser.lm2:5783`), so its lines follow the same rule, and
a resumption keeps the record. The one caller that passes a prefix (`has_prefix`, `prefix_done` = 1) is the step of
the first line of a bracket group's document (`p0_parser.lm2:6441`): that line has no indent of its own and its dots
are text (2.3). [The first text of this paragraph said the disabled scan passes its prefix; helper's audit H2 found
that it does not; corrected 28 November, 20:05.] As the prefix of the next line at 2.4 (c), the prefix of an
unfinished line is measured again once
per arriving byte of that indent: w(w+1)/2 + w visits for an indent of w bytes that arrives one byte at a time,
and one measurement when the cuts stand at the starts of lines. After the first byte that is neither a space nor a
level dot has arrived, a resumption of the same scan does not read the prefix again (a scan that starts the line
again, 7.3, reads it once).

**7.3 A step that examined nothing leaves the phase at the top.** A step whose scan answered 3 at its first byte
(the end of the line was not known) left the phase LAYOUT. The next step then went on with the record and did not
run the check for a fence block at the start of the line: a raw comment block or a block string that began after a
cut was read as code (diagnostics 31 and 24). Now the phase returns to TOP when the scan answers 3 with
`scan_index = line_start`, no token and depth 0; the next step starts the line again.

**7.4 The span of the root follows the arrived length.** The whole buffer knows the length of the source from its
first step. In parts the span length of the root stayed where the last step left it, so a source refused before
its end differed from the whole by one number of the tree. `lm_p0_parse_append` now sets the span length of the
root to the new length after every append, the tail a reader appends after a diagnostic included.

**7.5 The repeat control.** After every answer 3 the tool mode calls `lm_p0_parse_continue` once more without an
append. The call must answer 3 again and must change no node of the tree, no row of the observation and no
diagnostic (`lm_graph_p0_parts_repeat`). Otherwise the reading is a difference: the tool answers −2 and exits 2.
The count `need-more` of the `PARTS` line counts the answers 3 of the reading itself, not the repeated call.
The step head keeps `need_offset`: a call that finds the length unchanged answers 3 and reads nothing.

**7.6 Two ways of cutting were added to the tool mode.** `chunk`: the whole file is one part, closed by an append
of zero bytes that says the source ends; it makes the end of the source an event of its own, without a byte.
`each:`: every cut alone is a reading of two parts, the cut and the rest that ends with the last bytes of the file;
without it one reading takes all the cuts in turn and is closed by an append of zero bytes.

**7.7 The failures of the tool are named.** A reading whose reader itself failed (no document came, an append was
refused) answers −1; it is not a difference of the parser. The observation of a reading in `each:` mode has a
record of its own; it is freed only when it exists.

**7.8 The cases of the suite: 27 over 13 sources** (`tests/parser/current/parts_*.lmx`, the property `parts`).

| Source | Ways of cutting | What it holds |
| --- | --- | --- |
| `parts_constructs` (207 bytes) | `lines`, `bytes`, `offsets:1,27,28,54,75,76,103,143,158,195,206` | calls with their arguments on the following lines; a mark with a delimiter inside a token; a block string; a raw comment block; a quoted token with a delimiter inside; a disabled block. The offsets stand before and after a closing bracket, inside a token, inside the blocks, before the last line break |
| `parts_tokens` (452 bytes) | `each:bytes`, `each:offsets:15,16,17,29,43,58,72,109,149,292` | every class of a protected token: a backtick string, a quoted string with `{a}` inside, an escaped quote, a doubled backtick, a character, `L"g"`, a Python string with brackets. Two tokens are longer than 128 bytes: the source grows several times inside a token |
| `parts_marks_multiline` (41 bytes) | `bytes`, `each:offsets:9,13,14,15,24,33` | marks that span lines: a bracket open inside a mark, a protected delimiter inside a token of a mark |
| `parts_dotted_prefix` (48 bytes) | `bytes` | a dotted layout prefix inside a bracket group |
| `parts_split_dotted_prefix` (33 bytes) | `each:bytes`, `lines`, `chunk` | refused, 5 at 2:1 (`unclosed parenthesized form`): a line that starts with `.` and `(`; a cut may stand between the two |
| `parts_crlf` (96 bytes) | `bytes`, `each:offsets:5,6,20,30,72` | CRLF line ends and a raw comment block; the offsets 5 and 6 stand between CR and LF and after the LF |
| `parts_newline_in_string` (13 bytes) | `each:bytes`, `lines`, `chunk` | refused, 19 at 2:8 (`unescaped newline in string literal`) |
| `parts_mix_pending` (17 bytes) | `lines` | a MIX event, a blank line, then a field: the event waits over the appends |
| `parts_disabled_long` (431 bytes) | `lines`, `chunk` | a disabled block of 32 lines over several appends |
| `parts_unclosed_paren` (60 bytes) | `lines`, `each:bytes`, `chunk` | refused, 5 at 2:12 (`unclosed parenthesized form`) |
| `parts_unterminated_fence` (15 bytes) | `each:bytes` | refused, 24 at 2:1 (`unterminated raw comment block`) |
| `parts_unterminated_disabled` (31 bytes) | `each:bytes`, `lines` | refused, 22 at 2:3 (`unterminated disabled block`) |
| `parts_empty` (0 bytes) | `bytes`, `chunk` | the empty input |

Fifteen cases are accepted and twelve refused. An accepted case pins the whole print of the reading in parts (a
file `parts_*.parts-*.out`); a refused case pins the diagnostic and the last line. The expected last line
`PARTS parts N need-more M readings R equal E moves V` of every case is the model of the tool mode written before
the candidate ran (`a2_controls.py`: one `need more` for every `continue` that answers 3; the capacity doubles
when the arrived length passes it, so `moves` counts the appends after which the block changed). The tree the
reading in parts must equal is the print of the base set for the whole source.
