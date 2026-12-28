# Inside the start: the translation of an empty program (TOOL-START-COST section 5; 28 December, tool 228 6a9eb0ed1, callgrind)

`count.sh`, `calls.py`, `edges.py`. 8.21 G instructions in all, `Stub load_graph` 5.06 G.

| Part of `load_graph` | G |
| --- | --- |
| `L1Graph read`: the Reader (3 reads of the text) | 3.45 |
| `L1Graph read`: `Builder root_graph` (`owed` 0.28, `blocked` 0.23, `typed` 0.15, `intern` 0.13 inside `root_from_graph`) | 0.99 |
| the rows of machine code (`NativeRows root_from`) | 0.41 |
| `Builder root_bytes_count` (the C block) | 0.14 |
| `names_reserve`, `Splice` | 0.07 |

Counts of the whole run (not of `load_graph` alone):

| What | Calls | G (inclusive) |
| --- | --- | --- |
| records made | 1.29 M (942 k cells by `Graph parent_count_create`, 319 k atoms of the Reader) | |
| named cells bound (`record_bind`) | 835 k | 0.43 |
| spellings asked to intern | 1.84 M, of them 12 672 new | 0.39 |
| `arena_slot lookup` | 13.57 M | 0.70 |
| `arena_place field` | 4.57 M | 1.02 |
| allocations (`arena allocate`) | 3.13 M | 0.45 |
| `Splice … line` (lines of a text, counted) | 1.59 M | 0.54 of its own; 0.76 under `Unit tests_lines`, outside `load_graph` |

A record: about 10 lookups, 3.5 `field`, 0.65 binds, 2.4 allocations.
