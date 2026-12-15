# Объекты, зависимости и композиция

Числа в таблице показывают, сколько символов занимает каждое решение без учёта пробелов и переносов строк. В одной строке сравниваются решения одной задачи. Минимум выделен зелёным и подчёркнут.

| ID | Сценарий | LMX | Java | Python | Слой |
| --- | --- | --- | --- | --- | --- |
| 072 | [Dependency Injection](072_dependency_injection_comparision.md) | 157 | 246 | <span style="color:#176233"><u>154</u></span> | Сценарий |
| 073 | [Service Locator](073_service_locator_comparision.md) | 203 | 238 | <span style="color:#176233"><u>151</u></span> | Сценарий |
| 074 | [Null Object](074_null_object_comparision.md) | 127 | 205 | <span style="color:#176233"><u>98</u></span> | Сценарий |
| 075 | [Object Pool](075_object_pool_comparision.md) | <span style="color:#176233"><u>259</u></span> | 350 | 280 | Сценарий |
| 076 | [Simple Factory](076_simple_factory_comparision.md) | 158 | 155 | <span style="color:#176233"><u>141</u></span> | Сценарий |
| 077 | [Multiton](077_multiton_comparision.md) | <span style="color:#176233"><u>248</u></span> | 283 | 291 | Сценарий |
| 078 | [Marker Interface](078_marker_interface_comparision.md) | 178 | 238 | <span style="color:#176233"><u>177</u></span> | Сценарий |
| 079 | [Fluent Interface](079_fluent_interface_comparision.md) | <span style="color:#176233"><u>204</u></span> | 251 | 220 | Сценарий |
| 080 | [Type Object](080_type_object_comparision.md) | <span style="color:#176233"><u>229</u></span> | 283 | 265 | Сценарий |
| 081 | [Extension Object](081_extension_object_comparision.md) | <span style="color:#176233"><u>249</u></span> | 285 | 308 | Сценарий |

Java показывает номинальные интерфейсы, классы и явные объектные контракты; Python — динамическую композицию и функции. Такое сравнение не вынуждает все языки копировать Java-иерархии и выявляет реальные различия nominal/structural.

В Fluent Interface каждый метод передаёт следующему тот же объект настроек.

[Как сравнивать примеры](../COMPARISON_METHODOLOGY.ru.md).
