# battery-win-s515r2, item 1 — parser-suite 556 on the win-s5-15-r2 stage (Windows)

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

`lmxtool-tool.exe 0 entry 0 -- parser-suite REPO GRAPH EXPECTATIONS OUT` on
Windows (git-bash), with REPO =
`C:\Nyasha_Planet\LMX\build2\coder-probes\win-battery-corpus` (a `cp -r` of
the worktree `tests/parser` at HEAD `1bab048ac`, `diff -rq` clean, exit 0;
the FULL tree — `current`, `imported`, `previous-l1`, `history`), GRAPH =
the win s5-15-r2 graph02 PE (`a198b95e…`), EXPECTATIONS =
REPO`\tests\parser\current\expectations.json`, OUT =
`C:\Nyasha_Planet\LMX\build2\coder-probes\win-battery-logs\item1-suite`
(untracked). Direct calls, no lock, no build.

## Result — 556 cases, 6 failed; the three resume_escaped_crlf legs PASS on Windows

- **`PARSER-SUITE 556 cases, 6 failed`** (`build2\coder-probes\win-battery-logs\item1-suite-win.log`);
  suite stderr 0 bytes; the suite dir holds 556 case dirs + `report.tsv`
  (kept here as `item1/report.tsv`, header + 556 rows, per
  battery-str11/s517 convention).
- The six, by name and entry number, all under `tests/parser/current`
  (`item1/failed-names.txt`): t236_c04_cast_bare 247 ·
  t236_i03_sizeof_bare 259 · t236_i04_const_bare 260 ·
  prefix_type_pointer_lowering 286 · prefix_type_pointer_cast 289 ·
  prefix_type_literal_count_lowering 294.
- `resume_escaped_crlf` 488/504/505 — FAILED in battery-s517 (linux s5-17,
  nine failed) — **PASS here**: `report.tsv` rows 490/506/507 say
  `passed=1`, the suite log says PASS, and the observed prints of the three
  legs are in `build2\...\item1-suite\488`, `\504`, `\505`: case 488
  prints `PARTS parts 16 need-more 16 readings 1 equal 1 moves 5`; cases
  504 and 505 print equal stdout (cmp clean) — `WAIT offset 5 line 2
  phase 1 nodes 5 … WAIT-END` then `PARTS parts 2 need-more 1 readings 1
  equal 1 moves 2`; every leg ends `l2_eternal_driver: 42 checks, 0 roots`.
- Comparison against battery-s517 (`item1/suite-log-diff-vs-s517.txt`,
  `diff --strip-trailing-cr`): the 560 PASS/FAIL case lines are the same
  except (a) six refusal lines that differ only in the case-dir path text
  (`/home/mtk/bats517/...` vs `C:/...`), (b) the three
  `resume_escaped_crlf` lines (`FAIL … 488/504/505` vs `PASS`), and (c)
  the two count lines (`556 cases, 9 failed` → `6 failed`;
  `l2_eternal_driver: exit 9` → `exit 6`). `report.tsv` differs ONLY in the
  passed flag of the same three rows — every other of the 556 rows is
  identical.
- The task's expectation "exactly the nine known refusals" is NOT met
  literally on Windows: six red here, three of the linux battery's nine
  green. Per the running correction from coder: a target-dependent answer
  is a FACT to record, not a divergence criterion — recorded above.
- Layer note (fact): item 2 of this battery shows the two graph producers
  byte-identical on all 493 corpus files × 3 p0 legs, so this difference
  sits in the SUITE-RUNNER layer — the win tool01 (`017d246e…`) vs the
  linux tool (`e3be3490…`) — in the PARTS legs of this one fixture, not in
  the parser; the plain/flags/nodes answers of the same fixture bytes agree.

## Corpus-copy note (a corrected first run)

The first suite run used REPO carrying only `tests/parser/current`: it
reported `556 cases, 11 failed` — the six above PLUS the five
`tests/parser/imported/…` rows, whose `stdout_file` goldens
(`tests/parser/previous-l1/goldens/*.stdout`) were missing from the copy.
The full-tree copy fixes exactly those five (case 132 `test3.lmx`, expected
exit 1 with diagnostic `13@26:3`, passes both ways) and leaves the 6 above.
The first run's numbers are not used anywhere.
