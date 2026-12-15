# The registry converter: the route facts + the walker dispatch anomaly

helper, 5 Dec 2026 — Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.
The converter unit: `build2/coder-probes/registry-converter/registry_converter.lm2`
(the step-4 plan prototype; D2 stays yours per the author's order — this is the probe
receipt, not a competing implementation).

## A. The route facts (all verified by runs)

1. A program unit's entry = `MainLetter:` + `MainLetter: m / receive: m` at column 0;
   `fn: main` does NOT run as a program entry (the letter's `send: exit(exit_code: rc;
   stdout: ""; stderr: "")` sets the success; without it the close fails «R0 closed
   without an exit Message»). The launch args = the words after `--`; `mainArgs[0]` =
   the process name; `length(m\mainArgs)` = argc.
2. l2trans: `<l2trans> 0 entry 0 -- <source.lm2> <part...> <out.lm1>` — the SOURCE FIRST,
   the parts after, the output last. A tool needs the parts `convert.lm2 primitive.lm2`
   (without them: «the program has no source table `primitive.description`» at the first
   pointer write). `--library --machine NAME` needs an fn named NAME at the root.
3. l1trans resolves predef imports against the CWD (`l2src/...` under cwd), no flag
   changes that; `--unit-root` did not affect it. Run it from a dir holding `l2src/`.
4. gcc: `-std=c99 -O0 -I <stage>/headers -Dmain=l2_generated_main -Dlmx_root_launch=...`
   (the lmxtool -D set) + link `<unit>.o driver.o l2_libc.o -lshell32 -lbcrypt`.
   Without driver.o: undefined lmx_msg_poll_escape / lmx_execution_roots_* / lmx_walk_*.
5. Forms: formals `const: (char@: name)` / bare `char@: name`; a string literal into an
   L2 fn = ONLY `(cast: (char@) "...")` (a bare literal refuses «assignment value has
   incompatible type»; const formals do not help). `@ x` = the address of a LOCAL; a
   pointer formal passes bare. Pointer arithmetic byte-steps with `+ 1U`.
6. The parser shape rule (mechanical, proven by refusals): a line-to-line indent decrease
   must be one 4-column step, EXCEPT into a `---` line (any drop lands). The drop OUT of
   a `---` is measured again (one step). A deep last line followed by a shallower
   statement needs `---` chains: one cutter per level (a-4 … b+4).
7. `---` between sibling ifs = a SEQUENTIAL separator (probe: both branch bodies ran;
   BRANCH0 then BRANCH0b). NOT an else. The explicit `else:` = the only else form.

## B. The anomaly (records per the general-rule rule: rule, expected, observed)

The converter's line-walk dispatch: 11 sibling `if:` handlers + a fallback inside
`while: p[0] != 0`. Expected: one handler per line (guards or continue), the fallback
only for unhandled lines. Observed (two independent dispatch forms — the `---`-chain
with continues, and the flat chain with `handled := 1U` guards): the handlers' outputs
AND a raw per-line copy of the whole input BOTH land in the output (8312 bytes; the
input appears verbatim exactly once, at offset 0, followed by the handlers' converted
pieces). The `handled` flag written by one sibling reads STALE (0) in the next sibling's
guard, while the same pattern across loop iterations (`saw_define := 1` read in the
tail) sticks. The trace: 54 iterations, correct `line`/`trim` per line, correct
`starts_with` results per line.

Isolated probes (all PASS, `build2/coder-probes/registry-converter/cont_probe.lm2`
history): sibling-if forward order; call-in-condition; `&&`/`||` conditions; `p[0] = N`
element reads; `continue` jumps. The divergence = the whole-dispatch shape in the walk
frames, not any component. Question for the D2 design: the local-visibility contract
across sibling walk frames (does a local written in one sibling-if read stale in the
next?), and the execution order of handler output vs the per-line fallback copy.

## C. What works end to end

The unit translates (l2trans rc 0 on stage-win-s5-15-r2 feh01), builds (gcc + driver.o
+ l2_libc.o), runs (the letter, the `--` args, the file write, the stderr summary), the
file walk + trim + dispatch conditions all correct per the trace. The remaining defect
is only the dispatch execution semantics above.
