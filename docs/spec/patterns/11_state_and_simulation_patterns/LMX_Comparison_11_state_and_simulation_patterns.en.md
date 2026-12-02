# State and sequential simulations

Revision of December 2, 2026. Complete listing sizes.

## State and sequential simulations

### Two LMX styles and a language pair for each scenario

| ID | Scenario | LMX procedural | LMX functional | Language 1 | Characters | Language 2 | Characters |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 106 | Double Buffer | 917 | 1166 | C++ | 516 | Go | <span style="color:#176233"><u>478</u></span> |
| 107 | Dirty Flag | 832 | 776 | C++ | 555 | JavaScript | <span style="color:#176233"><u>438</u></span> |
| 108 | Fixed Timestep Game Loop | 942 | 1106 | C++ | 713 | JavaScript | <span style="color:#176233"><u>501</u></span> |

The pair is selected for each mechanism: C++/Go for buffers, and C++/JavaScript for the cache and frame simulation.

Three additional patterns with explicit state, effects, and finite reproducible scenarios. The two LMX forms use one shared mechanism per example.

Both LMX variants are published for functional client scenarios: procedural with an explicit algorithm, and functional with shared operations and composition. They preserve one observable contract. No single variant is selected on brevity. Shared library implementations are counted separately and are not duplicated across styles.

All non-whitespace Unicode characters in the complete listing shown are counted, including declarations, local helper methods, comments, and Throws. Error lists are copied from called methods where this preserves the contract; the copy text and all additional failures are included in the size. Green underlining marks the smallest number in a comparable row; ties highlight all winners.

LMX parser/runtime: NOT_RUN for modified listings. Source and publication checks do not constitute execution of the language. Code size does not measure speed or memory usage.

The same numerical data is used in Markdown, PDF, and XLSX. The machine-readable source is PUBLICATION_DATA.json at the root of the patterns directory; the generator is tools/build_publication_data.py.
