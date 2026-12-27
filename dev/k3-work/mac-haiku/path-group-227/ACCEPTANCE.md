# Acceptance rows for the refusal of `S\x` (fifth's part)

Status: the words of the refusal are not known yet. fifth's part is HELD (commit `afedf3d30`: "group-path: HELD, not for a share"). These rows are ready, and the words are filled in from fifth's part when it lands on main. They go to opus together with that part, as mac-opus asked.

The six programs are those of `targeted_probe.py`; the library snapshots are the two forms:

- single form: the library on main after `32722f9c9` (the single declarations);
- group form: the library before it (base `5f32f2156`).

Procedure, when fifth's part lands:

1. Build the tool with that part (a tool of the new kernel), and point `run_targeted.sh` to it instead of `build/mac-haiku/tool225/lmx`.
2. Run `sh dev/k3-work/mac-haiku/path-group-227/run_targeted.sh`. The rows are in `build/mac-haiku/targeted/<snapshot>.tsv`.
3. Compare with the table below. A single form must give the answer in the column "today on 225". A group form must be refused, with the words of fifth's part.

| program | form | today on 225 (translator / LM3) | expected on the new kernel | refusal words (from fifth's part) |
| --- | --- | --- | --- | --- |
| control_int | no group in the program | 0 C / 1 | 0 C / 1 | — |
| control_at | no group in the program | 0 C / 7 | 0 C / 7 | — |
| owner_pattern | single (main after 32722f9c9) | 0 C / 7 | 0 C / 7 | — |
| owner_pattern | group (base 5f32f2156) | 0 C / 7 | refusal | TBD (fifth's part) |
| owner_cursor | single | 0 C / 9 | 0 C / 9 | — |
| owner_cursor | group | 0 C / 9 | refusal | TBD (fifth's part) |
| retry_job | single | 0 C / 4 | 0 C / 4 | — |
| retry_job | group | 0 C / 4 | refusal | TBD (fifth's part) |
| array_defaults | single | 0 C / 1 | 0 C / 1 | — |
| array_defaults | group | 0 C / 1 | refusal | TBD (fifth's part) |

Evidence of today's column: `evidence/targeted-base.tsv` (group form) and `evidence/targeted-after2.tsv` (single form), with `evidence/compare-targeted.txt`. The mutant controls (one declaration removed) changed only the program that reads it, so each program reads its declaration.

Notes:

- The refusal status code (for example 11 or 15) is recorded with the words when they are known.
- The control rows must not change on the new kernel: they have no group.
