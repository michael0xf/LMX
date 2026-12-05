# battery-win-s515r2, item 3 — the `entry_puts_triple_fence4` row on the Windows hosted route

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.
FACTS ONLY — what the runs printed, with commands and exit codes. No
fixture state beyond that: no `entry_puts_triple_*` row ran on this route,
so there is nothing to compare against any row's expected text.

`tools\l2_harness.ps1` at HEAD `1bab048ac` (the file is byte-identical to
the task base `048bc3811`; `git diff --stat 048bc3811..HEAD -- tools/` is
empty), Windows PowerShell 5.1, gcc from PATH =
`C:\Qt\Tools\mingw1310_64\bin\gcc.exe`. Scope requested:
`-OnlyFixture entry_puts_triple,entry_puts_triple_fence4,
entry_puts_triple_lead,entry_puts_triple_lead_sq,entry_puts_triple_long,
entry_puts_triple_runs,entry_puts_triple_seven,entry_puts_triple_seven_sq,
entry_puts_triple_single` with `-KeepAll`. Both runs stopped at the step
that translates l2trans itself; the fixture chain (l2trans → generated L1 →
l1trans → gcc → run) never started. Nothing was adjusted.

## Run 1 — `-Translator` = the stage's feh01 l1trans.exe (sha256 `f0a0f905…`)

Command:
`powershell -NoProfile -ExecutionPolicy Bypass -File tools\l2_harness.ps1 -OutDir C:\Nyasha_Planet\LMX\build2\coder-probes\win-battery-logs\harness-d96 -Translator C:\Nyasha_Planet\LMX\build2\opus-lw\stage-win-s5-15-r2\opus-win-s5-15-r2-feh01\l1trans.exe -KeepAll -OnlyFixture <the nine stems above>`

Console (first lines): `l2_harness on 1bab048a; translator
C:\...\opus-win-s5-15-r2-feh01\l1trans.exe; gcc C:\Qt\Tools\mingw1310_64\bin\gcc.exe`
→ `l2_harness RED: l2trans itself did not build; evidence
C:\...\harness-d96`. (Run 1's console file was overwritten by run 2's
rerun; the text above is the recorded console. Run 1's translate log,
verbatim):

```
command: "C:\Nyasha_Planet\LMX\build2\opus-lw\stage-win-s5-15-r2\opus-win-s5-15-r2-feh01\l1trans.exe" l2src/l2trans.lm1 C:\Nyasha_Planet\LMX\build2\coder-probes\win-battery-logs\harness-d96\gen\l2trans.c
cwd: C:\Nyasha_Planet\LMX\build2\coder-probes\win-battery-logs\harness-d96\src
l1trans parse error 6 at 5216:29: unexpected dot before a designator; write .(expression)op for depth
exit: 1
```

The refusing text: `dev/l2src_sandbox/l2trans.lm1` line 5216 is
`        stmt: l2_e_fields[i].value`; 1-based column 29 is the dot before
`value`. The same text is at the task base `048bc3811` (the file's last
change is `89caa75cc`, an ancestor of `048bc3811`). The stage carries its
own staged copy, `feh01/l2trans.lm1`, sha256 `76b0fa7e…` — NOT
byte-identical to the worktree's (`931928f1…`) — and it has no line 5216.

## Run 2 — the pinned default `bin\l1trans.exe` (sha256 `601d350e…`, equal to `L1_PIN.txt`)

Same command without `-Translator`. Console
(`build2\coder-probes\win-battery-logs\harness-d96-console.txt`):

```
l2_harness on 1bab048a; translator C:\Nyasha_Planet\LMX\bin\l1trans.exe; gcc C:\Qt\Tools\mingw1310_64\bin\gcc.exe
l2_harness: evidence C:\Nyasha_Planet\LMX\build2\coder-probes\win-battery-logs\harness-d96
l2_harness: staged 181 files into C:\Nyasha_Planet\LMX\build2\coder-probes\win-battery-logs\harness-d96\src

l2_harness RED: l2trans itself did not build; evidence C:\Nyasha_Planet\LMX\build2\coder-probes\win-battery-logs\harness-d96
```

Translate log (`harness-d96\logs\build.l2trans.translate.log`, verbatim):

```
command: "C:\Nyasha_Planet\LMX\bin\l1trans.exe" l2src/l2trans.lm1 C:\Nyasha_Planet\LMX\build2\coder-probes\win-battery-logs\harness-d96\gen\l2trans.c
cwd: C:\Nyasha_Planet\LMX\build2\coder-probes\win-battery-logs\harness-d96\src
l1trans error: cannot read import l1src/parser.lm1
exit: 1
```

The staged root's `l1src\` (`harness-d96\src\l1src\`) contains exactly
`own.h.lm1`, `own.lm1`, `p0.h`, `p0.h.lm1`, `parser_text.lm1` — no
`parser.lm1`, no `libc_abi.lm1`. The harness stages `l1src` from
`dev/l2src_sandbox/l1src` only (its staging section); that directory lost
`parser.lm1` at `1817ad625` (Port remaining P0 parser to L2, Verified225)
and `libc_abi.lm1` at `42207dfb5` (Move265, Verified236), while
`l2trans.lm1` still predefs `l1src/parser.lm1` (line 1) and
`l1src/libc_abi.lm1` (line 2). The repository root's `l1src\` carries
`parser.lm1`; the harness never stages it.

## The predef-resolution probe (the fact behind run 2's refusal)

`probe.lm1` = two lines, `predef: "l1src/parser.lm1"` / `int: probe_x 0`,
translated by `bin\l1trans.exe` with no flags
(`build2\coder-probes\win-battery-logs\probe-predef\`):

- cwd = a directory with no `l1src` → `l1trans error: cannot read import
  l1src/parser.lm1`, exit 1.
- cwd = the repository root (`l1src/parser.lm1` present) → exit 0,
  `probe_b.c` written, 224 295 bytes.

So the predef resolves against the process cwd only; the harness's staged
root is what must carry `l1src/parser.lm1`, and it does not. (The probe
exercised the `parser.lm1` predef only; it says nothing about
`libc_abi.lm1` beyond the file also being absent from the staged l1src.)

## State

- Run 1 evidence: removed by the rerun of the same `-OutDir`; its console
  and translate log are quoted verbatim above.
- Run 2 evidence: kept, untracked —
  `build2\coder-probes\win-battery-logs\harness-d96\` (`summary.txt` is not
  written on a RED `build:l2trans` run; `logs\`, `src\` staged 181 files,
  empty `bin\`, `gen\`) and `harness-d96-console.txt`.
- For coder: two blockers, both before any fixture — (a) the stage's
  feh01 l1trans generation refuses the `x[i].field` designator form that
  `dev/l2src_sandbox/l2trans.lm1` has carried since ≤ `89caa75cc`; (b) the
  harness's staged `l1src` no longer contains `parser.lm1`/`libc_abi.lm1`
  after the L1→L2 moves that deleted them from the sandbox, while
  `l2trans.lm1` still predefs both. Recorded AS-IS; nothing adjusted.
