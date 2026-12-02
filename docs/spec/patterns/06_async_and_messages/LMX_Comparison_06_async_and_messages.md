# Асинхронность, исполнители и Message

Редакция 1 декабря 2026 года. Полные размеры листингов.

## Асинхронность, исполнители и Message

### Сравнения

| ID | Паттерн | LMX | Go | Erlang | Граница |
| ---: | --- | ---: | ---: | ---: | --- |
| 058 | [Thread Pool](058_thread_pool_comparision.md) | 233 / 20 | 290 / 11 | 322 / 14 | Протокол и порты |
| 059 | [Producer-Consumer](059_producer_consumer_comparision.md) | 225 / 17 | 154 / 7 | 276 / 11 | Протокол и порты |
| 060 | [Actor Model](060_actor_model_comparision.md) | 100 / 9 | 141 / 8 | 144 / 7 | Протокол и порты |
| 061 | [Active Object](061_active_object_comparision.md) | 143 / 14 | 247 / 11 | 194 / 9 | Протокол и порты |
| 062 | [Reactor](062_reactor_comparision.md) | 100 / 10 | 157 / 8 | 168 / 8 | Протокол и порты |
| 063 | [Proactor](063_proactor_comparision.md) | 140 / 11 | 214 / 8 | 106 / 3 | Протокол и порты |
| 064 | [Future / Promise](064_future_promise_comparision.md) | 288 / 21 | 256 / 7 | 292 / 11 | Протокол и порты |
| 071 | [Half-Sync / Half-Async](071_half_sync_half_async_comparision.md) | 174 / 15 | 205 / 10 | 259 / 10 | Протокол и порты |
| 088 | [Structured Concurrency](088_structured_concurrency_comparision.md) | 316 / 22 | 517 / 20 | 602 / 18 | Протокол и порты |
| 089 | [Supervision Tree](089_supervision_tree_comparision.md) | 205 / 14 | 181 / 10 | 269 / 6 | Протокол и порты |
| 090 | [MapReduce](090_map_reduce_comparision.md) | 216 / 22 | 290 / 16 | 267 / 7 | Протокол и порты |
| 109 | [Request-Response / Ask](109_request_response_ask_comparision.md) | 907 / 52 | 799 / 38 | 1024 / 33 | Протокол и порты |
| 110 | [Become / Selective Stash](110_become_selective_stash_comparision.md) | 1072 / 64 | 936 / 43 | 1120 / 36 | Протокол и порты |
| 111 | [Phased Message Lifecycle](111_phased_message_lifecycle_comparision.md) | 1482 / 80 | 1233 / 55 | 1858 / 52 | Протокол и порты |
| 112 | [External Blocking Adapter](112_external_blocking_adapter_comparision.md) | 837 / 49 | 1031 / 37 | 1109 / 33 | Протокол и порты |

Go показывает каналы и goroutine, Erlang — изолированные процессы, mail и OTP supervision. Это характерные контроли для Message-модели LMX. Сравнения явно различают логического исполнителя, OS thread, readiness и завершение I/O.

15 сравнений: базовые исполнители/Message, structured concurrency, supervision, MapReduce и четыре явных прикладных протокола 109–112. Message сохраняет штатное исполнение; физические блокирующие native операции остаются на L2 boundary.

Считаются все непробельные Unicode-символы полного показанного листинга, включая объявления, локальные вспомогательные методы, комментарии и Throws. Списки ошибок копируются из вызываемых методов там, где это сохраняет контракт; текст copy и всех дополнительных отказов входит в размер. Зелёным подчёркивается минимальное число в сопоставимой строке; при равенстве — все победители.

LMX parser/runtime: NOT_RUN для изменённых листингов. Проверки исходников и публикации не являются исполнением языка. Размер кода не измеряет скорость или расход памяти.

Одинаковые числовые данные используются в Markdown, PDF и XLSX. Машинный источник — PUBLICATION_DATA.json в корне каталога patterns; генератор — tools/build_publication_data.py.
