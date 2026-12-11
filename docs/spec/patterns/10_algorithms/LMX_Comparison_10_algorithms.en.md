# Common algorithms

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

### Two LMX styles and a language pair for each scenario

| ID | Scenario | LMX procedural | LMX functional | Language 1 | Characters | Language 2 | Characters |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 100 | [Lower bound / binary boundary search](100_lower_bound_comparision.en.md) | 532 | 820 | Python | <span style="color:#176233"><u>182</u></span> | C++ | 328 |
| 101 | [Breadth-first search / BFS](101_breadth_first_search_comparision.en.md) | 1259 | 1413 | Python | <span style="color:#176233"><u>293</u></span> | Java | 447 |
| 102 | [Kahn topological sort / dependency order](102_topological_sort_comparision.en.md) | 1579 | 1829 | Python | <span style="color:#176233"><u>333</u></span> | Java | 423 |
| 103 | [Union–find / disjoint sets](103_union_find_comparision.en.md) | 1724 | 1678 | C++ | <span style="color:#176233"><u>578</u></span> | Java | 608 |
| 104 | [Levenshtein distance / edit distance](104_edit_distance_comparision.en.md) | 1197 | 1530 | Python | <span style="color:#176233"><u>296</u></span> | JavaScript | 388 |
| 105 | [Dijkstra / weighted shortest paths](105_dijkstra_comparision.en.md) | 1592 | 1683 | Python | <span style="color:#176233"><u>443</u></span> | C++ | 753 |

Languages are chosen by task: generic search and weighted graphs use Python/C++; traversals and dependencies use Python/Java; indexed union-find uses C++/Java; token processing uses Python/JavaScript.

Six complete algorithms for arbitrary valid inputs. Shared LMX bodies exist once and are included in the complete boundary.

Both LMX variants are published for functional client scenarios: procedural with an explicit algorithm, and functional with shared operations and composition. They preserve one observable contract. No single variant is selected on brevity. Shared library implementations are counted separately and are not duplicated across styles.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
