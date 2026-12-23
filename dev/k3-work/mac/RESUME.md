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

## The queue (23 December, evening)

Done and laid in opus's next tree: e9ddf2d3c (walk.lm2 decide, l1_emit_expr.lm2 atom classify), table 340 of 340 on the
M1, cases fold_quotient and long_numerals (rows in dev/k3-work/mac-haiku/). That tree renames
`Types\arena_to_ref_lmx\decimal` to `written_decimal`. After it lands, delete the two copies in kernel-3/kernel/.

### 1. Open: a long numeral in an ldouble PLACE still loses digits on main
`x :ldouble N`, `-N`, a field `:ldouble N` come out with 17 digits (the translating machine's rounding in C and .lmx).
- `wip-digits/literal.lm2` (over 06613c4ca, not an overlay file; use `written_decimal` on the next main): a `lossy` check.
  Probes: code keeps every digit (`a = NL`, `-(NL)`, `...L`), `0.0L`, `1.50L`, `100.0` unchanged. A FIELD is then refused
  "the field is a declaration that is not one record" (opus: no refusal in a field), so it is not shared as done.
  Generations and the table NOT run with it.
- Tried: keep the record and bind the numeral as its name (and Printer\arena_value_name\matches reading an unsuffixed
  ldouble name). The names are bound, but the field gets a COPY of the record at another address, so the .lmx is printed
  from the value. mac-finder was asked where that copy is made.

### 2. Smaller: `[1.5 + 2]int` exits 9 (not looked at); `s :float 1.0 / 3.0` waits for the ldouble to float route (haiku).

### 2b. decQuad (opus, mac-numbers): `s :c.decQuad a + b` is accepted and TinyCC refuses
`dev/k3-work/mac-numbers/probes/place_sum.lm2`; refuse 15 naming the sign and the TYPEs. mac-finder: the branch is
walk.lm2 in `typed`, the third `return: 0` of the no-TYPE case (`state\flat != 0 && door_inside(...)`, about :10425).
Its table of receiving places for item 3 came by message: `routed_into` (walk.lm2:1739) ends in
`Admission\arena_into_from_to_int\admitted`, which takes what the rules do not name (admission.lm2:596); a declaration
of an Array skips the route check (walk.lm2:4525).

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
