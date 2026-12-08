# kann:kann — справка по методам

Закреплённая версия исходников: `r557 (Kautodiff r556); pinned snapshot 2025-06-06`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_493263fca773885a"></a>
## `kad_1minus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_1minus ( kad_node_t * x )
```

f(x) = 1 - х

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_1minus`](../ml.lm2#L1637):**

```lm2
ml\kann\kad_1minus(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-121) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:180](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L180)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_1minus](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L180)


<a id="method-capi_80dab22db0aeaf31"></a>
## `kad_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_add ( kad_node_t * x , kad_node_t * y )
```

operator, принимающие два операнда

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_add`](../ml.lm2#L1721):**

```lm2
ml\kann\kad_add(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-102) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:147](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L147) · [kautodiff.h:148](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L148)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_add](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L148)


<a id="method-capi_6fc5b2ad9b567664"></a>
## `kad_avg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов-операндов, передаваемых этой операции графа с несколькими входами. † |
| `x` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_avg ( int n , kad_node_t * * x )
```

operator, принимающие неопределенное количество операндов (например, объединение в пул)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_avg`](../ml.lm2#L776):**

```lm2
ml\kann\kad_avg(input_n input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-240)

Источник: [kautodiff.h:187](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L187) · [kautodiff.h:188](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L188)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_avg](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L188)


<a id="method-capi_0d27fe4c69897794"></a>
## `kad_avg1d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `kernel_size` | `int` | Пространственная длина одномерного ядра или окна объединения. † |
| `stride` | `int` | Шаг между соседними окнами одномерной свёртки или объединения. † |
| `pad` | `int` | Дополнение соответствующего пространственного измерения, включая поддерживаемые библиотекой автоматические режимы. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_avg1d ( kad_node_t * x , int kernel_size , int stride , int pad )
```

Среднее объединение 1D

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_avg1d`](../ml.lm2#L1195):**

```lm2
ml\kann\kad_avg1d(input_x input_kernel_size input_stride input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-216)

Источник: [kautodiff.h:169](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L169)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_avg1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L169)


<a id="method-capi_1f4d7d8662a7a2f8"></a>
## `kad_ce_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_ce_bin ( kad_node_t * x , kad_node_t * y )
```

двоичная кросс-энтропия для (0,1)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_ce_bin`](../ml.lm2#L1728):**

```lm2
ml\kann\kad_ce_bin(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-108) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:158](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L158)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_ce_bin](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L158)


<a id="method-capi_d1db985db8c3b958"></a>
## `kad_ce_bin_neg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_ce_bin_neg ( kad_node_t * x , kad_node_t * y )
```

двоичная кросс-энтропия для (-1,1)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_ce_bin_neg`](../ml.lm2#L1735):**

```lm2
ml\kann\kad_ce_bin_neg(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-109) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:159](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L159)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_ce_bin_neg](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L159)


<a id="method-capi_a3b11324a4cc9e7e"></a>
## `kad_ce_multi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_ce_multi ( kad_node_t * x , kad_node_t * y )
```

многоклассовая кросс-энтропия; x — предсказание, а y — истина

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_ce_multi`](../ml.lm2#L1742):**

```lm2
ml\kann\kad_ce_multi(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-107) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:157](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L157)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_ce_multi](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L157)


<a id="method-capi_9d3550c78423a741"></a>
## `kad_ce_multi_weighted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pred` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `truth` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `weight` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_ce_multi_weighted ( kad_node_t * pred , kad_node_t * truth , kad_node_t * weight )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_ce_multi_weighted`](../ml.lm2#L1627):**

```lm2
ml\kann\kad_ce_multi_weighted(input_pred input_truth input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-125)

Источник: [kautodiff.h:160](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L160)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_ce_multi_weighted](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L160)


<a id="method-capi_aae615381212e700"></a>
## `kad_check_grad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов в скомпилированном графе вычислений. † |
| `a` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `from` | `int` | Индекс узла скалярного результата, аналитический градиент которого проверяется численно. † |

```c
void kad_check_grad ( int n , kad_node_t * * a , int from )
```

**Нативный результат:** `void`.

**Форма вызова [`kad_check_grad`](../ml.lm2#L818):**

```lm2
ml\kann\kad_check_grad(input_n input_a input_from)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:2407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2407)

Источник: [kautodiff.h:224](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L224)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_check_grad](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L224)


<a id="method-capi_1c6ca95c37cb29f1"></a>
## `kad_clone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов в скомпилированном графе вычислений. † |
| `v` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `batch_size` | `int` | Размер пакета для графа; синхронизация также поддерживает предусмотренный режим запроса. † |

**Тип результата LMX:** `@@kad_node_t`.

```c
kad_node_t * * kad_clone ( int n , kad_node_t * * v , int batch_size )
```

**Нативный результат:** `kad_node_t * *`.

**Форма вызова [`kad_clone`](../ml.lm2#L852):**

```lm2
ml\kann\kad_clone(input_n input_v input_batch_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-698)

Источник: [kautodiff.h:140](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L140)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_clone](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L140)


<a id="method-capi_95a3f31afcb314b8"></a>
## `kad_cmul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_cmul ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x * y^T (произведение матрицы по столбцу; т.е. y транспонируется)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_cmul`](../ml.lm2#L1749):**

```lm2
ml\kann\kad_cmul(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-105) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:153](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L153)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_cmul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L153)


<a id="method-capi_7e95130378a9b29c"></a>
## `kad_compile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_node` | `@int` | Принимает число узлов скомпилированного графа. † |
| `n_roots` | `int` | Число корневых узлов для сбора графа вычислений. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@@kad_node_t`.

```c
kad_node_t * * kad_compile ( int * n_node , int n_roots , ... )
```

альтернатива API выше

**Нативный результат:** `kad_node_t * *`.

**Форма вызова `kad_compile`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kautodiff.c:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-481)

Источник: [kautodiff.h:100](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L100)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_compile](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L100)


<a id="method-capi_edcf4e1e498559b6"></a>
## `kad_compile_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_node` | `@int` | количество узлов (out) |
| `n_roots` | `int` | количество узлов без предшественников |
| `roots` | `@@kad_node_t` | список узлов без предшественников |

**Тип результата LMX:** `@@kad_node_t`.

```c
kad_node_t * * kad_compile_array ( int * n_node , int n_roots , kad_node_t * * roots )
```

Скомпилировать/линеаризовать вычислительный граф

важно: kad_node_t::tmp должен быть установлен в ноль для BE перед вызовом этой function.

**Результат:** список узлов размером *n_node

**Форма вызова [`kad_compile_array`](../ml.lm2#L999):**

```lm2
ml\kann\kad_compile_array(input_n_node input_n_roots input_roots)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-432)

Источник: [kautodiff.c:431](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L431) · [kautodiff.h:89](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L89) · [kautodiff.h:98](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L98)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_compile_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L98)


<a id="method-capi_e381295b3ef30304"></a>
## `kad_concat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `axis` | `int` | Измерение тензора, вдоль которого выполняется выбранная операция графа. † |
| `n` | `int` | Число узлов-операндов, передаваемых этой операции графа с несколькими входами. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_concat ( int axis , int n , ... )
```

объединить по оси-го измерения

**Нативный результат:** `kad_node_t *`.

**Форма вызова `kad_concat`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kautodiff.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-319)

Источник: [kautodiff.h:199](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L199)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_concat](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L199)


<a id="method-capi_4f0228f3ef56b3f1"></a>
## `kad_concat_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `axis` | `int` | Измерение тензора, вдоль которого выполняется выбранная операция графа. † |
| `n` | `int` | Число узлов-операндов, передаваемых этой операции графа с несколькими входами. † |
| `p` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_concat_array ( int axis , int n , kad_node_t * * p )
```

версия array concat

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_concat_array`](../ml.lm2#L692):**

```lm2
ml\kann\kad_concat_array(input_axis input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-306)

Источник: [kautodiff.h:200](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L200)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_concat_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L200)


<a id="method-capi_146cd3b48f3751fd"></a>
## `kad_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@float` | Хранилище постоянных либо обучаемых значений тензора листового узла. † |
| `n_d` | `int` | Число измерений тензора; ноль означает скаляр. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_const ( float * x , int n_d , ... )
```

константа; градиенты не рассчитываются; не развернутый

**Нативный результат:** `kad_node_t *`.

**Форма вызова `kad_const`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kautodiff.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-43)

Источник: [kautodiff.h:144](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L144)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_const](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L144)


<a id="method-capi_7b3d5a05d701bded"></a>
## `kad_conv1d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `w` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `stride` | `int` | Шаг между соседними окнами одномерной свёртки или объединения. † |
| `pad` | `int` | Дополнение соответствующего пространственного измерения, включая поддерживаемые библиотекой автоматические режимы. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_conv1d ( kad_node_t * x , kad_node_t * w , int stride , int pad )
```

1D-свертка с перевернутым весом

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_conv1d`](../ml.lm2#L1301):**

```lm2
ml\kann\kad_conv1d(input_x input_w input_stride input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-194)

Источник: [kautodiff.h:167](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L167)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L167)


<a id="method-capi_8a9b2a5916660091"></a>
## `kad_conv2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `w` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `r_stride` | `int` | Вертикальный шаг между соседними окнами. † |
| `c_stride` | `int` | Горизонтальный шаг между соседними окнами. † |
| `r_pad` | `int` | Дополнение соответствующего пространственного измерения, включая поддерживаемые библиотекой автоматические режимы. † |
| `c_pad` | `int` | Дополнение соответствующего пространственного измерения, включая поддерживаемые библиотекой автоматические режимы. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_conv2d ( kad_node_t * x , kad_node_t * w , int r_stride , int c_stride , int r_pad , int c_pad )
```

2D-свертка с перевернутой весовой матрицей

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_conv2d`](../ml.lm2#L1322):**

```lm2
ml\kann\kad_conv2d(input_x input_w input_r_stride input_c_stride input_r_pad input_c_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-163)

Источник: [kautodiff.h:165](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L165)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L165)


<a id="method-capi_7acc2c90845727a8"></a>
## `kad_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов в скомпилированном графе вычислений. † |
| `a` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

```c
void kad_delete ( int n , kad_node_t * * a )
```

освободить скомпилированный/линеаризованный график

********************************* Разное на скомпилированных графиках *
**********************************

**Нативный результат:** `void`.

**Форма вызова [`kad_delete`](../ml.lm2#L746):**

```lm2
ml\kann\kad_delete(input_n input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-500)

Источник: [kautodiff.c:496](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L496) · [kautodiff.h:101](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L101)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_delete](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L101)


<a id="method-capi_183edfa08931b8ec"></a>
## `kad_drand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@` | Необязательное состояние генератора; null выбирает общее состояние xoroshiro библиотеки. † |

**Тип результата LMX:** `double`.

```c
double kad_drand ( void * d )
```

**Нативный результат:** `double`.

**Форма вызова [`kad_drand`](../ml.lm2#L1570):**

```lm2
ml\kann\kad_drand(input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1036)

Источник: [kautodiff.h:217](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L217)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_drand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L217)


<a id="method-capi_8ed8aa4bf8d2484a"></a>
## `kad_drand_normal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@` | Необязательное состояние генератора; null выбирает общее состояние xoroshiro библиотеки. † |

**Тип результата LMX:** `double`.

```c
double kad_drand_normal ( void * d )
```

**Нативный результат:** `double`.

**Форма вызова [`kad_drand_normal`](../ml.lm2#L1575):**

```lm2
ml\kann\kad_drand_normal(input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1043)

Источник: [kautodiff.h:218](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L218)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_drand_normal](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L218)


<a id="method-capi_8e7c0206ace0253f"></a>
## `kad_dropout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `r` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_dropout ( kad_node_t * x , kad_node_t * r )
```

отсев со скоростью r

******* Отбор проб *********

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_dropout`](../ml.lm2#L1709):**

```lm2
ml\kann\kad_dropout(input_x input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-275)

Источник: [kautodiff.c:273](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L273) · [kautodiff.h:171](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L171)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_dropout](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L171)


<a id="method-capi_c064cb719c5aec17"></a>
## `kad_eval_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | количество узлов |
| `a` | `@@kad_node_t` | список узлов |
| `from` | `int` | вычислить значение в этом узле, 0<=from<n |

**Тип результата LMX:** `const_float_ptr`.

```c
const float * kad_eval_at ( int n , kad_node_t * * a , int from )
```

Вычислить значение в узле

**Результат:** pointer на значение (указывающий на kad_node_t::x, поэтому не вызывайте для него free()!)

**Форма вызова [`kad_eval_at`](../ml.lm2#L806):**

```lm2
ml\kann\kad_eval_at(input_n input_a input_from)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-564)

Источник: [kautodiff.h:103](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L103) · [kautodiff.h:113](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L113)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_eval_at](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L113)


<a id="method-capi_537e70060657cbbf"></a>
## `kad_eval_marked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов в скомпилированном графе вычислений. † |
| `a` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

```c
void kad_eval_marked ( int n , kad_node_t * * a )
```

**Нативный результат:** `void`.

**Форма вызова [`kad_eval_marked`](../ml.lm2#L752):**

```lm2
ml\kann\kad_eval_marked(input_n input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-554)

Источник: [kautodiff.h:115](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L115)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_eval_marked](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L115)


<a id="method-capi_e09e074b7201c279"></a>
## `kad_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_exp ( kad_node_t * x )
```

е(х) = ехр(х)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_exp`](../ml.lm2#L1643):**

```lm2
ml\kann\kad_exp(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-115) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:181](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L181)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_exp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L181)


<a id="method-capi_e4fc1ecd376b769e"></a>
## `kad_feed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_d` | `int` | Число измерений тензора; ноль означает скаляр. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_feed ( int n_d , ... )
```

ввод/вывод; градиенты не рассчитываются; развернутый

**Нативный результат:** `kad_node_t *`.

**Форма вызова `kad_feed`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kautodiff.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-51)

Источник: [kautodiff.h:145](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L145)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_feed](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L145)


<a id="method-capi_bf54fd4d9e028445"></a>
## `kad_grad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | количество узлов |
| `a` | `@@kad_node_t` | список узлов |
| `from` | `int` | функциональный узел; должен быть скаляром (вычислить \nabla a[from]) |

```c
void kad_grad ( int n , kad_node_t * * a , int from )
```

Вычислить градиент

**Нативный результат:** `void`.

**Форма вызова [`kad_grad`](../ml.lm2#L826):**

```lm2
ml\kann\kad_grad(input_n input_a input_from)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-573)

Источник: [kautodiff.h:118](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L118) · [kautodiff.h:125](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L125)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_grad](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L125)


<a id="method-capi_7ad113e4ebee4519"></a>
## `kad_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `int`.

```c
static int kad_len ( const kad_node_t * p )
```

**Нативный результат:** `int`.

**Форма вызова [`kad_len`](../ml.lm2#L1604):**

```lm2
ml\kann\kad_len(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kautodiff.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-239)

Источник: [kautodiff.h:239](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L239)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_len](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L239)


<a id="method-capi_1e57c1dc4f7e1a5d"></a>
## `kad_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |
| `_n_node` | `@int` | Принимает число узлов графа, прочитанных из файла. † |

**Тип результата LMX:** `@@kad_node_t`.

```c
kad_node_t * * kad_load ( FILE * fp , int * _n_node )
```

**Нативный результат:** `kad_node_t * *`.

**Форма вызова [`kad_load`](../ml.lm2#L923):**

```lm2
ml\kann\kad_load(input_fp input__n_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-654)

Источник: [kautodiff.h:211](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L211)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_load](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L211)


<a id="method-capi_72358cb238599186"></a>
## `kad_log`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_log ( kad_node_t * x )
```

е (х) = журнал (х)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_log`](../ml.lm2#L1649):**

```lm2
ml\kann\kad_log(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-114) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:182](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L182)

**По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_log](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L182)


<a id="method-capi_16dff0fed62da5a2"></a>
## `kad_matmul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_matmul ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x * y (общее матричное произведение)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_matmul`](../ml.lm2#L1756):**

```lm2
ml\kann\kad_matmul(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-106) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:152](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L152)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_matmul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L152)


<a id="method-capi_817b4b6b9a439cb7"></a>
## `kad_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов-операндов, передаваемых этой операции графа с несколькими входами. † |
| `x` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_max ( int n , kad_node_t * * x )
```

f(x_1,...,x_n) = max{x_1,...,x_n} (максимальное объединение)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_max`](../ml.lm2#L783):**

```lm2
ml\kann\kad_max(input_n input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-241)

Источник: [kautodiff.h:189](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L189)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_max](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L189)


<a id="method-capi_555b84f912adce3d"></a>
## `kad_max1d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `kernel_size` | `int` | Пространственная длина одномерного ядра или окна объединения. † |
| `stride` | `int` | Шаг между соседними окнами одномерной свёртки или объединения. † |
| `pad` | `int` | Дополнение соответствующего пространственного измерения, включая поддерживаемые библиотекой автоматические режимы. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_max1d ( kad_node_t * x , int kernel_size , int stride , int pad )
```

Максимальный пул 1D

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_max1d`](../ml.lm2#L1204):**

```lm2
ml\kann\kad_max1d(input_x input_kernel_size input_stride input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-205)

Источник: [kautodiff.h:168](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L168)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_max1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L168)


<a id="method-capi_b7b6ab957e334eed"></a>
## `kad_max2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `kernel_h` | `int` | Высота ядра или окна объединения в пространственных элементах. † |
| `kernel_w` | `int` | Ширина ядра или окна объединения в пространственных элементах. † |
| `r_stride` | `int` | Вертикальный шаг между соседними окнами. † |
| `c_stride` | `int` | Горизонтальный шаг между соседними окнами. † |
| `r_pad` | `int` | Дополнение соответствующего пространственного измерения, включая поддерживаемые библиотекой автоматические режимы. † |
| `c_pad` | `int` | Дополнение соответствующего пространственного измерения, включая поддерживаемые библиотекой автоматические режимы. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_max2d ( kad_node_t * x , int kernel_h , int kernel_w , int r_stride , int c_stride , int r_pad , int c_pad )
```

2D макс пулинг

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_max2d`](../ml.lm2#L1245):**

```lm2
ml\kann\kad_max2d(input_x input_kernel_h input_kernel_w input_r_stride input_c_stride input_r_pad input_c_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-174)

Источник: [kautodiff.h:166](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L166)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_max2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L166)


<a id="method-capi_397d0229a9f7e297"></a>
## `kad_mse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_mse ( kad_node_t * x , kad_node_t * y )
```

function потерь; выходной скаляр

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_mse`](../ml.lm2#L1763):**

```lm2
ml\kann\kad_mse(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-110) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:155](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L155) · [kautodiff.h:156](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L156)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_mse](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L156)


<a id="method-capi_ce1f500ab4ff820d"></a>
## `kad_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_mul ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x * y (обобщенное поэлементное произведение)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_mul`](../ml.lm2#L1770):**

```lm2
ml\kann\kad_mul(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-104) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:150](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L150)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_mul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L150)


<a id="method-capi_b3accdba75eb3d12"></a>
## `kad_n_pivots`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_v` | `int` | Число узлов графа, проверяемых на наличие точек развёртки рекуррентности. † |
| `v` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `int`.

```c
int kad_n_pivots ( int n_v , kad_node_t * * v )
```

**Нативный результат:** `int`.

**Форма вызова [`kad_n_pivots`](../ml.lm2#L735):**

```lm2
ml\kann\kad_n_pivots(input_n_v input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-785)

Источник: [kautodiff.h:138](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L138)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_n_pivots](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L138)


<a id="method-capi_dccb406a03bf0fe2"></a>
## `kad_print_graph`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |
| `n` | `int` | Число узлов в скомпилированном графе вычислений. † |
| `v` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

```c
void kad_print_graph ( FILE * fp , int n , kad_node_t * * v )
```

**Нативный результат:** `void`.

**Форма вызова [`kad_print_graph`](../ml.lm2#L911):**

```lm2
ml\kann\kad_print_graph(input_fp input_n input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:2369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2369)

Источник: [kautodiff.h:223](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L223)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_print_graph](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L223)


<a id="method-capi_54617fea29b749fb"></a>
## `kad_rand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@` | Необязательное состояние генератора; null выбирает общее состояние xoroshiro библиотеки. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t kad_rand ( void * d )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`kad_rand`](../ml.lm2#L1584):**

```lm2
ml\kann\kad_rand(input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1034)

Источник: [kautodiff.h:216](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L216)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_rand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L216)


<a id="method-capi_b47aaf864360e49c"></a>
## `kad_reduce_mean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется выбранная операция графа. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_reduce_mean ( kad_node_t * x , int axis )
```

tf.reduce_mean(x, ось)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_reduce_mean`](../ml.lm2#L1108):**

```lm2
ml\kann\kad_reduce_mean(input_x input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-271)

Источник: [kautodiff.h:195](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L195)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_reduce_mean](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L195)


<a id="method-capi_5fdf576e49f0284d"></a>
## `kad_reduce_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется выбранная операция графа. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_reduce_sum ( kad_node_t * x , int axis )
```

уменьшение размеров

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_reduce_sum`](../ml.lm2#L1115):**

```lm2
ml\kann\kad_reduce_sum(input_x input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-270)

Источник: [kautodiff.h:193](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L193) · [kautodiff.h:194](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L194)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_reduce_sum](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L194)


<a id="method-capi_e3ace1753ea180a3"></a>
## `kad_relu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_relu ( kad_node_t * x )
```

f(x) = max{0,x} (поэлементный выпрямитель, он же ReLU)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_relu`](../ml.lm2#L1655):**

```lm2
ml\kann\kad_relu(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-120) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:178](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L178)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: kann: kad_relu](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L178)


<a id="method-capi_4073921fff24b830"></a>
## `kad_reshape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `n_d` | `int` | Число измерений тензора; ноль означает скаляр. † |
| `d` | `@int` | Новые длины измерений тензора узла графа. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_reshape ( kad_node_t * x , int n_d , int * d )
```

изменить форму; поведение аналогично функции reshape() TensorFlow

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_reshape`](../ml.lm2#L1284):**

```lm2
ml\kann\kad_reshape(input_x input_n_d input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-333)

Источник: [kautodiff.h:201](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L201)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_reshape](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L201)


<a id="method-capi_533806aa41edf27e"></a>
## `kad_reverse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется выбранная операция графа. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_reverse ( kad_node_t * x , int axis )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_reverse`](../ml.lm2#L1121):**

```lm2
ml\kann\kad_reverse(input_x input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-346)

Источник: [kautodiff.h:202](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L202)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_reverse](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L202)


<a id="method-capi_7ebca89b3babe0f7"></a>
## `kad_rng`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@`.

```c
void * kad_rng ( void )
```

генератор случайных чисел

**Нативный результат:** `void *`.

**Форма вызова [`kad_rng`](../ml.lm2#L1552):**

```lm2
ml\kann\kad_rng()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [kautodiff.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1025)

Источник: [kautodiff.h:213](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L213) · [kautodiff.h:214](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L214)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_rng](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L214)


<a id="method-capi_b54805fbdc7aaa3a"></a>
## `kad_sample_normal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_sample_normal ( kad_node_t * x )
```

f(x) = x * r, где r взято из стандартного нормального распределения

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_sample_normal`](../ml.lm2#L1661):**

```lm2
ml\kann\kad_sample_normal(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-283)

Источник: [kautodiff.h:172](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L172)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_sample_normal](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L172)


<a id="method-capi_8ca04975c53f90b0"></a>
## `kad_save`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |
| `n_node` | `int` | Количество элементов `node`. † |
| `node` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `int`.

```c
int kad_save ( FILE * fp , int n_node , kad_node_t * * node )
```

графический ввод/вывод

**Нативный результат:** `int`.

**Форма вызова [`kad_save`](../ml.lm2#L899):**

```lm2
ml\kann\kad_save(input_fp input_n_node input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-644)

Источник: [kautodiff.h:209](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L209) · [kautodiff.h:210](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L210)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_save](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L210)


<a id="method-capi_f5acc2ba3448dc12"></a>
## `kad_saxpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число элементов вектора в операции y += a*x. † |
| `a` | `float` | Скалярный множитель x в операции y += a*x. † |
| `x` | `const_float_ptr` | Входной вектор, добавляемый после умножения на a. † |
| `y` | `@float` | Вектор, изменяемый на месте добавлением a*x. † |

```c
void kad_saxpy ( int n , float a , const float * x , float * y )
```

**Нативный результат:** `void`.

**Форма вызова [`kad_saxpy`](../ml.lm2#L677):**

```lm2
ml\kann\kad_saxpy(input_n input_a input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-941)

Источник: [kautodiff.h:219](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L219)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_saxpy](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L219)


<a id="method-capi_9edc40f460c113ad"></a>
## `kad_select`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов-операндов, передаваемых этой операции графа с несколькими входами. † |
| `x` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `which` | `int` | Индекс выбранного операнда узла, начиная с нуля. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_select ( int n , kad_node_t * * x , int which )
```

f(x_1,...,x_n;i) = x_i (выберите пул; -1 для последнего)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_select`](../ml.lm2#L866):**

```lm2
ml\kann\kad_select(input_n input_x input_which)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-244)

Источник: [kautodiff.h:191](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L191)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_select](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L191)


<a id="method-capi_eef0bca8b0e898ae"></a>
## `kad_sigm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_sigm ( kad_node_t * x )
```

f(x) = 1/(1+exp(-x)) (поэлементная сигмоида)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_sigm`](../ml.lm2#L1667):**

```lm2
ml\kann\kad_sigm(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-118) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:176](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L176)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_sigm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L176)


<a id="method-capi_bd040247e2c7073a"></a>
## `kad_sin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_sin ( kad_node_t * x )
```

е(х) = грех(х)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_sin`](../ml.lm2#L1673):**

```lm2
ml\kann\kad_sin(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-116) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:183](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L183)

**По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_sin](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L183)


<a id="method-capi_487e691987a71e0b"></a>
## `kad_size_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов в скомпилированном графе вычислений. † |
| `v` | `@kad_node_t_ptr_const` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `int`.

```c
int kad_size_const ( int n , kad_node_t * const * v )
```

общий размер всех констант

**Нативный результат:** `int`.

**Форма вызова [`kad_size_const`](../ml.lm2#L716):**

```lm2
ml\kann\kad_size_const(input_n input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-522)

Источник: [kautodiff.h:207](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L207)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_size_const](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L207)


<a id="method-capi_227a6b14a1d4413d"></a>
## `kad_size_var`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов в скомпилированном графе вычислений. † |
| `v` | `@kad_node_t_ptr_const` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `int`.

```c
int kad_size_var ( int n , kad_node_t * const * v )
```

разные операции над скомпилированным графом

**Нативный результат:** `int`.

**Форма вызова [`kad_size_var`](../ml.lm2#L723):**

```lm2
ml\kann\kad_size_var(input_n input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-513)

Источник: [kautodiff.h:205](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L205) · [kautodiff.h:206](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L206)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_size_var](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L206)


<a id="method-capi_dd6ecbf6637bcea5"></a>
## `kad_slice`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется выбранная операция графа. † |
| `start` | `int` | Первый включаемый индекс среза вдоль axis. † |
| `end` | `int` | Исключающий конечный индекс среза вдоль axis. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_slice ( kad_node_t * x , int axis , int start , int end )
```

специальные operator

******* Разное *********

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_slice`](../ml.lm2#L1179):**

```lm2
ml\kann\kad_slice(input_x input_axis input_start input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-293)

Источник: [kautodiff.c:291](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L291) · [kautodiff.h:197](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L197) · [kautodiff.h:198](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L198)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_slice](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L198)


<a id="method-capi_fb101f6e5bfe5032"></a>
## `kad_softmax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_softmax ( kad_node_t * x )
```

f_i(x_1,...,x_n) = exp(x_i) / \sum_j exp(x_j) (softmax: tf.nn.softmax(x,dim=-1))

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_softmax`](../ml.lm2#L1679):**

```lm2
ml\kann\kad_softmax(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-122) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:179](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L179)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_softmax](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L179)


<a id="method-capi_9124310967e14942"></a>
## `kad_square`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_square ( kad_node_t * x )
```

operator, принимающие один операнд

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_square`](../ml.lm2#L1685):**

```lm2
ml\kann\kad_square(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-117) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:174](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L174) · [kautodiff.h:175](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L175)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_square](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L175)


<a id="method-capi_851fa6042ed5b2f6"></a>
## `kad_srand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@` | Необязательное состояние генератора; null выбирает общее состояние xoroshiro библиотеки. † |
| `seed` | `uint64_t` | Начальное значение состояния генератора псевдослучайных чисел. † |

```c
void kad_srand ( void * d , uint64_t seed )
```

**Нативный результат:** `void`.

**Форма вызова [`kad_srand`](../ml.lm2#L946):**

```lm2
ml\kann\kad_srand(input_d input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1017)

Источник: [kautodiff.h:215](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L215)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_srand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L215)


<a id="method-capi_d2bdf71a24b82150"></a>
## `kad_stack`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов-операндов, передаваемых этой операции графа с несколькими входами. † |
| `x` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_stack ( int n , kad_node_t * * x )
```

f(x_1,...,x_n) = [x_1,...,x_n] (объединение stack)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_stack`](../ml.lm2#L790):**

```lm2
ml\kann\kad_stack(input_n input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-242)

Источник: [kautodiff.h:190](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L190)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_stack](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L190)


<a id="method-capi_6b5aa5f227feafa6"></a>
## `kad_stdnorm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_stdnorm ( kad_node_t * x )
```

нормализация слоев; применяется к последнему размеру

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_stdnorm`](../ml.lm2#L1691):**

```lm2
ml\kann\kad_stdnorm(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-123) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:185](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L185)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_stdnorm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L185)


<a id="method-capi_1bba56aa1b23597c"></a>
## `kad_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_sub ( kad_node_t * x , kad_node_t * y )
```

f(x,y) = x - y (обобщенное поэлементное вычитание)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_sub`](../ml.lm2#L1777):**

```lm2
ml\kann\kad_sub(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-103) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:149](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L149)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_sub](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L149)


<a id="method-capi_d11d46cdc06bf60e"></a>
## `kad_switch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов-операндов, передаваемых этой операции графа с несколькими входами. † |
| `p` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_switch ( int n , kad_node_t * * p )
```

вручную (в качестве гиперпараметра) выберите один вход, по умолчанию 0

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_switch`](../ml.lm2#L764):**

```lm2
ml\kann\kad_switch(input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-357)

Источник: [kautodiff.h:203](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L203)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_switch](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L203)


<a id="method-capi_bbe56b2d98652970"></a>
## `kad_sync_dim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов в скомпилированном графе вычислений. † |
| `v` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `batch_size` | `int` | Размер пакета для графа; синхронизация также поддерживает предусмотренный режим запроса. † |

**Тип результата LMX:** `int`.

```c
int kad_sync_dim ( int n , kad_node_t * * v , int batch_size )
```

**Нативный результат:** `int`.

**Форма вызова [`kad_sync_dim`](../ml.lm2#L839):**

```lm2
ml\kann\kad_sync_dim(input_n input_v input_batch_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-401)

Источник: [kautodiff.h:116](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L116)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_sync_dim](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L116)


<a id="method-capi_93e5cb805bbdc6a6"></a>
## `kad_tanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_tanh ( kad_node_t * x )
```

f(x) = (1-exp(-2x)) / (1+exp(-2x)) (поэлементный tanh)

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_tanh`](../ml.lm2#L1697):**

```lm2
ml\kann\kad_tanh(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация через макрос:** [kautodiff.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-119) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:177](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L177)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_tanh](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L177)


<a id="method-capi_19befc21ee3d9778"></a>
## `kad_trap_fe`

### Аргументы

Без аргументов.

```c
void kad_trap_fe ( void )
```

процедуры отладки

***********************
** Процедуры отладки ***
************************

**Нативный результат:** `void`.

**Форма вызова [`kad_trap_fe`](../ml.lm2#L1560):**

```lm2
ml\kann\kad_trap_fe()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [kautodiff.c:2362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2362)

Источник: [kautodiff.c:2358](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L2358) · [kautodiff.h:221](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L221) · [kautodiff.h:222](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L222)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_trap_fe](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L222)


<a id="method-capi_d66a0ee11268cb80"></a>
## `kad_unroll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_v` | `int` | количество узлов |
| `v` | `@@kad_node_t` | список узлов |
| `new_n` | `@int` | количество узлов в развернутом графе (out) |
| `len` | `@int` | сколько раз разворачивать, по одному на каждый поворот |

**Тип результата LMX:** `@@kad_node_t`.

```c
kad_node_t * * kad_unroll ( int n_v , kad_node_t * * v , int * new_n , int * len )
```

Разверните граф рекуррентных вычислений

**Результат:** список узлов в развернутом графе

**Форма вызова [`kad_unroll`](../ml.lm2#L884):**

```lm2
ml\kann\kad_unroll(input_n_v input_v input_new_n input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kautodiff.c:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-793)

Источник: [kautodiff.h:127](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L127) · [kautodiff.h:137](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L137)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_unroll](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L137)


<a id="method-capi_4955583869d30c7f"></a>
## `kad_var`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@float` | Хранилище постоянных либо обучаемых значений тензора листового узла. † |
| `g` | `@float` | Хранилище градиентов обучаемых значений листового узла. † |
| `n_d` | `int` | Число измерений тензора; ноль означает скаляр. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_var ( float * x , float * g , int n_d , ... )
```

определить переменную, константу или канал (заполнитель в TensorFlow)

**Нативный результат:** `kad_node_t *`.

**Форма вызова `kad_var`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kautodiff.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-59)

Источник: [kautodiff.h:142](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L142) · [kautodiff.h:143](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L143)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_var](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L143)


<a id="method-capi_08c8ddbefc4d01b5"></a>
## `kann_RMSprop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | количество переменных |
| `h0` | `float` | скорость обучения |
| `h` | `const_float_ptr` | скорость обучения для каждой переменной; NULL, если неприменимо |
| `decay` | `float` | Распад RMSprop; используйте 0.9, если не уверены |
| `g` | `const_float_ptr` | градиент размера n |
| `t` | `@float` | переменные для изменения |
| `r` | `@float` | memory размером n |

```c
void kann_RMSprop ( int n , float h0 , const float * h , float decay , const float * g , float * t , float * r )
```

Обновление RMSprop

************************
** @@MIN: минимизация ***
*************************

**Нативный результат:** `void`.

**Форма вызова [`kann_RMSprop`](../ml.lm2#L662):**

```lm2
ml\kann\kann_RMSprop(input_n input_h0 input_h input_decay input_g input_t input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [kann.c:802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-802) · [kann.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-826)

Источник: [kann.c:795](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L795) · [kann.h:190](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L190) · [kann.h:201](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L201)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_RMSprop](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L201)


<a id="method-capi_b195ba9b508e75b0"></a>
## `kann_apply1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |
| `x` | `@float` | Вектор входных признаков одного примера. † |

**Тип результата LMX:** `const_float_ptr`.

```c
const float * kann_apply1 ( kann_t * a , float * x )
```

**Нативный результат:** `const float *`.

**Форма вызова [`kann_apply1`](../ml.lm2#L1470):**

```lm2
ml\kann\kann_apply1(input_a input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-989)

Источник: [kann.h:237](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L237)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_apply1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L237)


<a id="method-capi_e213f6a3d82e06a9"></a>
## `kann_apply1_to`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |
| `x` | `@float` | Вектор входных признаков одного примера. † |
| `ext_flag` | `int` | Внешние флаги узлов, выбирающие вычисляемые выходы графа. † |
| `ext_label` | `int` | Внешняя метка узла, выбирающая запрошенный выход. † |

**Тип результата LMX:** `const_float_ptr`.

```c
const float * kann_apply1_to ( kann_t * a , float * x , int ext_flag , int ext_label )
```

**Нативный результат:** `const float *`.

**Форма вызова [`kann_apply1_to`](../ml.lm2#L1486):**

```lm2
ml\kann\kann_apply1_to(input_a input_x input_ext_flag input_ext_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-978)

Источник: [kann.h:236](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L236)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_apply1_to](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L236)


<a id="method-capi_20ff420784bebd54"></a>
## `kann_class_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@const_kann_t` | Модель нейросети под управлением KANN. † |
| `base` | `@int` | Принимает число классификационных решений, учитываемых при подсчёте ошибок. † |

**Тип результата LMX:** `int`.

```c
int kann_class_error ( const kann_t * ann , int * base )
```

**Нативный результат:** `int`.

**Форма вызова [`kann_class_error`](../ml.lm2#L958):**

```lm2
ml\kann\kann_class_error(input_ann input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [kann.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-442) · [kann.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-469)

Источник: [kann.h:137](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L137)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_class_error](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L137)


<a id="method-capi_8fb2804d47c5dcac"></a>
## `kann_clone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |
| `batch_size` | `int` | Размер пакета для графа; синхронизация также поддерживает предусмотренный режим запроса. † |

**Тип результата LMX:** `@kann_t`.

```c
kann_t * kann_clone ( kann_t * a , int batch_size )
```

**Нативный результат:** `kann_t *`.

**Форма вызова [`kann_clone`](../ml.lm2#L1389):**

```lm2
ml\kann\kann_clone(input_a input_batch_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-94)

Источник: [kann.h:95](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L95)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_clone](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L95)


<a id="method-capi_82c432d9de452161"></a>
## `kann_copy_mt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | сеть |
| `mbs` | `int` | размер мини-партии; используйте kad_sync_dim(a->n, a->v, -1) для обеспечения устойчивости к RNN |
| `i` | `int` | узел ID |

```c
void kann_copy_mt ( kann_t * a , int mbs , int i )
```

Скопируйте внутренние значения обратно в узел

В многопоточном режиме значения узлов сохраняются в kann_t::mt, но не в каждом узле. Эта function копирует значения обратно в указанный узел.

**Нативный результат:** `void`.

**Форма вызова [`kann_copy_mt`](../ml.lm2#L1429):**

```lm2
ml\kann\kann_copy_mt(input_a input_mbs input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-409)

Источник: [kann.h:139](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L139) · [kann.h:149](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L149)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_copy_mt](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L149)


<a id="method-capi_1fe190d17f88d382"></a>
## `kann_cost`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | сеть |
| `cost_label` | `int` | требуется внешняя этикетка |
| `cal_grad` | `int` | нужно ли вычислять градиенты |

**Тип результата LMX:** `float`.

```c
float kann_cost ( kann_t * a , int cost_label , int cal_grad )
```

Рассчитайте стоимость и, при необходимости, градиенты

**Результат:** стоимость

**Форма вызова [`kann_cost`](../ml.lm2#L1416):**

```lm2
ml\kann\kann_cost(input_a input_cost_label input_cal_grad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [kann.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-375) · [kann.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-467)

Источник: [kann.h:124](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L124) · [kann.h:133](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L133)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_cost](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L133)


<a id="method-capi_bff9290feda377d8"></a>
## `kann_cost_fnn1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |
| `n` | `int` | Число пар вход–цель в предоставленном наборе данных. † |
| `x` | `@@float` | Массив указателей на векторы входных признаков примеров. † |
| `y` | `@@float` | Массив указателей на векторы целевых выходов примеров. † |

**Тип результата LMX:** `float`.

```c
float kann_cost_fnn1 ( kann_t * a , int n , float * * x , float * * y )
```

**Нативный результат:** `float`.

**Форма вызова [`kann_cost_fnn1`](../ml.lm2#L1458):**

```lm2
ml\kann\kann_cost_fnn1(input_a input_n input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-949)

Источник: [kann.h:235](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L235)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_cost_fnn1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L235)


<a id="method-capi_95ad82ede1496f22"></a>
## `kann_data_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@kann_data_t` | Объект набора данных со строками примеров, сведениями о столбцах и хранилищем данных. † |

```c
void kann_data_free ( kann_data_t * d )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_data_free`](../ml.lm2#L1786):**

```lm2
ml\kann\kann_data_free(input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann_data.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=ru#line-100)

Источник: [kann_data.h:16](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L16)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_data_free](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L16)


<a id="method-capi_415712e1bf7c85a7"></a>
## `kann_data_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `const_char_ptr` | Имя файла набора данных для табличного загрузчика. † |

**Тип результата LMX:** `@kann_data_t`.

```c
kann_data_t * kann_data_read ( const char * fn )
```

**Нативный результат:** `kann_data_t *`.

**Форма вызова [`kann_data_read`](../ml.lm2#L477):**

```lm2
ml\kann\kann_data_read(input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann_data.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=ru#line-15)

Источник: [kann_data.h:15](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_data_read](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L15)


<a id="method-capi_7b2e99f701e84da9"></a>
## `kann_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |

```c
void kann_delete ( kann_t * a )
```

удалить сеть, созданную kann_new() или kann_layer_final()

**Нативный результат:** `void`.

**Форма вызова [`kann_delete`](../ml.lm2#L1805):**

```lm2
ml\kann\kann_delete(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-135)

Источник: [kann.h:96](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L96)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_delete](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L96)


<a id="method-capi_60df097b606fae6b"></a>
## `kann_delete_unrolled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |

```c
void kann_delete_unrolled ( kann_t * a )
```

удалить сеть, созданную kann_unroll()

**Нативный результат:** `void`.

**Форма вызова [`kann_delete_unrolled`](../ml.lm2#L1811):**

```lm2
ml\kann\kann_delete_unrolled(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-128)

Источник: [kann.h:97](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L97)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_delete_unrolled](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L97)


<a id="method-capi_fefcdd6be914f756"></a>
## `kann_eval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |
| `ext_flag` | `uint32_t` | Внешние флаги узлов, выбирающие вычисляемые выходы графа. † |
| `ext_label` | `int` | Внешняя метка узла, выбирающая запрошенный выход. † |

**Тип результата LMX:** `int`.

```c
int kann_eval ( kann_t * a , uint32_t ext_flag , int ext_label )
```

**Нативный результат:** `int`.

**Форма вызова [`kann_eval`](../ml.lm2#L1512):**

```lm2
ml\kann\kann_eval(input_a input_ext_flag input_ext_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-192)

Источник: [kann.h:135](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L135)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_eval](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L135)


<a id="method-capi_56a585a92fab5895"></a>
## `kann_eval_out`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |

**Тип результата LMX:** `int`.

```c
int kann_eval_out ( kann_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`kann_eval_out`](../ml.lm2#L1796):**

```lm2
ml\kann\kann_eval_out(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [kann.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-427) · [kann.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-468)

Источник: [kann.h:136](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L136)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_eval_out](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L136)


<a id="method-capi_643c4425eaf59884"></a>
## `kann_feed_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | сеть |
| `ext_flag` | `uint32_t` | необходимые внешние flag |
| `ext_label` | `int32_t` | требуется внешняя этикетка |
| `x` | `@@float` | pointer (размер равен количеству совпадающих узлов ленты) |

**Тип результата LMX:** `int`.

```c
int kann_feed_bind ( kann_t * a , uint32_t ext_flag , int32_t ext_label , float * * x )
```

Привязка array float к узлам подачи

**Результат:** количество совпадающих узлов подачи

**Форма вызова [`kann_feed_bind`](../ml.lm2#L1530):**

```lm2
ml\kann\kann_feed_bind(input_a input_ext_flag input_ext_label input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-162)

Источник: [kann.h:112](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L112) · [kann.h:122](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L122)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_feed_bind](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L122)


<a id="method-capi_52b5d97be6564da2"></a>
## `kann_feed_dim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_kann_t` | сеть |
| `ext_flag` | `uint32_t` | необходимые внешние flag |
| `ext_label` | `int32_t` | требуется внешняя этикетка |

**Тип результата LMX:** `int`.

```c
int kann_feed_dim ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )
```

Получите размер узла подачи, предполагая размер мини-пакета 1.

**Результат:** размер>=0; -1 если не найден; -2, если обнаружено несколько

**Форма вызова [`kann_feed_dim`](../ml.lm2#L974):**

```lm2
ml\kann\kann_feed_dim(input_a input_ext_flag input_ext_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-172)

Источник: [kann.h:162](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L162) · [kann.h:171](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L171)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_feed_dim](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L171)


<a id="method-capi_983d53368a84e5ba"></a>
## `kann_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_kann_t` | сеть |
| `ext_flag` | `uint32_t` | необходимые внешние flag; установите 0 для соответствия всем flag |
| `ext_label` | `int32_t` | требуется внешняя этикетка |

**Тип результата LMX:** `int`.

```c
int kann_find ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )
```

Найти узел

**Результат:** >=0, если найден; -1, если не найден; -2, если обнаружено несколько

**Форма вызова [`kann_find`](../ml.lm2#L983):**

```lm2
ml\kann\kann_find(input_a input_ext_flag input_ext_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-153)

Источник: [kann.h:151](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L151) · [kann.h:160](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L160)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_find](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L160)


<a id="method-capi_bbe4ad8e3bc846f9"></a>
## `kann_grad_clip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thres` | `float` | Порог евклидовой нормы, при превышении которого эта реализация нормирует вектор до единичной нормы. † |
| `n` | `int` | Число компонент градиента для вычисления нормы и масштабирования. † |
| `g` | `@float` | Вектор градиента, изменяемый на месте при превышении порога нормы. † |

**Тип результата LMX:** `float`.

```c
float kann_grad_clip ( float thres , int n , float * g )
```

**Нативный результат:** `float`.

**Форма вызова [`kann_grad_clip`](../ml.lm2#L640):**

```lm2
ml\kann\kann_grad_clip(input_thres input_n input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-837)

Источник: [kann.h:204](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L204) · [kann.c:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kann/kann.c#L837)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_grad_clip](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L204)


<a id="method-capi_ebe1036791aff840"></a>
## `kann_layer_conv1d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `n_flt` | `int` | Число фильтров свёртки и выходных каналов. † |
| `k_size` | `int` | Пространственная длина одномерного ядра или окна объединения. † |
| `stride` | `int` | Шаг между соседними окнами одномерной свёртки или объединения. † |
| `pad` | `int` | Дополнение соответствующего пространственного измерения, включая поддерживаемые библиотекой автоматические режимы. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_conv1d ( kad_node_t * in , int n_flt , int k_size , int stride , int pad )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_conv1d`](../ml.lm2#L1222):**

```lm2
ml\kann\kann_layer_conv1d(input_in input_n_flt input_k_size input_stride input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-756)

Источник: [kann.h:215](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L215)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L215)


<a id="method-capi_7d31f94c2ec246a4"></a>
## `kann_layer_conv2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `n_flt` | `int` | Число фильтров свёртки и выходных каналов. † |
| `k_rows` | `int` | Высота ядра или окна объединения в пространственных элементах. † |
| `k_cols` | `int` | Ширина ядра или окна объединения в пространственных элементах. † |
| `stride_r` | `int` | Вертикальный шаг между соседними окнами. † |
| `stride_c` | `int` | Горизонтальный шаг между соседними окнами. † |
| `pad_r` | `int` | Дополнение соответствующего пространственного измерения, включая поддерживаемые библиотекой автоматические режимы. † |
| `pad_c` | `int` | Дополнение соответствующего пространственного измерения, включая поддерживаемые библиотекой автоматические режимы. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_conv2d ( kad_node_t * in , int n_flt , int k_rows , int k_cols , int stride_r , int stride_c , int pad_r , int pad_c )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_conv2d`](../ml.lm2#L1269):**

```lm2
ml\kann\kann_layer_conv2d(input_in input_n_flt input_k_rows input_k_cols input_stride_r input_stride_c input_pad_r input_pad_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-749)

Источник: [kann.h:214](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L214)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L214)


<a id="method-capi_b375eb2557b3da84"></a>
## `kann_layer_cost`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `n_out` | `int` | Число предсказываемых выходов для сравнения с целевыми значениями. † |
| `cost_type` | `int` | Выбор функции потерь KANN_C_*, например бинарной/многоклассовой перекрёстной энтропии или средней квадратичной ошибки. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_cost ( kad_node_t * t , int n_out , int cost_type )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_cost`](../ml.lm2#L1162):**

```lm2
ml\kann\kann_layer_cost(input_t input_n_out input_cost_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-763)

Источник: [kann.h:216](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L216)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_cost](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L216)


<a id="method-capi_5937fef36b75437e"></a>
## `kann_layer_dense`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `n1` | `int` | Число элементов создаваемого входного, полносвязного или рекуррентного слоя. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_dense ( kad_node_t * in , int n1 )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_dense`](../ml.lm2#L1096):**

```lm2
ml\kann\kann_layer_dense(input_in input_n1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-682)

Источник: [kann.h:208](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L208)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_dense](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L208)


<a id="method-capi_f1ef295ef8008cfc"></a>
## `kann_layer_dense2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `offset` | `@int` | Текущий индекс массива повторно используемых узлов параметров; увеличивается при повторном использовании или создании листьев. † |
| `par` | `@kad_node_p` | Массив листовых узлов параметров для повторного использования между создаваемыми слоями. † |
| `in` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `n1` | `int` | Число элементов создаваемого входного, полносвязного или рекуррентного слоя. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_dense2 ( int * offset , kad_node_p * par , kad_node_t * in , int n1 )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_dense2`](../ml.lm2#L1031):**

```lm2
ml\kann\kann_layer_dense2(input_offset input_par input_in input_n1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-568)

Источник: [kann.h:226](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L226)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_dense2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L226)


<a id="method-capi_9fa3884abd5fdc76"></a>
## `kann_layer_dropout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `r` | `float` | Вероятность отключения элемента в ветви обучения. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_dropout ( kad_node_t * t , float r )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_dropout`](../ml.lm2#L1084):**

```lm2
ml\kann\kann_layer_dropout(input_t input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-683)

Источник: [kann.h:209](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L209)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_dropout](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L209)


<a id="method-capi_d785943dd9d0e262"></a>
## `kann_layer_dropout2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `offset` | `@int` | Текущий индекс массива повторно используемых узлов параметров; увеличивается при повторном использовании или создании листьев. † |
| `par` | `@kad_node_p` | Массив листовых узлов параметров для повторного использования между создаваемыми слоями. † |
| `t` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `r` | `float` | Вероятность отключения элемента в ветви обучения. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_dropout2 ( int * offset , kad_node_p * par , kad_node_t * t , float r )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_dropout2`](../ml.lm2#L1015):**

```lm2
ml\kann\kann_layer_dropout2(input_offset input_par input_t input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-578)

Источник: [kann.h:227](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L227)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_dropout2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L227)


<a id="method-capi_ddaf17ea1b0d3ae3"></a>
## `kann_layer_gru`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `n1` | `int` | Число элементов создаваемого входного, полносвязного или рекуррентного слоя. † |
| `rnn_flag` | `int` | Параметры KANN_RNN_* для обучаемого начального скрытого состояния и нормализации слоя. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_gru ( kad_node_t * in , int n1 , int rnn_flag )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_gru`](../ml.lm2#L1135):**

```lm2
ml\kann\kann_layer_gru(input_in input_n1 input_rnn_flag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-694)

Источник: [kann.h:213](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L213)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_gru](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L213)


<a id="method-capi_cd5a75817eead49e"></a>
## `kann_layer_gru2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `offset` | `@int` | Текущий индекс массива повторно используемых узлов параметров; увеличивается при повторном использовании или создании листьев. † |
| `par` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `in` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `h0` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `rnn_flag` | `int` | Параметры KANN_RNN_* для обучаемого начального скрытого состояния и нормализации слоя. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_gru2 ( int * offset , kad_node_t * * par , kad_node_t * in , kad_node_t * h0 , int rnn_flag )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_gru2`](../ml.lm2#L1063):**

```lm2
ml\kann\kann_layer_gru2(input_offset input_par input_in input_h0 input_rnn_flag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-619)

Источник: [kann.h:230](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L230)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_gru2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L230)


<a id="method-capi_3b7ed1a0529eb21b"></a>
## `kann_layer_input`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n1` | `int` | Число элементов создаваемого входного, полносвязного или рекуррентного слоя. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_input ( int n1 )
```

общие слои

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_input`](../ml.lm2#L517):**

```lm2
ml\kann\kann_layer_input(input_n1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-675)

Источник: [kann.h:206](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L206) · [kann.h:207](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L207)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_input](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L207)


<a id="method-capi_51ca3601f1e5b66a"></a>
## `kann_layer_layernorm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_layernorm ( kad_node_t * in )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_layernorm`](../ml.lm2#L1614):**

```lm2
ml\kann\kann_layer_layernorm(input_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-684)

Источник: [kann.h:210](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L210)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_layernorm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L210)


<a id="method-capi_a2070c4394c638ea"></a>
## `kann_layer_layernorm2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `offset` | `@int` | Текущий индекс массива повторно используемых узлов параметров; увеличивается при повторном использовании или создании листьев. † |
| `par` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `in` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_layernorm2 ( int * offset , kad_node_t * * par , kad_node_t * in )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_layernorm2`](../ml.lm2#L1045):**

```lm2
ml\kann\kann_layer_layernorm2(input_offset input_par input_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-586)

Источник: [kann.h:228](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L228)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_layernorm2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L228)


<a id="method-capi_84523910109e65c8"></a>
## `kann_layer_lstm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `n1` | `int` | Число элементов создаваемого входного, полносвязного или рекуррентного слоя. † |
| `rnn_flag` | `int` | Параметры KANN_RNN_* для обучаемого начального скрытого состояния и нормализации слоя. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_lstm ( kad_node_t * in , int n1 , int rnn_flag )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_lstm`](../ml.lm2#L1142):**

```lm2
ml\kann\kann_layer_lstm(input_in input_n1 input_rnn_flag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-707)

Источник: [kann.h:212](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L212)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_lstm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L212)


<a id="method-capi_e9efbc4031a6bc95"></a>
## `kann_layer_rnn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `n1` | `int` | Число элементов создаваемого входного, полносвязного или рекуррентного слоя. † |
| `rnn_flag` | `int` | Параметры KANN_RNN_* для обучаемого начального скрытого состояния и нормализации слоя. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_rnn ( kad_node_t * in , int n1 , int rnn_flag )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_rnn`](../ml.lm2#L1149):**

```lm2
ml\kann\kann_layer_rnn(input_in input_n1 input_rnn_flag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-686)

Источник: [kann.h:211](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L211)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_rnn](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L211)


<a id="method-capi_1b39da2d0e0285b7"></a>
## `kann_layer_rnn2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `offset` | `@int` | Текущий индекс массива повторно используемых узлов параметров; увеличивается при повторном использовании или создании листьев. † |
| `par` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `in` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `h0` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `rnn_flag` | `int` | Параметры KANN_RNN_* для обучаемого начального скрытого состояния и нормализации слоя. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_rnn2 ( int * offset , kad_node_t * * par , kad_node_t * in , kad_node_t * h0 , int rnn_flag )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_rnn2`](../ml.lm2#L1072):**

```lm2
ml\kann\kann_layer_rnn2(input_offset input_par input_in input_h0 input_rnn_flag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-601)

Источник: [kann.h:229](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L229)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_rnn2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L229)


<a id="method-capi_5d66343a2574c3a1"></a>
## `kann_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `const_char_ptr` | Имя файла сериализованной модели; null или один дефис выбирает стандартный ввод. † |

**Тип результата LMX:** `@kann_t`.

```c
kann_t * kann_load ( const char * fn )
```

**Нативный результат:** `kann_t *`.

**Форма вызова [`kann_load`](../ml.lm2#L486):**

```lm2
ml\kann\kann_load(input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-520)

Источник: [kann.h:243](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L243)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_load](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L243)


<a id="method-capi_faf96c02ae22a93f"></a>
## `kann_load_fp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `@kann_t`.

```c
kann_t * kann_load_fp ( FILE * fp )
```

**Нативный результат:** `kann_t *`.

**Форма вызова [`kann_load_fp`](../ml.lm2#L1594):**

```lm2
ml\kann\kann_load_fp(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-496)

Источник: [kann.h:242](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L242)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_load_fp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L242)


<a id="method-capi_1745e1d1b7d64741"></a>
## `kann_mt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@kann_t` | сеть |
| `n_threads` | `int` | количество thread; <=1, чтобы полностью отключить многопоточность |
| `max_batch_size` | `int` | максимальный размер мини-партии; должен быть не меньше n_threads |

```c
void kann_mt ( kann_t * ann , int n_threads , int max_batch_size )
```

Включить/отключить многопоточность (требуется pthread)

KANN разбивает мини-пакет на мини-мини-пакеты $n_threads и помещает каждый из них в один thread. Пока что только kann_cost() использует преимущества многопоточности.

**Нативный результат:** `void`.

**Форма вызова [`kann_mt`](../ml.lm2#L1442):**

```lm2
ml\kann\kann_mt(input_ann input_n_threads input_max_batch_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [kann.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-319) · [kann.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-466)

Источник: [kann.h:99](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L99) · [kann.h:110](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L110)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_mt](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L110)


<a id="method-capi_bc4f64cd69969f61"></a>
## `kann_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cost` | `@kad_node_t` | узел стоимости (должен быть скаляром, т.е. стоимость->n_d==0) |
| `n_rest` | `int` | количество других узлов без предшественников |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@kann_t`.

```c
kann_t * kann_new ( kad_node_t * cost , int n_rest , ... )
```

Создайте сеть из вычислительного графа

Сеть должна иметь хотя бы один скалярный узел стоимости (т. е. чей n_d==0). It может опционально содержать другие узлы стоимости или выходные узлы, не ведущие к основному узлу стоимости.

... другие узлы (type kad_node_t*) без предшественников

**Результат:** сеть в случае успеха или NULL в противном случае

**Форма вызова `kann_new`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kann.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-59)

Источник: [kann.h:69](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L69) · [kann.h:82](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L82)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L82)


<a id="method-capi_7c10c6d99eb153dc"></a>
## `kann_new_bias`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число элементов вектора смещения с нулевой инициализацией. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_new_bias ( int n )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_new_bias`](../ml.lm2#L565):**

```lm2
ml\kann\kann_new_bias(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-671)

Источник: [kann.h:221](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L221)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_bias](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L221)


<a id="method-capi_8698b6649c673b7d"></a>
## `kann_new_leaf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag` | `uint8_t` | Флаги листового узла, выбирающие обучаемую переменную, константу или подаваемый вход. † |
| `x0_01` | `float` | Начальное значение скалярных и векторных листьев; многомерные веса используют масштабированную случайную инициализацию реализации. † |
| `n_d` | `int` | Число измерений тензора; ноль означает скаляр. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_new_leaf ( uint8_t flag , float x0_01 , int n_d , ... )
```

flag может быть KAD_CONST или KAD_VAR

**Нативный результат:** `kad_node_t *`.

**Форма вызова `kann_new_leaf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kann.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-660)

Источник: [kann.h:218](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L218)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_leaf](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L218)


<a id="method-capi_bd684aa8ac206336"></a>
## `kann_new_leaf2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `offset` | `@int` | Текущий индекс массива повторно используемых узлов параметров; увеличивается при повторном использовании или создании листьев. † |
| `par` | `@kad_node_p` | Массив листовых узлов параметров для повторного использования между создаваемыми слоями. † |
| `flag` | `uint8_t` | Флаги листового узла, выбирающие обучаемую переменную, константу или подаваемый вход. † |
| `x0_01` | `float` | Начальное значение скалярных и векторных листьев; многомерные веса используют масштабированную случайную инициализацию реализации. † |
| `n_d` | `int` | Число измерений тензора; ноль означает скаляр. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_new_leaf2 ( int * offset , kad_node_p * par , uint8_t flag , float x0_01 , int n_d , ... )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова `kann_new_leaf2`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kann.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-560)

Источник: [kann.h:225](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L225)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_leaf2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L225)


<a id="method-capi_2d3c75130d9276bc"></a>
## `kann_new_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flag` | `uint8_t` | Флаги листового узла, выбирающие обучаемую переменную, константу или подаваемый вход. † |
| `x` | `float` | Начальное числовое значение скалярного листа. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_new_scalar ( uint8_t flag , float x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_new_scalar`](../ml.lm2#L1542):**

```lm2
ml\kann\kann_new_scalar(input_flag input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-668)

Источник: [kann.h:219](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L219)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_scalar](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L219)


<a id="method-capi_14cc94c50803edbc"></a>
## `kann_new_weight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_row` | `int` | Число строк матрицы весов. † |
| `n_col` | `int` | Число столбцов матрицы весов. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_new_weight ( int n_row , int n_col )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_new_weight`](../ml.lm2#L556):**

```lm2
ml\kann\kann_new_weight(input_n_row input_n_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-669)

Источник: [kann.h:220](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L220)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_weight](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L220)


<a id="method-capi_871b7681e5076004"></a>
## `kann_new_weight_conv1d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_out` | `int` | Число выходных каналов весов свёртки. † |
| `n_in` | `int` | Число входных каналов весов свёртки. † |
| `kernel_len` | `int` | Длина одномерного ядра свёртки. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_new_weight_conv1d ( int n_out , int n_in , int kernel_len )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_new_weight_conv1d`](../ml.lm2#L545):**

```lm2
ml\kann\kann_new_weight_conv1d(input_n_out input_n_in input_kernel_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-673)

Источник: [kann.h:223](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L223)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_weight_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L223)


<a id="method-capi_cfa57dfb5e831ff7"></a>
## `kann_new_weight_conv2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_out` | `int` | Число выходных каналов весов свёртки. † |
| `n_in` | `int` | Число входных каналов весов свёртки. † |
| `k_row` | `int` | Высота двумерного ядра свёртки. † |
| `k_col` | `int` | Ширина двумерного ядра свёртки. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_new_weight_conv2d ( int n_out , int n_in , int k_row , int k_col )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_new_weight_conv2d`](../ml.lm2#L532):**

```lm2
ml\kann\kann_new_weight_conv2d(input_n_out input_n_in input_k_row input_k_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-672)

Источник: [kann.h:222](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L222)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_weight_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L222)


<a id="method-capi_9a5589fb03d23b7d"></a>
## `kann_rnn_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |

```c
void kann_rnn_end ( kann_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_rnn_end`](../ml.lm2#L1816):**

```lm2
ml\kann\kann_rnn_end(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-218)

Источник: [kann.h:180](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L180)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_rnn_end](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L180)


<a id="method-capi_93e9f7f09fae7151"></a>
## `kann_rnn_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | сеть |

```c
void kann_rnn_start ( kann_t * a )
```

Подготовьте RNN к непрерывной подаче.

**Нативный результат:** `void`.

**Форма вызова [`kann_rnn_start`](../ml.lm2#L1822):**

```lm2
ml\kann\kann_rnn_start(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-202)

Источник: [kann.h:173](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L173) · [kann.h:178](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L178)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_rnn_start](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L178)


<a id="method-capi_a1e473139a105e9e"></a>
## `kann_save`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `const_char_ptr` | Имя выходного файла для сериализованной сети. † |
| `ann` | `@kann_t` | Модель нейросети под управлением KANN. † |

```c
void kann_save ( const char * fn , kann_t * ann )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_save`](../ml.lm2#L626):**

```lm2
ml\kann\kann_save(input_fn input_ann)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-488)

Источник: [kann.h:241](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L241)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_save](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L241)


<a id="method-capi_e91d8b60c0874fc6"></a>
## `kann_save_fp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |
| `ann` | `@kann_t` | Модель нейросети под управлением KANN. † |

```c
void kann_save_fp ( FILE * fp , kann_t * ann )
```

модель ввода-вывода

********************
** @@IO: модель ввода-вывода ***
*********************

**Нативный результат:** `void`.

**Форма вызова [`kann_save_fp`](../ml.lm2#L935):**

```lm2
ml\kann\kann_save_fp(input_fp input_ann)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-479)

Источник: [kann.c:473](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L473) · [kann.h:239](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L239) · [kann.h:240](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L240)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_save_fp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L240)


<a id="method-capi_3889aab2e4cf754a"></a>
## `kann_shuffle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число целочисленных элементов для перестановки. † |
| `s` | `@int` | Массив целочисленных индексов, перемешиваемый на месте. † |

```c
void kann_shuffle ( int n , int * s )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_shuffle`](../ml.lm2#L703):**

```lm2
ml\kann\kann_shuffle(input_n input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-785)

Источник: [kann.h:203](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L203)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_shuffle](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L203)


<a id="method-capi_13efd091c3c24235"></a>
## `kann_switch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | сеть |
| `is_train` | `int` | 0 для сети прогнозирования и ненулевое значение для обучающей сети |

```c
void kann_switch ( kann_t * a , int is_train )
```

Переключение между сетями обучения и прогнозирования (эффективно только при наличии узлов переключения)

**Нативный результат:** `void`.

**Форма вызова [`kann_switch`](../ml.lm2#L1400):**

```lm2
ml\kann\kann_switch(input_a input_is_train)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [kann.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-454) · [kann.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-470)

Источник: [kann.h:182](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L182) · [kann.h:188](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L188)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_switch](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L188)


<a id="method-capi_a12f82b2fd77319c"></a>
## `kann_train_fnn1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@kann_t` | Модель нейросети под управлением KANN. † |
| `lr` | `float` | Скорость обучения для оптимизатора. † |
| `mini_size` | `int` | Максимальное число примеров в одном мини-пакете оптимизатора. † |
| `max_epoch` | `int` | Максимальное число полных проходов обучающих данных. † |
| `max_drop_streak` | `int` | Допустимое число последовательных эпох без улучшения на проверочной выборке до ранней остановки. † |
| `frac_val` | `float` | Доля примеров для проверки вместо обновлений оптимизатора. † |
| `n` | `int` | Число пар вход–цель в предоставленном наборе данных. † |
| `_x` | `@@float` | Массив указателей на векторы входных признаков примеров. † |
| `_y` | `@@float` | Массив указателей на векторы целевых выходов примеров. † |

**Тип результата LMX:** `int`.

```c
int kann_train_fnn1 ( kann_t * ann , float lr , int mini_size , int max_epoch , int max_drop_streak , float frac_val , int n , float * * _x , float * * _y )
```

**Нативный результат:** `int`.

**Форма вызова [`kann_train_fnn1`](../ml.lm2#L1348):**

```lm2
ml\kann\kann_train_fnn1(input_ann input_lr input_mini_size input_max_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-944)

Источник: [kann.h:234](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L234)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_train_fnn1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L234)


<a id="method-capi_768441b83edb91f6"></a>
## `kann_train_fnn1b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@kann_t` | Модель нейросети под управлением KANN. † |
| `lr` | `float` | Скорость обучения для оптимизатора. † |
| `mini_size` | `int` | Максимальное число примеров в одном мини-пакете оптимизатора. † |
| `max_epoch` | `int` | Максимальное число полных проходов обучающих данных. † |
| `min_epoch` | `int` | Порог числа эпох до применения ранней остановки по проверочной выборке. † |
| `max_drop_streak` | `int` | Допустимое число последовательных эпох без улучшения на проверочной выборке до ранней остановки. † |
| `frac_val` | `float` | Доля примеров для проверки вместо обновлений оптимизатора. † |
| `n` | `int` | Число пар вход–цель в предоставленном наборе данных. † |
| `_x` | `@@float` | Массив указателей на векторы входных признаков примеров. † |
| `_y` | `@@float` | Массив указателей на векторы целевых выходов примеров. † |

**Тип результата LMX:** `int`.

```c
int kann_train_fnn1b ( kann_t * ann , float lr , int mini_size , int max_epoch , int min_epoch , int max_drop_streak , float frac_val , int n , float * * _x , float * * _y )
```

операции в сети с одним входным узлом и одним выходным узлом

**********************************************************
** @@XY: более простой API для сети с одним входом/выходом ***
**************************************************************

**Нативный результат:** `int`.

**Форма вызова [`kann_train_fnn1b`](../ml.lm2#L1377):**

```lm2
ml\kann\kann_train_fnn1b(input_ann input_lr input_mini_size input_max_epoch input_min_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-854)

Источник: [kann.c:850](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L850) · [kann.h:232](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L232) · [kann.h:233](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L233)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_train_fnn1b](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L233)


<a id="method-capi_2d2a5a75d2d58227"></a>
## `kann_unroll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | сеть |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@kann_t`.

```c
kann_t * kann_unroll ( kann_t * a , ... )
```

Разверните RNN

**Результат:** развернутая сеть или NULL, если сеть не RNN

**Форма вызова `kann_unroll`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kann.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-113)

Источник: [kann.h:84](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L84) · [kann.h:92](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L92)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_unroll](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L92)


<a id="method-capi_80de6ae90386b4fc"></a>
## `kann_unroll_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |
| `len` | `@int` | Число развёрток для каждой рекуррентной опорной точки графа. † |

**Тип результата LMX:** `@kann_t`.

```c
kann_t * kann_unroll_array ( kann_t * a , int * len )
```

**Нативный результат:** `kann_t *`.

**Форма вызова [`kann_unroll_array`](../ml.lm2#L1498):**

```lm2
ml\kann\kann_unroll_array(input_a input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kann.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-104)

Источник: [kann.h:94](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L94)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_unroll_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L94)
