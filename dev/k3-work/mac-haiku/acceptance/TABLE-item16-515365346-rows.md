# Acceptance cases with expected exit 0, through the interpreter

The cases: all the 12 rows of `/private/tmp/claude-501/s/431164140249/scratchpad/rows-item16-515365346.tsv`; the expected exits there are the translator's, the outcome written is the interpreter's. The rows are those of the acceptance table at main 515365346.
The kernel: main at `515365346`; generation 3 is built by `dev/k3-work/mac-sonnet/interpreter_generations.sh` from that commit's lmx-dev/kernel-3 with the files of mac-sonnet's folder laid over it, and the wrapper `acceptance_run.lm2` by `build_wrapper.sh` with that generation. Each case is prepared by that commit's `tools/lmx_dev/prepare_case.sh`.
Each process gets quintuples: case, recipe, sources, program, entry; each case in its own arena. A case open when its process ends is a crash; one that passes 20 s is a hang, the process is killed, and the next process starts from the next case.
A value is known where the state of the returned StaticValue is `Static\states\known` (1; none is 0, undefined is 2). The number is the value the method returns; the acceptance compares the native's exit status, so a value that is a multiple of 256 would be the same there and `different` here.
The graph of a case is the kernel of generation 3 and the case's sources as ONE graph (the recipe the preparer writes: components kernel with program test, or kernel and test); the entry is found in it by its names.
A refusal of a call names the call that the case shows (call_names.py): the first call of the entry's text that names nothing in the program, then the other such calls in brackets; a C function (c.name) names nothing. The text is read, not the run's trace.
Processes: 2. Run time: 41 s.

## Counts

- same: 0
- note: 11
- different: 0
- crash: 0
- hang: 1
- not-run: 0
- total: 12

## Note words, by count

- 6 x `a pointer to what the interpreter holds no record of`
- 2 x `a sizeof of what is no system TYPE and no pointer is not interpreted yet`
- 1 x `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read (also: ReferenceText\reference_cursor\number, ReferenceText\written_used_text\add, ReferenceText\written_at_lmx\copy, ReferenceText\arena_type_written_used\spelled)`
- 1 x `a declaration of an Array from this value is not interpreted yet`
- 1 x `a name that no place of the method has is not interpreted yet`

## Not-run reasons, by count

- none

## Processes

- process 000-01: 5 cases begun, ended by killed after 20 s with the case open
- process 000-02: 7 cases begun, ended by exit 0

## Rows

| case | entry | outcome | words or value |
| --- | --- | --- | --- |
| running_answer | `RunningAnswer\run` | hang | `no outcome line within 20 s` |
| walk_check | `WalkCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read (also: ReferenceText\reference_cursor\number, ReferenceText\written_used_text\add, ReferenceText\written_at_lmx\copy, ReferenceText\arena_type_written_used\spelled)` |
| arrays_family | `ArrayFamily\run` | note | `a declaration of an Array from this value is not interpreted yet` |
| thread_stack | `ThreadStackCheck\run` | note | `a name that no place of the method has is not interpreted yet` |
| running | `RunningCheck\run` | note | `a pointer to what the interpreter holds no record of` |
| running_continue | `RunningContinue\run` | note | `a pointer to what the interpreter holds no record of` |
| running_endless | `RunningEndless\run` | note | `a pointer to what the interpreter holds no record of` |
| running_nested | `RunningNested\run` | note | `a pointer to what the interpreter holds no record of` |
| running_operation | `RunningOperation\run` | note | `a pointer to what the interpreter holds no record of` |
| translate_asked | `TranslateAsked\run` | note | `a pointer to what the interpreter holds no record of` |
| arrays | `ArrayCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| physical | `PhysicalCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
