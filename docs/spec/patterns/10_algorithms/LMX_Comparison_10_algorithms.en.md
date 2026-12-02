# Common algorithms

Revision of December 2, 2026. Complete listing sizes.

## Common algorithms

### Two LMX styles and a language pair for each scenario

| ID | Scenario | LMX procedural | LMX functional | Language 1 | Characters | Language 2 | Characters |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 100 | Lower bound / binary boundary search | 532 | 820 | Python | <span style="color:#176233"><u>182</u></span> | C++ | 328 |
| 101 | Breadth-first search / BFS | 1259 | 1413 | Python | <span style="color:#176233"><u>293</u></span> | Java | 447 |
| 102 | Kahn topological sort / dependency order | 1579 | 1829 | Python | <span style="color:#176233"><u>333</u></span> | Java | 423 |
| 103 | Union–find / disjoint sets | 1724 | 1678 | C++ | <span style="color:#176233"><u>578</u></span> | Java | 608 |
| 104 | Levenshtein distance / edit distance | 1197 | 1530 | Python | <span style="color:#176233"><u>296</u></span> | JavaScript | 388 |
| 105 | Dijkstra / weighted shortest paths | 1592 | 1683 | Python | <span style="color:#176233"><u>443</u></span> | C++ | 753 |

Languages are chosen by task: generic search and weighted graphs use Python/C++; traversals and dependencies use Python/Java; indexed union-find uses C++/Java; token processing uses Python/JavaScript.

Six complete algorithms for arbitrary valid inputs. Shared LMX bodies exist once and are included in the complete boundary.

Both LMX variants are published for functional client scenarios: procedural with an explicit algorithm, and functional with shared operations and composition. They preserve one observable contract. No single variant is selected on brevity. Shared library implementations are counted separately and are not duplicated across styles.

All non-whitespace Unicode characters in the complete listing shown are counted, including declarations, local helper methods, comments, and Throws. Error lists are copied from called methods where this preserves the contract; the copy text and all additional failures are included in the size. Green underlining marks the smallest number in a comparable row; ties highlight all winners.

LMX parser/runtime: NOT_RUN for modified listings. Source and publication checks do not constitute execution of the language. Code size does not measure speed or memory usage.

The same numerical data is used in Markdown, PDF, and XLSX. The machine-readable source is PUBLICATION_DATA.json at the root of the patterns directory; the generator is tools/build_publication_data.py.
