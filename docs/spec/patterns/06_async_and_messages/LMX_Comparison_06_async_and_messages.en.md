# Asynchrony, workers, and Message

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

| ID | Pattern | LMX | Go | Erlang | Boundary |
| ---: | --- | ---: | ---: | ---: | --- |
| 058 | [Thread Pool](058_thread_pool_comparision.en.md) | <span style="color:#176233"><u>243</u></span> | 290 | 322 | Protocol and ports |
| 059 | [Producer-Consumer](059_producer_consumer_comparision.en.md) | 231 | <span style="color:#176233"><u>154</u></span> | 276 | Protocol and ports |
| 060 | [Actor Model](060_actor_model_comparision.en.md) | <span style="color:#176233"><u>106</u></span> | 141 | 144 | Protocol and ports |
| 061 | [Active Object](061_active_object_comparision.en.md) | <span style="color:#176233"><u>141</u></span> | 247 | 194 | Protocol and ports |
| 062 | [Reactor](062_reactor_comparision.en.md) | <span style="color:#176233"><u>100</u></span> | 157 | 168 | Protocol and ports |
| 063 | [Proactor](063_proactor_comparision.en.md) | 130 | 214 | <span style="color:#176233"><u>106</u></span> | Protocol and ports |
| 064 | [Future / Promise](064_future_promise_comparision.en.md) | 277 | <span style="color:#176233"><u>256</u></span> | 292 | Protocol and ports |
| 071 | [Half-Sync / Half-Async](071_half_sync_half_async_comparision.en.md) | <span style="color:#176233"><u>176</u></span> | 205 | 259 | Protocol and ports |
| 088 | [Structured Concurrency](088_structured_concurrency_comparision.en.md) | <span style="color:#176233"><u>360</u></span> | 517 | 602 | Protocol and ports |
| 089 | [Supervision Tree](089_supervision_tree_comparision.en.md) | 211 | <span style="color:#176233"><u>181</u></span> | 269 | Protocol and ports |
| 090 | [MapReduce](090_map_reduce_comparision.en.md) | <span style="color:#176233"><u>224</u></span> | 290 | 267 | Protocol and ports |
| 109 | [Request-Response / Ask](109_request_response_ask_comparision.en.md) | 1039 | <span style="color:#176233"><u>799</u></span> | 1024 | Protocol and ports |
| 110 | [Become / Selective Stash](110_become_selective_stash_comparision.en.md) | 1290 | <span style="color:#176233"><u>936</u></span> | 1120 | Protocol and ports |
| 111 | [Phased Message Lifecycle](111_phased_message_lifecycle_comparision.en.md) | 1710 | <span style="color:#176233"><u>1233</u></span> | 1858 | Protocol and ports |
| 112 | [External Blocking Adapter](112_external_blocking_adapter_comparision.en.md) | <span style="color:#176233"><u>975</u></span> | 1031 | 1109 | Protocol and ports |

Go shows channels and goroutines, while Erlang shows isolated processes, mail, and OTP supervision. These are characteristic reference implementations for the LMX Message model. The comparisons explicitly distinguish logical workers, OS threads, readiness, and I/O completion.

15 comparisons: basic workers/Message, structured concurrency, supervision, MapReduce, and four explicit application protocols, 109–112. Message retains its standard execution model; physically blocking native operations remain at the L2 boundary.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
