# Архитектура и границы компонентов

Числа в таблице показывают, сколько символов занимает каждое решение без учёта пробелов и переносов строк. В одной строке сравниваются решения одной задачи. Минимум выделен зелёным и подчёркнут.

| ID | Сценарий | LMX | Java | Go | Слой |
| --- | --- | --- | --- | --- | --- |
| 005 | [Layered Architecture](005_layered_architecture_comparision.md) | <span style="color:#176233"><u>195</u></span> | 274 | 217 | Сценарий |
| 006 | [Hexagonal Architecture (Ports and Adapters)](006_hexagonal_architecture_comparision.md) | <span style="color:#176233"><u>183</u></span> | 264 | <span style="color:#176233"><u>183</u></span> | Сценарий |
| 007 | [Clean Architecture](007_clean_architecture_comparision.md) | 300 | 341 | <span style="color:#176233"><u>268</u></span> | Сценарий |
| 008 | [Onion Architecture](008_onion_architecture_comparision.md) | <span style="color:#176233"><u>236</u></span> | 363 | 308 | Сценарий |
| 009 | [Microservices](009_microservices_comparision.md) | <span style="color:#176233"><u>186</u></span> | 241 | 211 | Сценарий |
| 010 | [Event-Driven Architecture](010_event_driven_architecture_comparision.md) | <span style="color:#176233"><u>215</u></span> | 263 | 241 | Сценарий |
| 013 | [Pipe and Filter](013_pipe_and_filter_comparision.md) | 309 | 374 | <span style="color:#176233"><u>246</u></span> | Клиент |
| 093 | [Pipe — implementation](093_pipe_implementation_comparision.md) | 369 | 215 | <span style="color:#176233"><u>111</u></span> | Реализация |
| 014 | [Blackboard](014_blackboard_comparision.md) | 355 | 351 | <span style="color:#176233"><u>325</u></span> | Сценарий |
| 015 | [Microkernel / Plug-in](015_microkernel_comparision.md) | 364 | 356 | <span style="color:#176233"><u>326</u></span> | Сценарий |
| 046 | [Anti-Corruption Layer (ACL)](046_anti_corruption_layer_comparision.md) | 165 | 177 | <span style="color:#176233"><u>162</u></span> | Сценарий |
| 047 | [Strangler Fig](047_strangler_fig_comparision.md) | 316 | 309 | <span style="color:#176233"><u>227</u></span> | Сценарий |

Java представляет явные интерфейсы, классы и модульную серверную разработку; Go — композицию функций и небольшие сервисные контракты. Пара позволяет проверить, требует ли паттерн иерархии классов или достаточно одинаковых границ и эффектов.

Layered, Hexagonal, Clean и Onion перекрываются по приёмам, но различаются акцентом на направления зависимостей. Message служит владельцем изменяемого состояния. Microservices/EDA/Strangler учитывают описанный HTTP и Message transport; их листинги показывают ядро и точные порты, а не обещают реализованную инфраструктуру.

[Как сравнивать примеры](../COMPARISON_METHODOLOGY.ru.md).
