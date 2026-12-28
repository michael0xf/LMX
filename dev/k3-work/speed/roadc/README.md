# Road C of TOOL-START-COST: the four counts, and the memory (speed, 28 December, kernel 230 be5e0b91d; no kernel code)

The graph tool (`tests/graph_tool.lm2`) was given the text the tool reads at its start (its `lmx.lmx`). Scripts: `census.sh`, `table.sh`, `bytes.sh`, `walk.sh`.

## 1. Commands of today's graph
586 738 `GraphPut` commands (590 888 lines, 35.6 MB of LMX; the tool wrote it in 9 s, 373 MiB). By kind, the largest: `put_count_name` 282 891, `put_name` 117 533, `put_name_text` 96 003, `put_type_int_name` 47 153, `put_chars_count_name` 17 775, `put_type_uint_name` 13 540; 34 kinds in all.

## 2. Bytes of a literal table
34 446 distinct words, 1.67 MB of bytes. Rows of 4 words of 32 bits: 9.39 MB; kind in the top byte of 3 words: 7.04 MB (1 610 rows have more than three values). With the words: 8.7 to 11.1 MB.

## 3. The compilers on a literal Array of 586 622 rows of 4 words (10.1 MB of C)
| | seconds | peak memory | binary |
| --- | --- | --- | --- |
| gcc -O1 | 13 – 18 | 207 MiB | 9.40 MB |
| TinyCC | 1.2 | 19 MiB | 9.39 MB |
| clang 14 -O1 | 14.7 | 334 MiB | 9.40 MB |

## 4. How long a walk would take: an ESTIMATE, not a measure
The second build of the tool's test (`graph_tool_run.lm2`, which times a start by the commands against reading) does not translate by 230: `a cast TYPE that is not one system TYPE name is not written in this slice, at the name cast` (it is not a row of the table).
From the costs of the start measured today (5.37 G in all): a walk needs the making of the records (about 0.5 G), the binds (0.43 G), the arena's allocations (0.45 G) and interning of 34 446 words once (not 1.84 M asks, 0.39 G now);
reading, scanning and the Builder's passes (3.66 G and 1.21 G) go. About 1.4 – 1.8 G against 5.37 G: three times less. A measure wants the second build mended first.

## Memory of the start (194 MiB resident)
The arena is asked for 199.5 MB in 3.76 M allocations; the heap holds about 211 MB of chunks: little slack, about 5 %. The largest askers: the rows that bind names (`Names record_bind` → association rows, about 72 MB), the name table reserved at the start (33.6 MB, two allocations),
the lists of the Reader (31 MB), records' descriptions (28 MB). No plain waste found: the memory is the graph and its names.

## The row that waits for the cast (opus, 28 December)
When a cast to a TYPE that is no system word is written (mac-sonnet, after FxKernel slice 1), add to the table: `graph_tool.lm2 GraphToolCheck\make 0 two:graph_tool_run.lm2:GraphToolRun\run:11` — `two:` then takes the second program from the first build (opus changes `acceptance_by_tool_wsl.sh`); check it by a run.
