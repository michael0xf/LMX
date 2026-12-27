# Words of empty_control_space by the copy of tw.sh (mac-haiku, 27 December 2026)

Run: `sh dev/k3-work/mac-haiku/words-tw/tw_mine.sh c5 k226 empty_control_space` on the released 226 (tool c5), the twin in
`build/mac-haiku/tw/k226/programs/` (the program up to its `end:` line, then the driver with Probe replaced by `AstraKernelStatus`,
the name of the entry in the program's `end:` line).

Result: `empty_control_space: exit 1`, and the program printed nothing (its `out` file is empty). The phrase
"a call of a post was not made:" is not printed, so no words were taken. The run's files: `build/mac-haiku/tw/w/tw_empty_control_space`.

Open question for mac-opus: whether the main Structure of the twin should be the file name capitalized (`Empty_control_space`), which
the program does not declare, or whether the driver needs another form.

## Second reading (27 December 2026, with mac-opus)

The `exit 1` above is not the interpreter's answer. The twin keeps the program's own root run line `AstraKernelStatus\run()`
before the driver: the compiled program runs it first and exits with 1 before the driver asks the interpreter (mac-opus). The
name of the main Structure, `AstraKernelStatus` (the `end:` line of the program), is right, as mac-opus confirmed.

Mac-opus removed the program's line and asked the words himself (c5, k226): exit 126, and the words "the running program holds no
machine code of a method whose address is taken as `@`: join". The cause is the same as for `empty_sep_a` and `empty_no_sep`
(WORDS-interpreter.md). No rerun by mac-haiku, as he instructed.

The LM3 runner executes a root run line too. Checked on my twins (scratch runs with `build/mac-haiku/lm3-runner-226`):
- `empty-text-227/twins/empty_control_space.lm3` with its line: "lm3: the run is not returned and known"; without it: "the running
  program holds no machine code of a method whose address is taken as `@`: join".
- `forms224/twins/s0377_01a_interp.lm2` with its line `RuleDriver\start()`: "lm3: the run is not returned and known"; without it:
  "an answer of a post: by a path that does not begin at the root is not interpreted yet".
So the interpreter's answer depends on that line.

The rule is in `tw_mine.sh`: the twin copy is written by `strip_root_lines.py`, which removes the program's root run lines and keeps
the last one, the driver's start (`RuleDriver\start()` ends the driver that tw.sh appends). The list of my programs and twins with a
root run line is `ROOT-CALL-LIST-20261227.tsv` (5 programs, 68 twins).
