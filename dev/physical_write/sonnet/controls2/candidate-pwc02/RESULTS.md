# Controls of the second physical-write design on pwc02

Graph tool `C:/Nyasha_Planet/LMX/build2/opus-pw/stage-pwc02/opus-pwc02-graph02/graph_trans-prod.exe`, sha256 `9641a9f799ae5a51e8700918560422846edcb848202945a691d39ffde0ac0ea0`.
Command: `python -I -B dev/physical_write/sonnet/controls2/run_candidate2.py TOOL pwc02`. Interp, sandbox slot.
Expected: the `candidate` column of `../EXPECTED.tsv`; the graph verdict as in `../BASE.tsv`.

**Result: 25 of 25 as expected, 0 differ.**

| folder | name | status | expected | expected graph | actual | actual graph | |
| --- | --- | --- | --- | --- | --- | --- | --- |
| programs | name_group | changes | exit 42 | same graph | exit 42 | same graph | ok |
| programs | name_plain | same | exit 42 | same graph | exit 42 | same graph | ok |
| programs | method_group | changes | exit 42 | same graph | exit 42 | same graph | ok |
| programs | method_plain | same | exit 42 | same graph | exit 42 | same graph | ok |
| programs | path_group | changes | exit 42 | graph changed | exit 42 | graph changed | ok |
| programs | path_plain | same | exit 42 | graph changed | exit 42 | graph changed | ok |
| programs | index_group | same | exit 41 | graph changed | exit 41 | graph changed | ok |
| programs | index_plain | same | exit 42 | graph changed | exit 42 | graph changed | ok |
| programs | index_int_group | same | exit 41 | graph changed | exit 41 | graph changed | ok |
| programs | index_int_plain | same | run 4 | same graph | run 4 | same graph | ok |
| programs | int_name_group | same | exit 47 | same graph | exit 47 | same graph | ok |
| programs | int_path_group | same | exit 47 | graph changed | exit 47 | graph changed | ok |
| reach | immutable_path_write | outside | run 4 | same graph | run 4 | same graph | ok |
| reach | const_path_write | outside | run 4 | same graph | run 4 | same graph | ok |
| reach | immutable_size_path_write | outside | run 4 | same graph | run 4 | same graph | ok |
| reach | immutable_head_path_write | outside | run 3 | same graph | run 3 | same graph | ok |
| reach | const_head_path_write | outside | run 3 | same graph | run 3 | same graph | ok |
| reach | immutable_head_read | outside | run 3 | same graph | run 3 | same graph | ok |
| reach | immutable_short_read | outside | run 5 | same graph | run 5 | same graph | ok |
| reach | immutable_index_read | same | exit 41 | same graph | exit 41 | same graph | ok |
| reach | immutable_index_write | same | run 4 | same graph | run 4 | same graph | ok |
| reach | plain_index_write | same | run 4 | same graph | run 4 | same graph | ok |
| reach | plain_size_path_write | same | exit 41 | graph changed | exit 41 | graph changed | ok |
| reach | plain_long_path_write | outside | run 4 | same graph | run 4 | same graph | ok |
| reach | group_assign | outside | build answered 2 |  | build answered 2 |  | ok |
