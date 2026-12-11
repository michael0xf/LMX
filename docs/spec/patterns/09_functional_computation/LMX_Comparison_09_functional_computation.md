# Функциональные вычисления

Числа в таблице показывают, сколько символов занимает каждое решение без учёта пробелов и переносов строк. В одной строке сравниваются решения одной задачи. Минимум выделен зелёным и подчёркнут.

### Два стиля LMX: один договор

| ID | Сценарий | LMX процедурный | LMX функциональный | Haskell | Scala |
| --- | --- | --- | --- | --- | --- |
| 082 | [Monad](082_monad_comparision.md) | 191 | 183 | <span style="color:#176233"><u>125</u></span> | 135 |
| 083 | [Trampoline](083_trampoline_comparision.md) | <span style="color:#176233"><u>82</u></span> | 357 | 307 | 265 |
| 084 | [Execute Around](084_execute_around_comparision.md) | 745 | 623 | 642 | <span style="color:#176233"><u>521</u></span> |
| 085 | [Currying](085_currying_comparision.md) | 501 | 207 | <span style="color:#176233"><u>131</u></span> | 169 |
| Итого | — | 1519 | 1370 | 1205 | <span style="color:#176233"><u>1090</u></span> |

### Общие реализации библиотеки

| ID | Компонент | LMX — реализация | Haskell | Scala |
| --- | --- | --- | --- | --- |
| 091 | [Maybe container and bind implementation](091_maybe_container_and_bind_implementation_comparision.md) | 389 | 271 | <span style="color:#176233"><u>265</u></span> |
| 092 | [Trampoline container and runner implementation](092_trampoline_container_and_runner_implementation_comparision.md) | 559 | <span style="color:#176233"><u>198</u></span> | 303 |
| 098 | [Execute Around implementation](098_execute_around_implementation_comparision.md) | 401 | <span style="color:#176233"><u>390</u></span> | 836 |
| 099 | [General partial-application implementation](099_integer_partial_application_implementation_comparision.md) | 497 | 699 | <span style="color:#176233"><u>263</u></span> |

Haskell даёт естественный контроль для Maybe/Monad и каррирования. Scala сочетает функциональные приёмы с JVM, явным батутом и обычным управлением ресурсами. Эти языки выбраны за подходящие механизмы, а не для универсального рейтинга краткости.

Четыре задачи имеют две полные LMX-записи: процедурную и функциональную. Haskell и Scala сохраняют контрольные договоры; в 085 также убраны неиспользуемая переменная и одноразовое промежуточное имя. Четыре реализации ядра сравниваются отдельно и имеют по одному общему LMX-телу.

Для функциональных клиентских сценариев опубликованы оба варианта LMX: процедурный с явным алгоритмом и функциональный с общими операциями и композицией. Они сохраняют один наблюдаемый договор. Выбор единственного варианта по краткости не производится. Общие реализации библиотеки учитываются отдельно и не размножаются по стилям.

[Как сравнивать примеры](../COMPARISON_METHODOLOGY.ru.md).
