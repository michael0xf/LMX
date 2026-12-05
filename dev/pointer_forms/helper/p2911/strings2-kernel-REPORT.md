# strings-2, the kernel stage — report

Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13. Date: 5 Dec 2026. File:
`dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2` (the only carrier of the run module in the
dev overlays; it was byte-identical to `build2/opus-lw/stand-scratch/src/l2src/lmx_graph_run.lm2`
before this stage, so the working delta of this file is exactly this stage: 117 insertions,
14 deletions). S8 (`lmx_graph_intern_length`, `lmx_graph_word_text_length` in sonnet/s5
`lmx_graph.lm2` :70-94, exported as `graph_names[172]`/`[173]` in BOTH `tools/build.lm2` carriers —
sonnet/s5 :2517-2518 and astra_port :2609-2610) was NOT redone. No commits made. No WSL builds.

## S10 — `lmx_graph_string_bytes` becomes the dispatcher (was :17021-17074, now :17021-17133)

- The header comment (:17021-17035) rewrites to the three forms and the one series reader; the
  grammar pointer moves from §6 to §8; the buffer note keeps the shape (calloc by the word length;
  for the series forms the length is the bound, the emitted count is the body length).
- The NUL walk dies (:17041-17043 of the old text); `n := c.lmx_graph_word_text_length(g, value)`
  (:17058) — the comment at :17056-17057 notes the code-0-as-data reason.
- New locals `m, head, tail, start, stop` (size_t) and `s` (int, the sign, loaded by the file's own
  int-cast style; no language word among the names).
- Classification (:17061-17072): leading run `head` of `s`, trailing run `tail`; the series branch
  takes `(s = 34 || 39 || 61) && 3 <= head <= 80 && head + head <= n && tail = head` — the same
  steps as S9, the bounds re-checked here for words from other routes (:17070-17071).
- Raw quoted (s = 34/39): body span `start = head`, `stop = n - head` (:17073-17074).
- Block (s = 61, :17075-17096): from `head` walk to the LF inclusive (no LF → structural failure,
  return 0, :17083-17084); `start = i + 1`; `stop = n - tail`; the LF immediately before the run
  start is excluded bounded (`stop > start` first), so the minimal empty body `===\n===` folds to an
  EMPTY span (S3's «empty body yields an empty span»), not a negative one; the CR rule as given: if
  the byte before is 13 and the byte before it is 10, one more step back (:17090-17091) — unbounded
  below is safe because the byte before `start` is always the opener's LF, never 13; the final
  `stop < start` guard (:17094-17095) keeps O6's refusal for a folded span.
- The ONE series reader (:17097-17124), shared by both raw forms: every maximal run of `s` in the
  body emits `m - 1` when `m > head`, else `m`; every other byte (line breaks, backslash, code 0,
  runs of another sign) verbatim; NO escape decoding, NO malformed-inner-quote refusal. Answers 1
  with the emitted count.
- The ordinary form (:17126-17133): the gate `text[0] = 34 && text[n-1] = 34` (words the series
  branch did not match), then the EXISTING C99 escape loop UNCHANGED over `1 .. n-1` with all its
  refusals (now :17134-17252, byte-identical to the old :17049-17167; `i := 1U` re-set at :17133).
- A structural failure of a raw/block word answers 0 (before any calloc for the missing-LF and
  folded-span cases) → `lmx_graph_literal_chars` still answers 5, `lmx_graph_string_value` 0.

Traced by hand on the plan's own cases: `"""x"""`→`x`; `'''x'''`→`x` (the `'` kind); raw backslash
verbatim; `"""x'''y"""`→`x'''y` (another sign whole); block `===/line one/===`→`line one`; the n3
reduction body `==`,`====`,`=====` → `==`,`===`,`====`; a mid-line `x====y` → `x===y` and `x"""y`
whole; `===\n===` → empty value; `"a\nb"` keeps its C99 newline; `'a'` refused (run 1); `======`
refused (`2*head <= n` fails); `""` and `"""` keep today's answers (ordinary; `"""` refuses in the
loop as today).

## S9 — `lmx_graph_string_literal` reworks to the three-form predicate (now :17280-17308)

- Word length by `c.lmx_graph_word_text_length` (:17294) — the second NUL walk dies.
- Leading run `head`, trailing run `tail` of the same sign `s` (:17296-17303).
- Literal 1 when `s` is 34/39/61, `3 <= head <= 80`, `head + head <= n`, `tail = head` (:17304).
- Else the ordinary fallback (the old test, by `s = 34` and the last byte) (:17307).
- The comment notes the kernel re-checks the bounds 3..80 because a word can arrive from other
  routes than the parser (:17283-17285). `'''a'''` passes now; `'a'` still fails (run 1); the block
  word passes; `n = 0` (empty or non-canonical cell) answers 0 both here and in S10.

## The eval-branch comment (now :11679-11682)

- :11680 widens «the bytes of its ordinary reading» → «the bytes of the reading of the literal».
  One line; the code text of the branch is untouched.

## Not touched (verified by the diff)

- `lmx_graph_name_value` (П3): its gate `text[0] = 34` and its quote walk stay; a raw series naming
  a receiver part is refused as today (the str2_name_contract control expectation holds).
- `lmx_graph_priority_key` (:13298 — the line number is unchanged), the dense-char admission,
  `lmx_graph_operand_read`, `lmx_graph_string_value`, `lmx_graph_literal_chars` (their header
  comments still say «ordinary reading» — left as the task listed them unchanged; a later
  comment-only pass may widen them).

## Verification

- l2_check (the accepted frontend `build2/coder-grammar-20261127/stage-p0a4-02/coder-p0a402-feh01/l2trans.exe`):
  `bash dev/leaf_writer/opus/l1/l2_check.sh build2/opus-lw/stand-scratch/src dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2`
  → `ok lmx_graph_run`, rc 0. The produced `/tmp/l2_check/lmx_graph_run.lm1` is fresh and carries
  both `c.lmx_graph_word_text_length` calls (:43830 string_bytes, :44420 string_literal) and the
  full series branch (the block walk, the bounded LF/CR exclusion, the run reduction, the calloc by
  `n + 1U`) — the block structure translated as written. Log: `l2_eternal_driver: 42 checks, 0 roots`.
- Honest caveat: `build2/opus-lw/stand-scratch/src/l2src/lmx_graph.h.lm1` does NOT yet declare
  `lmx_graph_word_text_length`/`lmx_graph_intern_length` (no build has run since S8 landed — the
  known «scratch headers lag» state). l2trans accepted the calls without the prototypes; the
  emitted C resolves against the NEXT build's generated header, where both names exist because both
  `tools/build.lm2` carriers export them. The type agreement rests on S8's definition
  `(c.LmxGraph@: g; @: cell) size_t` and my uses assigning to `size_t` locals — checked by eye, not
  by a compiler. The C compile/link and the runtime behaviour of the reader are unverifiable until
  the candidate build (no WSL builds on this task).
- Censor after EVERY edit: `awk '/[\x01-\x08\x0b\x0c\x0e-\x1f]/'` — empty all three times (the
  final run re-confirmed). check_dedent after every edit: `deep dedents: 0` all three times. No
  tabs introduced. All edit work went through the Edit tool with exact strings; no Python script
  touched the file.

## Open for the next stage

- The P0 half (S1-S3) and the L1 emitter half (S6/S6b) are not in this file; R1's sequencing (one
  candidate after all of S1-S11) still applies.
- The mirror into `tree1c`/`selfbuild` copies of `lmx_graph_run.lm2` (if the overlay tree carries
  them) is NOT done here — the task scoped this stage to the helper/s5 carrier.
