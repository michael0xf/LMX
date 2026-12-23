# Three programs of fable_pc (haiku, 23 December 2026)

Setup: the kernel is main at 403527b99 (git archive of lmx-dev/kernel-3, not committed); the tool is the j156 run's generation 3 (the newest
product of the tree I have; generation 3 of main's kernel was not built). Each program is prepared as the acceptance prepares a case: the entry is
the root call. Native: translated by the tool, built by the pinned TinyCC for Linux with the acceptance's flags, run. Interpreter: the same text
(without include and comment lines, with a main: block that calls the entry) is given to the interpreter check (InterpreterCheck\text_expected_rule_to_int\program
with the expected value -1, so that the check prints what the interpreter got).

MODE OF EVERY TRANSLATION HERE: a walk, not a whole translation. The j156 tool has its own C beside it (the j156 kernel), which is not the kernel of
the graph of these programs (main's kernel). Every run printed `every method is walked, for: the kernel of the graph is not the program's own` first,
and the tool wrote only what the programs reach. The answers below are the walk's answers. A whole-mode answer needs the tool built from the current
main (the tool whose own C is main's kernel, the generation that j159 will publish); these answers are to be taken again then.

## 1. Turns of the root (turns_root.lm2; entry Turns\run)

- Native: translated (exit 0), built, run: **exit 0**. Not 3.
- Observed variant (turns_root_observed.lm2, the same program printing the place before each sys.endturn()): one line only,
  `turn, the place holds 1`. The program ends at the first sys.endturn(), and the place holds **1**.
- Interpreter: `another value: 0` (flow 1). The interpreter also answers 0.

## 2. post block in a method's body (post_block.lm2; entry Client\run)

- Native: **REFUSED** by the tool, exit 11. First line: `every method is walked, for:`; then `the kernel of the graph is not the program's own`;
  cause: `the local is read before anything gives it a value value` (the name is `value`); location: `in the root of the file: the code of the root, R0`.
- Interpreter: `a call of what is not one method of the program is not interpreted yet` (flow 2).

## 3. send to the parent (send_parent.lm2; entry SendParent\run; the guide's body, with a bare return)

- Native: **REFUSED** by the tool, exit 15. First line: `every method is walked, for:`; cause: `a form is not written yet: call_method send`;
  location: `in SendParent\run`. The message with exit_code 7 was not reached.
- Interpreter: `a call of what is not one method of the program is not interpreted yet` (flow 2).

## Files

- turns_root.lm2, post_block.lm2, send_parent.lm2: the three texts as fable_pc wrote them (the entry is the call of the acceptance).
- turns_root_observed.lm2: program 1 with one printing line added before sys.endturn() (observation only; not a mend).
- fable_three_interp.lm2 (the interpreter texts, made by make_interp_case.py; run from its own folder with interpreter_check.lm2 copied from HEAD,
  because the preparation takes the files named in the text from the folder of the test file).
- fable_three_run.sh: the native runner; make_interp_case.py: the texts for the interpreter.
