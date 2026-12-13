# Асинхронность, исполнители и Message

Числа в таблице показывают, сколько символов занимает каждое решение без учёта пробелов и переносов строк. В одной строке сравниваются решения одной задачи. Минимум выделен зелёным и подчёркнут.

| ID | Сценарий | LMX | Go | Erlang | Слой |
| --- | --- | --- | --- | --- | --- |
| 058 | [Thread Pool](058_thread_pool_comparision.md) | <span style="color:#176233"><u>243</u></span> | 290 | 322 | Сценарий |
| 059 | [Producer-Consumer](059_producer_consumer_comparision.md) | 231 | <span style="color:#176233"><u>154</u></span> | 276 | Сценарий |
| 060 | [Actor Model](060_actor_model_comparision.md) | <span style="color:#176233"><u>106</u></span> | 141 | 144 | Сценарий |
| 061 | [Active Object](061_active_object_comparision.md) | <span style="color:#176233"><u>141</u></span> | 247 | 194 | Сценарий |
| 062 | [Reactor](062_reactor_comparision.md) | <span style="color:#176233"><u>100</u></span> | 157 | 168 | Сценарий |
| 063 | [Proactor](063_proactor_comparision.md) | 130 | 214 | <span style="color:#176233"><u>106</u></span> | Сценарий |
| 064 | [Future / Promise](064_future_promise_comparision.md) | 277 | <span style="color:#176233"><u>256</u></span> | 292 | Сценарий |
| 071 | [Half-Sync / Half-Async](071_half_sync_half_async_comparision.md) | <span style="color:#176233"><u>176</u></span> | 205 | 259 | Сценарий |
| 088 | [Structured Concurrency](088_structured_concurrency_comparision.md) | <span style="color:#176233"><u>360</u></span> | 517 | 602 | Сценарий |
| 089 | [Supervision Tree](089_supervision_tree_comparision.md) | 211 | <span style="color:#176233"><u>181</u></span> | 269 | Сценарий |
| 090 | [MapReduce](090_map_reduce_comparision.md) | <span style="color:#176233"><u>224</u></span> | 290 | 267 | Сценарий |
| 109 | [Request-Response / Ask](109_request_response_ask_comparision.md) | 1039 | <span style="color:#176233"><u>799</u></span> | 1024 | Сценарий |
| 110 | [Become / Selective Stash](110_become_selective_stash_comparision.md) | 1290 | <span style="color:#176233"><u>936</u></span> | 1120 | Сценарий |
| 111 | [Phased Message Lifecycle](111_phased_message_lifecycle_comparision.md) | 1710 | <span style="color:#176233"><u>1233</u></span> | 1858 | Сценарий |
| 112 | [External Blocking Adapter](112_external_blocking_adapter_comparision.md) | <span style="color:#176233"><u>975</u></span> | 1031 | 1109 | Сценарий |

Go показывает каналы и goroutine, Erlang — изолированные процессы, mail и OTP supervision. Это характерные контроли для Message-модели LMX. Сравнения явно различают логического исполнителя, OS thread, readiness и завершение I/O.

15 сравнений: базовые исполнители/Message, structured concurrency, supervision, MapReduce и четыре явных прикладных протокола 109–112. Message сохраняет штатное исполнение; физические блокирующие native операции остаются на L2 boundary.

[Как сравнивать примеры](../COMPARISON_METHODOLOGY.ru.md).
