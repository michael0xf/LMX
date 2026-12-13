# State coordination: Message and shared memory

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

| ID | Pattern | LMX | Java | Rust | Boundary |
| ---: | --- | ---: | ---: | ---: | --- |
| 065 | [Read-Write Lock](065_read_write_lock_comparision.en.md) | <span style="color:#176233"><u>113</u></span> | 348 | 239 | Protocol and ports |
| 066 | [Double-Checked Locking](066_double_checked_locking_comparision.en.md) | <span style="color:#176233"><u>133</u></span> | 292 | 179 | Protocol and ports |
| 067 | [Guarded Suspension](067_guarded_suspension_comparision.en.md) | 258 | <span style="color:#176233"><u>208</u></span> | 386 | Protocol and ports |
| 068 | [Balking](068_balking_comparision.en.md) | <span style="color:#176233"><u>120</u></span> | 211 | 296 | Protocol and ports |
| 069 | [Thread-Local Storage](069_thread_local_storage_comparision.en.md) | <span style="color:#176233"><u>80</u></span> | 202 | 157 | Protocol and ports |
| 070 | [Monitor Object](070_monitor_object_comparision.en.md) | <span style="color:#176233"><u>149</u></span> | 184 | 299 | Protocol and ports |

Java shows monitors, volatile, and TLS; Rust shows Mutex/RwLock, OnceLock, and safe access scopes. These expose properties that LMX replaces with Message ownership, rather than making them disappear for free.

All six original patterns are retained separately. The LMX alternative based on Message provides the selected observations, but does not claim to be a shared-memory RW lock, DCL fast path, or OS-thread-local storage. Differences in parallelism, affinity, and latency are stated for each example.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
