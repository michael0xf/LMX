# The acceptance by the tool's list road (`--list`; fable_pc, TOOL-START-COST-20261227.md, B1; 27 December)

`acceptance_by_tool_wsl.sh … --list`: every row is prepared, one start of the tool translates them all (it reads its graph once and forks a child a case, `--jobs` places at once, 9 at most), then each product is compiled and run as before.
A case's words stand in one `tool.out` (both streams); its limit is the list road's alarm of 900 s. Without `--list` nothing changes. Not with `--env-launch`; Windows' tool refuses a list.

The first 300 rows of the table on one tree (j228b), 8 at once, one after the other under load about 14 (`both.sh 300 full`):

| | one start a row | `--list` |
| --- | --- | --- |
| wall | 1453 s | 861 s |
| processor time (user) | 7572 s | 5299 s |
| rows | 300 PASS | 300 PASS |

The verdict lines do not differ; 572 files of the products (`lmx.c`, `lmx.lmx`) are byte for byte the same.

In portions (opus): 300 rows are prepared, translated by one start, compiled and run, then the next (`LMX_LIST_PORTION`). A row whose child has no line or ends with 125 and above (killed, could not start)
is translated by a start of its own and the log says which. `generations_wsl.sh` and `daily_wsl.sh` add `--list` when `LMX_LIST=1`. `kill.sh`: 40 rows in portions of 15, one child killed: 40 PASS both ways, no verdict differs.
