# Координация состояния: Message и общая память

Числа в таблице показывают, сколько символов занимает каждое решение без учёта пробелов и переносов строк. В одной строке сравниваются решения одной задачи. Минимум выделен зелёным и подчёркнут.

| ID | Сценарий | LMX | Java | Rust | Слой |
| --- | --- | --- | --- | --- | --- |
| 065 | [Read-Write Lock](065_read_write_lock_comparision.md) | <span style="color:#176233"><u>107</u></span> | 348 | 239 | Сценарий |
| 066 | [Double-Checked Locking](066_double_checked_locking_comparision.md) | <span style="color:#176233"><u>117</u></span> | 292 | 179 | Сценарий |
| 067 | [Guarded Suspension](067_guarded_suspension_comparision.md) | 252 | <span style="color:#176233"><u>208</u></span> | 386 | Сценарий |
| 068 | [Balking](068_balking_comparision.md) | <span style="color:#176233"><u>106</u></span> | 211 | 296 | Сценарий |
| 069 | [Thread-Local Storage](069_thread_local_storage_comparision.md) | <span style="color:#176233"><u>70</u></span> | 202 | 157 | Сценарий |
| 070 | [Monitor Object](070_monitor_object_comparision.md) | <span style="color:#176233"><u>143</u></span> | 184 | 299 | Сценарий |

Java показывает мониторы, volatile и TLS; Rust — Mutex/RwLock, OnceLock и безопасные области доступа. Они делают видимыми свойства, которые у LMX заменяются владением Message, а не исчезают бесплатно.

Все шесть исходных паттернов сохранены отдельно. LMX-альтернатива через Message обеспечивает выбранные наблюдения, но не притворяется shared-memory RW lock, DCL fast path или OS-thread-local storage. Различия параллелизма, affinity и latency указаны по каждому примеру.

[Как сравнивать примеры](../COMPARISON_METHODOLOGY.ru.md).
