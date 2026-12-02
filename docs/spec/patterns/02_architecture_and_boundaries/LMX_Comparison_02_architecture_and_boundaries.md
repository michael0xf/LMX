# Архитектура и границы компонентов

Редакция 1 декабря 2026 года. Полные размеры листингов.

## Архитектура и границы компонентов

### Сравнения

| ID | Паттерн | LMX | Java | Go | Граница |
| ---: | --- | ---: | ---: | ---: | --- |
| 005 | [Layered Architecture](005_layered_architecture_comparision.md) | 195 / 16 | 274 / 10 | 217 / 5 | Ядро сценария |
| 006 | [Hexagonal Architecture (Ports and Adapters)](006_hexagonal_architecture_comparision.md) | 183 / 14 | 264 / 9 | 183 / 5 | Ядро сценария |
| 007 | [Clean Architecture](007_clean_architecture_comparision.md) | 301 / 22 | 341 / 9 | 268 / 7 | Ядро сценария |
| 008 | [Onion Architecture](008_onion_architecture_comparision.md) | 236 / 20 | 363 / 13 | 308 / 8 | Ядро сценария |
| 009 | [Microservices](009_microservices_comparision.md) | 186 / 11 | 241 / 7 | 211 / 6 | Протокол и порты |
| 010 | [Event-Driven Architecture](010_event_driven_architecture_comparision.md) | 215 / 13 | 263 / 11 | 241 / 8 | Протокол и порты |
| 013 | [Pipe and Filter](013_pipe_and_filter_comparision.md) | 309 / 17 | 374 / 11 | 246 / 6 | Использование библиотеки |
| 093 | [Pipe — implementation](093_pipe_implementation_comparision.md) | 390 / 19 | 215 / 8 | 111 / 5 | Реализация библиотеки |
| 014 | [Blackboard](014_blackboard_comparision.md) | 355 / 24 | 351 / 18 | 325 / 18 | Ядро сценария |
| 015 | [Microkernel / Plug-in](015_microkernel_comparision.md) | 364 / 22 | 356 / 14 | 326 / 10 | Ядро сценария |
| 046 | [Anti-Corruption Layer (ACL)](046_anti_corruption_layer_comparision.md) | 165 / 15 | 177 / 6 | 162 / 5 | Ядро сценария |
| 047 | [Strangler Fig](047_strangler_fig_comparision.md) | 316 / 20 | 309 / 15 | 227 / 12 | Протокол и порты |

Java представляет явные интерфейсы, классы и модульную серверную разработку; Go — композицию функций и небольшие сервисные контракты. Пара позволяет проверить, требует ли паттерн иерархии классов или достаточно одинаковых границ и эффектов.

Все 11 исходных позиций сохранены. Layered, Hexagonal, Clean и Onion перекрываются по приёмам, но различаются акцентом на направления зависимостей. Message служит владельцем изменяемого состояния. Microservices/EDA/Strangler учитывают описанный HTTP и Message transport; их листинги показывают ядро и точные порты, а не обещают реализованную инфраструктуру.

Считаются все непробельные Unicode-символы полного показанного листинга, включая объявления, локальные вспомогательные методы, комментарии и Throws. Списки ошибок копируются из вызываемых методов там, где это сохраняет контракт; текст copy и всех дополнительных отказов входит в размер. Зелёным подчёркивается минимальное число в сопоставимой строке; при равенстве — все победители.

LMX parser/runtime: NOT_RUN для изменённых листингов. Проверки исходников и публикации не являются исполнением языка. Размер кода не измеряет скорость или расход памяти.

Одинаковые числовые данные используются в Markdown, PDF и XLSX. Машинный источник — PUBLICATION_DATA.json в корне каталога patterns; генератор — tools/build_publication_data.py.
