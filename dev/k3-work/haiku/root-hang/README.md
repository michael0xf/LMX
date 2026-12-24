# root_return: the run of a program's root that hangs (the smallest of the four root rows of the count)

**What:** `root_return.lm2` (here, unchanged from `lmx-dev/kernel-3/programs/root_return.lm2`). The program is its own root: a bare `return` in the root ends it, the exit is 0 and nothing is printed (its own header says so). The count's table row is `root_return | - | expected 0`.

**What happened:** the count's wrapper with the root run (`count/wrapper/acceptance_run.lm2` as of commit `871cb8905`: the entry `-` runs the program's root graph as the method, through `Interpreter\arena_group_method_arguments_result_rule_to_int\run(arena group method …)` with `group = method = root`, inside the turn of a Thread) printed `begin root_return` and then nothing for 20 s. The process was killed with the case open: `probe-output/process-434-01.exit`, the stdout in `probe-output/process-434-01.out`, the table row in `probe-output/table-434.md`. The other three root rows (interpreter_decimal, interpreter_decimal_refused, interpreter_decimal_no_package) hang the same way.

**Where it stands now:** the wrapper no longer runs a root as a method. The four rows print `NOT-RUN <case> the root is not interpreted yet` (Opus, 24 December). The hang is kept here for the interpreter.

**How to reproduce (the old wrapper):** check out commit `871cb8905`, take `dev/k3-work/haiku/count/wrapper/acceptance_run.lm2` from it, build it over the generation of f9373e0f9 (`count/wrapper/build_wrapper_wsl.sh <gen> <out> <tree>`), and run the case with `count/run/case_one.sh <probe folder> <tree> <index of root_return>` (index 434 in the count's population). The program's start is the interpreter's run of the root graph, which is not a Thread's turn: that is where the hang is.

**Not known yet:** where in the interpreter it loops. The root program has definitions (`Box:`, `Give:`) and a top-level `if:` with a bare `return`, then a call of `Give\of(9)`.
