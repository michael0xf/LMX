# receiver-cost (helper, 29 December 2026; coder's request on tree /tmp/k3-tree-opus-bm234)

Question: what does `coder/apply_receiver.py` cost in conversions, before and after, on the stack of 234? Threshold: not more than 1 %.

Setup done:
- T0 = /tmp/k3-tree-opus-bm234 (untouched; its mtimes and sizes of the four changed files were checked before and after).
- T1 = /tmp/k3-helper-receiver/T1: `cp -al` of T0; the four files the script changes (kernel/interpreter.lm2, kernel/conversion_table.lm2, kernel/walk.lm2, tools/lmx_dev/acceptance_cases.tsv) replaced by real copies (`cp --remove-destination`); `apply_receiver.py T1` exit 0 (message: «ok the receiver of a row is called in the interpreter; compiled code refuses it in words»). The script also writes tests/conversion_receiver.lm2 (a new file in T1).

Measures (planned, not yet run; the room is busy):
- metric: instructions (callgrind, Ir), not wall time: wall time is noisy at 1 %;
- command 1: the acceptance case `interpreter_whole` (tools/lmx_dev/acceptance_cases.tsv line 751, file tests/interpreter_whole.lm2, entry InterpreterWhole\run), built by the tree's own tool for each tree;
- command 2: loop/program.lm2 (100000 steps of int -> double -> int by the standard table), translated by the tree's own tool and run.

Results: pending.
