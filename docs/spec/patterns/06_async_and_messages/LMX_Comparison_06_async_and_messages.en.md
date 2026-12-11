# Asynchrony, workers, and Message

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

| ID | Pattern | LMX | Go | Erlang | Boundary |
| ---: | --- | ---: | ---: | ---: | --- |
| 058 | [Thread Pool](058_thread_pool_comparision.en.md) | 233 / 20 | 290 / 11 | 322 / 14 | Protocol and ports |
| 059 | [Producer-Consumer](059_producer_consumer_comparision.en.md) | 225 / 17 | 154 / 7 | 276 / 11 | Protocol and ports |
| 060 | [Actor Model](060_actor_model_comparision.en.md) | 100 / 9 | 141 / 8 | 144 / 7 | Protocol and ports |
| 061 | [Active Object](061_active_object_comparision.en.md) | 143 / 14 | 247 / 11 | 194 / 9 | Protocol and ports |
| 062 | [Reactor](062_reactor_comparision.en.md) | 100 / 10 | 157 / 8 | 168 / 8 | Protocol and ports |
| 063 | [Proactor](063_proactor_comparision.en.md) | 140 / 11 | 214 / 8 | 106 / 3 | Protocol and ports |
| 064 | [Future / Promise](064_future_promise_comparision.en.md) | 288 / 21 | 256 / 7 | 292 / 11 | Protocol and ports |
| 071 | [Half-Sync / Half-Async](071_half_sync_half_async_comparision.en.md) | 174 / 15 | 205 / 10 | 259 / 10 | Protocol and ports |
| 088 | [Structured Concurrency](088_structured_concurrency_comparision.en.md) | 316 / 22 | 517 / 20 | 602 / 18 | Protocol and ports |
| 089 | [Supervision Tree](089_supervision_tree_comparision.en.md) | 205 / 14 | 181 / 10 | 269 / 6 | Protocol and ports |
| 090 | [MapReduce](090_map_reduce_comparision.en.md) | 216 / 22 | 290 / 16 | 267 / 7 | Protocol and ports |
| 109 | [Request-Response / Ask](109_request_response_ask_comparision.en.md) | 901 / 52 | 799 / 38 | 1024 / 33 | Protocol and ports |
| 110 | [Become / Selective Stash](110_become_selective_stash_comparision.en.md) | 1067 / 64 | 936 / 43 | 1120 / 36 | Protocol and ports |
| 111 | [Phased Message Lifecycle](111_phased_message_lifecycle_comparision.en.md) | 1478 / 80 | 1233 / 55 | 1858 / 52 | Protocol and ports |
| 112 | [External Blocking Adapter](112_external_blocking_adapter_comparision.en.md) | 832 / 49 | 1031 / 37 | 1109 / 33 | Protocol and ports |

Go shows channels and goroutines, while Erlang shows isolated processes, mail, and OTP supervision. These are characteristic reference implementations for the LMX Message model. The comparisons explicitly distinguish logical workers, OS threads, readiness, and I/O completion.

15 comparisons: basic workers/Message, structured concurrency, supervision, MapReduce, and four explicit application protocols, 109–112. Message retains its standard execution model; physically blocking native operations remain at the L2 boundary.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
