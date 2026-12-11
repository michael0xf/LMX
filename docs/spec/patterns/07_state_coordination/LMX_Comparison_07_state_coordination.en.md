# State coordination: Message and shared memory

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

| ID | Pattern | LMX | Java | Rust | Boundary |
| ---: | --- | ---: | ---: | ---: | --- |
| 065 | [Read-Write Lock](065_read_write_lock_comparision.en.md) | 107 / 9 | 348 / 14 | 239 / 10 | Protocol and ports |
| 066 | [Double-Checked Locking](066_double_checked_locking_comparision.en.md) | 117 / 10 | 292 / 15 | 179 / 8 | Protocol and ports |
| 067 | [Guarded Suspension](067_guarded_suspension_comparision.en.md) | 273 / 19 | 208 / 11 | 386 / 14 | Protocol and ports |
| 068 | [Balking](068_balking_comparision.en.md) | 106 / 11 | 211 / 6 | 296 / 9 | Protocol and ports |
| 069 | [Thread-Local Storage](069_thread_local_storage_comparision.en.md) | 70 / 6 | 202 / 7 | 157 / 5 | Protocol and ports |
| 070 | [Monitor Object](070_monitor_object_comparision.en.md) | 143 / 11 | 184 / 8 | 299 / 11 | Protocol and ports |

Java shows monitors, volatile, and TLS; Rust shows Mutex/RwLock, OnceLock, and safe access scopes. These expose properties that LMX replaces with Message ownership, rather than making them disappear for free.

All six original patterns are retained separately. The LMX alternative based on Message provides the selected observations, but does not claim to be a shared-memory RW lock, DCL fast path, or OS-thread-local storage. Differences in parallelism, affinity, and latency are stated for each example.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
