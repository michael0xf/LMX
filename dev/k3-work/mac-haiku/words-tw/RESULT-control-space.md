# Words of empty_control_space by the copy of tw.sh (mac-haiku, 27 December 2026)

Run: `sh dev/k3-work/mac-haiku/words-tw/tw_mine.sh c5 k226 empty_control_space` on the released 226 (tool c5), the twin in
`build/mac-haiku/tw/k226/programs/` (the program up to its `end:` line, then the driver with Probe replaced by `AstraKernelStatus`,
the name of the entry in the program's `end:` line).

Result: `empty_control_space: exit 1`, and the program printed nothing (its `out` file is empty). The phrase
"a call of a post was not made:" is not printed, so no words were taken. The run's files: `build/mac-haiku/tw/w/tw_empty_control_space`.

Open question for mac-opus: whether the main Structure of the twin should be the file name capitalized (`Empty_control_space`), which
the program does not declare, or whether the driver needs another form.
