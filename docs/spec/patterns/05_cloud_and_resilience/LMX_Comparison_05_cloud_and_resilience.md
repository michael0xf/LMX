# Облако, HTTP и отказоустойчивость

Числа в таблице показывают, сколько символов занимает каждое решение без учёта пробелов и переносов строк. В одной строке сравниваются решения одной задачи. Минимум выделен зелёным и подчёркнут.

| ID | Сценарий | LMX | Go | C# | Слой |
| --- | --- | --- | --- | --- | --- |
| 038 | [Circuit Breaker](038_circuit_breaker_comparision.md) | 216 | 205 | <span style="color:#176233"><u>200</u></span> | Сценарий |
| 039 | [Retry](039_retry_comparision.md) | 264 | <span style="color:#176233"><u>112</u></span> | 125 | Общий клиент |
| 097 | [Retry Library — Implementation](097_retry_library_implementation_comparision.md) | 715 | <span style="color:#176233"><u>276</u></span> | 420 | Реализация |
| 040 | [Bulkhead](040_bulkhead_comparision.md) | <span style="color:#176233"><u>113</u></span> | 238 | 196 | Сценарий |
| 042 | [API Gateway](042_api_gateway_comparision.md) | 187 | 227 | <span style="color:#176233"><u>175</u></span> | Сценарий |
| 043 | [Backends for Frontends](043_backends_for_frontends_comparision.md) | 146 | 136 | <span style="color:#176233"><u>130</u></span> | Сценарий |
| 044 | [Sidecar](044_sidecar_comparision.md) | 132 | <span style="color:#176233"><u>130</u></span> | 204 | Сценарий |
| 045 | [Ambassador](045_ambassador_comparision.md) | 219 | 177 | <span style="color:#176233"><u>167</u></span> | Общий клиент |
| 049 | [Cache-Aside](049_cache_aside_comparision.md) | <span style="color:#176233"><u>182</u></span> | 234 | 222 | Сценарий |
| 052 | [Throttling](052_throttling_comparision.md) | 179 | 177 | <span style="color:#176233"><u>170</u></span> | Сценарий |
| 053 | [Queue-Based Load Leveling](053_queue_based_load_leveling_comparision.md) | <span style="color:#176233"><u>113</u></span> | 189 | 202 | Сценарий |
| 054 | [Competing Consumers](054_competing_consumers_comparision.md) | 242 | <span style="color:#176233"><u>233</u></span> | 445 | Сценарий |
| 056 | [Health Endpoint Monitoring](056_health_endpoint_monitoring_comparision.md) | 96 | 84 | <span style="color:#176233"><u>77</u></span> | Сценарий |
| 087 | [Backpressure](087_backpressure_comparision.md) | 187 | 194 | <span style="color:#176233"><u>166</u></span> | Сценарий |

Go и C# дают два привычных стиля сетевых сервисов: функции/каналы и .NET delegates/Channel. Сравнивается прикладной алгоритм поверх одинаково описанных transport/provider контрактов; развёртывание учитывается отдельно.

Сохранены все 12 исходных паттернов группы и добавленный Backpressure. Retry и Ambassador используют общую прикладную RetryLibrary; её полный алгоритм показан отдельным примером реализации. LMX использует Message и уже определённый HTTP-профиль. HTTP admission, исполнение операции и семантический успех различаются. Общая обвязка перечислена отдельно и не считается бесплатной.

[Как сравнивать примеры](../COMPARISON_METHODOLOGY.ru.md).
