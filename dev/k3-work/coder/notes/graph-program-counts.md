# The size of the graph program of the Python bootstrap

For the page of fable_pc on the tool that prints the commands which build the kernel's graph (the author, 20 December). The numbers are counted from the C of generation 1
that the Python bootstrap wrote on 20 December at 14:14 for the small checkout of my folder (BASE 05cb1180f with the stub that enters the Thread; 114 source files; the entry
`ToolEntry\run`): 312,148 lines, 23,626,638 bytes. The translation took 142 s and 610,256 KiB. The counter is my scratch script; nothing of it is in the repository.

## 1. The words

| table | uint32 words | operations |
|---|---:|---:|
| `lm_graph_scope_code` (`lm_graph_scope_code_count`) | 7,416 | 3,708 |
| `lm_graph_code` (`lm_graph_code_count`) | 35,200 | 15,835 |
| together | 42,616 | 19,543 |

42,616 words are 170,464 bytes in memory. As C text (`.long` lines) the two tables take 169,359 bytes on 1,789 lines.

## 2. The operations of each kind

| kind | scope program | content program | together |
|---|---:|---:|---:|
| segment | 927 | 1,246 | 2,173 |
| slot | 927 | 3,368 | 4,295 |
| scope | 927 | 0 | 927 |
| structure | 0 | 3,166 | 3,166 |
| word | 0 | 2,183 | 2,183 |
| value | 0 | 261 | 261 |
| absent | 0 | 2,026 | 2,026 |
| name | 927 | 2,486 | 3,413 |
| array | 0 | 101 | 101 |
| string_pointer | 0 | 1 | 1 |
| comment | 0 | 997 | 997 |
| document_comment | 0 | 0 | 0 |
| square_name, fixed_square_name | 0 | 0 | 0 |

`square_name` and `fixed_square_name` are not in the enum of this output (`render` of graph.py takes the first twelve operations).

The two programs make 4,093 Structures (927 scopes and 3,166 others), 4,472 records (2,183 words, 261 values, 2,026 absent pointers and the two records of the one string pointer), 101 arrays
and 997 comments.

## 3. The tables

| table | entries | lines of C | bytes of C |
|---|---:|---:|---:|
| types (`TypeRef types[]` in `lm_build_graph`) | 90 | in the 15 lines of the function | in its 1,494 bytes |
| names (`lm_names` and `lm_names_init`) | 1,178 | 1,185 | 30,746 |
| values (`lm_gv_0` … `lm_gv_36`) | 37 | 74 | 1,617 |
| the table of values (`lm_graph_values`) | 37 rows | 40 | 1,964 |
| arrays (the data statics) | 14 | 28 | 553 |
| the table of arrays (`lm_graph_arrays`) | 14 rows | 17 | 1,204 |
| the table of comments (`lm_graph_comments`) | 997 rows | 1,000 | 300,411 |
| `lm_graph_frames` and `lm_graph_at` | 5 places each | 2 | in the content program's block |

A row of a comment carries its placement, source, offset, line, column, text, length and ordinal.

## 4. The graph program against the whole file

| part | lines | bytes |
|---|---:|---:|
| the declarations and `lm_graph_run` | 103 | 4,359 |
| the values | 74 | 1,617 |
| the arrays | 28 | 553 |
| the table of values | 40 | 1,964 |
| the table of arrays | 17 | 1,204 |
| the table of comments | 1,000 | 300,411 |
| the scope program | 314 | 30,730 |
| the content program | 1,475 | 138,629 |
| `lm_build_graph` | 15 | 1,494 |
| together | 3,357 | 480,961 |
| the names beside them | 1,185 | 30,746 |

The graph program and its tables are 2.0 % of the file (2.2 % with the names). The table of comments is 62 % of that part.

## The time at the start

A copy of the same C with four marks in `lm_build_graph` (built by the pinned TinyCC in 0.48 s, 39,948 KiB; five runs agree within 0.05 ms):

| from the start of `lm_build_graph` | ms |
|---|---:|
| `lm_names_init` | 0.35 |
| the scope program | 0.31 |
| the owners and the requirements | 0.21 |
| the content program | 2.68 |
| `lm_build_graph` together | 3.56 |

The whole run with no work after the start is 0.01 s and 8,900 KiB.

## 5. Against the unit of generations 2 and 3

| | generation 1 (the bootstrap's C) | generations 2 and 3 (the C the kernel writes) |
|---|---:|---:|
| functions | 11,281 definitions (prepare 11,178; invoke_complete 9,746; invoke 3,894; prepared 3,693; prepared_complete 3,693; lm_seed 2,225; lm_prepare 2,225; lm_init 1,664) | 1,250 (`l_<path>_<hash>`; the reach table says 1,228) |
| Structures of the graph the tool holds | 4,093 by the two programs | counted by the walk of `sys.toLmx` with its first run on the kernel's sources |
| records | 4,472 | the same run |
| lines and bytes of the C | 312,148 and 23,626,638 | 32,966 and 1,890,668 (the C of 12:29, beside its text of 4,031,760 bytes) |

The program of generation 1 holds what its compiled methods read of the graph; the bodies are C. The tool of generations 2 and 3 holds the whole kernel as a graph: helper's
measure of the kernel's text is 148,111 cells.
