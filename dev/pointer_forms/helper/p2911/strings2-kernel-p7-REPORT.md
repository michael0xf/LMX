# strings-2, the kernel rework: the implementation report (П7, П6)

Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13. Date: 5 Dec 2026 (work of the night of 4 Dec).
Executor: helper. File: `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2` (the strings-2 overlay,
S9/S10 already in it). Discipline held: Edit with exact strings only; no builds, no commits, no WSL writes.

Coder's correction of 01:52 accepted: item П7(a) withdrawn — the `n < 2U` guard in `lmx_graph_string_bytes`
was already in place; nothing was added there. The guard the new recognition function needs for its own
`text[n - 1]` read stands inside that function (`:17047`).

## П7. One recognition function — done

### The new function `lmx_graph_literal_form`

`lmx_graph_run.lm2:17021–17111` (comment `:17021–17031`, `fn:` `:17032`), placed before its two readers.

Signature — as requested, with the out-pointers typed per the kernel's convention (in this file bare
`@:` params are read-only value params; every out-param is a typed pointer, as `char@@: bytes` /
`size_t@: count` of `lmx_graph_string_bytes` itself):

```
fn: lmx_graph_literal_form (c.LmxGraph@: g; @: value; int@: sign; size_t@: head; size_t@: start; size_t@: stop) int
```

Return: 0 no literal; 1 raw quoted series; 2 block text; 3 ordinary `"…"`; −1 a series that failed the
structure. The outputs are zeroed on entry (`:17041–17044`, the house style of `lmx_graph_code_body`).

Branch map (line numbers of the accepted l2_check state):

- `:17039` null guard: `text = 0 || sign = 0 || head = 0 || start = 0 || stop = 0` → 0.
- `:17045–17048` the word length from the intern table (`c.lmx_graph_word_text_length`), the `n < 2U`
  guard BEFORE any byte read — an n = 0 word reads nothing (the old `lmx_graph_string_literal` read
  `text[0]` and walked `text[n - 1U - tail]` with an underflowing index at n = 0; gone).
- `:17050–17057` the leading run of one sign into the local `fence`, the trailing run into the local
  `tail` (the runs are computed in locals; the out-pointers take the results at the branch exits —
  the l2trans refusal «a reference where a number is asked» on the first attempt caught the
  scalar-style use of the pointer params, fixed by this).
- `:17058` the series gate: `s ∈ {34, 39, 61} && 3 ≤ fence ≤ 80 && fence + fence ≤ n && tail = fence`.
- `:17059–17066` form 1 (s ≠ 61): `sign[0] := s`, `head[0] := fence`, body `start = fence`,
  `stop = n − fence`.
- `:17067–17103` form 2 (s = 61):
  - `:17072–17075` after the series, only spaces (32) and tabs (9) may stand;
  - `:17076–17086` the line-break width at the first byte beyond them, the notion of
    `lm_p0_line_break_width_at` (p0_text.lm2:34: CR → 2 with an LF after, else 1; LF → 1; else 0)
    computed inline — the kernel unit does not call into the parser unit;
  - `:17087–17088` width 0 → −1 (a foreign byte on the opener line, or no line break before the word
    ends);
  - `:17089–17090` `start = i + width`, `stop = n − tail`;
  - `:17094–17099` the П6 removals (below);
  - `:17100–17101` a span folded below its start → −1;
  - `:17102` form 2.
- `:17106–17108` form 3: `s = 34 && text[n − 1U] = 34` (read guarded by the n ≥ 2 held at `:17047`).
- `:17109` everything else → 0.

### The reworked predicate

`lmx_graph_string_literal`, `:17350–17360`: one call, `form = 0 || form = −1` → 0, else 1. The
duplicated head/tail scans are removed. Doc comment tail `:17348` names the П7 refusal. The callers at
`:11679` and `:13298` keep their unchanged signatures; a structurally failed `=`-series word now
answers 0 here (before: 1, with the refusal surfacing only in the reader).

### The reworked reader

`lmx_graph_string_bytes`, `:17128–17323`: null guard `:17145`, the length + `n < 2U` guard
`:17147–17151` (left in place per the 01:52 correction), then the one recognition call `:17154–17156`
(`0/−1` → 0). Form 1/2 → the series reader `:17161–17190` over `start..stop`, its body byte-for-byte
the previous stage's loop (every maximal run of s: `m > head` emits `m − 1`, else `m`; every other
byte verbatim; no escape decoding), the fence length from `head[0]`. Form 3 → the C99 escape loop
unchanged (`:17193–17322`). Removed: the reader's own head/tail scans, the inline block recognition
(the LF-only opener scan with the early `return: 0`s), and the redundant
`text[0] != 34 || text[n − 1U] != 34` guard of the ordinary branch — form 3 already implies it
(`:17191–17192` states this). The `tail` local is gone from the reader; `width` stays (the `\u` branch
uses it).

## П6. The CR fix in the block branch — done

Inside the form function, `:17094–17099`: after the trailing-run detection the line break before the
closer line is removed in two single independent `if`s — the LF (10) first, then the CR (13), each
guarded only by the bound `stop[0] > start[0]`:

```
if: stop[0] > start[0] && text[stop[0] - 1U] = (cast: (char) 10)
    stop[0] := stop[0] - 1U
---
if: stop[0] > start[0] && text[stop[0] - 1U] = (cast: (char) 13)
    stop[0] := stop[0] - 1U
---
```

The old condition (`text[stop - 1U] = 13 && text[stop - 2U] = 10`) required an LF BEFORE the CR in
byte order — in a CRLF file (CR then LF) it never matched, so the CR of the closer's break stayed in
the value; it also read `text[stop - 2U]` with a stop of 1 possible — an out-of-bounds read. Both
gone. The bound guard is required by the empty-body cases: without it `===\n===` would let the LF of
its only break be eaten, fold the span, and answer −1 instead of the empty value.

## Verification

- l2_check: `bash dev/leaf_writer/opus/l1/l2_check.sh build2/opus-lw/stand-scratch/src
  dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2` → `ok lmx_graph_run` (exit 0). First run
  failed (`:17051:5: a reference where a number is asked`, the pointer params used scalar-style in the
  run scans); fixed with the `fence`/`tail` locals; second run ok.
- Censor: `awk '/[\x01-\x08\x0b\x0c\x0e-\x1f]/{print FILENAME":"NR}' FILE` — empty, exit 0.
- Dedent: `python -I dev/leaf_writer/opus/l1/check_dedent.py FILE` — `deep dedents: 0`, exit 0.

Hand trace of the observables (against the accepted text):

| word | trace | result |
| --- | --- | --- |
| `"""x"""` | fence 3, tail 3, s = 34 → form 1, body [3,4) | `x` |
| `'''x'''` | fence 3, tail 3, s = 39 → form 1, body [3,4) | `x` |
| `"""a"""b"""` | mid-line run of 3, m = 3 not > head | `a"""b` (stays whole) |
| `"""a""""b"""` | mid-line run of 4, m = 4 > head → 3 | `a"""b` (loses one) |
| `===\n===` | opener break LF width 1, start = stop = 4, removals held off by the bound guard | form 2, empty value |
| `===\r\nA\r\n===` | opener CRLF width 2 → start 5; closer: LF `:17094` then CR `:17098` | `A`, no CR at the ends |
| `===\rA\r===` | opener single CR width 1; closer's CR removed by the second if alone | `A` |
| `===x===` | a byte beyond spaces/tabs on the opener line → −1 | not a literal, reader 0 |
| `"abc"` (as `x: "abc"`) | fence 1 < 3 → form 3 | `abc` by the escape loop |
| n = 0 word | `n < 2U` at `:17047` before any byte read | 0, no out-of-bounds |

Recorded behavior change (П7 by design): a word of fences with a broken block structure
(`===x===` and the like) was previously `lmx_graph_string_literal` = 1 with the refusal only in the
reader; now it is form −1 → the predicate answers 0 and the gate at `:11679` routes it to the
non-literal path. The spec source: the −1 form of this task package.

No builds, no commits; the scratch stage and the seed untouched.
