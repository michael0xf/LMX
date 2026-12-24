# Interpreted count of acceptance programs on main c3282ae20 (haiku, 24 December 2026)

Method. The population: the 460 rows of `tools/lmx_dev/acceptance_cases.tsv` at c3282ae20 whose expected exit is 0
(`acceptance_cases_c3282ae20.tsv` here). The interpreter: the generation-3 wrapper `acceptance-run` built by the shared translator (the
build of c3282ae20, `lmx.build` beside it) from `count/wrapper/acceptance_run.lm2` with its `NativeRows` line and the recipe
`components: kernel` with `packages: test`, the root line dotted (see `count/wrapper/README.md`); compiled by TinyCC 0.9.27 for Linux.
The environment of each run: `LMX_KERNEL_TEST_ROOT` (the checkout of c3282ae20), `LMX_KERNEL_TEST_MODULES` (its kernel and test files,
joined by `;`), `LMX_KERNEL_TEST_OUT` (a folder). `LMX_KERNEL_TEST_CASE` is not set: one process runs many cases, and the case name is
not needed (measured earlier on the four differing programs). Runs: `run_cases.py` (mac-haiku's runner) in 12 parts of 40 cases through the
WSL room (one job per part), 20 s hang limit, 1212 MiB memory limit. Tables of the parts: WSL `/tmp/k3-haiku-count97/table-*.md`.

Result: same 168, note 278, different 6, crash 1, hang 1, not-run 6 (460 rows). The rows: `RESULT-c3282ae20.tsv`.

# Counts of the interpreted count (c3282ae20): 460 rows

- same: 168
- note: 278
- different: 6
- crash: 1
- hang: 1
- not-run: 6

## Note words, most frequent first

- 58 x `a pointer to what the interpreter holds no record of`
- 41 x `more arguments than the method has inputs`
- 22 x `sys.thread outside of the turn of a Thread`
- 18 x `a place of this TYPE is not interpreted yet`
- 15 x `a call of what is not one method of the program is not interpreted yet`
- 11 x `an operation of this sign is not interpreted yet`
- 8 x `a sizeof of what is no system TYPE and no pointer is not interpreted yet`
- 8 x `an index of what is no Array of a system TYPE or of pointers is not interpreted yet`
- 7 x `a path whose Structure is not found is not interpreted yet`
- 7 x `a write to what is no place of an activation is not interpreted yet`
- 6 x `a pointer place takes a pointer of its TYPE or 0`
- 6 x `a path that names no one value is not interpreted yet`
- 6 x `a call of what is not one method of the program is not interpreted yet: sys.c\zero (also: c.decContextDefault, c.decQuadFromString, c.decQuadToString, c.strcmp)`
- 5 x `a method whose group describes no integer result is not interpreted yet`
- 5 x `the library of this method is not among the components of the build (packages: numbers): Decimal`
- 5 x `a statement of this form is not interpreted yet`
- 4 x `a call of what is not one method of the program is not interpreted yet: Platform.text_code\line`
- 4 x `a value that is no number is not interpreted yet`
- 3 x `a group of several expressions has no one value`
- 3 x `a value that is no Array where an Array is wanted is not interpreted yet`
- 2 x `an address of this form is not interpreted yet`
- 2 x `a method that ends without return: is not interpreted yet`
- 2 x `a name that no place of the method has is not interpreted yet`
- 2 x `a call of what is not one method of the program is not interpreted yet: choose`
- 2 x `an assignment between Arrays of different TYPEs is not interpreted yet`
- 2 x `an index of this form is not interpreted yet`
- 2 x `an operation of this sign on a floating value is not interpreted yet`
- 1 x `a declaration of this form is not interpreted yet`
- 1 x `a call of what is not one method of the program is not interpreted yet: PrototypeResult\atomics\run`
- 1 x `a read of a place that holds no value`
- 1 x `an operation with no value`
- 1 x `a call of what is not one method of the program is not interpreted yet: L1Platform\path_is_absolute\run (also: L1Platform\replace_file\run)`
- 1 x `a call of what is not one method of the program is not interpreted yet: c.fflush`
- 1 x `a call of what is not one method of the program is not interpreted yet: c.memcpy (also: c.memset)`
- 1 x `a call of what is not one method of the program is not interpreted yet: c.strtof (also: c.memcmp)`
- 1 x `a call of what is not one method of the program is not interpreted yet: sys.c\zero (also: c.memset, c.memcmp)`
- 1 x `an assignment between Arrays of several axes of different TYPEs is not interpreted yet`
- 1 x `a call of what is not one method of the program is not interpreted yet: c.decQuadToString (also: c.strcmp)`
- 1 x `a list of lists as the value of an Array is not interpreted yet`
- 1 x `a call of what is not one method of the program is not interpreted yet: local (also: measured)`
- 1 x `a call of what is not one method of the program is not interpreted yet: Platform.text_code\line (also: Memory.left_right_count\compare)`
- 1 x `a call of what is not one method of the program is not interpreted yet: Thread.ref_lmx\current`
- 1 x `a call of what is not one method of the program is not interpreted yet: c.isdigit`
- 1 x `a call of what is not one method of the program is not interpreted yet: sumPtr`
- 1 x `a call of what is not one method of the program is not interpreted yet: sumPtr (also: Platform.text_code\line)`
- 1 x `a call of what is not one method of the program is not interpreted yet: c.getrusage`
- 1 x `a call of what is not one method of the program is not interpreted yet: c.memcpy (also: c.strlen, HexReaderCheck\library\differs, c.printf)`
- 1 x `a call of what is not one method of the program is not interpreted yet: sys.c\zero (also: c.decContextDefault, c.decQuadFromString)`
- 1 x `a post: outside of the turn of a Thread`

## Cases that are not same or note

- literal_typed (LiteralTypedCheck\run): different: 2
- conversion_rule (ConversionRuleCheck\run): different: 7
- kernel_lines (KernelLinesCheck\run): different: 1
- held_bytes (HeldBytesCheck\all\run): different: 1
- interpreter_check (InterpreterCheck\run): crash: the process ended with the case open: signal 11 (SIGSEGV)
- in_07_2d_same (InTwoDSame\run): different: 1
- running_answer (RunningAnswer\run): hang: no outcome line within 20 s
- common_table (CommonTableCheck\run): different: 2
- decimal_compare (NumbersDecimalCompare\run): not-run: no group NumbersDecimalCompare in the graph
- decimal_ops (NumbersDecimalOps\run): not-run: no group NumbersDecimalOps in the graph
- decimal_values (NumbersDecimalValues\run): not-run: no group NumbersDecimalValues in the graph
- operator_branches (NumbersOperatorBranches\run): not-run: no group NumbersOperatorBranches in the graph
- power_check (NumbersPowerCheck\run): not-run: no group NumbersPowerCheck in the graph
- root_return (-): not-run: no method - at the top of the graph

## Parts

- table-A-0.md: 40 rows
- table-A-120.md: 40 rows
- table-A-160.md: 40 rows
- table-A-200.md: 30 rows
- table-A-40.md: 40 rows
- table-A-80.md: 40 rows
- table-B-230.md: 40 rows
- table-B-270.md: 40 rows
- table-B-310.md: 40 rows
- table-B-350.md: 40 rows
- table-B-390.md: 40 rows
- table-B-430.md: 30 rows
