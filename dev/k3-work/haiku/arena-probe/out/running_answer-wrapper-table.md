# Acceptance cases with expected exit 0, through the interpreter

The cases: the 1 rows of `/tmp/k3-haiku-arena-probe/population.tsv` whose expected exit is 0 (rows 277 to 277). The rows are those of the acceptance table at main f9373e0f9.
The kernel: main at `f9373e0f9`; generation 3 is built by `dev/k3-work/mac-sonnet/interpreter_generations.sh` from that commit's lmx-dev/kernel-3 with the files of mac-sonnet's folder laid over it, and the wrapper `acceptance_run.lm2` by `build_wrapper.sh` with that generation. Each case is prepared by that commit's `tools/lmx_dev/prepare_case.sh`.
Each process gets quintuples: case, recipe, sources, program, entry; each case in its own arena. A case open when its process ends is a crash; one that passes 20 s is a hang, the process is killed, and the next process starts from the next case.
A value is known where the state of the returned StaticValue is `Static\states\known` (1; none is 0, undefined is 2). The number is the value the method returns; the acceptance compares the native's exit status, so a value that is a multiple of 256 would be the same there and `different` here.
The graph of a case is the kernel of generation 3 and the case's sources as ONE graph (the recipe the preparer writes: components kernel with program test, or kernel and test); the entry is found in it by its names.
A refusal of a call names the call that the case shows (call_names.py): the first call of the entry's text that names nothing in the program, then the other such calls in brackets; a C function (c.name) names nothing. The text is read, not the run's trace.
Processes: 1. Run time: 24 s.

## Counts

- same: 0
- note: 0
- different: 0
- crash: 0
- hang: 1
- not-run: 0
- total: 1

## Note words, by count

- none

## Not-run reasons, by count

- none

## Processes

- process 277-01: 1 cases begun, ended by killed after 20 s with the case open

## Rows

| case | entry | outcome | words or value |
| --- | --- | --- | --- |
| running_answer | `RunningAnswer\run` | hang | `no outcome line within 20 s` |
