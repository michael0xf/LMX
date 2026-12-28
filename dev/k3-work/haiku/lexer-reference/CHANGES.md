# Lexer reference and parser random check: changes for the `#` raw-comment fence (haiku, 28 December 2026)

## 1. `lmx-dev/kernel-3/tests/lexer-reference.txt`: six lines

The samples `blank_08b_blank_inside_raw_comment`, `parts_constructs`, `parts_unterminated_fence`, `quotes_raw_n3`, `quotes_raw_n4`
and `quotes_raw_n80` have raw-comment fences `####` in `refs/opus/graph1` (kernel 231) and `****` in `main`. The list matched `main`.
Only these six lines differ from the list of `refs/opus/graph1`:

| sample | source hash (old → new) | answers hash (old → new) |
| --- | --- | --- |
| blank_08b_blank_inside_raw_comment | 86728411 → eea4ca69 | 6b7f9503 → fe63d8ef |
| parts_constructs | 08bbe991 → 56939e19 | 2e87411b → 6cc48e9f |
| parts_unterminated_fence | 6722f79c → f9fc78b8 | 5316ac42 → fa23ed98 |
| quotes_raw_n3 | 20cfa970 → 3aa663d5 | 3583ff77 → 121d0abd |
| quotes_raw_n4 | 624c9870 → 6fb1cc68 | 7fbf8acb → 3b534201 |
| quotes_raw_n80 | 55a77370 → d0dcaf44 | 639b0273 → 109b5fa9 |

**Source hash.** The FNV-1a of the file's bytes, the function the test uses. The other 1148 lines agree with the bytes of
`refs/opus/graph1` (checked for every line).

**Answers hash.** The writer `lmx-dev/redesign/sonnet/parser-port/lexer_reference.py` needs `GRAPH_TRANS_C`, the C of the former
P0 stage built from `493f3d277`. That file is not in git and no longer on disk, so the writer cannot run. The new answers come from
the kernel's own answer functions (`make_probe.py`, run with the jg1 tool). Two checks back this:
- the kernel reproduces the list's answers for the 1148 unchanged files, and
- for the six main copies (the bytes the list was written for) the kernel gives the list's source and answers hashes.
So the kernel agrees with the list on every byte set it covers. The six new answers are the kernel's answers, not an independent
run of the former P0 scanners; that regeneration is still open.

**Each change looked at.** `make_pos_probe.py` and `analyze_pos.py` compare the answers at each position of the old and the new bytes
(the bytes differ only by `*` → `#`, so positions line up). The answers differ at exactly the positions where a byte changed, and
nowhere else: 8, 8, 4, 15, 22 and 402 positions for the six samples in the order of the table (459 in all).

**Check.** `tests/lexer.lm2` unchanged, on the `refs/opus/graph1` tree with the new list, translated and run with the jg1 tool:
translate, compile and run exit 0. With the old list the same test gave exit 24 at `blank_08b_blank_inside_raw_comment`.

## 2. `lmx-dev/kernel-3/tests/parser_random.lm2`, line 29

`if: ParserService\arena_thread\start(arena thread) != 0` → `= 0`.

On `refs/opus/graph1` the parser service's `start` returns the address of the service, and 0 where it could not be made (the
graph1 comment says so). The line had the condition of the 230 kernel, where `start` returns an int status: `return: 1` on each
failure, and the result of `RunningLane\arena_schedule\start` on success, so 0 meant success there (a probe on the 230 tree printed
`start value 0`, and the test passed on 230). The change follows the new result of `start`; nothing in the kernel was changed.

On graph1 the test passes with `= 0`: 16 seeds of 84 sources, mismatches 0, `kernel parser random: PASS`.

Release note candidate: `ParserService\arena_thread\start` changed its result from an int status (230) to the service's address (graph1).

## Files

- `lmx-dev/kernel-3/tests/lexer-reference.txt`: the list with the six lines updated (mirrors the tree's path).
- `make_probe.py`, `analyze_probe.py`: the probe of the lexer answers for all files of the list; its check.
- `make_pos_probe.py`, `analyze_pos.py`: the per-position probe for the six samples; its comparison.
- `../row-run/`: `row_run.sh` (one program: prepare, translate, compile, run) and the runners used for these results.
- `../graph-judge/`: `judge_list.sh` (the list judge: one start of each tool per list), `judge_prepare_row.sh`, `tree_from_git.sh`.
