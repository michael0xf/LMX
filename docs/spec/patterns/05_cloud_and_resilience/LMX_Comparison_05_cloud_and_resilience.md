# Облако, HTTP и отказоустойчивость

Редакция 1 декабря 2026 года. Полные размеры листингов.

## Облако, HTTP и отказоустойчивость

### Сравнения

| ID | Паттерн | LMX | Go | C# | Граница |
| ---: | --- | ---: | ---: | ---: | --- |
| 038 | [Circuit Breaker](038_circuit_breaker_comparision.md) | 216 / 18 | 205 / 8 | 200 / 10 | Протокол и порты |
| 039 | [Retry](039_retry_comparision.md) | 263 / 13 | 112 / 4 | 125 / 4 | Клиент общего компонента |
| 097 | [Retry Library — Implementation](097_retry_library_implementation_comparision.md) | 747 / 37 | 276 / 14 | 420 / 20 | Реализация библиотеки |
| 040 | [Bulkhead](040_bulkhead_comparision.md) | 113 / 11 | 238 / 7 | 196 / 6 | Протокол и порты |
| 042 | [API Gateway](042_api_gateway_comparision.md) | 189 / 10 | 227 / 9 | 175 / 7 | Протокол и порты |
| 043 | [Backends for Frontends](043_backends_for_frontends_comparision.md) | 146 / 10 | 136 / 3 | 130 / 3 | Протокол и порты |
| 044 | [Sidecar](044_sidecar_comparision.md) | 132 / 12 | 130 / 4 | 204 / 5 | Протокол и порты |
| 045 | [Ambassador](045_ambassador_comparision.md) | 220 / 8 | 177 / 5 | 167 / 5 | Клиент общего компонента |
| 049 | [Cache-Aside](049_cache_aside_comparision.md) | 182 / 15 | 234 / 7 | 222 / 9 | Протокол и порты |
| 052 | [Throttling](052_throttling_comparision.md) | 179 / 14 | 177 / 7 | 170 / 9 | Протокол и порты |
| 053 | [Queue-Based Load Leveling](053_queue_based_load_leveling_comparision.md) | 113 / 10 | 189 / 6 | 202 / 7 | Протокол и порты |
| 054 | [Competing Consumers](054_competing_consumers_comparision.md) | 242 / 24 | 233 / 9 | 445 / 11 | Протокол и порты |
| 056 | [Health Endpoint Monitoring](056_health_endpoint_monitoring_comparision.md) | 96 / 9 | 84 / 5 | 77 / 2 | Протокол и порты |
| 087 | [Backpressure](087_backpressure_comparision.md) | 187 / 17 | 194 / 6 | 166 / 8 | Протокол и порты |

Go и C# дают два привычных стиля сетевых сервисов: функции/каналы и .NET delegates/Channel. Сравнивается прикладной алгоритм поверх одинаково описанных transport/provider контрактов; развёртывание учитывается отдельно.

Сохранены все 12 исходных паттернов группы и добавленный Backpressure. Retry и Ambassador используют общую прикладную RetryLibrary; её полный алгоритм показан отдельным примером реализации. LMX использует Message и уже определённый HTTP-профиль. HTTP admission, исполнение операции и семантический успех различаются. Общая обвязка перечислена отдельно и не считается бесплатной.

Считаются все непробельные Unicode-символы полного показанного листинга, включая объявления, локальные вспомогательные методы, комментарии и Throws. Списки ошибок копируются из вызываемых методов там, где это сохраняет контракт; текст copy и всех дополнительных отказов входит в размер. Зелёным подчёркивается минимальное число в сопоставимой строке; при равенстве — все победители.

LMX parser/runtime: NOT_RUN для изменённых листингов. Проверки исходников и публикации не являются исполнением языка. Размер кода не измеряет скорость или расход памяти.

Одинаковые числовые данные используются в Markdown, PDF и XLSX. Машинный источник — PUBLICATION_DATA.json в корне каталога patterns; генератор — tools/build_publication_data.py.
