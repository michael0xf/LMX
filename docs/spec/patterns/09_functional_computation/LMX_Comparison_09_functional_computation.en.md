# Functional computation

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

### Two LMX styles: one contract

| ID | Scenario | LMX procedural | LMX functional | Haskell | Scala |
| --- | --- | --- | --- | --- | --- |
| 082 | [Monad](082_monad_comparision.en.md) | 192 | 183 | <span style="color:#176233"><u>125</u></span> | 135 |
| 083 | [Trampoline](083_trampoline_comparision.en.md) | <span style="color:#176233"><u>82</u></span> | 357 | 307 | 265 |
| 084 | [Execute Around](084_execute_around_comparision.en.md) | 748 | 626 | 642 | <span style="color:#176233"><u>521</u></span> |
| 085 | [Currying](085_currying_comparision.en.md) | 502 | 207 | <span style="color:#176233"><u>131</u></span> | 169 |
| Total | — | 1524 | 1373 | 1205 | <span style="color:#176233"><u>1090</u></span> |

### Shared library implementations

| ID | Component | LMX — implementation | Haskell | Scala |
| --- | --- | --- | --- | --- |
| 091 | [Maybe container and bind implementation](091_maybe_container_and_bind_implementation_comparision.en.md) | 421 | 271 | <span style="color:#176233"><u>265</u></span> |
| 092 | [Trampoline container and runner implementation](092_trampoline_container_and_runner_implementation_comparision.en.md) | 574 | <span style="color:#176233"><u>198</u></span> | 303 |
| 098 | [Execute Around implementation](098_execute_around_implementation_comparision.en.md) | 404 | <span style="color:#176233"><u>390</u></span> | 836 |
| 099 | [General partial-application implementation](099_integer_partial_application_implementation_comparision.en.md) | 500 | 699 | <span style="color:#176233"><u>263</u></span> |

Haskell provides a natural reference for Maybe/Monad and currying. Scala combines functional techniques with the JVM, an explicit trampoline, and ordinary resource management. These languages were selected for suitable mechanisms, not for a universal brevity ranking.

Four tasks have two complete LMX forms: procedural and functional. Haskell and Scala retain the reference contracts; in 085, an unused variable and a one-use intermediate name were also removed. Four core implementations are compared separately, each with one shared LMX body.

Both LMX variants are published for functional client scenarios: procedural with an explicit algorithm, and functional with shared operations and composition. They preserve one observable contract. No single variant is selected on brevity. Shared library implementations are counted separately and are not duplicated across styles.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
