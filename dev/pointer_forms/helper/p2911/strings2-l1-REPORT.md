# strings-2, the L1 stage (S6, S6b + П4) — the helper's report

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.
Plan: [STRINGS-2-PLAN.md](STRINGS-2-PLAN.md) (K16). No builds, no commits, no WSL writes (linux-s5-12 in flight);
light Windows p0 runs only; Edit-tool exact strings; censor awk + `check_dedent.py` after every edit (all clean,
"deep dedents: 0", no control characters).

## The active copies (verified, then edited)

- `l1_backend_state_helpers.lm2`: `dev/leaf_writer/opus/l1/tree1c/src/l2src/` AND `selfbuild/src/l2src/` —
  byte-equal twins (cmp after each edit: EQUAL). Before the edit both were byte-equal to the
  `build2/opus-lw/strings-check/tree-win` and `tree-linux` shadows.
- `l1_backend_text.lm2`: the same twins, byte-equal (cmp: EQUAL). Before the edit both were NEWER than the
  `strings-check` shadows: the shadows carry the pre-strings-1 inline body of `l1_emit_block_string_body`
  (39 fewer lines), the dev copies carry the committed delegation to `l1_emit_triple_body`. The dev copies
  are the current truth; the shadows are an earlier stage snapshot.
- `l1_backend_emit.lm2`: **exists in `selfbuild/src/l2src/` ONLY** — the task listed a `tree1c` twin, but
  `tree1c/src/l2src/` has no `l1_backend_emit.lm2` (its last git touch is an old fable commit). One copy
  edited. (`dev/pointer_forms/helper/p2911/fix-strings/` holds a byte-equal snapshot of the same
  generation — a past task's receipt, left untouched.)

## S6 — what changed, per site (file:line per copy)

### 1. New `l1_block_fence_length` — `l1_backend_text.lm2`
Both twins: new fn at **:695-718** (inserted after `end: l1_python_triple_quote` at :676, beside it as the
plan says). The atom-head reader: the leading run of 61 (`=`), 3..`LM_P0_MAX_FENCE_LENGTH`; the tail check
reads the LAST run of the atom backwards and requires exactly N members as a run SEPARATE from the head run
(`i > n`), with a line break byte (10 or 13) after the head run and before the tail run. Returns N, or 0.

Two deviations from a literal mirror of `l1_python_triple_quote`'s loop, both principled:
- The quoted loop refuses on the FIRST inner run of exactly N that does not end the atom (a quoted closer is
  a run anywhere, so such a run cannot stand inside a quoted atom). A BLOCK body may hold mid-line runs of
  exactly N (`x===y` lines: the parser's closer is a line run, the matcher refuses a line that does not
  start with the run), so the block twin checks the TRAILING run instead — the atom bound ("from the opening
  fence's first `=` to the closing fence's last `=`") names the last run the closer.
- The break-byte checks (10/13 after the head run, 10/13 before the tail run) implement the classification's
  own condition ("between the opener and the closer stand the adjacent line breaks"); without them
  `===x===` (head 3, tail 3, no break) would classify as a block atom and emit a garbage value, while the
  norm's step 4/5 make it no literal at all.

### 2. New `l1_block_atom_body_span` — `l1_backend_text.lm2`
Both twins: new fn at **:727-760**, signature
`(const: (c.LmP0Text@: text); size_t@: out_start; size_t@: out_end) int` (0 ok / 1 refuse; out-param style of
`l1_assign_index_close`). Arithmetic per the task: skip the head run N, skip the opener's break by the byte
rule (10 = 1; 13+10 = 2; 13 alone = 1 — `lm_p0_line_break_width_at` is P0-only, the L1 layer carries its own
copy), body_start = after it; body_end = atom end − N; strip a 10 then a 13 before the closer, each guarded
by `stop > at`. Answers 1 on a degenerate atom (`at >= length`, `stop < at`).

One boundary recorded: the strips are clamped at body_start, so an EMPTY body (`===\n===`) answers the EMPTY
span. The plan states both "if the body span is negative the word is no block literal" (:43) and "empty body
(`====\n====`) yields an empty span" (S3 :104); the clamp is the reading that satisfies S3's explicit
sentence, keeps L1 equal to the P0 helper S3 specifies, and keeps an emitted empty-body block an empty C
value instead of an emit refusal. Unclamped, `===\n===` would answer span [4, 3) and `l1_emit_atom_node`
would refuse a legal program. Coder may flip this — one guard pair, marked in the comment.

### 3. `l1_node_is_block_string` — `l1_backend_state_helpers.lm2`
Both twins: rewritten at **:486-492** (new numbering) to three lines over the atom:
`c.l1_block_fence_length(source_node\as\atom) != 0`. NO span, NO loaded source, NO `c.l1_src`, no
`span\offset`; the `source_node = 0 || kind != LM_P0_NODE_ATOM` guard stays.

### 4. `l1_emit_atom_node` — `l1_backend_state_helpers.lm2`
Both twins: rewritten at **:504-527** (new numbering). The block branch is the twin of the triple branch:
`fence_n := (cast: (size_t) (c.l1_block_fence_length(text)))`; on fence_n != 0 the span comes from
`c.l1_block_atom_body_span(text, @ body_start, @ body_end)` and the value goes out through
`c.l1_emit_block_string_body(out, text\data + body_start, body_end - body_start, (cast: (char) 61), fence_n)`
— the body span, not the whole atom. `l1_emit_triple_body`, `l1_emit_c99_string`, `l1_emit_atom_c` are
untouched; the old dead special case (block + null atom text → empty body) is gone with the source dependency.

Value arithmetic on the norm's record (quotes_block_n3 atom, 30 bytes): fence 3, span [4, 26) =
`line one` LF `==` LF `====` LF `=====` → run-reduced value `line one` LF `==` LF `===` LF `====` — the body
lines with no fence bytes, exactly S14's str2_block_reduction expectation and the pre-strings-2 value of that
block. The emitted-C byte-identity diff itself is the candidate's stage-3 gate (no build here).

### S6b — the freed code list (actual ranges, original numbering)

`l1_backend_state_helpers.lm2` (BOTH twins):
- :486-495 `l1_src_release` (with its `# Original` line) — freed.
- :496-530 `l1_src_load` (with its `# Original` line and the joining blank) — freed. Diff hunk: `-486,46`.
- :534-536, :538 (the src_cell/srcn_cell bindings, the span/src null check, the
  `l1_source_is_eq_fence` call) — replaced by the atom test.

`l1_backend_text.lm2` (BOTH twins):
- :637-655 `l1_source_eq_fence_length` (with its comment) — freed. Diff hunk: `-637,20`.
- :752-773 `l1_source_is_eq_fence` (with its `# Original` line) — freed. Diff hunk: `-752,23`.

`l1_backend_emit.lm2` (selfbuild):
- :3033-3034 the `src_cell`/`srcn_cell` bindings of `l1_emit_imported`; :3036-3037 `saved_src`/`saved_n`.
- :3130-3141 the import save+load block (save, zero, `c.l1_src_load` + its failure restore).
- :3144-3146, :3157-3159, :3168-3170 (failure release+restore pairs), :3178-3180 (tail release+restore).
- `l1_translate_header`: :3765-3771 the `c.l1_src_load` block; :3773 and :3781 the `c.l1_src_release` calls.
- `l1_translate_unit`: :3864-3869 the `c.l1_src_load` block; :3872, :3883, :3892, :3900 the releases.
Net: the file went 3955 → 3908 lines. The import no longer loads the imported file's source at all.

Post-edit grep over the five active sources: `c.l1_src`, `c.l1_srcn`, `l1_src_load`, `l1_src_release`,
`l1_source_is_eq_fence`, `l1_source_eq_fence_length`, `src_cell`, `saved_src` — **0 code uses**; the only
textual mention left is the new fence-length fn's comment naming the two fns it replaces.

### The globals `c.l1_src` / `c.l1_srcn` — where they actually live, and what now must follow

They are declared in `tools/build.lm2`'s generated-header writer (the decl fputs line:
`const: @: char l1_src 0` + `size_t: l1_srcn 0` at selfbuild :7690, tree1c :7596), and the freed fns are in
the `--machine` export lists at:
- `selfbuild/tools/build.lm2` :7538-7539 (`l1_src_release`, `l1_src_load`), :7479 (`l1_source_is_eq_fence`);
- `tree1c/tools/build.lm2` :7446-7447 and :7387 (the same three);
- the astra_port shadow generation `dev/linux_bootstrap/sonnet/astra_port/tools/build.lm2` :7831-7832, :7772.

Per the plan (S15: "strings-2 does not touch tools/build.lm2") these are NOT edited in this task. Recorded
consequence for the candidate: `lm_compiler_machine_validate` (selfbuild/src/l2src/l2_frontend_core.lm2
:12495-12506) refuses with "--machine <name> names no function with a body at the unit's root" once these
three functions leave the sources — the three export entries (three generations) must leave the lists, and
the two state globals can leave the decl line, in the same follow-up step. Until then the candidate build
refuses at the validate gate, not at C.

## П4 — the four asymmetric fixtures rewritten (dev/l2src_sandbox/tests/, edited in place)

Each file keeps its three-line program shape (no description header existed to keep) and takes the anchor
line `# Rewrite (strings-2, K16 item: the plan's paragraph 3 — rewritten to test the named claim)` plus one
rule line; non-ASCII (—, §) in comments verified parseable by a p0 probe first (the .lm2 corpus had none
before; the parse accepts comment bytes — probe receipt in the session).

| fixture | old line 1 | new line 1 | value (candidate expectation) |
| --- | --- | --- | --- |
| entry_puts_triple_seven.lm2 | `c.puts("""""""x""")` | `c.puts("""""""x""""""")` | `x`, length 1 |
| entry_puts_triple_seven_sq.lm2 | `c.puts('''''''x''')` | `c.puts('''''''x''''''')` | `x`, length 1 |
| entry_puts_triple_lead.lm2 | `c.puts(""""hello""")` | `c.puts('''"x''')` | `"x`, length 2 |
| entry_puts_triple_lead_sq.lm2 | `c.puts(''''hello''')` | `c.puts("""'x""")` | `'x`, length 2 |

Adjusted seen expectations: **none inside the programs** — read each file whole: the four programs carry no
length/byte checks (only `c.puts(...)`, the exit-7 marker, `return`), so nothing else changes. The lengths
above are the candidate-run expectations recorded here for S14/S13's receipt.

Parse verification status: the Windows ready binary (newest found: stage-coder-ptrfix01, 4 Dec 13:59)
PREdates strings-1 — the old asymmetric spellings still parse on it (probe: `""""hello"""` atom 12 bytes,
old N=3 reading), so it cannot confirm the new spellings; on it the balanced N=7 forms refuse (error 4) and
the N=3 forms parse (lead atoms `'''"x'''` / `"""'x"""`, 8 bytes each). Under the COMMITTED strings-1 reader
(`lm_p0_find_python_string_end`, sonnet p0_parser.lm2 :719-747: closer = first run of exactly open_length,
open_length = the whole leading run) the balanced spellings close: seven → open 7, first exact-7 run ends
the atom. Candidate runs confirm (the task's own sequencing).

## l2_check verdicts (dev/leaf_writer/opus/l1/l2_check.sh, stage build2/opus-lw/stand-scratch/src)

- `l1_backend_state_helpers.lm2` (selfbuild copy) — **ok**
- `l1_backend_text.lm2` (selfbuild copy) — **ok**
- `l1_backend_emit.lm2` (selfbuild copy; bonus, same scratch) — **ok**

The scratch's generated headers predate the removal and still prototype the freed fns
(`l1_backend_state_helpers.h.lm1` :27-28, `l1_backend_text.h.lm1` :45) — declared-but-undefined does not
refuse the check; the next build regenerates the headers (the plan's generated-prototype discipline).

## cmp equalities

- text twins: `cmp` EQUAL (after every edit round and finally).
- state_helpers twins: `cmp` EQUAL (after every edit round and finally).
- emit: single copy (no twin exists); `dev/pointer_forms/helper/p2911/fix-strings/.../l1_backend_emit.lm2`
  was byte-equal BEFORE my edit and is now intentionally different (it is a past task's snapshot).

## Unverifiable here (honest list)

1. The emitted-C byte-identity of the block value (stage-3 gate) — needs the candidate build; arithmetic
   check above says the value is the norm's and the fences stay out.
2. The four rewritten fixtures' run verdicts — candidate runs (the task's sequencing; expectations table above).
3. The full-graph rebuild with the export lists updated — blocked by the plan's own "strings-2 does not
   touch tools/build.lm2"; the validate-gate refusal is recorded with exact lines above.
4. The kernel half (S8-S11) and the P0 atom change (S1-S3) are other stages of the plan — untouched here.
