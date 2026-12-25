# return lines with a TYPE operand inside a method body (helper's request; base bb7bdfc9e; read only)

Base: commit bb7bdfc9e (2026-12-24), read with `git show` / `git grep` at that commit. Folders: lmx-dev/kernel-3/kernel, tests, programs (875 .lm2 files, 23,588 `return:` lines).

## Pattern
A return line: `^\s*return:\s*(\S+)\s*$`. A TYPE operand: a C scalar name (int, double, float, long, longlong, ulonglong, short, char, byte, size_t, ssize_t, uintN_t, intN_t, uintptr_t, void, bool, ulong, uint, decimal, bigint), or a pointer TYPE `@`, `@@`, `@Name` with no `(`, `[` or `\` after it. Capitalised bare names (e.g. `Interpreter\flows\next`) are not TYPE operands; 534 such lines were left out.
The method: the nearest heading `name:` above the line (not if/else/while/until/for). Its signature block is the lines at the indent of its first child (formals `name :TYPE`, `return:`).

## Rule A — body hits (the return is indented deeper than the method's signature block)
Result: **0 hits** in 875 files (hits-ruleA.tsv has the header only). Return TYPE lines at the signature indent are signatures, e.g. programs/array_pointer.lm2:11 `return: int` under `Take:` (indent 8, its formals at 8).

## Rule B — child-level TYPE returns that follow a statement in the header
A `return: TYPE` at the signature indent, but after a non-declaration statement of the same method (`test:`, `throws:`, `catch:`, `if:`, a call, …). These are still signatures of their method; they are listed because they are the only lines the pattern finds that sit after statements. Result: **19 hits** in 19 files (15 `int`, 3 `@char`, 1 `@KernelLmx`) (hits-ruleB.tsv; counts-ruleB.tsv).
- kernel: kernel/types.lm2:28 (`arena_to_int`), kernel/l1_unit.lm2:298 (`join`), kernel/l1_path.lm2:16 (`L1Path`, group), kernel/l1_emit_fn.lm2:36 (`L1EmitFn`, group).
- tests (acceptance test files): refused_test_{zero, two_calls, throws, second, returns_two, returns_minus, override, no_input}.lm2 (method `counted`, `CheckX`, `TestX` after `test:`); test_{data_group, expression, in_data, override_rev, uncalled, unknown_candidate, unreadable}.lm2 (method `counted`, `CheckX`, after `test:`).

## Programs and acceptance
No hit is in lmx-dev/kernel-3/programs. Acceptance cases (tools/lmx_dev/acceptance_cases.tsv at bb7bdfc9e) with the same basename as a hit file, with the expected exit:
- l1_emit_fn → 0; l1_unit → 0; test_data_group → 0; test_uncalled → 0;
- test_in_data → 3; test_override_rev → 3; test_unknown_candidate → 3;
- test_expression → refused:15; test_unreadable → refused:15;
- refused_test_zero, refused_test_two_calls, refused_test_throws, refused_test_second, refused_test_returns_two, refused_test_returns_minus, refused_test_override → refused:16; refused_test_no_input → refused:17.
- kernel/types.lm2, kernel/l1_path.lm2: no acceptance row with that basename.
Pass or fail of these cases was not run (no WSL, no build); the expected exits are the table's values only.
