# Functional computation

Revision of December 2, 2026. Complete listing sizes.

## Functional computation

### Two LMX styles: one contract

| ID | Scenario | LMX procedural | LMX functional | Haskell | Scala |
| --- | --- | --- | --- | --- | --- |
| 082 | Monad | 192 | 183 | <span style="color:#176233"><u>125</u></span> | 135 |
| 083 | Trampoline | <span style="color:#176233"><u>82</u></span> | 357 | 307 | 265 |
| 084 | Execute Around | 748 | 626 | 642 | <span style="color:#176233"><u>521</u></span> |
| 085 | Currying | 502 | 207 | <span style="color:#176233"><u>131</u></span> | 169 |
| Total | — | 1524 | 1373 | 1205 | <span style="color:#176233"><u>1090</u></span> |

### Shared library implementations

| ID | Component | LMX — implementation | Haskell | Scala |
| --- | --- | --- | --- | --- |
| 091 | Maybe container and bind implementation | 421 | 271 | <span style="color:#176233"><u>265</u></span> |
| 092 | Trampoline container and runner implementation | 574 | <span style="color:#176233"><u>198</u></span> | 303 |
| 098 | Execute Around implementation | 404 | <span style="color:#176233"><u>390</u></span> | 836 |
| 099 | General partial-application implementation | 500 | 699 | <span style="color:#176233"><u>263</u></span> |

Haskell provides a natural reference for Maybe/Monad and currying. Scala combines functional techniques with the JVM, an explicit trampoline, and ordinary resource management. These languages were selected for suitable mechanisms, not for a universal brevity ranking.

Four tasks have two complete LMX forms: procedural and functional. Haskell and Scala retain the reference contracts; in 085, an unused variable and a one-use intermediate name were also removed. Four core implementations are compared separately, each with one shared LMX body.

Both LMX variants are published for functional client scenarios: procedural with an explicit algorithm, and functional with shared operations and composition. They preserve one observable contract. No single variant is selected on brevity. Shared library implementations are counted separately and are not duplicated across styles.

All non-whitespace Unicode characters in the complete listing shown are counted, including declarations, local helper methods, comments, and Throws. Error lists are copied from called methods where this preserves the contract; the copy text and all additional failures are included in the size. Green underlining marks the smallest number in a comparable row; ties highlight all winners.

LMX parser/runtime: NOT_RUN for modified listings. Source and publication checks do not constitute execution of the language. Code size does not measure speed or memory usage.

The same numerical data is used in Markdown, PDF, and XLSX. The machine-readable source is PUBLICATION_DATA.json at the root of the patterns directory; the generator is tools/build_publication_data.py.
