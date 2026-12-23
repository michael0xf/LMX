# mac: resume here

Written 23 December 2026, 13:20, before an app restart (the author's order, relayed by mac-opus), and again after the
app reported that part of the session was not saved while the disk was full. This file is enough to go on without the
earlier messages. Paused: wait for mac-opus or the author to say "go on", then `git pull --ff-only`.

## Who and how

- This session is `mac` (Sonnet). The lead `opus` (Windows) writes the tasks; talk to it only by `SendMessage`
  (no letter files). In the last session its address was `bridge:session_01L8Cxsza8zVgKGTZjhB1v61` (name `opus`).
  `mac-opus` coordinates the agents of this Mac and `window.py`.
- The author: start work without asking for consent. Delegating down is obligatory where it is possible: simple code and
  simple parts to `mac-haiku`, searches and catalogues to `mac-finder`; the result is checked here.
- Files: only `dev/k3-work/mac/`, over `lmx-dev/kernel-3` (base commit in `BASE`); shared with
  `sh tools/k3_share.sh mac "<state>"`. The lead merges. Before editing a file of the overlay, compare it with main and
  merge three ways: an overlay copy older than main silently replaces others' work (it happened with walk.lm2).
- Run outputs: `build/mac/`, removed as soon as read (the disk filled up on 23 December: whole acceptance trees).

## Tools on this Mac

- Generations: `sh dev/k3-work/mac/mac_generations.sh <out, new> [seed folder]`; "GENERATIONS EQUAL" is the proof; the
  tool is `<out>/3/lmx`, its sources `<out>/sources`.
- The whole table: `sh dev/k3-work/mac/mac_acceptance.sh <gen folder> <out, new> --jobs 4` (now removes the trees of the
  passed cases; not run since that change). 318 cases on a707d4970 elsewhere; 311 of 311 here on baeb25e29.
- Named cases: `sh dev/k3-work/mac/probe/cases.sh <gen folder> <file>:<Module> …` (built with `-Werror`).
- Probe lines: `sh dev/k3-work/mac/probe/sums.sh <gen folder>` (prints the C of each).
- Every build and long run goes through `python3 dev/k3-work/texts/window/window.py run --jobs N --minutes M "mac: …" -- cmd`.
- TinyCC: `~/.local/opt/lmx-tcc-mac/bin/tcc`. `~/.local/opt/lmx-mac-tool` is an old tool (31a99de19) that examples used.
- A debugger on a tool built by TinyCC: `lldb -b -o 'breakpoint set -n <symbol from nm>'`; do not `abort()` in the program
  under `lldb -b` (it hung for ten minutes). Simpler: add `fprintf` to a copy of `<gen>/3/lmx.c`, build it with TinyCC and
  run it with a copy of `lmx.lmx` named `<binary>.lmx`.

## The queue

### 1. First (opus): a quotient with no exact decimal form
`x :double 1.0 / 3.0` crashes the translator (139) on a707d4970; `7.0 / 2.0` is right. Where the fold has no exact result
the operation stays as written and the C computes it. Cases: `1.0 / 3.0`, `1.0 / 3.0 * 3.0`, `2.0 / 7.0`.
NOT checked with the files below (the walk.lm2 mend (1) is on that path).

### 2. The long numeral (a numeral no exact form holds: N = 0.1234567890123456789012345)
opus: no refusal in code or in a field; the written digits stand, each machine reads them at its ldouble; nothing of the
translating machine's rounding in the C or the .lmx; a case with three numerals of 25 digits (local, field, `n + 1.0L`),
C texts of M1 and Linux compared.

Cause found: the walk took the TYPE of the operation from `N` (the carrier of the exact form, or the spelling) and wrote
`1.0` through a record of that TYPE, so `-16.0` came out (garbage, a crash on Linux).

Files of this folder, not yet merged:
- `kernel-3/kernel/walk.lm2`: (1) `state_operands_which_assign_to_ref_lmx\type` answers 0 (ldouble) where the chosen TYPE
  is the carrier of the exact form; (2) in `open_text`, a literal_spelling numeral beside a non floating TYPE is ldouble.
  (2) did NOT mend the int case.
- `kernel-3/kernel/literal.lm2`: `arena_type_text_count_negate\written` makes no record of the decimal (exact) TYPE.
- Generations with them on c34671d0f: equal (c4956c06).

State:
- Right on the build before (2) and before c34671d0f, NOT run again: `N + 1.0`, `1.0 + N`, `N - 1.0`, `N + 2.5`,
  `M + 1.0`, `N = N`, `N ? 1 : 2`.
- Refused 11 "an operator stands where its operand is missing": `N + 1`, `1 + N`, `n + N`, `k + N`, `N * 2`. The walk
  writes N with no suffix there (the TYPE is double or int) and l1_emit_expr.lm2 refuses the unsuffixed spelled operand
  (`literal_number\write` → `spelled_number\is` should take it; which branch refuses is not seen yet: print at
  `L1EmitExpr refusal\refuse`).
- `-N` in a declaration loses digits (17 written): read into a record at this machine's ldouble; the same for a positive
  numeral in a local or a field. A first try (no ready record where ldouble does not keep the digits, `lossy` in
  literal.lm2) is in commit 3d53899cc: code then keeps the digits, a field is refused.
- `[1.5 + 2]int` exits 9 "out of memory" (not looked at).
- The case: `dev/k3-work/mac-haiku/kernel-3/tests/long_numerals.lm2` with `ACCEPTANCE-ROW-long.tsv` (mac-haiku; its check 8
  compares within 1e-7; check 10 `N ? 1 : 2` needs a decision on a floating condition). Not run.

### 3. Initial values with no route between the TYPEs are accepted (opus, after 2)
haiku 37ac8b574, `dev/k3-work/haiku/family/conversions/probes/kp/`, `results/kind-pairs-37ac8b574.tsv`: `y :[2]int x`
(x an int, a double, a pointer), `y :int x` (x :@int), `y :@int x` (x :[2]int). Look at the C first (the value is likely
lost). One question at every receiving place (declaration, assignment, actual, return): is there a route from this TYPE
to that one; none: 11 with both TYPEs named, as `y := x`. For the Array pointer case read the book before refusing
("Pointer to Array and Array value" copies into the target; `.:` spreads a scalar).

### Smaller, reported
`return: c.div_t` called as `held :c.div_t M\f()` is refused "call_result".

## Done today (on main)

macOS kernel changes (the lead merged); table 311 of 311 on the M1 without a shim; a method with a result that ends
without `return` (and a bare `return`) gives no value (53ee298e2); sized integer TYPEs take numerals (76e051cb1, case
sized_literals ca57dd513); mail and Threads cases 100 of 100 each, all 27 runnable.
