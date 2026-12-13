# kann:kann — справка по методам

Закреплённая версия исходников: `r557 (Kautodiff r556); pinned snapshot 2025-06-06`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `kad_len`

В графе вычислений узел хранит матрицу из двух строк по три значения. Узнаем длину её плоского представления.

```lm2
NodeElements:
    const: @ml\kann\kad_node_t: node
    return: int
    run:
        return: ml\kann\kad_len(node)
```

Произведение размеров равно 6. Именно столько чисел нужно разместить в буфере.

[`kad_len`](#method-capi_7ad113e4ebee4519)

## Практические примеры

- [Производная вычислительного графа](#scenario-more_science_square_gradient)

## Примеры вызовов

[`kad_concat_array`](#worked-capi_4f0228f3ef56b3f1) · [`kad_matmul`](#worked-capi_16dff0fed62da5a2) · [`kad_max`](#worked-capi_817b4b6b9a439cb7) · [`kad_size_var`](#worked-capi_227a6b14a1d4413d)

[`kad_softmax`](#worked-capi_fb101f6e5bfe5032) · [`kann_cost`](#worked-capi_1fe190d17f88d382) · [`kann_layer_cost`](#worked-capi_b375eb2557b3da84)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_493263fca773885a"></a>
## `kad_1minus`

f(x) = 1 - х

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_1minus ( kad_node_t * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_1minus`](../ml.lm2#L1589):**

```lm2
ml\kann\kad_1minus(input_x)
```

**Реализация через макрос:** [kautodiff.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-121) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-180) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:180 (kann: kad_1minus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-180) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)


<a id="method-capi_80dab22db0aeaf31"></a>
## `kad_add`

operator, принимающие два операнда

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_add ( kad_node_t * x , kad_node_t * y )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_add`](../ml.lm2#L1671):**

```lm2
ml\kann\kad_add(input_x input_y)
```

**Реализация через макрос:** [kautodiff.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-102) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-147) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664) · [kautodiff.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-148) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:148 (kann: kad_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-148) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)


<a id="method-capi_6fc5b2ad9b567664"></a>
## `kad_avg`

operator, принимающие неопределенное количество операндов (например, объединение в пул)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов-операндов, передаваемых этой операции графа с несколькими входами. † |
| `x` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_avg ( int n , kad_node_t * * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_avg`](../ml.lm2#L752):**

```lm2
ml\kann\kad_avg(input_n input_x)
```

**Реализация C:** [kautodiff.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-240)

Источник: [kautodiff.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-187) · [Адаптер LMX: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-744) · [kautodiff.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-188) · [Адаптер LMX: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-744)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:188 (kann: kad_avg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-188) · [Адаптер LMX: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-744)


<a id="method-capi_0d27fe4c69897794"></a>
## `kad_avg1d`

Среднее объединение 1D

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_avg1d`](../ml.lm2#L1171):**

```lm2
ml\kann\kad_avg1d(input_x input_kernel_size input_stride input_pad)
```

**Реализация C:** [kautodiff.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-216)

Источник: [kautodiff.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-169) · [Адаптер LMX: ml.lm2:1160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1160)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:169 (kann: kad_avg1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-169) · [Адаптер LMX: ml.lm2:1160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1160)


<a id="method-capi_1f4d7d8662a7a2f8"></a>
## `kad_ce_bin`

двоичная кросс-энтропия для (0,1)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_ce_bin ( kad_node_t * x , kad_node_t * y )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_ce_bin`](../ml.lm2#L1678):**

```lm2
ml\kann\kad_ce_bin(input_x input_y)
```

**Реализация через макрос:** [kautodiff.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-108) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-158) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:158 (kann: kad_ce_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-158) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)


<a id="method-capi_d1db985db8c3b958"></a>
## `kad_ce_bin_neg`

двоичная кросс-энтропия для (-1,1)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_ce_bin_neg ( kad_node_t * x , kad_node_t * y )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_ce_bin_neg`](../ml.lm2#L1685):**

```lm2
ml\kann\kad_ce_bin_neg(input_x input_y)
```

**Реализация через макрос:** [kautodiff.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-109) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-159) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:159 (kann: kad_ce_bin_neg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-159) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)


<a id="method-capi_a3b11324a4cc9e7e"></a>
## `kad_ce_multi`

многоклассовая кросс-энтропия; x — предсказание, а y — истина

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_ce_multi ( kad_node_t * x , kad_node_t * y )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_ce_multi`](../ml.lm2#L1692):**

```lm2
ml\kann\kad_ce_multi(input_x input_y)
```

**Реализация через макрос:** [kautodiff.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-107) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-157) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:157 (kann: kad_ce_multi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-157) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)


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

**Форма вызова [`kad_ce_multi_weighted`](../ml.lm2#L1579):**

```lm2
ml\kann\kad_ce_multi_weighted(input_pred input_truth input_weight)
```

**Реализация C:** [kautodiff.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-125)

Источник: [kautodiff.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-160) · [Адаптер LMX: ml.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1572)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:160 (kann: kad_ce_multi_weighted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-160) · [Адаптер LMX: ml.lm2:1572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1572)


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

**Форма вызова [`kad_check_grad`](../ml.lm2#L794):**

```lm2
ml\kann\kad_check_grad(input_n input_a input_from)
```

**Реализация C:** [kautodiff.c:2407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2407)

Источник: [kautodiff.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-224) · [Адаптер LMX: ml.lm2:786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-786)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:224 (kann: kad_check_grad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-224) · [Адаптер LMX: ml.lm2:786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-786)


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

**Форма вызова [`kad_clone`](../ml.lm2#L830):**

```lm2
ml\kann\kad_clone(input_n input_v input_batch_size)
```

**Реализация C:** [kautodiff.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-698)

Источник: [kautodiff.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-140) · [Адаптер LMX: ml.lm2:820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-820)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:140 (kann: kad_clone)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-140) · [Адаптер LMX: ml.lm2:820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-820)


<a id="method-capi_95a3f31afcb314b8"></a>
## `kad_cmul`

f(x,y) = x * y^T (произведение матрицы по столбцу; т.е. y транспонируется)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_cmul ( kad_node_t * x , kad_node_t * y )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_cmul`](../ml.lm2#L1699):**

```lm2
ml\kann\kad_cmul(input_x input_y)
```

**Реализация через макрос:** [kautodiff.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-105) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-153) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:153 (kann: kad_cmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-153) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)


<a id="method-capi_7e95130378a9b29c"></a>
## `kad_compile`

альтернатива API выше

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

**Нативный результат:** `kad_node_t * *`.

**Форма вызова `kad_compile`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kautodiff.c:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-481)

Источник: [kautodiff.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-100) · [Описание LMX: kann_kann.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-60)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:100 (kann: kad_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-100) · [Описание LMX: kann_kann.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-60)


<a id="method-capi_edcf4e1e498559b6"></a>
## `kad_compile_array`

Скомпилировать/линеаризовать вычислительный граф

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

**Результат:** список узлов размером *n_node

**Форма вызова [`kad_compile_array`](../ml.lm2#L976):**

```lm2
ml\kann\kad_compile_array(input_n_node input_n_roots input_roots)
```

<details>
<summary>Подробности из документации библиотеки</summary>

важно: kad_node_t::tmp должен быть установлен в ноль для BE перед вызовом этой function.

</details>

**Реализация C:** [kautodiff.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-432)

Источник: [kautodiff.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-431) · [kautodiff.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-89) · [Адаптер LMX: ml.lm2:965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-965) · [kautodiff.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-98) · [Адаптер LMX: ml.lm2:965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-965)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:98 (kann: kad_compile_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-98) · [Адаптер LMX: ml.lm2:965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-965)


<a id="method-capi_e381295b3ef30304"></a>
## `kad_concat`

объединить по оси-го измерения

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова `kad_concat`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kautodiff.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-319)

Источник: [kautodiff.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-199) · [Описание LMX: kann_kann.lmx:62](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-62)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:199 (kann: kad_concat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-199) · [Описание LMX: kann_kann.lmx:62](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-62)


<a id="method-capi_4f0228f3ef56b3f1"></a>
## `kad_concat_array`

версия array concat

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_concat_array`](../ml.lm2#L668):**

```lm2
ml\kann\kad_concat_array(input_axis input_n input_p)
```

<a id="worked-capi_4f0228f3ef56b3f1"></a>
**Пример на LMX · `kad_concat_array`**

Сохраним адрес, возвращённый `kad_concat_array`, и проверим его перед обращением к данным.

```lm2
@ml\kann\kad_node_t: address := ml\kann\kad_concat_array(axis n p)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [kautodiff.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-306)

Источник: [kautodiff.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-200) · [Адаптер LMX: ml.lm2:659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-659)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:200 (kann: kad_concat_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-200) · [Адаптер LMX: ml.lm2:659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-659)


<a id="method-capi_146cd3b48f3751fd"></a>
## `kad_const`

константа; градиенты не рассчитываются; не развернутый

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова `kad_const`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kautodiff.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-43)

Источник: [kautodiff.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-144) · [Описание LMX: kann_kann.lmx:64](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-64)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:144 (kann: kad_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-144) · [Описание LMX: kann_kann.lmx:64](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-64)


<a id="method-capi_7b3d5a05d701bded"></a>
## `kad_conv1d`

1D-свертка с перевернутым весом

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_conv1d`](../ml.lm2#L1268):**

```lm2
ml\kann\kad_conv1d(input_x input_w input_stride input_pad)
```

**Реализация C:** [kautodiff.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-194)

Источник: [kautodiff.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-167) · [Адаптер LMX: ml.lm2:1257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1257)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:167 (kann: kad_conv1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-167) · [Адаптер LMX: ml.lm2:1257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1257)


<a id="method-capi_8a9b2a5916660091"></a>
## `kad_conv2d`

2D-свертка с перевернутой весовой матрицей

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_conv2d`](../ml.lm2#L1287):**

```lm2
ml\kann\kad_conv2d(input_x input_w input_r_stride input_c_stride input_r_pad input_c_pad)
```

**Реализация C:** [kautodiff.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-163)

Источник: [kautodiff.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-165) · [Адаптер LMX: ml.lm2:1273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1273)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:165 (kann: kad_conv2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-165) · [Адаптер LMX: ml.lm2:1273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1273)


<a id="method-capi_7acc2c90845727a8"></a>
## `kad_delete`

освободить скомпилированный/линеаризованный график

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов в скомпилированном графе вычислений. † |
| `a` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

```c
void kad_delete ( int n , kad_node_t * * a )
```

**Нативный результат:** `void`.

**Форма вызова [`kad_delete`](../ml.lm2#L722):**

```lm2
ml\kann\kad_delete(input_n input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

********************************* Разное на скомпилированных графиках *
**********************************

</details>

**Реализация C:** [kautodiff.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-500)

Источник: [kautodiff.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-496) · [kautodiff.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-101) · [Адаптер LMX: ml.lm2:715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-715)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:101 (kann: kad_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-101) · [Адаптер LMX: ml.lm2:715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-715)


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

**Форма вызова [`kad_drand`](../ml.lm2#L1524):**

```lm2
ml\kann\kad_drand(input_d)
```

**Реализация C:** [kautodiff.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1036)

Источник: [kautodiff.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-217) · [Адаптер LMX: ml.lm2:1519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1519)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:217 (kann: kad_drand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-217) · [Адаптер LMX: ml.lm2:1519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1519)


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

**Форма вызова [`kad_drand_normal`](../ml.lm2#L1529):**

```lm2
ml\kann\kad_drand_normal(input_d)
```

**Реализация C:** [kautodiff.c:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1043)

Источник: [kautodiff.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-218) · [Адаптер LMX: ml.lm2:1519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1519)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:218 (kann: kad_drand_normal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-218) · [Адаптер LMX: ml.lm2:1519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1519)


<a id="method-capi_8e7c0206ace0253f"></a>
## `kad_dropout`

отсев со скоростью r

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `r` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_dropout ( kad_node_t * x , kad_node_t * r )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_dropout`](../ml.lm2#L1660):**

```lm2
ml\kann\kad_dropout(input_x input_r)
```

<details>
<summary>Подробности из документации библиотеки</summary>

******* Отбор проб *********

</details>

**Реализация C:** [kautodiff.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-275)

Источник: [kautodiff.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-273) · [kautodiff.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-171) · [Адаптер LMX: ml.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1653)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:171 (kann: kad_dropout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-171) · [Адаптер LMX: ml.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1653)


<a id="method-capi_c064cb719c5aec17"></a>
## `kad_eval_at`

Вычислить значение в узле

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | количество узлов |
| `a` | `@@kad_node_t` | список узлов |
| `from` | `int` | вычислить значение в этом узле, 0<=from<n |

**Тип результата LMX:** `const: @float`.

```c
const float * kad_eval_at ( int n , kad_node_t * * a , int from )
```

**Результат:** pointer на значение (указывающий на kad_node_t::x, поэтому не вызывайте для него free()!)

**Форма вызова [`kad_eval_at`](../ml.lm2#L782):**

```lm2
ml\kann\kad_eval_at(input_n input_a input_from)
```

**Реализация C:** [kautodiff.c:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-564)

Источник: [kautodiff.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-103) · [Адаптер LMX: ml.lm2:771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-771) · [kautodiff.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-113) · [Адаптер LMX: ml.lm2:771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-771)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:113 (kann: kad_eval_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-113) · [Адаптер LMX: ml.lm2:771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-771)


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

**Форма вызова [`kad_eval_marked`](../ml.lm2#L728):**

```lm2
ml\kann\kad_eval_marked(input_n input_a)
```

**Реализация C:** [kautodiff.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-554)

Источник: [kautodiff.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-115) · [Адаптер LMX: ml.lm2:715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-715)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:115 (kann: kad_eval_marked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-115) · [Адаптер LMX: ml.lm2:715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-715)


<a id="method-capi_e09e074b7201c279"></a>
## `kad_exp`

е(х) = ехр(х)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_exp ( kad_node_t * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_exp`](../ml.lm2#L1595):**

```lm2
ml\kann\kad_exp(input_x)
```

**Реализация через макрос:** [kautodiff.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-115) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-181) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:181 (kann: kad_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-181) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)


<a id="method-capi_e4fc1ecd376b769e"></a>
## `kad_feed`

ввод/вывод; градиенты не рассчитываются; развернутый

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова `kad_feed`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kautodiff.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-51)

Источник: [kautodiff.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-145) · [Описание LMX: kann_kann.lmx:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-76)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:145 (kann: kad_feed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-145) · [Описание LMX: kann_kann.lmx:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-76)


<a id="method-capi_bf54fd4d9e028445"></a>
## `kad_grad`

Вычислить градиент

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | количество узлов |
| `a` | `@@kad_node_t` | список узлов |
| `from` | `int` | функциональный узел; должен быть скаляром (вычислить \nabla a[from]) |

```c
void kad_grad ( int n , kad_node_t * * a , int from )
```

**Нативный результат:** `void`.

**Форма вызова [`kad_grad`](../ml.lm2#L802):**

```lm2
ml\kann\kad_grad(input_n input_a input_from)
```

**Реализация C:** [kautodiff.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-573)

Источник: [kautodiff.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-118) · [Адаптер LMX: ml.lm2:786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-786) · [kautodiff.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-125) · [Адаптер LMX: ml.lm2:786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-786)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:125 (kann: kad_grad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-125) · [Адаптер LMX: ml.lm2:786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-786)

<a id="scenario-more_science_square_gradient"></a>
**Производная вычислительного графа**

Создадим переменную x=3 и граф y=x·x. Прямой проход вычисляет значение, обратный проход накапливает производную по входной переменной.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/kann_kann.lm2"

SquareGradient:
    return: int
    run:
        @ml\kann\kad_node_t: x := ml\kann_new_scalar(KannNative\variableFlag() 3)
        Standard\assert(x != 0)
        float: gradient := 0
        x\g := @gradient
        @ml\kann\kad_node_t: y := ml\kad_mul(x x)
        [1]@ml\kann\kad_node_t: roots := [y]
        int: count
        @@ml\kann\kad_node_t: graph := ml\kad_compile_array(@count 1 @roots[0])
        Standard\assert(graph != 0)
        const: @float: value := ml\kad_eval_at(count graph count - 1)
        Standard\assert(value[0] = 9)
        ml\kad_grad(count graph count - 1)
        Standard\assert(x\g[0] = 6)
        Standard\free(x\x)
        ml\kad_delete(count graph)
        Standard\puts("y = 9; dy/dx = 6")
        return: 0
```

Получаем y=9 и dy/dx=6. Значение внешнего узла освобождается отдельно; его градиент хранится в локальной переменной до удаления графа.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_gradient.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_gradient.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_7ad113e4ebee4519"></a>
## `kad_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `int`.

```c
static int kad_len ( const kad_node_t * p )
```

**Нативный результат:** `int`.

**Форма вызова [`kad_len`](../ml.lm2#L1558):**

```lm2
ml\kann\kad_len(input_p)
```

**Реализация в заголовке:** [kautodiff.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-239) · [Адаптер LMX: ml.lm2:1553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1553)

Источник: [kautodiff.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-239) · [Адаптер LMX: ml.lm2:1553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1553)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:239 (kann: kad_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-239) · [Адаптер LMX: ml.lm2:1553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1553)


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

**Форма вызова [`kad_load`](../ml.lm2#L900):**

```lm2
ml\kann\kad_load(input_fp input__n_node)
```

**Реализация C:** [kautodiff.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-654)

Источник: [kautodiff.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-211) · [Адаптер LMX: ml.lm2:893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-893)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:211 (kann: kad_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-211) · [Адаптер LMX: ml.lm2:893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-893)


<a id="method-capi_72358cb238599186"></a>
## `kad_log`

е (х) = журнал (х)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_log ( kad_node_t * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_log`](../ml.lm2#L1601):**

```lm2
ml\kann\kad_log(input_x)
```

**Реализация через макрос:** [kautodiff.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-114) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-182) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)

**По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:182 (kann: kad_log)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-182) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)


<a id="method-capi_16dff0fed62da5a2"></a>
## `kad_matmul`

f(x,y) = x * y (общее матричное произведение)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_matmul ( kad_node_t * x , kad_node_t * y )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_matmul`](../ml.lm2#L1706):**

```lm2
ml\kann\kad_matmul(input_x input_y)
```

<a id="worked-capi_16dff0fed62da5a2"></a>
**Пример на LMX · `kad_matmul`**

Сохраним адрес, возвращённый `kad_matmul`, и проверим его перед обращением к данным.

```lm2
@ml\kann\kad_node_t: address := ml\kann\kad_matmul(x y)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация через макрос:** [kautodiff.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-106) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-152) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:152 (kann: kad_matmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-152) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)


<a id="method-capi_817b4b6b9a439cb7"></a>
## `kad_max`

f(x_1,...,x_n) = max{x_1,...,x_n} (максимальное объединение)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов-операндов, передаваемых этой операции графа с несколькими входами. † |
| `x` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_max ( int n , kad_node_t * * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_max`](../ml.lm2#L759):**

```lm2
ml\kann\kad_max(input_n input_x)
```

<a id="worked-capi_817b4b6b9a439cb7"></a>
**Пример на LMX · `kad_max`**

Сохраним адрес, возвращённый `kad_max`, и проверим его перед обращением к данным.

```lm2
@ml\kann\kad_node_t: address := ml\kann\kad_max(n x)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [kautodiff.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-241)

Источник: [kautodiff.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-189) · [Адаптер LMX: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-744)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:189 (kann: kad_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-189) · [Адаптер LMX: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-744)


<a id="method-capi_555b84f912adce3d"></a>
## `kad_max1d`

Максимальный пул 1D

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_max1d`](../ml.lm2#L1181):**

```lm2
ml\kann\kad_max1d(input_x input_kernel_size input_stride input_pad)
```

**Реализация C:** [kautodiff.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-205)

Источник: [kautodiff.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-168) · [Адаптер LMX: ml.lm2:1160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1160)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:168 (kann: kad_max1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-168) · [Адаптер LMX: ml.lm2:1160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1160)


<a id="method-capi_b7b6ab957e334eed"></a>
## `kad_max2d`

2D макс пулинг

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_max2d`](../ml.lm2#L1217):**

```lm2
ml\kann\kad_max2d(input_x input_kernel_h input_kernel_w input_r_stride input_c_stride input_r_pad input_c_pad)
```

**Реализация C:** [kautodiff.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-174)

Источник: [kautodiff.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-166) · [Адаптер LMX: ml.lm2:1202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1202)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:166 (kann: kad_max2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-166) · [Адаптер LMX: ml.lm2:1202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1202)


<a id="method-capi_397d0229a9f7e297"></a>
## `kad_mse`

function потерь; выходной скаляр

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_mse ( kad_node_t * x , kad_node_t * y )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_mse`](../ml.lm2#L1713):**

```lm2
ml\kann\kad_mse(input_x input_y)
```

**Реализация через макрос:** [kautodiff.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-110) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-155) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664) · [kautodiff.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-156) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:156 (kann: kad_mse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-156) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)


<a id="method-capi_ce1f500ab4ff820d"></a>
## `kad_mul`

f(x,y) = x * y (обобщенное поэлементное произведение)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_mul ( kad_node_t * x , kad_node_t * y )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_mul`](../ml.lm2#L1720):**

```lm2
ml\kann\kad_mul(input_x input_y)
```

**Реализация через макрос:** [kautodiff.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-104) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-150) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:150 (kann: kad_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-150) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)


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

**Форма вызова [`kad_n_pivots`](../ml.lm2#L711):**

```lm2
ml\kann\kad_n_pivots(input_n_v input_v)
```

**Реализация C:** [kautodiff.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-785)

Источник: [kautodiff.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-138) · [Адаптер LMX: ml.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-704)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:138 (kann: kad_n_pivots)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-138) · [Адаптер LMX: ml.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-704)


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

**Форма вызова [`kad_print_graph`](../ml.lm2#L888):**

```lm2
ml\kann\kad_print_graph(input_fp input_n input_v)
```

**Реализация C:** [kautodiff.c:2369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2369)

Источник: [kautodiff.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-223) · [Адаптер LMX: ml.lm2:880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-880)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:223 (kann: kad_print_graph)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-223) · [Адаптер LMX: ml.lm2:880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-880)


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

**Форма вызова [`kad_rand`](../ml.lm2#L1538):**

```lm2
ml\kann\kad_rand(input_d)
```

**Реализация C:** [kautodiff.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1034)

Источник: [kautodiff.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-216) · [Адаптер LMX: ml.lm2:1533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1533)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:216 (kann: kad_rand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-216) · [Адаптер LMX: ml.lm2:1533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1533)


<a id="method-capi_b47aaf864360e49c"></a>
## `kad_reduce_mean`

tf.reduce_mean(x, ось)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется выбранная операция графа. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_reduce_mean ( kad_node_t * x , int axis )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_reduce_mean`](../ml.lm2#L1089):**

```lm2
ml\kann\kad_reduce_mean(input_x input_axis)
```

**Реализация C:** [kautodiff.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-271)

Источник: [kautodiff.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-195) · [Адаптер LMX: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1081)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:195 (kann: kad_reduce_mean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-195) · [Адаптер LMX: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1081)


<a id="method-capi_5fdf576e49f0284d"></a>
## `kad_reduce_sum`

уменьшение размеров

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется выбранная операция графа. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_reduce_sum ( kad_node_t * x , int axis )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_reduce_sum`](../ml.lm2#L1096):**

```lm2
ml\kann\kad_reduce_sum(input_x input_axis)
```

**Реализация C:** [kautodiff.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-270)

Источник: [kautodiff.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-193) · [Адаптер LMX: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1081) · [kautodiff.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-194) · [Адаптер LMX: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1081)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:194 (kann: kad_reduce_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-194) · [Адаптер LMX: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1081)


<a id="method-capi_e3ace1753ea180a3"></a>
## `kad_relu`

f(x) = max{0,x} (поэлементный выпрямитель, он же ReLU)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_relu ( kad_node_t * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_relu`](../ml.lm2#L1607):**

```lm2
ml\kann\kad_relu(input_x)
```

**Реализация через макрос:** [kautodiff.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-120) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-178) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: kautodiff.h:178 (kann: kad_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-178) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)


<a id="method-capi_4073921fff24b830"></a>
## `kad_reshape`

изменить форму; поведение аналогично функции reshape() TensorFlow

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_reshape`](../ml.lm2#L1252):**

```lm2
ml\kann\kad_reshape(input_x input_n_d input_d)
```

**Реализация C:** [kautodiff.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-333)

Источник: [kautodiff.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-201) · [Адаптер LMX: ml.lm2:1242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1242)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:201 (kann: kad_reshape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-201) · [Адаптер LMX: ml.lm2:1242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1242)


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

**Форма вызова [`kad_reverse`](../ml.lm2#L1102):**

```lm2
ml\kann\kad_reverse(input_x input_axis)
```

**Реализация C:** [kautodiff.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-346)

Источник: [kautodiff.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-202) · [Адаптер LMX: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1081)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:202 (kann: kad_reverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-202) · [Адаптер LMX: ml.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1081)


<a id="method-capi_7ebca89b3babe0f7"></a>
## `kad_rng`

генератор случайных чисел

### Аргументы

Без аргументов.

**Тип результата LMX:** `@`.

```c
void * kad_rng ( void )
```

**Нативный результат:** `void *`.

**Форма вызова [`kad_rng`](../ml.lm2#L1506):**

```lm2
ml\kann\kad_rng()
```

**Реализация C:** [kautodiff.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1025)

Источник: [kautodiff.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-213) · [Адаптер LMX: ml.lm2:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1500) · [kautodiff.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-214) · [Адаптер LMX: ml.lm2:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1500)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:214 (kann: kad_rng)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-214) · [Адаптер LMX: ml.lm2:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1500)


<a id="method-capi_b54805fbdc7aaa3a"></a>
## `kad_sample_normal`

f(x) = x * r, где r взято из стандартного нормального распределения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_sample_normal ( kad_node_t * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_sample_normal`](../ml.lm2#L1613):**

```lm2
ml\kann\kad_sample_normal(input_x)
```

**Реализация C:** [kautodiff.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-283)

Источник: [kautodiff.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-172) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:172 (kann: kad_sample_normal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-172) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)


<a id="method-capi_8ca04975c53f90b0"></a>
## `kad_save`

графический ввод/вывод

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

**Нативный результат:** `int`.

**Форма вызова [`kad_save`](../ml.lm2#L876):**

```lm2
ml\kann\kad_save(input_fp input_n_node input_node)
```

**Реализация C:** [kautodiff.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-644)

Источник: [kautodiff.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-209) · [Адаптер LMX: ml.lm2:866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-866) · [kautodiff.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-210) · [Адаптер LMX: ml.lm2:866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-866)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:210 (kann: kad_save)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-210) · [Адаптер LMX: ml.lm2:866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-866)


<a id="method-capi_f5acc2ba3448dc12"></a>
## `kad_saxpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число элементов вектора в операции y += a*x. † |
| `a` | `float` | Скалярный множитель x в операции y += a*x. † |
| `x` | `const: @float` | Входной вектор, добавляемый после умножения на a. † |
| `y` | `@float` | Вектор, изменяемый на месте добавлением a*x. † |

```c
void kad_saxpy ( int n , float a , const float * x , float * y )
```

**Нативный результат:** `void`.

**Форма вызова [`kad_saxpy`](../ml.lm2#L654):**

```lm2
ml\kann\kad_saxpy(input_n input_a input_x input_y)
```

**Реализация C:** [kautodiff.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-941)

Источник: [kautodiff.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-219) · [Адаптер LMX: ml.lm2:644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-644)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:219 (kann: kad_saxpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-219) · [Адаптер LMX: ml.lm2:644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-644)


<a id="method-capi_9edc40f460c113ad"></a>
## `kad_select`

f(x_1,...,x_n;i) = x_i (выберите пул; -1 для последнего)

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_select`](../ml.lm2#L844):**

```lm2
ml\kann\kad_select(input_n input_x input_which)
```

**Реализация C:** [kautodiff.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-244)

Источник: [kautodiff.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-191) · [Адаптер LMX: ml.lm2:834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-834)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:191 (kann: kad_select)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-191) · [Адаптер LMX: ml.lm2:834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-834)


<a id="method-capi_eef0bca8b0e898ae"></a>
## `kad_sigm`

f(x) = 1/(1+exp(-x)) (поэлементная сигмоида)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_sigm ( kad_node_t * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_sigm`](../ml.lm2#L1619):**

```lm2
ml\kann\kad_sigm(input_x)
```

**Реализация через макрос:** [kautodiff.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-118) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-176) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:176 (kann: kad_sigm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-176) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)


<a id="method-capi_bd040247e2c7073a"></a>
## `kad_sin`

е(х) = грех(х)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_sin ( kad_node_t * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_sin`](../ml.lm2#L1625):**

```lm2
ml\kann\kad_sin(input_x)
```

**Реализация через макрос:** [kautodiff.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-116) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-183) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)

**По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:183 (kann: kad_sin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-183) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)


<a id="method-capi_487e691987a71e0b"></a>
## `kad_size_const`

общий размер всех констант

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов в скомпилированном графе вычислений. † |
| `v` | `@kad_node_t_ptr_const` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `int`.

```c
int kad_size_const ( int n , kad_node_t * const * v )
```

**Нативный результат:** `int`.

**Форма вызова [`kad_size_const`](../ml.lm2#L692):**

```lm2
ml\kann\kad_size_const(input_n input_v)
```

**Реализация C:** [kautodiff.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-522)

Источник: [kautodiff.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-207) · [Адаптер LMX: ml.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-684)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:207 (kann: kad_size_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-207) · [Адаптер LMX: ml.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-684)


<a id="method-capi_227a6b14a1d4413d"></a>
## `kad_size_var`

разные операции над скомпилированным графом

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов в скомпилированном графе вычислений. † |
| `v` | `@kad_node_t_ptr_const` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `int`.

```c
int kad_size_var ( int n , kad_node_t * const * v )
```

**Нативный результат:** `int`.

**Форма вызова [`kad_size_var`](../ml.lm2#L699):**

```lm2
ml\kann\kad_size_var(input_n input_v)
```

<a id="worked-capi_227a6b14a1d4413d"></a>
**Пример на LMX · `kad_size_var`**

Сравним результат `kad_size_var` с порогом 16, включая саму границу.

```lm2
int: measured := ml\kann\kad_size_var(n v), atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [kautodiff.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-513)

Источник: [kautodiff.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-205) · [Адаптер LMX: ml.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-684) · [kautodiff.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-206) · [Адаптер LMX: ml.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-684)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:206 (kann: kad_size_var)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-206) · [Адаптер LMX: ml.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-684)


<a id="method-capi_dd6ecbf6637bcea5"></a>
## `kad_slice`

специальные operator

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_slice`](../ml.lm2#L1156):**

```lm2
ml\kann\kad_slice(input_x input_axis input_start input_end)
```

<details>
<summary>Подробности из документации библиотеки</summary>

******* Разное *********

</details>

**Реализация C:** [kautodiff.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-293)

Источник: [kautodiff.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-291) · [kautodiff.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-197) · [Адаптер LMX: ml.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1146) · [kautodiff.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-198) · [Адаптер LMX: ml.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1146)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:198 (kann: kad_slice)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-198) · [Адаптер LMX: ml.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1146)


<a id="method-capi_fb101f6e5bfe5032"></a>
## `kad_softmax`

f_i(x_1,...,x_n) = exp(x_i) / \sum_j exp(x_j) (softmax: tf.nn.softmax(x,dim=-1))

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_softmax ( kad_node_t * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_softmax`](../ml.lm2#L1631):**

```lm2
ml\kann\kad_softmax(input_x)
```

<a id="worked-capi_fb101f6e5bfe5032"></a>
**Пример на LMX · `kad_softmax`**

Сохраним адрес, возвращённый `kad_softmax`, и проверим его перед обращением к данным.

```lm2
@ml\kann\kad_node_t: address := ml\kann\kad_softmax(x)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация через макрос:** [kautodiff.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-122) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-179) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:179 (kann: kad_softmax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-179) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)


<a id="method-capi_9124310967e14942"></a>
## `kad_square`

operator, принимающие один операнд

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_square ( kad_node_t * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_square`](../ml.lm2#L1637):**

```lm2
ml\kann\kad_square(input_x)
```

**Реализация через макрос:** [kautodiff.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-117) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-174) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583) · [kautodiff.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-175) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:175 (kann: kad_square)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-175) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)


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

**Форма вызова [`kad_srand`](../ml.lm2#L923):**

```lm2
ml\kann\kad_srand(input_d input_seed)
```

**Реализация C:** [kautodiff.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1017)

Источник: [kautodiff.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-215) · [Адаптер LMX: ml.lm2:917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-917)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:215 (kann: kad_srand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-215) · [Адаптер LMX: ml.lm2:917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-917)


<a id="method-capi_d2bdf71a24b82150"></a>
## `kad_stack`

f(x_1,...,x_n) = [x_1,...,x_n] (объединение stack)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов-операндов, передаваемых этой операции графа с несколькими входами. † |
| `x` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_stack ( int n , kad_node_t * * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_stack`](../ml.lm2#L766):**

```lm2
ml\kann\kad_stack(input_n input_x)
```

**Реализация C:** [kautodiff.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-242)

Источник: [kautodiff.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-190) · [Адаптер LMX: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-744)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:190 (kann: kad_stack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-190) · [Адаптер LMX: ml.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-744)


<a id="method-capi_6b5aa5f227feafa6"></a>
## `kad_stdnorm`

нормализация слоев; применяется к последнему размеру

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_stdnorm ( kad_node_t * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_stdnorm`](../ml.lm2#L1643):**

```lm2
ml\kann\kad_stdnorm(input_x)
```

**Реализация через макрос:** [kautodiff.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-123) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-185) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:185 (kann: kad_stdnorm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-185) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)


<a id="method-capi_1bba56aa1b23597c"></a>
## `kad_sub`

f(x,y) = x - y (обобщенное поэлементное вычитание)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |
| `y` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_sub ( kad_node_t * x , kad_node_t * y )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_sub`](../ml.lm2#L1727):**

```lm2
ml\kann\kad_sub(input_x input_y)
```

**Реализация через макрос:** [kautodiff.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-103) · [тело макроса: kautodiff.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

Источник: [kautodiff.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-149) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:149 (kann: kad_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-149) · [Адаптер LMX: ml.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1664)


<a id="method-capi_d11d46cdc06bf60e"></a>
## `kad_switch`

вручную (в качестве гиперпараметра) выберите один вход, по умолчанию 0

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число узлов-операндов, передаваемых этой операции графа с несколькими входами. † |
| `p` | `@@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_switch ( int n , kad_node_t * * p )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_switch`](../ml.lm2#L740):**

```lm2
ml\kann\kad_switch(input_n input_p)
```

**Реализация C:** [kautodiff.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-357)

Источник: [kautodiff.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-203) · [Адаптер LMX: ml.lm2:732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-732)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:203 (kann: kad_switch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-203) · [Адаптер LMX: ml.lm2:732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-732)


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

**Форма вызова [`kad_sync_dim`](../ml.lm2#L816):**

```lm2
ml\kann\kad_sync_dim(input_n input_v input_batch_size)
```

**Реализация C:** [kautodiff.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-401)

Источник: [kautodiff.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-116) · [Адаптер LMX: ml.lm2:806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-806)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:116 (kann: kad_sync_dim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-116) · [Адаптер LMX: ml.lm2:806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-806)


<a id="method-capi_93e5cb805bbdc6a6"></a>
## `kad_tanh`

f(x) = (1-exp(-2x)) / (1+exp(-2x)) (поэлементный tanh)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@kad_node_t` | Узел вычислительного графа автоматического дифференцирования. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kad_tanh ( kad_node_t * x )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kad_tanh`](../ml.lm2#L1649):**

```lm2
ml\kann\kad_tanh(input_x)
```

**Реализация через макрос:** [kautodiff.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-119) · [тело макроса: kautodiff.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

Источник: [kautodiff.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-177) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:177 (kann: kad_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-177) · [Адаптер LMX: ml.lm2:1583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1583)


<a id="method-capi_19befc21ee3d9778"></a>
## `kad_trap_fe`

процедуры отладки

### Аргументы

Без аргументов.

```c
void kad_trap_fe ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`kad_trap_fe`](../ml.lm2#L1514):**

```lm2
ml\kann\kad_trap_fe()
```

<details>
<summary>Подробности из документации библиотеки</summary>

***********************
** Процедуры отладки ***
************************

</details>

**Реализация C:** [kautodiff.c:2362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2362)

Источник: [kautodiff.c:2358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2358) · [kautodiff.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-221) · [Адаптер LMX: ml.lm2:1509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1509) · [kautodiff.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-222) · [Адаптер LMX: ml.lm2:1509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1509)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:222 (kann: kad_trap_fe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-222) · [Адаптер LMX: ml.lm2:1509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1509)


<a id="method-capi_d66a0ee11268cb80"></a>
## `kad_unroll`

Разверните граф рекуррентных вычислений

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

**Результат:** список узлов в развернутом графе

**Форма вызова [`kad_unroll`](../ml.lm2#L861):**

```lm2
ml\kann\kad_unroll(input_n_v input_v input_new_n input_len)
```

**Реализация C:** [kautodiff.c:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-793)

Источник: [kautodiff.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-127) · [Адаптер LMX: ml.lm2:849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-849) · [kautodiff.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-137) · [Адаптер LMX: ml.lm2:849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-849)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:137 (kann: kad_unroll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-137) · [Адаптер LMX: ml.lm2:849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-849)


<a id="method-capi_4955583869d30c7f"></a>
## `kad_var`

определить переменную, константу или канал (заполнитель в TensorFlow)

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова `kad_var`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kautodiff.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-59)

Источник: [kautodiff.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-142) · [Описание LMX: kann_kann.lmx:125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-125) · [kautodiff.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-143) · [Описание LMX: kann_kann.lmx:125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-125)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:143 (kann: kad_var)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-143) · [Описание LMX: kann_kann.lmx:125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-125)


<a id="method-capi_08c8ddbefc4d01b5"></a>
## `kann_RMSprop`

Обновление RMSprop

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | количество переменных |
| `h0` | `float` | скорость обучения |
| `h` | `const: @float` | скорость обучения для каждой переменной; NULL, если неприменимо |
| `decay` | `float` | Распад RMSprop; используйте 0.9, если не уверены |
| `g` | `const: @float` | градиент размера n |
| `t` | `@float` | переменные для изменения |
| `r` | `@float` | memory размером n |

```c
void kann_RMSprop ( int n , float h0 , const float * h , float decay , const float * g , float * t , float * r )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_RMSprop`](../ml.lm2#L639):**

```lm2
ml\kann\kann_RMSprop(input_n input_h0 input_h input_decay input_g input_t input_r)
```

<details>
<summary>Подробности из документации библиотеки</summary>

************************
** @@MIN: минимизация ***
*************************

</details>

**Реализация C — варианты исходников:** [kann.c:802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-802) · [kann.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-826)

Источник: [kann.c:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-795) · [kann.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-190) · [Адаптер LMX: ml.lm2:623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-623) · [kann.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-201) · [Адаптер LMX: ml.lm2:623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-623)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:201 (kann: kann_RMSprop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-201) · [Адаптер LMX: ml.lm2:623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-623)


<a id="method-capi_b195ba9b508e75b0"></a>
## `kann_apply1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |
| `x` | `@float` | Вектор входных признаков одного примера. † |

**Тип результата LMX:** `const: @float`.

```c
const float * kann_apply1 ( kann_t * a , float * x )
```

**Нативный результат:** `const float *`.

**Форма вызова [`kann_apply1`](../ml.lm2#L1425):**

```lm2
ml\kann\kann_apply1(input_a input_x)
```

**Реализация C:** [kann.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-989)

Источник: [kann.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-237) · [Адаптер LMX: ml.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1418)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:237 (kann: kann_apply1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-237) · [Адаптер LMX: ml.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1418)


<a id="method-capi_e213f6a3d82e06a9"></a>
## `kann_apply1_to`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |
| `x` | `@float` | Вектор входных признаков одного примера. † |
| `ext_flag` | `int` | Внешние флаги узлов, выбирающие вычисляемые выходы графа. † |
| `ext_label` | `int` | Внешняя метка узла, выбирающая запрошенный выход. † |

**Тип результата LMX:** `const: @float`.

```c
const float * kann_apply1_to ( kann_t * a , float * x , int ext_flag , int ext_label )
```

**Нативный результат:** `const float *`.

**Форма вызова [`kann_apply1_to`](../ml.lm2#L1440):**

```lm2
ml\kann\kann_apply1_to(input_a input_x input_ext_flag input_ext_label)
```

**Реализация C:** [kann.c:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-978)

Источник: [kann.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-236) · [Адаптер LMX: ml.lm2:1430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1430)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:236 (kann: kann_apply1_to)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-236) · [Адаптер LMX: ml.lm2:1430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1430)


<a id="method-capi_20ff420784bebd54"></a>
## `kann_class_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `const: @kann_t` | Модель нейросети под управлением KANN. † |
| `base` | `@int` | Принимает число классификационных решений, учитываемых при подсчёте ошибок. † |

**Тип результата LMX:** `int`.

```c
int kann_class_error ( const kann_t * ann , int * base )
```

**Нативный результат:** `int`.

**Форма вызова [`kann_class_error`](../ml.lm2#L935):**

```lm2
ml\kann\kann_class_error(input_ann input_base)
```

**Реализация C — варианты исходников:** [kann.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-442) · [kann.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-469)

Источник: [kann.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-137) · [Адаптер LMX: ml.lm2:928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-928)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:137 (kann: kann_class_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-137) · [Адаптер LMX: ml.lm2:928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-928)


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

**Форма вызова [`kann_clone`](../ml.lm2#L1348):**

```lm2
ml\kann\kann_clone(input_a input_batch_size)
```

**Реализация C:** [kann.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-94)

Источник: [kann.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-95) · [Адаптер LMX: ml.lm2:1340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:95 (kann: kann_clone)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-95) · [Адаптер LMX: ml.lm2:1340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1340)


<a id="method-capi_82c432d9de452161"></a>
## `kann_copy_mt`

Скопируйте внутренние значения обратно в узел

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | сеть |
| `mbs` | `int` | размер мини-партии; используйте kad_sync_dim(a->n, a->v, -1) для обеспечения устойчивости к RNN |
| `i` | `int` | узел ID |

```c
void kann_copy_mt ( kann_t * a , int mbs , int i )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_copy_mt`](../ml.lm2#L1386):**

```lm2
ml\kann\kann_copy_mt(input_a input_mbs input_i)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В многопоточном режиме значения узлов сохраняются в kann_t::mt, но не в каждом узле. Эта function копирует значения обратно в указанный узел.

</details>

**Реализация C:** [kann.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-409)

Источник: [kann.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-139) · [Адаптер LMX: ml.lm2:1378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1378) · [kann.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-149) · [Адаптер LMX: ml.lm2:1378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1378)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:149 (kann: kann_copy_mt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-149) · [Адаптер LMX: ml.lm2:1378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1378)


<a id="method-capi_1fe190d17f88d382"></a>
## `kann_cost`

Рассчитайте стоимость и, при необходимости, градиенты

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

**Результат:** стоимость

**Форма вызова [`kann_cost`](../ml.lm2#L1374):**

```lm2
ml\kann\kann_cost(input_a input_cost_label input_cal_grad)
```

<a id="worked-capi_1fe190d17f88d382"></a>
**Пример на LMX · `kann_cost`**

Измерим отклонение результата `kann_cost` от опорного значения `reference`.

```lm2
float:
    observed := ml\kann\kann_cost(a cost_label cal_grad)
    difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация C — варианты исходников:** [kann.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-375) · [kann.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-467)

Источник: [kann.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-124) · [Адаптер LMX: ml.lm2:1364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1364) · [kann.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-133) · [Адаптер LMX: ml.lm2:1364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1364)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:133 (kann: kann_cost)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-133) · [Адаптер LMX: ml.lm2:1364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1364)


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

**Форма вызова [`kann_cost_fnn1`](../ml.lm2#L1413):**

```lm2
ml\kann\kann_cost_fnn1(input_a input_n input_x input_y)
```

**Реализация C:** [kann.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-949)

Источник: [kann.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-235) · [Адаптер LMX: ml.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1403)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:235 (kann: kann_cost_fnn1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-235) · [Адаптер LMX: ml.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1403)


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

**Форма вызова [`kann_data_free`](../ml.lm2#L1736):**

```lm2
ml\kann\kann_data_free(input_d)
```

**Реализация C:** [kann_data.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=ru#line-100)

Источник: [kann_data.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=ru#line-16) · [Адаптер LMX: ml.lm2:1732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1732)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann_data.h:16 (kann: kann_data_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=ru#line-16) · [Адаптер LMX: ml.lm2:1732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1732)


<a id="method-capi_415712e1bf7c85a7"></a>
## `kann_data_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `const: @char` | Имя файла набора данных для табличного загрузчика. † |

**Тип результата LMX:** `@kann_data_t`.

```c
kann_data_t * kann_data_read ( const char * fn )
```

**Нативный результат:** `kann_data_t *`.

**Форма вызова [`kann_data_read`](../ml.lm2#L471):**

```lm2
ml\kann\kann_data_read(input_fn)
```

**Реализация C:** [kann_data.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=ru#line-15)

Источник: [kann_data.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=ru#line-15) · [Адаптер LMX: ml.lm2:466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-466)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann_data.h:15 (kann: kann_data_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=ru#line-15) · [Адаптер LMX: ml.lm2:466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-466)


<a id="method-capi_7b2e99f701e84da9"></a>
## `kann_delete`

удалить сеть, созданную kann_new() или kann_layer_final()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |

```c
void kann_delete ( kann_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_delete`](../ml.lm2#L1755):**

```lm2
ml\kann\kann_delete(input_a)
```

**Реализация C:** [kann.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-135)

Источник: [kann.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-96) · [Адаптер LMX: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1750)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:96 (kann: kann_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-96) · [Адаптер LMX: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1750)


<a id="method-capi_60df097b606fae6b"></a>
## `kann_delete_unrolled`

удалить сеть, созданную kann_unroll()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | Модель нейросети под управлением KANN. † |

```c
void kann_delete_unrolled ( kann_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_delete_unrolled`](../ml.lm2#L1761):**

```lm2
ml\kann\kann_delete_unrolled(input_a)
```

**Реализация C:** [kann.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-128)

Источник: [kann.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-97) · [Адаптер LMX: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1750)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:97 (kann: kann_delete_unrolled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-97) · [Адаптер LMX: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1750)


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

**Форма вызова [`kann_eval`](../ml.lm2#L1466):**

```lm2
ml\kann\kann_eval(input_a input_ext_flag input_ext_label)
```

**Реализация C:** [kann.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-192)

Источник: [kann.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-135) · [Адаптер LMX: ml.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1457)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:135 (kann: kann_eval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-135) · [Адаптер LMX: ml.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1457)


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

**Форма вызова [`kann_eval_out`](../ml.lm2#L1746):**

```lm2
ml\kann\kann_eval_out(input_a)
```

**Реализация C — варианты исходников:** [kann.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-427) · [kann.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-468)

Источник: [kann.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-136) · [Адаптер LMX: ml.lm2:1741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1741)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:136 (kann: kann_eval_out)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-136) · [Адаптер LMX: ml.lm2:1741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1741)


<a id="method-capi_643c4425eaf59884"></a>
## `kann_feed_bind`

Привязка array float к узлам подачи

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

**Результат:** количество совпадающих узлов подачи

**Форма вызова [`kann_feed_bind`](../ml.lm2#L1484):**

```lm2
ml\kann\kann_feed_bind(input_a input_ext_flag input_ext_label input_x)
```

**Реализация C:** [kann.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-162)

Источник: [kann.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-112) · [Адаптер LMX: ml.lm2:1471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1471) · [kann.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-122) · [Адаптер LMX: ml.lm2:1471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1471)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:122 (kann: kann_feed_bind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-122) · [Адаптер LMX: ml.lm2:1471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1471)


<a id="method-capi_52b5d97be6564da2"></a>
## `kann_feed_dim`

Получите размер узла подачи, предполагая размер мини-пакета 1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @kann_t` | сеть |
| `ext_flag` | `uint32_t` | необходимые внешние flag |
| `ext_label` | `int32_t` | требуется внешняя этикетка |

**Тип результата LMX:** `int`.

```c
int kann_feed_dim ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )
```

**Результат:** размер>=0; -1 если не найден; -2, если обнаружено несколько

**Форма вызова [`kann_feed_dim`](../ml.lm2#L951):**

```lm2
ml\kann\kann_feed_dim(input_a input_ext_flag input_ext_label)
```

**Реализация C:** [kann.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-172)

Источник: [kann.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-162) · [Адаптер LMX: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-940) · [kann.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-171) · [Адаптер LMX: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-940)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:171 (kann: kann_feed_dim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-171) · [Адаптер LMX: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-940)


<a id="method-capi_983d53368a84e5ba"></a>
## `kann_find`

Найти узел

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @kann_t` | сеть |
| `ext_flag` | `uint32_t` | необходимые внешние flag; установите 0 для соответствия всем flag |
| `ext_label` | `int32_t` | требуется внешняя этикетка |

**Тип результата LMX:** `int`.

```c
int kann_find ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )
```

**Результат:** >=0, если найден; -1, если не найден; -2, если обнаружено несколько

**Форма вызова [`kann_find`](../ml.lm2#L960):**

```lm2
ml\kann\kann_find(input_a input_ext_flag input_ext_label)
```

**Реализация C:** [kann.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-153)

Источник: [kann.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-151) · [Адаптер LMX: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-940) · [kann.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-160) · [Адаптер LMX: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-940)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:160 (kann: kann_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-160) · [Адаптер LMX: ml.lm2:940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-940)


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

**Форма вызова [`kann_grad_clip`](../ml.lm2#L618):**

```lm2
ml\kann\kann_grad_clip(input_thres input_n input_g)
```

**Реализация C:** [kann.c:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-837)

Источник: [kann.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-204) · [Адаптер LMX: ml.lm2:609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-609) · [kann.c:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-837)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:204 (kann: kann_grad_clip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-204) · [Адаптер LMX: ml.lm2:609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-609)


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

**Форма вызова [`kann_layer_conv1d`](../ml.lm2#L1197):**

```lm2
ml\kann\kann_layer_conv1d(input_in input_n_flt input_k_size input_stride input_pad)
```

**Реализация C:** [kann.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-756)

Источник: [kann.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-215) · [Адаптер LMX: ml.lm2:1186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1186)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:215 (kann: kann_layer_conv1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-215) · [Адаптер LMX: ml.lm2:1186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1186)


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

**Форма вызова [`kann_layer_conv2d`](../ml.lm2#L1237):**

```lm2
ml\kann\kann_layer_conv2d(input_in input_n_flt input_k_rows input_k_cols input_stride_r input_stride_c input_pad_r input_pad_c)
```

**Реализация C:** [kann.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-749)

Источник: [kann.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-214) · [Адаптер LMX: ml.lm2:1222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1222)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:214 (kann: kann_layer_conv2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-214) · [Адаптер LMX: ml.lm2:1222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1222)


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

**Форма вызова [`kann_layer_cost`](../ml.lm2#L1141):**

```lm2
ml\kann\kann_layer_cost(input_t input_n_out input_cost_type)
```

<a id="worked-capi_b375eb2557b3da84"></a>
**Пример на LMX · `kann_layer_cost`**

Сохраним адрес, возвращённый `kann_layer_cost`, и проверим его перед обращением к данным.

```lm2
@ml\kann\kad_node_t: address := ml\kann\kann_layer_cost(t n_out cost_type)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [kann.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-763)

Источник: [kann.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-216) · [Адаптер LMX: ml.lm2:1133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1133)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:216 (kann: kann_layer_cost)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-216) · [Адаптер LMX: ml.lm2:1133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1133)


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

**Форма вызова [`kann_layer_dense`](../ml.lm2#L1077):**

```lm2
ml\kann\kann_layer_dense(input_in input_n1)
```

**Реализация C:** [kann.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-682)

Источник: [kann.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:1070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1070)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:208 (kann: kann_layer_dense)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:1070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1070)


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

**Форма вызова [`kann_layer_dense2`](../ml.lm2#L1010):**

```lm2
ml\kann\kann_layer_dense2(input_offset input_par input_in input_n1)
```

**Реализация C:** [kann.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-568)

Источник: [kann.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-226) · [Адаптер LMX: ml.lm2:998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-998)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:226 (kann: kann_layer_dense2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-226) · [Адаптер LMX: ml.lm2:998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-998)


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

**Форма вызова [`kann_layer_dropout`](../ml.lm2#L1065):**

```lm2
ml\kann\kann_layer_dropout(input_t input_r)
```

**Реализация C:** [kann.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-683)

Источник: [kann.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-209) · [Адаптер LMX: ml.lm2:1058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1058)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:209 (kann: kann_layer_dropout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-209) · [Адаптер LMX: ml.lm2:1058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1058)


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

**Форма вызова [`kann_layer_dropout2`](../ml.lm2#L993):**

```lm2
ml\kann\kann_layer_dropout2(input_offset input_par input_t input_r)
```

**Реализация C:** [kann.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-578)

Источник: [kann.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-227) · [Адаптер LMX: ml.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-981)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:227 (kann: kann_layer_dropout2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-227) · [Адаптер LMX: ml.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-981)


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

**Форма вызова [`kann_layer_gru`](../ml.lm2#L1115):**

```lm2
ml\kann\kann_layer_gru(input_in input_n1 input_rnn_flag)
```

**Реализация C:** [kann.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-694)

Источник: [kann.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-213) · [Адаптер LMX: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1107)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:213 (kann: kann_layer_gru)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-213) · [Адаптер LMX: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1107)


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

**Форма вызова [`kann_layer_gru2`](../ml.lm2#L1043):**

```lm2
ml\kann\kann_layer_gru2(input_offset input_par input_in input_h0 input_rnn_flag)
```

**Реализация C:** [kann.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-619)

Источник: [kann.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-230) · [Адаптер LMX: ml.lm2:1030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1030)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:230 (kann: kann_layer_gru2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-230) · [Адаптер LMX: ml.lm2:1030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1030)


<a id="method-capi_3b7ed1a0529eb21b"></a>
## `kann_layer_input`

общие слои

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n1` | `int` | Число элементов создаваемого входного, полносвязного или рекуррентного слоя. † |

**Тип результата LMX:** `@kad_node_t`.

```c
kad_node_t * kann_layer_input ( int n1 )
```

**Нативный результат:** `kad_node_t *`.

**Форма вызова [`kann_layer_input`](../ml.lm2#L491):**

```lm2
ml\kann\kann_layer_input(input_n1)
```

**Реализация C:** [kann.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-675)

Источник: [kann.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-206) · [Адаптер LMX: ml.lm2:485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-485) · [kann.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-207) · [Адаптер LMX: ml.lm2:485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-485)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:207 (kann: kann_layer_input)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-207) · [Адаптер LMX: ml.lm2:485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-485)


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

**Форма вызова [`kann_layer_layernorm`](../ml.lm2#L1568):**

```lm2
ml\kann\kann_layer_layernorm(input_in)
```

**Реализация C:** [kann.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-684)

Источник: [kann.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-210) · [Адаптер LMX: ml.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1563)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:210 (kann: kann_layer_layernorm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-210) · [Адаптер LMX: ml.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1563)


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

**Форма вызова [`kann_layer_layernorm2`](../ml.lm2#L1025):**

```lm2
ml\kann\kann_layer_layernorm2(input_offset input_par input_in)
```

**Реализация C:** [kann.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-586)

Источник: [kann.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-228) · [Адаптер LMX: ml.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1015)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:228 (kann: kann_layer_layernorm2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-228) · [Адаптер LMX: ml.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1015)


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

**Форма вызова [`kann_layer_lstm`](../ml.lm2#L1122):**

```lm2
ml\kann\kann_layer_lstm(input_in input_n1 input_rnn_flag)
```

**Реализация C:** [kann.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-707)

Источник: [kann.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-212) · [Адаптер LMX: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1107)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:212 (kann: kann_layer_lstm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-212) · [Адаптер LMX: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1107)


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

**Форма вызова [`kann_layer_rnn`](../ml.lm2#L1129):**

```lm2
ml\kann\kann_layer_rnn(input_in input_n1 input_rnn_flag)
```

**Реализация C:** [kann.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-686)

Источник: [kann.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-211) · [Адаптер LMX: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1107)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:211 (kann: kann_layer_rnn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-211) · [Адаптер LMX: ml.lm2:1107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1107)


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

**Форма вызова [`kann_layer_rnn2`](../ml.lm2#L1053):**

```lm2
ml\kann\kann_layer_rnn2(input_offset input_par input_in input_h0 input_rnn_flag)
```

**Реализация C:** [kann.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-601)

Источник: [kann.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-229) · [Адаптер LMX: ml.lm2:1030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1030)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:229 (kann: kann_layer_rnn2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-229) · [Адаптер LMX: ml.lm2:1030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1030)


<a id="method-capi_5d66343a2574c3a1"></a>
## `kann_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `const: @char` | Имя файла сериализованной модели; null или один дефис выбирает стандартный ввод. † |

**Тип результата LMX:** `@kann_t`.

```c
kann_t * kann_load ( const char * fn )
```

**Нативный результат:** `kann_t *`.

**Форма вызова [`kann_load`](../ml.lm2#L480):**

```lm2
ml\kann\kann_load(input_fn)
```

**Реализация C:** [kann.c:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-520)

Источник: [kann.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-243) · [Адаптер LMX: ml.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-475)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:243 (kann: kann_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-243) · [Адаптер LMX: ml.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-475)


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

**Форма вызова [`kann_load_fp`](../ml.lm2#L1548):**

```lm2
ml\kann\kann_load_fp(input_fp)
```

**Реализация C:** [kann.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-496)

Источник: [kann.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-242) · [Адаптер LMX: ml.lm2:1543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1543)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:242 (kann: kann_load_fp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-242) · [Адаптер LMX: ml.lm2:1543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1543)


<a id="method-capi_1745e1d1b7d64741"></a>
## `kann_mt`

Включить/отключить многопоточность (требуется pthread)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ann` | `@kann_t` | сеть |
| `n_threads` | `int` | количество thread; <=1, чтобы полностью отключить многопоточность |
| `max_batch_size` | `int` | максимальный размер мини-партии; должен быть не меньше n_threads |

```c
void kann_mt ( kann_t * ann , int n_threads , int max_batch_size )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_mt`](../ml.lm2#L1398):**

```lm2
ml\kann\kann_mt(input_ann input_n_threads input_max_batch_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

KANN разбивает мини-пакет на мини-мини-пакеты $n_threads и помещает каждый из них в один thread. Пока что только kann_cost() использует преимущества многопоточности.

</details>

**Реализация C — варианты исходников:** [kann.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-319) · [kann.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-466)

Источник: [kann.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-99) · [Адаптер LMX: ml.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1390) · [kann.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-110) · [Адаптер LMX: ml.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1390)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:110 (kann: kann_mt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-110) · [Адаптер LMX: ml.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1390)


<a id="method-capi_bc4f64cd69969f61"></a>
## `kann_new`

Создайте сеть из вычислительного графа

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

**Результат:** сеть в случае успеха или NULL в противном случае

**Форма вызова `kann_new`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

<details>
<summary>Подробности из документации библиотеки</summary>

Сеть должна иметь хотя бы один скалярный узел стоимости (т. е. чей n_d==0). It может опционально содержать другие узлы стоимости или выходные узлы, не ведущие к основному узлу стоимости.

... другие узлы (type kad_node_t*) без предшественников

</details>

**Реализация C:** [kann.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-59)

Источник: [kann.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-69) · [Описание LMX: kann_kann.lmx:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-165) · [kann.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-82) · [Описание LMX: kann_kann.lmx:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-165)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:82 (kann: kann_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-82) · [Описание LMX: kann_kann.lmx:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-165)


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

**Форма вызова [`kann_new_bias`](../ml.lm2#L533):**

```lm2
ml\kann\kann_new_bias(input_n)
```

**Реализация C:** [kann.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-671)

Источник: [kann.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-221) · [Адаптер LMX: ml.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-528)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:221 (kann: kann_new_bias)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-221) · [Адаптер LMX: ml.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-528)


<a id="method-capi_8698b6649c673b7d"></a>
## `kann_new_leaf`

flag может быть KAD_CONST или KAD_VAR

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

**Нативный результат:** `kad_node_t *`.

**Форма вызова `kann_new_leaf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kann.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-660)

Источник: [kann.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-218) · [Описание LMX: kann_kann.lmx:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-167)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:218 (kann: kann_new_leaf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-218) · [Описание LMX: kann_kann.lmx:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-167)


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

Источник: [kann.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-225) · [Описание LMX: kann_kann.lmx:168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-168)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:225 (kann: kann_new_leaf2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-225) · [Описание LMX: kann_kann.lmx:168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-168)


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

**Форма вызова [`kann_new_scalar`](../ml.lm2#L1496):**

```lm2
ml\kann\kann_new_scalar(input_flag input_x)
```

**Реализация C:** [kann.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-668)

Источник: [kann.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-219) · [Адаптер LMX: ml.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1489)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:219 (kann: kann_new_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-219) · [Адаптер LMX: ml.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1489)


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

**Форма вызова [`kann_new_weight`](../ml.lm2#L524):**

```lm2
ml\kann\kann_new_weight(input_n_row input_n_col)
```

**Реализация C:** [kann.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-669)

Источник: [kann.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-220) · [Адаптер LMX: ml.lm2:518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-518)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:220 (kann: kann_new_weight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-220) · [Адаптер LMX: ml.lm2:518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-518)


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

**Форма вызова [`kann_new_weight_conv1d`](../ml.lm2#L514):**

```lm2
ml\kann\kann_new_weight_conv1d(input_n_out input_n_in input_kernel_len)
```

**Реализация C:** [kann.c:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-673)

Источник: [kann.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-223) · [Адаптер LMX: ml.lm2:507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-507)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:223 (kann: kann_new_weight_conv1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-223) · [Адаптер LMX: ml.lm2:507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-507)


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

**Форма вызова [`kann_new_weight_conv2d`](../ml.lm2#L503):**

```lm2
ml\kann\kann_new_weight_conv2d(input_n_out input_n_in input_k_row input_k_col)
```

**Реализация C:** [kann.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-672)

Источник: [kann.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-222) · [Адаптер LMX: ml.lm2:495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-495)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:222 (kann: kann_new_weight_conv2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-222) · [Адаптер LMX: ml.lm2:495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-495)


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

**Форма вызова [`kann_rnn_end`](../ml.lm2#L1766):**

```lm2
ml\kann\kann_rnn_end(input_a)
```

**Реализация C:** [kann.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-218)

Источник: [kann.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-180) · [Адаптер LMX: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1750)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:180 (kann: kann_rnn_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-180) · [Адаптер LMX: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1750)


<a id="method-capi_93e9f7f09fae7151"></a>
## `kann_rnn_start`

Подготовьте RNN к непрерывной подаче.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | сеть |

```c
void kann_rnn_start ( kann_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_rnn_start`](../ml.lm2#L1772):**

```lm2
ml\kann\kann_rnn_start(input_a)
```

**Реализация C:** [kann.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-202)

Источник: [kann.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-173) · [Адаптер LMX: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1750) · [kann.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-178) · [Адаптер LMX: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1750)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:178 (kann: kann_rnn_start)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-178) · [Адаптер LMX: ml.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1750)


<a id="method-capi_a1e473139a105e9e"></a>
## `kann_save`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `const: @char` | Имя выходного файла для сериализованной сети. † |
| `ann` | `@kann_t` | Модель нейросети под управлением KANN. † |

```c
void kann_save ( const char * fn , kann_t * ann )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_save`](../ml.lm2#L604):**

```lm2
ml\kann\kann_save(input_fn input_ann)
```

**Реализация C:** [kann.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-488)

Источник: [kann.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-241) · [Адаптер LMX: ml.lm2:598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-598)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:241 (kann: kann_save)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-241) · [Адаптер LMX: ml.lm2:598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-598)


<a id="method-capi_e91d8b60c0874fc6"></a>
## `kann_save_fp`

модель ввода-вывода

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |
| `ann` | `@kann_t` | Модель нейросети под управлением KANN. † |

```c
void kann_save_fp ( FILE * fp , kann_t * ann )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_save_fp`](../ml.lm2#L912):**

```lm2
ml\kann\kann_save_fp(input_fp input_ann)
```

<details>
<summary>Подробности из документации библиотеки</summary>

********************
** @@IO: модель ввода-вывода ***
*********************

</details>

**Реализация C:** [kann.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-479)

Источник: [kann.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-473) · [kann.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-239) · [Адаптер LMX: ml.lm2:905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-905) · [kann.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-240) · [Адаптер LMX: ml.lm2:905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-905)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:240 (kann: kann_save_fp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-240) · [Адаптер LMX: ml.lm2:905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-905)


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

**Форма вызова [`kann_shuffle`](../ml.lm2#L679):**

```lm2
ml\kann\kann_shuffle(input_n input_s)
```

**Реализация C:** [kann.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-785)

Источник: [kann.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-203) · [Адаптер LMX: ml.lm2:673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-673)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:203 (kann: kann_shuffle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-203) · [Адаптер LMX: ml.lm2:673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-673)


<a id="method-capi_13efd091c3c24235"></a>
## `kann_switch`

Переключение между сетями обучения и прогнозирования (эффективно только при наличии узлов переключения)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@kann_t` | сеть |
| `is_train` | `int` | 0 для сети прогнозирования и ненулевое значение для обучающей сети |

```c
void kann_switch ( kann_t * a , int is_train )
```

**Нативный результат:** `void`.

**Форма вызова [`kann_switch`](../ml.lm2#L1359):**

```lm2
ml\kann\kann_switch(input_a input_is_train)
```

**Реализация C — варианты исходников:** [kann.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-454) · [kann.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-470)

Источник: [kann.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-182) · [Адаптер LMX: ml.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1352) · [kann.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-188) · [Адаптер LMX: ml.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1352)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:188 (kann: kann_switch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-188) · [Адаптер LMX: ml.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1352)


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

**Форма вызова [`kann_train_fnn1`](../ml.lm2#L1310):**

```lm2
ml\kann\kann_train_fnn1(input_ann input_lr input_mini_size input_max_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
```

**Реализация C:** [kann.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-944)

Источник: [kann.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-234) · [Адаптер LMX: ml.lm2:1292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1292)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:234 (kann: kann_train_fnn1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-234) · [Адаптер LMX: ml.lm2:1292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1292)


<a id="method-capi_768441b83edb91f6"></a>
## `kann_train_fnn1b`

операции в сети с одним входным узлом и одним выходным узлом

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

**Нативный результат:** `int`.

**Форма вызова [`kann_train_fnn1b`](../ml.lm2#L1335):**

```lm2
ml\kann\kann_train_fnn1b(input_ann input_lr input_mini_size input_max_epoch input_min_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
```

<details>
<summary>Подробности из документации библиотеки</summary>

**********************************************************
** @@XY: более простой API для сети с одним входом/выходом ***
**************************************************************

</details>

**Реализация C:** [kann.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-854)

Источник: [kann.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-850) · [kann.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-232) · [Адаптер LMX: ml.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1315) · [kann.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-233) · [Адаптер LMX: ml.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1315)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:233 (kann: kann_train_fnn1b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-233) · [Адаптер LMX: ml.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1315)


<a id="method-capi_2d2a5a75d2d58227"></a>
## `kann_unroll`

Разверните RNN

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

**Результат:** развернутая сеть или NULL, если сеть не RNN

**Форма вызова `kann_unroll`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kann.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-113)

Источник: [kann.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-84) · [Описание LMX: kann_kann.lmx:185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-185) · [kann.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-92) · [Описание LMX: kann_kann.lmx:185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-185)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:92 (kann: kann_unroll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-92) · [Описание LMX: kann_kann.lmx:185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-185)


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

**Форма вызова [`kann_unroll_array`](../ml.lm2#L1452):**

```lm2
ml\kann\kann_unroll_array(input_a input_len)
```

**Реализация C:** [kann.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-104)

Источник: [kann.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-94) · [Адаптер LMX: ml.lm2:1445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1445)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:94 (kann: kann_unroll_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-94) · [Адаптер LMX: ml.lm2:1445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1445)
