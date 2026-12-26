# same_name: two methods of one name called without an occurrence (letter 14:16, FINDING 2)

Program: `programs/same_name.lm2` (copied from the letter). `S` declares `func` twice (returns 4, then 9). `Probe\run` returns `S\func()` with no occurrence prefix.

## Translator road (exit 11, already right; not changed)

- Expected: `Tool 11 the name is declared more than once at this level; write (i)name` (the tool adds ` func in Probe\run`).
- Rule: `html/LMX_semantics.en.md:1184`: "An ambiguous target name needs an occurrence prefix ... Argument count and types do not choose among same-name targets." See also lines 501 and 2281.
- Code (base `walk.lm2`): the frame step of a path takes the first method with `Walk\state_holder_name_to_ref_lmx\level` (lines 20280-20286), then refuses at lines 20353-20354 when `Walk\state_holder_name_to_size_t\occurrence(state group name -1 0 1 0 0) > 1U`.
- This change: none on this road; `walk.lm2` is not touched.

## Interpreter road (answered 4 in the base; expected: refusal with the same words)

- Expected: a refusal `the name is declared more than once at this level; write (i)name`, not a number.
- Base cause: the call goes to `state_base_name_to_ref_lmx\stepped` (`interpreter.lm2` lines 5159-5160). `stepped` (lines 604-614) returns the walker's first `func` when `walking\named = 1`. The duplicate sets only `walking\twice` (`walk.lm2` lines 17315-17320), which `stepped` never reads.
- This change (`apply.py`, two anchored blocks in `interpreter.lm2`):
  - a new `state_base_method_name_to_int`, method `several` (work lines 672-685), asks the walker the translator's own count, `Walk\state_holder_name_to_size_t\occurrence(walking base name -1 0 1 0 0)`; more than 1 gives the refusal;
  - the call (work lines 5176-5179) runs it before `stepped`, only where no occurrence is written (`counted_call = 0`).
- Result: the refusal with the same words. `S\(0)func()` stays 4 and `S\(1)func()` stays 9, because the counted path bypasses the check. A single method has count 1 and is unchanged. If the walker cannot be opened, the check is skipped and `stepped` then refuses with `a call of what is not one method of the program is not interpreted yet` (not 4).

## Checks and open points

- Not run (rules: no tool, generation, acceptance or build). Replay: the first run printed `applied 2 of 2 blocks`, the second `already applied; nothing changed`. The diff of base against work shows only the two hunks.
- Opus's question: kernels 223 and 224 must be checked for this change once 223 is out. That cannot be checked here.
- The letter's line numbers do not match this base: `walk.lm2` lines 10079-10080 are unrelated code here. The call-target refusal is at 20353-20354, and line 10213 is the context-name refusal.
- Same defect class, not changed: (a) an atom path step (no call) that names a method group with two same-name Structures: `stepped` at `interpreter.lm2` line 712 takes the first, while the translator refuses at `walk.lm2` lines 20224-20225; (b) the `@`-address route, `state_holder_last_to_int` (`interpreter.lm2` line 1224); (c) `resulting` (line 2722) gives the first method's result TYPE for a path call; (d) a bare call `func()` (line 5207) is not checked.
