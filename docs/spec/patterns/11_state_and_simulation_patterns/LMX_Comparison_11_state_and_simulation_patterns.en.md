# State and sequential simulations

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

### Two LMX styles and a language pair for each scenario

| ID | Scenario | LMX procedural | LMX functional | Language 1 | Characters | Language 2 | Characters |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 106 | [Double Buffer](106_double_buffer_comparision.en.md) | 917 | 1166 | C++ | 516 | Go | <span style="color:#176233"><u>478</u></span> |
| 107 | [Dirty Flag](107_dirty_flag_comparision.en.md) | 832 | 776 | C++ | 555 | JavaScript | <span style="color:#176233"><u>438</u></span> |
| 108 | [Fixed Timestep Game Loop](108_fixed_timestep_comparision.en.md) | 942 | 1106 | C++ | 713 | JavaScript | <span style="color:#176233"><u>501</u></span> |

The pair is selected for each mechanism: C++/Go for buffers, and C++/JavaScript for the cache and frame simulation.

Three additional patterns with explicit state, effects, and finite reproducible scenarios. The two LMX forms use one shared mechanism per example.

Both LMX variants are published for functional client scenarios: procedural with an explicit algorithm, and functional with shared operations and composition. They preserve one observable contract. No single variant is selected on brevity. Shared library implementations are counted separately and are not duplicated across styles.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
