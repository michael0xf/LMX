# Item 53: a program sees no group of the kernel by a bare name (232, after the bridge FxKernel)

The rule (fable_pc, WALK-NOTES-20261222.md, section 96; opus, 28 December): the names of a program are its own, what it imports or includes, and the packages. The interpreter finds `Memory`, `Walk`, `Thread` of the kernel by a bare name today; the translator says "the name is not declared".

Lists: dev/k3-work/finder/ROOT-GROUP-NAMES-2a-PROGRAMS-20261228.tsv and -2b-QUOTED- (1daf1fd4e): 5 programs and the texts of 40 rows; dev/k3-work/mac-finder/KERNEL-NAMES-USED.md (5e75334b5).
Open, to fable_pc when it is begun: 81 of the hits stand in texts with `import: @layout` that the kernel's tests hand to the interpreter: do such texts go on seeing the kernel, or are the tests rewritten. Tests with `packages: test` keep the kernel's names.

Judges:
- a program with its own group `Memory`: its own answer on both roads;
- t_own_thread of the census of sys.translate (from sonnet): programs/own_thread.lm2, row own_thread, entry OwnThread\run, right natively; the wrapper of the census (dev/k3-work/sonnet/census-gate) is refused today, exit 11 "the name is declared more than once at this level", for its `Thread:` and the kernel's stand in one root. It is to turn right.

# Beside it, the same field: `import: parts.*` at the root of an ordinary program (mac-sonnet, 28 December)

`import: parts.*`, then `return: Parser\read()` in Probe\run, recipe `packages: parts;`: the translator says "A name that is not declared here is not written yet. Parser"; 2 is expected. The same file as a package answers 2, `parts.Parser\read()` in the program answers 2. No row of the table writes an `import:` at the root of a program. For 232.

# `out :@ (copy(()))` in code: "copy of an empty group in code" (walk.lm2, one place)

31 writings in docs/spec/patterns/LMX_Fn_Receivers/src; the first met is generic_runtime.lmx:29, FxTwo\make, then `sys.resize(out 2)` and `out[0] := first`. For 232.
