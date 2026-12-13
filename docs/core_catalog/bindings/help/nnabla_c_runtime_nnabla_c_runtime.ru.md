# nnabla_c_runtime:nnabla_c_runtime — справка по методам

Закреплённая версия исходников: `v1.38.0 (release tag); shipped NNabla header 1.34.0.dev1; C runtime 1.2.0.dev1_c1; NNB 2–3; compiled API level 44`. Лицензия: Apache-2.0.

<a id="example"></a>
## Пример на LMX · `rt_nnb_version`

В заголовке сохранённой модели NNabla записана версия формата 3. Сравним её с версией, которую ожидает библиотека.

```lm2
MatchesModelVersion:
    return: int
    run:
        const: int: version := ml\nnabla\nnabla_c_runtime\rt_nnb_version()
        return: version = 3
```

Здесь обе версии равны 3. Дальнейшее чтение проверит размеры и содержимое модели.

[`rt_nnb_version`](#method-capi_ba13fbc7a4db6d45)

## Практические примеры

- [Применение ReLU к тензору](#scenario-more_science_relu_tensor)

## Примеры вызовов

[`exec_abs`](#worked-capi_7086e769364ea4bd) · [`exec_batch_matmul`](#worked-capi_1af3c3f7fbccb42f) · [`exec_batch_normalization`](#worked-capi_1c38ae42c07e6d5a) · [`exec_depthwise_convolution`](#worked-capi_f4615defc46f9b8a)

[`exec_elu`](#worked-capi_553420b88ae17257) · [`exec_mean_subtraction`](#worked-capi_b63a70e5b2148838) · [`exec_pad`](#worked-capi_4d1bf3072e26bec3) · [`exec_relu`](#worked-capi_042a9c4f38cc5ef9)

[`exec_slice`](#worked-capi_8b99bffc782babe6) · [`exec_softmax`](#worked-capi_37a9350ce8f5a4e4) · [`exec_sum`](#worked-capi_a05a946e247687a2) · [`free_flip_local_context`](#worked-capi_b4aaf2256969bab9)

[`rt_input_size`](#worked-capi_8687f6f531099ef7)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_5053ff09decb8782"></a>
## `allocate_abs_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_abs_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_abs_local_context`](../ml.lm2#L2346):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_abs_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

пресс

</details>

**Реализация C:** [abs.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=ru#line-39)

Источник: [abs.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=ru#line-38) · [functions.h:2215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2215) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2221) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2221 (nnabla_c_runtime: allocate_abs_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2221) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_9ec1a82c1083b50d"></a>
## `allocate_add2_local_context`

Выделить локальный context Add2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_add2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_add2_local_context`](../ml.lm2#L2352):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_add2_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Add2

</details>

**Реализация C:** [add2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=ru#line-28)

Источник: [add2.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=ru#line-27) · [functions.h:1414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1414) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1415) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1415 (nnabla_c_runtime: allocate_add2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1415) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_3d0e2bc3ff24ae3e"></a>
## `allocate_add_scalar_local_context`

Выделить локальный context AddScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_add_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_add_scalar_local_context`](../ml.lm2#L2358):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_add_scalar_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

AddScalar

</details>

**Реализация C:** [add_scalar.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=ru#line-29)

Источник: [add_scalar.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=ru#line-28) · [functions.h:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1555) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1556) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1556 (nnabla_c_runtime: allocate_add_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1556) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_2c27f6f45e1ca536"></a>
## `allocate_affine_local_context`

Выделить аффинный локальный context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_affine_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_affine_local_context`](../ml.lm2#L2364):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_affine_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Аффинный

</details>

**Реализация C:** [affine.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=ru#line-27)

Источник: [affine.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=ru#line-26) · [functions.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-106) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-107) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:107 (nnabla_c_runtime: allocate_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-107) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_94cb100905f18b80"></a>
## `allocate_average_pooling_local_context`

Выделить локальный context AveragePooling

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_average_pooling_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_average_pooling_local_context`](../ml.lm2#L2370):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_average_pooling_local_context(input_f)
```

**Реализация C:** [average_pooling.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=ru#line-22)

Источник: [functions.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-416) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-417) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:417 (nnabla_c_runtime: allocate_average_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-417) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_2e6de29dee3316fc"></a>
## `allocate_batch_matmul_local_context`

Выделить локальный context BatchMatmul

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_batch_matmul_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_batch_matmul_local_context`](../ml.lm2#L2376):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_batch_matmul_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

BatchMatmul

</details>

**Реализация C:** [batch_matmul.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=ru#line-48)

Источник: [batch_matmul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=ru#line-47) · [functions.h:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2279) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2280) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2280 (nnabla_c_runtime: allocate_batch_matmul_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2280) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_fa6fb2d6c48d434e"></a>
## `allocate_batch_normalization_local_context`

Выделить локальный context BatchNormalization

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_batch_normalization_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_batch_normalization_local_context`](../ml.lm2#L2382):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_batch_normalization_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

BatchNormalization

</details>

**Реализация C:** [batch_normalization.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=ru#line-38)

Источник: [batch_normalization.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=ru#line-36) · [functions.h:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-924) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-926) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:926 (nnabla_c_runtime: allocate_batch_normalization_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-926) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1ee0eaf67601c714"></a>
## `allocate_binary_connect_affine_local_context`

Выделить локальный context BinaryConnectAffine

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_connect_affine_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_connect_affine_local_context`](../ml.lm2#L2388):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_connect_affine_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

BinaryConnectAffine

</details>

**Реализация C:** [binary_connect_affine.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=ru#line-26)

Источник: [binary_connect_affine.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=ru#line-24) · [functions.h:3966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3966) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3968) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3968 (nnabla_c_runtime: allocate_binary_connect_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3968) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_e2e3bb43d74776db"></a>
## `allocate_binary_connect_convolution_local_context`

Выделить локальный context BinaryConnectConvolution

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_connect_convolution_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_connect_convolution_local_context`](../ml.lm2#L2394):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_connect_convolution_local_context(input_f)
```

**Реализация C:** [binary_connect_convolution.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=ru#line-29)

Источник: [functions.h:3991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3991) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3993) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3993 (nnabla_c_runtime: allocate_binary_connect_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3993) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_19fb4dcc0e3a0dda"></a>
## `allocate_binary_sigmoid_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_sigmoid_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_sigmoid_local_context`](../ml.lm2#L2400):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_sigmoid_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

@}

/////////////////////////////////////////////////////////////////////////////

BinarySigmoid

</details>

**Реализация C:** [binary_sigmoid.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=ru#line-36)

Источник: [binary_sigmoid.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=ru#line-35) · [functions.h:3922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3922) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3934) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3934 (nnabla_c_runtime: allocate_binary_sigmoid_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3934) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_c84735183e4303a9"></a>
## `allocate_binary_tanh_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_tanh_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_tanh_local_context`](../ml.lm2#L2406):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_tanh_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

BinaryTanh

</details>

**Реализация C:** [binary_tanh.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=ru#line-36)

Источник: [binary_tanh.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=ru#line-35) · [functions.h:3941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3941) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3947) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3947 (nnabla_c_runtime: allocate_binary_tanh_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3947) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_9b1aee2d1821ef7f"></a>
## `allocate_binary_weight_affine_local_context`

Выделить локальный context BinaryWeightAffine

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_weight_affine_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_weight_affine_local_context`](../ml.lm2#L2412):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_weight_affine_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

BinaryWeightAffine

</details>

**Реализация C:** [binary_weight_affine.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=ru#line-27)

Источник: [binary_weight_affine.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=ru#line-25) · [functions.h:4013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4013) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:4015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4015) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:4015 (nnabla_c_runtime: allocate_binary_weight_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4015) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_da2acd6ad9615584"></a>
## `allocate_binary_weight_convolution_local_context`

Выделить локальный context BinaryWeightConvolution

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_weight_convolution_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_weight_convolution_local_context`](../ml.lm2#L2418):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_weight_convolution_local_context(input_f)
```

**Реализация C:** [binary_weight_convolution.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=ru#line-29)

Источник: [functions.h:4038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4038) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:4040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4040) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:4040 (nnabla_c_runtime: allocate_binary_weight_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4040) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_27736f5621e9abb5"></a>
## `allocate_celu_local_context`

Выделить локальный context CELU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_celu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_celu_local_context`](../ml.lm2#L2424):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_celu_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

CELU

</details>

**Реализация C:** [celu.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-39)

Источник: [celu.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-38) · [functions.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-708) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-709) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:709 (nnabla_c_runtime: allocate_celu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-709) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_93d71af56bc1c8e4"></a>
## `allocate_concatenate_local_context`

Выделить объединение локального context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_concatenate_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_concatenate_local_context`](../ml.lm2#L2430):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_concatenate_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Объединить

</details>

**Реализация C:** [concatenate.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=ru#line-39)

Источник: [concatenate.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=ru#line-38) · [functions.h:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2512) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2513) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2513 (nnabla_c_runtime: allocate_concatenate_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2513) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_c801c84e1c7dd0a9"></a>
## `allocate_convolution_local_context`

Выделить локальный context свертки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_convolution_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_convolution_local_context`](../ml.lm2#L2436):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_convolution_local_context(input_f)
```

**Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/convolution.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-35) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/convolution.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-35)

Источник: [functions.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-204) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-205) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:205 (nnabla_c_runtime: allocate_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-205) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_776cd883c107ccb1"></a>
## `allocate_crelu_local_context`

Выделить локальный context CReLU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_crelu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_crelu_local_context`](../ml.lm2#L2442):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_crelu_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

CReLU

</details>

**Реализация C:** [crelu.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-39)

Источник: [crelu.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-38) · [functions.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-688) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-689) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:689 (nnabla_c_runtime: allocate_crelu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-689) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_d3a6651e9f76a17c"></a>
## `allocate_deconvolution_local_context`

Выделить локальный context деконволюции

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_deconvolution_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_deconvolution_local_context`](../ml.lm2#L2448):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_deconvolution_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Деконволюция

</details>

**Реализация C:** [deconvolution.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=ru#line-52)

Источник: [deconvolution.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=ru#line-51) · [functions.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-303) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-304) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:304 (nnabla_c_runtime: allocate_deconvolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-304) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_b6599fcf28bc6a07"></a>
## `allocate_depthwise_convolution_local_context`

Выделить локальный context DepthwiseConvolution

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_depthwise_convolution_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_depthwise_convolution_local_context`](../ml.lm2#L2454):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_depthwise_convolution_local_context(input_f)
```

**Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-27) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-25)

Источник: [functions.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-277) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-279) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:279 (nnabla_c_runtime: allocate_depthwise_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-279) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_dd05833c327893a0"></a>
## `allocate_div2_local_context`

Выделить локальный context Div2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_div2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_div2_local_context`](../ml.lm2#L2460):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_div2_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Div2

</details>

**Реализация C:** [div2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=ru#line-28)

Источник: [div2.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=ru#line-27) · [functions.h:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1516) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1517) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1517 (nnabla_c_runtime: allocate_div2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1517) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_aa03fb2f4583d043"></a>
## `allocate_dropout_local_context`

Выделить локальный context Dropout

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_dropout_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_dropout_local_context`](../ml.lm2#L2466):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_dropout_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Отсев

</details>

**Реализация C:** [dropout.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=ru#line-34)

Источник: [dropout.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=ru#line-33) · [functions.h:3347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3347) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3348) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3348 (nnabla_c_runtime: allocate_dropout_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3348) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_6931f941e795126e"></a>
## `allocate_elu_local_context`

Выделить локальный context ELU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_elu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_elu_local_context`](../ml.lm2#L2472):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_elu_local_context(input_f)
```

**Реализация C:** [elu.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=ru#line-26)

Источник: [functions.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-649) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-650) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:650 (nnabla_c_runtime: allocate_elu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-650) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_435073533d505420"></a>
## `allocate_exp_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_exp_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_exp_local_context`](../ml.lm2#L2478):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_exp_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Опыт

</details>

**Реализация C:** [exp.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=ru#line-38)

Источник: [exp.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=ru#line-37) · [functions.h:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2228) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2234) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2234 (nnabla_c_runtime: allocate_exp_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2234) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_36991db850eabe56"></a>
## `allocate_flip_local_context`

Выделить локальный context Flip

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_flip_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_flip_local_context`](../ml.lm2#L2484):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_flip_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Перевернуть

</details>

**Реализация C:** [flip.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=ru#line-38)

Источник: [flip.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=ru#line-37) · [functions.h:2714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2714) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2715) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2715 (nnabla_c_runtime: allocate_flip_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2715) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_392539d46c2ad35a"></a>
## `allocate_identity_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_identity_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_identity_local_context`](../ml.lm2#L2490):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_identity_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

идентичность

</details>

**Реализация C:** [identity.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=ru#line-35)

Источник: [identity.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=ru#line-34) · [functions.h:2254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2254) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2260) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2260 (nnabla_c_runtime: allocate_identity_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2260) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_9c57e20451a117c5"></a>
## `allocate_leaky_relu_local_context`

Выделить локальный context LeakyReLU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_leaky_relu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_leaky_relu_local_context`](../ml.lm2#L2496):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_leaky_relu_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LeakyReLU

</details>

**Реализация C:** [leakyrelu.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=ru#line-28)

Источник: [leakyrelu.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=ru#line-27) · [functions.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-592) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-593) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:593 (nnabla_c_runtime: allocate_leaky_relu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-593) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_fc0494b0ecfa5eb2"></a>
## `allocate_log_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_log_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_log_local_context`](../ml.lm2#L2502):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_log_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Журнал

</details>

**Реализация C:** [log.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=ru#line-37)

Источник: [log.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=ru#line-36) · [functions.h:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2241) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2247) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2247 (nnabla_c_runtime: allocate_log_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2247) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_acefa5d7f14cdfc5"></a>
## `allocate_matrix_diag_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_matrix_diag_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_matrix_diag_local_context`](../ml.lm2#L2508):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_matrix_diag_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

MatrixDiag

</details>

**Реализация C:** [matrix_diag.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=ru#line-36)

Источник: [matrix_diag.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=ru#line-35) · [functions.h:2811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2811) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2817) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2817 (nnabla_c_runtime: allocate_matrix_diag_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2817) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_52265642c0302fbe"></a>
## `allocate_matrix_diag_part_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_matrix_diag_part_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_matrix_diag_part_local_context`](../ml.lm2#L2514):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_matrix_diag_part_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

MatrixDiag

</details>

**Реализация C:** [matrix_diag_part.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=ru#line-36)

Источник: [matrix_diag_part.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=ru#line-35) · [functions.h:2824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2824) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2830) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2830 (nnabla_c_runtime: allocate_matrix_diag_part_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2830) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_6219b501b40f60ee"></a>
## `allocate_max_pooling_local_context`

Выделить локальный context MaxPooling

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_max_pooling_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_max_pooling_local_context`](../ml.lm2#L2520):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_max_pooling_local_context(input_f)
```

**Реализация C:** [max_pooling.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=ru#line-25)

Источник: [functions.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-392) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-393) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:393 (nnabla_c_runtime: allocate_max_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-393) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_8b02b6363d60098f"></a>
## `allocate_maximum2_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_maximum2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_maximum2_local_context`](../ml.lm2#L2526):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_maximum2_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Maximum2

</details>

**Реализация C:** [maximum2.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=ru#line-26)

Источник: [maximum2.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=ru#line-25) · [functions.h:1698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1698) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1704) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1704 (nnabla_c_runtime: allocate_maximum2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1704) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_5518bb03eb4b9013"></a>
## `allocate_maximum_scalar_local_context`

Выделить локальный context MaximumScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_maximum_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_maximum_scalar_local_context`](../ml.lm2#L2532):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_maximum_scalar_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

MaximumScalar

</details>

**Реализация C:** [maximum_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=ru#line-26)

Источник: [maximum_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=ru#line-25) · [functions.h:1741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1741) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1742) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1742 (nnabla_c_runtime: allocate_maximum_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1742) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_83381025bcfbee43"></a>
## `allocate_mean_subtraction_local_context`

Выделить локальный context MeanSubtraction

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_mean_subtraction_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_mean_subtraction_local_context`](../ml.lm2#L2538):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_mean_subtraction_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

MeanSubtraction

</details>

**Реализация C:** [mean_subtraction.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-28)

Источник: [mean_subtraction.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-27) · [functions.h:1157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1157) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1158) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1158 (nnabla_c_runtime: allocate_mean_subtraction_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1158) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_09ed25762606e064"></a>
## `allocate_minimum2_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_minimum2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_minimum2_local_context`](../ml.lm2#L2544):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_minimum2_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Minimum2

</details>

**Реализация C:** [minimum2.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=ru#line-26)

Источник: [minimum2.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=ru#line-25) · [functions.h:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1685) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1691) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1691 (nnabla_c_runtime: allocate_minimum2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1691) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_d6f7942b84dfb584"></a>
## `allocate_minimum_scalar_local_context`

Выделить локальный context MinimumScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_minimum_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_minimum_scalar_local_context`](../ml.lm2#L2550):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_minimum_scalar_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

MinimumScalar

</details>

**Реализация C:** [minimum_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=ru#line-26)

Источник: [minimum_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=ru#line-25) · [functions.h:1722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1722) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1723) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1723 (nnabla_c_runtime: allocate_minimum_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1723) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_a07566dda4c12aa2"></a>
## `allocate_mul2_local_context`

Выделить локальный context Mul2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_mul2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_mul2_local_context`](../ml.lm2#L2556):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_mul2_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Mul2

</details>

**Реализация C:** [mul2.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=ru#line-29)

Источник: [mul2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=ru#line-28) · [functions.h:1484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1484) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1485) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1485 (nnabla_c_runtime: allocate_mul2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1485) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_123240844b994c0c"></a>
## `allocate_mul_scalar_local_context`

Выделить локальный context MulScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_mul_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_mul_scalar_local_context`](../ml.lm2#L2562):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_mul_scalar_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

MulScalar

</details>

**Реализация C:** [mul_scalar.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=ru#line-28)

Источник: [mul_scalar.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=ru#line-27) · [functions.h:1575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1575) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1576) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1576 (nnabla_c_runtime: allocate_mul_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1576) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_5494789656642022"></a>
## `allocate_pad_local_context`

Выделить локальный context Pad

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_pad_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_pad_local_context`](../ml.lm2#L2568):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_pad_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Подушка

</details>

**Реализация C:** [pad.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=ru#line-40)

Источник: [pad.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=ru#line-39) · [functions.h:2600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2600) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2601) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2601 (nnabla_c_runtime: allocate_pad_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2601) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1023a08d5cc1ee44"></a>
## `allocate_pow2_local_context`

Выделить локальный context Pow2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_pow2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_pow2_local_context`](../ml.lm2#L2574):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_pow2_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Pow2

</details>

**Реализация C:** [pow2.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=ru#line-26)

Источник: [pow2.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=ru#line-25) · [functions.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1535) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1536) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1536 (nnabla_c_runtime: allocate_pow2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1536) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_3198bc7f2fe9668a"></a>
## `allocate_pow_scalar_local_context`

Выделить локальный context PowScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_pow_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_pow_scalar_local_context`](../ml.lm2#L2580):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_pow_scalar_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PowScalar

</details>

**Реализация C:** [pow_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=ru#line-26)

Источник: [pow_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=ru#line-25) · [functions.h:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1595) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1596) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1596 (nnabla_c_runtime: allocate_pow_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1596) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_ffb17441094d1876"></a>
## `allocate_prelu_local_context`

Выделить локальный context PReLU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_prelu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_prelu_local_context`](../ml.lm2#L2586):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_prelu_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PRelu

</details>

**Реализация C:** [prelu.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=ru#line-39)

Источник: [prelu.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=ru#line-38) · [functions.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-727) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-728) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:728 (nnabla_c_runtime: allocate_prelu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-728) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_d98103235d3fe925"></a>
## `allocate_r_div_scalar_local_context`

Выделить локальный context RDivScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_r_div_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_r_div_scalar_local_context`](../ml.lm2#L2592):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_r_div_scalar_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

RDivScalar

</details>

**Реализация C:** [r_div_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=ru#line-26)

Источник: [r_div_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=ru#line-25) · [functions.h:1633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1633) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1634) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1634 (nnabla_c_runtime: allocate_r_div_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1634) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_00f287e4c6a37d88"></a>
## `allocate_r_pow_scalar_local_context`

Выделить локальный context RPowScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_r_pow_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_r_pow_scalar_local_context`](../ml.lm2#L2598):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_r_pow_scalar_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

RPowScalar

</details>

**Реализация C:** [r_pow_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=ru#line-26)

Источник: [r_pow_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=ru#line-25) · [functions.h:1652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1652) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1653) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1653 (nnabla_c_runtime: allocate_r_pow_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1653) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_f6199dd4e96cd374"></a>
## `allocate_r_sub_scalar_local_context`

Выделить локальный context RSubScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_r_sub_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_r_sub_scalar_local_context`](../ml.lm2#L2604):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_r_sub_scalar_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

RSubScalar

</details>

**Реализация C:** [r_sub_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=ru#line-26)

Источник: [r_sub_scalar.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=ru#line-25) · [functions.h:1614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1614) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1615) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1615 (nnabla_c_runtime: allocate_r_sub_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1615) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_59c8d73901f148d4"></a>
## `allocate_relu_local_context`

Выделить локальный context ReLU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_relu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_relu_local_context`](../ml.lm2#L2610):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_relu_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Релу

</details>

**Реализация C:** [relu.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=ru#line-41)

Источник: [relu.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=ru#line-40) · [functions.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-572) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-573) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:573 (nnabla_c_runtime: allocate_relu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-573) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_7a936bd22f3e9ffe"></a>
## `allocate_reshape_local_context`

Выделить локальный context Reshape

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_reshape_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_reshape_local_context`](../ml.lm2#L2616):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_reshape_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Изменить форму

</details>

**Реализация C:** [reshape.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=ru#line-38)

Источник: [reshape.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=ru#line-37) · [functions.h:2783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2783) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2784) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2784 (nnabla_c_runtime: allocate_reshape_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2784) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_d0aaf1cdda55847f"></a>
## `allocate_round_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_round_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_round_local_context`](../ml.lm2#L2622):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_round_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Круглый

</details>

**Реализация C:** [round.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=ru#line-37)

Источник: [round.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=ru#line-36) · [functions.h:2287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2287) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2293) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2293 (nnabla_c_runtime: allocate_round_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2293) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_cf88b6116eb48b2e"></a>
## `allocate_selu_local_context`

Выделить локальный context SELU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_selu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_selu_local_context`](../ml.lm2#L2628):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_selu_local_context(input_f)
```

**Реализация C:** [selu.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=ru#line-26)

Источник: [functions.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-669) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-670) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:670 (nnabla_c_runtime: allocate_selu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-670) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_65b0fe3483d46ad5"></a>
## `allocate_shift_local_context`

Выделить локальный context Shift

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_shift_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_shift_local_context`](../ml.lm2#L2634):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_shift_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Сдвиг

</details>

**Реализация C:** [shift.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=ru#line-45)

Источник: [shift.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=ru#line-44) · [functions.h:2741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2741) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2742) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2742 (nnabla_c_runtime: allocate_shift_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2742) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_c73ba4d6c315c569"></a>
## `allocate_sigmoid_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sigmoid_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_sigmoid_local_context`](../ml.lm2#L2640):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sigmoid_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

@}

//////////////////////////////////////////////////////////////////////////////////////////////////////////

сигмовидная

</details>

**Реализация C:** [sigmoid.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=ru#line-38)

Источник: [sigmoid.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=ru#line-37) · [functions.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-515) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-528) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:528 (nnabla_c_runtime: allocate_sigmoid_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-528) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_b54a518fb8afdbd1"></a>
## `allocate_sign_local_context`

Выделить локальный context Sign

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sign_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_sign_local_context`](../ml.lm2#L2646):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sign_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Знак

</details>

**Реализация C:** [sign.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=ru#line-26)

Источник: [sign.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=ru#line-25) · [functions.h:1677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1677) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1678) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1678 (nnabla_c_runtime: allocate_sign_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1678) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_6ed5d0d6d85158e6"></a>
## `allocate_slice_local_context`

Выделить локальный context Slice

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_slice_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_slice_local_context`](../ml.lm2#L2652):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_slice_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Срез

</details>

**Реализация C:** [slice.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=ru#line-39)

Источник: [slice.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=ru#line-38) · [functions.h:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2571) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2572) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2572 (nnabla_c_runtime: allocate_slice_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2572) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_dd58b140fae6efa8"></a>
## `allocate_softmax_local_context`

Выделить локальный context Softmax

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_softmax_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_softmax_local_context`](../ml.lm2#L2658):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_softmax_local_context(input_f)
```

**Реализация C:** [softmax.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=ru#line-35)

Источник: [functions.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-611) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-612) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:612 (nnabla_c_runtime: allocate_softmax_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-612) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_8d512ac152f0adff"></a>
## `allocate_split_local_context`

Выделить локальный context разделения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_split_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_split_local_context`](../ml.lm2#L2664):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_split_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Сплит

</details>

**Реализация C:** [split.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=ru#line-40)

Источник: [split.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=ru#line-39) · [functions.h:2531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2531) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2532) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2532 (nnabla_c_runtime: allocate_split_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2532) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_161513a1a42f5ec1"></a>
## `allocate_stack_local_context`

Выделить локальный context stack

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_stack_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_stack_local_context`](../ml.lm2#L2670):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_stack_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

stack

</details>

**Реализация C:** [stack.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=ru#line-39)

Источник: [stack.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=ru#line-38) · [functions.h:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2550) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2551) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2551 (nnabla_c_runtime: allocate_stack_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2551) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_99b20dbb724da28a"></a>
## `allocate_sub2_local_context`

Выделить локальный context Sub2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sub2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_sub2_local_context`](../ml.lm2#L2676):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sub2_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Sub2

</details>

**Реализация C:** [sub2.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=ru#line-29)

Источник: [sub2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=ru#line-28) · [functions.h:1465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1465) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1466) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1466 (nnabla_c_runtime: allocate_sub2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1466) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_bafb130cca2e6e0b"></a>
## `allocate_sum_local_context`

Выделить сумму в локальном context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sum_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_sum_local_context`](../ml.lm2#L2682):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sum_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Сумма

</details>

**Реализация C:** [sum.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=ru#line-37)

Источник: [sum.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=ru#line-36) · [functions.h:1216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1216) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1217) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1217 (nnabla_c_runtime: allocate_sum_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1217) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_70a43997e00a24a6"></a>
## `allocate_sum_pooling_local_context`

Выделить локальный context SumPooling

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sum_pooling_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_sum_pooling_local_context`](../ml.lm2#L2688):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sum_pooling_local_context(input_f)
```

**Реализация C:** [sum_pooling.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=ru#line-24)

Источник: [functions.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-453) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-454) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:454 (nnabla_c_runtime: allocate_sum_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-454) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_aaae92efb48a9079"></a>
## `allocate_swish_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_swish_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_swish_local_context`](../ml.lm2#L2694):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_swish_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Свиш

</details>

**Реализация C:** [swish.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=ru#line-38)

Источник: [swish.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=ru#line-37) · [functions.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-535) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-541) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:541 (nnabla_c_runtime: allocate_swish_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-541) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_43c5d4ac7645850c"></a>
## `allocate_tanh_local_context`

@}

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_tanh_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_tanh_local_context`](../ml.lm2#L2700):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_tanh_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Тань

</details>

**Реализация C:** [tanh.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=ru#line-38)

Источник: [tanh.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=ru#line-37) · [functions.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-548) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-554) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:554 (nnabla_c_runtime: allocate_tanh_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-554) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_840f13c0dc093370"></a>
## `allocate_transpose_local_context`

Выделить Транспонировать локальный context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_transpose_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_transpose_local_context`](../ml.lm2#L2706):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_transpose_local_context(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Транспонировать

</details>

**Реализация C:** [transpose.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=ru#line-41)

Источник: [transpose.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=ru#line-40) · [functions.h:2619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2619) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2620) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2620 (nnabla_c_runtime: allocate_transpose_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2620) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1fd3b66a0b72e0d0"></a>
## `allocate_unpooling_local_context`

Выделение локального context отмены пула

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_unpooling_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_unpooling_local_context`](../ml.lm2#L2712):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_unpooling_local_context(input_f)
```

**Реализация C:** [unpooling.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=ru#line-39)

Источник: [functions.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-473) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-474) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:474 (nnabla_c_runtime: allocate_unpooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-474) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_7086e769364ea4bd"></a>
## `exec_abs`

Исполнительный пресс

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_abs ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_abs`](../ml.lm2#L2718):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_abs(input_f)
```

<a id="worked-capi_7086e769364ea4bd"></a>
**Пример на LMX · `exec_abs`**

Вызовем `exec_abs` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_abs(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [abs.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=ru#line-82)

Источник: [functions.h:2226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2226) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2227) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2227 (nnabla_c_runtime: exec_abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2227) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_282e273706882684"></a>
## `exec_add2`

Руководитель Add2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_add2 ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_add2`](../ml.lm2#L2724):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_add2(input_f)
```

**Реализация C:** [add2.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=ru#line-80)

Источник: [functions.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1420) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1421) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1421 (nnabla_c_runtime: exec_add2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1421) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1def07b87fadd859"></a>
## `exec_add_scalar`

Выполнить AddScalar.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_add_scalar ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_add_scalar`](../ml.lm2#L2730):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_add_scalar(input_f)
```

**Реализация C:** [add_scalar.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=ru#line-69)

Источник: [functions.h:1561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1561) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1562) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1562 (nnabla_c_runtime: exec_add_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1562) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_0a5ae4b46a0a9063"></a>
## `exec_affine`

Исполнительный Аффин

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_affine ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_affine`](../ml.lm2#L2736):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_affine(input_f)
```

**Реализация C:** [affine.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=ru#line-119)

Источник: [functions.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-112) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-113) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:113 (nnabla_c_runtime: exec_affine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-113) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1c74c741a4cf3ecb"></a>
## `exec_average_pooling`

Exec AveragePooling

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_average_pooling ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_average_pooling`](../ml.lm2#L2742):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_average_pooling(input_f)
```

**Реализация C:** [average_pooling.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=ru#line-41)

Источник: [functions.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-422) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-423) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:423 (nnabla_c_runtime: exec_average_pooling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-423) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1af3c3f7fbccb42f"></a>
## `exec_batch_matmul`

Exec BatchMatmul

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_batch_matmul ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_batch_matmul`](../ml.lm2#L2748):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_batch_matmul(input_f)
```

<a id="worked-capi_1af3c3f7fbccb42f"></a>
**Пример на LMX · `exec_batch_matmul`**

Вызовем `exec_batch_matmul` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_batch_matmul(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [batch_matmul.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=ru#line-142)

Источник: [functions.h:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2285) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2286) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2286 (nnabla_c_runtime: exec_batch_matmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2286) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1c38ae42c07e6d5a"></a>
## `exec_batch_normalization`

Выполнить BatchNormalization.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_batch_normalization ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_batch_normalization`](../ml.lm2#L2754):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_batch_normalization(input_f)
```

<a id="worked-capi_1c38ae42c07e6d5a"></a>
**Пример на LMX · `exec_batch_normalization`**

Вызовем `exec_batch_normalization` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_batch_normalization(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [batch_normalization.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=ru#line-191)

Источник: [functions.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-931) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-932) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:932 (nnabla_c_runtime: exec_batch_normalization)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-932) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_c7ea6674a7229b3b"></a>
## `exec_binary_connect_affine`

Exec BinaryConnectAffine

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_connect_affine ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_connect_affine`](../ml.lm2#L2760):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_connect_affine(input_f)
```

**Реализация C:** [binary_connect_affine.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=ru#line-101)

Источник: [functions.h:3973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3973) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3974) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3974 (nnabla_c_runtime: exec_binary_connect_affine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3974) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_db6daca4fa240ad8"></a>
## `exec_binary_connect_convolution`

Exec BinaryConnectConvolution

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_connect_convolution ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_connect_convolution`](../ml.lm2#L2766):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_connect_convolution(input_f)
```

**Реализация C:** [binary_connect_convolution.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=ru#line-58)

Источник: [functions.h:3999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3999) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:4000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4000) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:4000 (nnabla_c_runtime: exec_binary_connect_convolution)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4000) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_c87603918a2192b3"></a>
## `exec_binary_sigmoid`

Выполнить BinarySigmoid.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_sigmoid ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_sigmoid`](../ml.lm2#L2772):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_sigmoid(input_f)
```

**Реализация C:** [binary_sigmoid.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=ru#line-76)

Источник: [functions.h:3939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3939) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3940) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3940 (nnabla_c_runtime: exec_binary_sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3940) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_80ac6c33a35b36e1"></a>
## `exec_binary_tanh`

Выполнить BinaryTanh.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_tanh ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_tanh`](../ml.lm2#L2778):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_tanh(input_f)
```

**Реализация C:** [binary_tanh.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=ru#line-76)

Источник: [functions.h:3952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3952) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3953) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3953 (nnabla_c_runtime: exec_binary_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3953) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_e7e3a6fbbb715b27"></a>
## `exec_binary_weight_affine`

Выполнить BinaryWeightAffine

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_weight_affine ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_weight_affine`](../ml.lm2#L2784):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_weight_affine(input_f)
```

**Реализация C:** [binary_weight_affine.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=ru#line-103)

Источник: [functions.h:4020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4020) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:4021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4021) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:4021 (nnabla_c_runtime: exec_binary_weight_affine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4021) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_e9f270b5743180a7"></a>
## `exec_binary_weight_convolution`

Exec BinaryWeightConvolution

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_weight_convolution ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_weight_convolution`](../ml.lm2#L2790):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_weight_convolution(input_f)
```

**Реализация C:** [binary_weight_convolution.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=ru#line-58)

Источник: [functions.h:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4046) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:4047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4047) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:4047 (nnabla_c_runtime: exec_binary_weight_convolution)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4047) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_b3f07a8d2e83b1a3"></a>
## `exec_celu`

Исполнительный CELU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_celu ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_celu`](../ml.lm2#L2796):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_celu(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

https://arxiv.org/pdf/1603.05201.pdf Определение 2.1. Активация CReLU, обозначаемая ρc: R →R2,* определяется следующим образом: ∀x ∈ R, ρc(x) = ([x]+, [−x]+).

</details>

**Реализация C:** [celu.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-93)

Источник: [celu.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-88) · [functions.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-714) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-715) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:715 (nnabla_c_runtime: exec_celu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-715) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_7cc570286eb08c33"></a>
## `exec_concatenate`

Объединение руководителей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_concatenate ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_concatenate`](../ml.lm2#L2802):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_concatenate(input_f)
```

**Реализация C:** [concatenate.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=ru#line-96)

Источник: [functions.h:2518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2518) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2519) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2519 (nnabla_c_runtime: exec_concatenate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2519) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_02ccca4aec0d4641"></a>
## `exec_convolution`

Исполнительная свертка

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_convolution ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_convolution`](../ml.lm2#L2808):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_convolution(input_f)
```

**Реализация C:** [convolution_float.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution_float.c&lang=ru#line-143)

Источник: [functions.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-210) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-211) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:211 (nnabla_c_runtime: exec_convolution)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-211) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_aeb08e320766394f"></a>
## `exec_crelu`

Исполнительный директор CReLU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_crelu ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_crelu`](../ml.lm2#L2814):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_crelu(input_f)
```

<details>
<summary>Подробности из документации библиотеки</summary>

https://arxiv.org/pdf/1603.05201.pdf Определение 2.1. Активация CReLU, обозначаемая ρc: R →R2,* определяется следующим образом: ∀x ∈ R, ρc(x) = ([x]+, [−x]+).

</details>

**Реализация C:** [crelu.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-94)

Источник: [crelu.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-89) · [functions.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-694) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-695) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:695 (nnabla_c_runtime: exec_crelu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-695) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_22428a19631acee5"></a>
## `exec_deconvolution`

Исполнительная деконволюция

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_deconvolution ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_deconvolution`](../ml.lm2#L2820):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_deconvolution(input_f)
```

**Реализация C:** [deconvolution.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=ru#line-133)

Источник: [functions.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-309) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-310) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:310 (nnabla_c_runtime: exec_deconvolution)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-310) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_f4615defc46f9b8a"></a>
## `exec_depthwise_convolution`

Exec DepthwiseConvolution

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_depthwise_convolution ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_depthwise_convolution`](../ml.lm2#L2826):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_depthwise_convolution(input_f)
```

<a id="worked-capi_f4615defc46f9b8a"></a>
**Пример на LMX · `exec_depthwise_convolution`**

Вызовем `exec_depthwise_convolution` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_depthwise_convolution(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-81) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-224)

Источник: [functions.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-284) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-285) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:285 (nnabla_c_runtime: exec_depthwise_convolution)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-285) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_449b35d5af6a5bfa"></a>
## `exec_div2`

Выполнить Div2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_div2 ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_div2`](../ml.lm2#L2832):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_div2(input_f)
```

**Реализация C:** [div2.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=ru#line-78)

Источник: [functions.h:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1522) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1523) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1523 (nnabla_c_runtime: exec_div2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1523) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_f861907d1a7d3a43"></a>
## `exec_dropout`

Отсев руководителя

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_dropout ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_dropout`](../ml.lm2#L2838):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_dropout(input_f)
```

**Реализация C:** [dropout.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=ru#line-76)

Источник: [functions.h:3353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3353) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3354) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3354 (nnabla_c_runtime: exec_dropout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3354) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_553420b88ae17257"></a>
## `exec_elu`

Исполнительный ELU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_elu ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_elu`](../ml.lm2#L2844):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_elu(input_f)
```

<a id="worked-capi_553420b88ae17257"></a>
**Пример на LMX · `exec_elu`**

Вызовем `exec_elu` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_elu(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [elu.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=ru#line-45)

Источник: [functions.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-655) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-656) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:656 (nnabla_c_runtime: exec_elu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-656) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_ced020ad915caba8"></a>
## `exec_exp`

Опыт руководителя

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_exp ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_exp`](../ml.lm2#L2850):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_exp(input_f)
```

**Реализация C:** [exp.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=ru#line-81)

Источник: [functions.h:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2239) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2240) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2240 (nnabla_c_runtime: exec_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2240) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_aef941bbf596908e"></a>
## `exec_flip`

Исполнительный флип

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_flip ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_flip`](../ml.lm2#L2856):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_flip(input_f)
```

**Реализация C:** [flip.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=ru#line-83)

Источник: [functions.h:2720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2720) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2721) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2721 (nnabla_c_runtime: exec_flip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2721) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_3028934063a2c1c5"></a>
## `exec_identity`

Личность руководителя

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_identity ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_identity`](../ml.lm2#L2862):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_identity(input_f)
```

**Реализация C:** [identity.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=ru#line-75)

Источник: [functions.h:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2265) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2266) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2266 (nnabla_c_runtime: exec_identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2266) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1f267960f1fa1ea8"></a>
## `exec_leaky_relu`

Исполнительный директор LeakyReLU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_leaky_relu ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_leaky_relu`](../ml.lm2#L2868):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_leaky_relu(input_f)
```

**Реализация C:** [leakyrelu.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=ru#line-62)

Источник: [functions.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-598) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-599) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:599 (nnabla_c_runtime: exec_leaky_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-599) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_23fbc208d4c2274d"></a>
## `exec_log`

Журнал руководителей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_log ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_log`](../ml.lm2#L2874):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_log(input_f)
```

**Реализация C:** [log.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=ru#line-80)

Источник: [functions.h:2252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2252) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2253) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2253 (nnabla_c_runtime: exec_log)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2253) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_5e1738fc705217f3"></a>
## `exec_matrix_diag`

Exec MatrixDiag

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_matrix_diag ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_matrix_diag`](../ml.lm2#L2880):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_matrix_diag(input_f)
```

**Реализация C:** [matrix_diag.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=ru#line-82)

Источник: [functions.h:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2822) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2823) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2823 (nnabla_c_runtime: exec_matrix_diag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2823) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_426f22462c2d059c"></a>
## `exec_matrix_diag_part`

Exec MatrixDiagPart

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_matrix_diag_part ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_matrix_diag_part`](../ml.lm2#L2886):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_matrix_diag_part(input_f)
```

**Реализация C:** [matrix_diag_part.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=ru#line-82)

Источник: [functions.h:2835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2835) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2836) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2836 (nnabla_c_runtime: exec_matrix_diag_part)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2836) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_b530a8ad3d9cbf62"></a>
## `exec_max_pooling`

Выполнить MaxPooling.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_max_pooling ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_max_pooling`](../ml.lm2#L2892):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_max_pooling(input_f)
```

**Реализация C:** [max_pooling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=ru#line-43)

Источник: [functions.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-398) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-399) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:399 (nnabla_c_runtime: exec_max_pooling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-399) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_83ed4eaf01ca6c88"></a>
## `exec_maximum2`

Выполнить Maximum2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_maximum2 ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_maximum2`](../ml.lm2#L2898):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_maximum2(input_f)
```

**Реализация C:** [maximum2.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=ru#line-58)

Источник: [functions.h:1709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1709) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1710) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1710 (nnabla_c_runtime: exec_maximum2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1710) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_734d8e4cf305d6a9"></a>
## `exec_maximum_scalar`

Выполнить MaximumScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_maximum_scalar ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_maximum_scalar`](../ml.lm2#L2904):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_maximum_scalar(input_f)
```

**Реализация C:** [maximum_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=ru#line-56)

Источник: [functions.h:1747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1747) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1748) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1748 (nnabla_c_runtime: exec_maximum_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1748) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_b63a70e5b2148838"></a>
## `exec_mean_subtraction`

Выполнить MeanSubtraction.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_mean_subtraction ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_mean_subtraction`](../ml.lm2#L2910):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_mean_subtraction(input_f)
```

<a id="worked-capi_b63a70e5b2148838"></a>
**Пример на LMX · `exec_mean_subtraction`**

Вызовем `exec_mean_subtraction` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_mean_subtraction(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

<details>
<summary>Подробности из документации библиотеки</summary>

ctx->update_running_mean опускается, поскольку во время вывода мы больше не обновляем текущее среднее значение.

</details>

**Реализация C:** [mean_subtraction.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-62)

Источник: [mean_subtraction.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-58) · [functions.h:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1163) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1164) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1164 (nnabla_c_runtime: exec_mean_subtraction)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1164) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_9bd220bceeb570ba"></a>
## `exec_minimum2`

Выполнить Minimum2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_minimum2 ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_minimum2`](../ml.lm2#L2916):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_minimum2(input_f)
```

**Реализация C:** [minimum2.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=ru#line-58)

Источник: [functions.h:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1696) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1697) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1697 (nnabla_c_runtime: exec_minimum2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1697) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_eb5e6aa8b44ec3c5"></a>
## `exec_minimum_scalar`

Выполнить MinimumScalar.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_minimum_scalar ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_minimum_scalar`](../ml.lm2#L2922):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_minimum_scalar(input_f)
```

**Реализация C:** [minimum_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=ru#line-56)

Источник: [functions.h:1728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1728) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1729) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1729 (nnabla_c_runtime: exec_minimum_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1729) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1d897cd503289f85"></a>
## `exec_mul2`

Выполнить Mul2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_mul2 ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_mul2`](../ml.lm2#L2928):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_mul2(input_f)
```

**Реализация C:** [mul2.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=ru#line-79)

Источник: [functions.h:1490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1490) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1491) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1491 (nnabla_c_runtime: exec_mul2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1491) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_bdc2e9efd03a3ebf"></a>
## `exec_mul_scalar`

Исполнительный директор MulScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_mul_scalar ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_mul_scalar`](../ml.lm2#L2934):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_mul_scalar(input_f)
```

**Реализация C:** [mul_scalar.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=ru#line-74)

Источник: [functions.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1581) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1582) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1582 (nnabla_c_runtime: exec_mul_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1582) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_4d1bf3072e26bec3"></a>
## `exec_pad`

Исполнительный блокнот

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_pad ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_pad`](../ml.lm2#L2940):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_pad(input_f)
```

<a id="worked-capi_4d1bf3072e26bec3"></a>
**Пример на LMX · `exec_pad`**

Вызовем `exec_pad` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_pad(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [pad.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=ru#line-108)

Источник: [functions.h:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2606) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2607) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2607 (nnabla_c_runtime: exec_pad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2607) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_698f22ad4c64d7a4"></a>
## `exec_pow2`

Исполнительный Pow2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_pow2 ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_pow2`](../ml.lm2#L2946):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_pow2(input_f)
```

**Реализация C:** [pow2.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=ru#line-58)

Источник: [functions.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1541) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1542) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1542 (nnabla_c_runtime: exec_pow2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1542) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_9f37e5d84d429d91"></a>
## `exec_pow_scalar`

Исполнительный PowScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_pow_scalar ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_pow_scalar`](../ml.lm2#L2952):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_pow_scalar(input_f)
```

**Реализация C:** [pow_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=ru#line-56)

Источник: [functions.h:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1601) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1602) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1602 (nnabla_c_runtime: exec_pow_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1602) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_e270ea391425ce7e"></a>
## `exec_prelu`

Выполнить PReLU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_prelu ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_prelu`](../ml.lm2#L2958):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_prelu(input_f)
```

**Реализация C:** [prelu.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=ru#line-86)

Источник: [functions.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-733) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-734) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:734 (nnabla_c_runtime: exec_prelu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-734) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_63a0453383b93ed3"></a>
## `exec_r_div_scalar`

Исполнительный RDivScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_r_div_scalar ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_r_div_scalar`](../ml.lm2#L2964):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_r_div_scalar(input_f)
```

**Реализация C:** [r_div_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=ru#line-56)

Источник: [functions.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1639) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1640) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1640 (nnabla_c_runtime: exec_r_div_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1640) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_6f7712bdf7003dea"></a>
## `exec_r_pow_scalar`

Исполнительный RPowScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_r_pow_scalar ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_r_pow_scalar`](../ml.lm2#L2970):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_r_pow_scalar(input_f)
```

**Реализация C:** [r_pow_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=ru#line-56)

Источник: [functions.h:1658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1658) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1659) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1659 (nnabla_c_runtime: exec_r_pow_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1659) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_f4ec30306c760845"></a>
## `exec_r_sub_scalar`

Исполнительный RSubScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_r_sub_scalar ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_r_sub_scalar`](../ml.lm2#L2976):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_r_sub_scalar(input_f)
```

**Реализация C:** [r_sub_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=ru#line-56)

Источник: [functions.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1620) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1621) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1621 (nnabla_c_runtime: exec_r_sub_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1621) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_042a9c4f38cc5ef9"></a>
## `exec_relu`

Выполнить ReLU.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_relu ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_relu`](../ml.lm2#L2982):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_relu(input_f)
```

<a id="worked-capi_042a9c4f38cc5ef9"></a>
**Пример на LMX · `exec_relu`**

Вызовем `exec_relu` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_relu(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [relu.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=ru#line-96)

Источник: [functions.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-578) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-579) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:579 (nnabla_c_runtime: exec_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-579) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

<a id="scenario-more_science_relu_tensor"></a>
**Применение ReLU к тензору**

Создадим вход и выход для четырёх чисел [−2,0,3,−0.5]. Операция ReLU сохраняет положительные значения и заменяет остальные нулём.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/nnabla_c_runtime_nnabla_c_runtime.lm2"

ReluTensor:
    return: int
    run:
        [1]int: shape := [4]
        [4]float: values := [-2, 0, 3, -0.5]
        [4]float: result := [0, 0, 0, 0]
        [4]float: expected := [0, 0, 3, 0]
        # Tensor descriptors connect the shapes and storage to this operation.
        NnablaNative\Variable: input
        NnablaNative\Variable: output
        Standard\memset(@input 0 sizeof(input))
        Standard\memset(@output 0 sizeof(output))
        input\shape\size := 1
        input\shape\data := @shape[0]
        input\type := NnablaNative\floatData()
        input\data := @values[0]
        output\shape\size := 1
        output\shape\data := @shape[0]
        output\type := NnablaNative\floatData()
        output\data := @result[0]
        [1]@NnablaNative\Variable: inputs := [@input]
        [1]@NnablaNative\Variable: outputs := [@output]
        NnablaNative\ReluContext: local
        ml\nnabla\nnabla_c_runtime\rt_function_t: operation
        Standard\memset(@local 0 sizeof(local))
        Standard\memset(@operation 0 sizeof(operation))
        operation\num_of_inputs := 1
        operation\inputs := @inputs[0]
        operation\num_of_outputs := 1
        operation\outputs := @outputs[0]
        operation\local_context := @local
        Standard\assert(ml\nnabla\allocate_relu_local_context(@operation) = NnablaNative\success())
        Standard\assert(ml\nnabla\exec_relu(@operation) = NnablaNative\success())
        int: i := 0
        while: i < 4
            Standard\assert(result[i] = expected[i])
            i := i + 1
        Standard\assert(ml\nnabla\free_relu_local_context(@operation) = NnablaNative\success())
        Standard\puts("NNabla ReLU = [0, 0, 3, 0]")
        return: 0
```

Получаем [0,0,3,0]. Проверим статусы подготовки, вычисления и освобождения локального контекста; сами буферы принадлежат вызывающей программе.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_relu_tensor.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_relu_tensor.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_8c37f9962ab6d4f4"></a>
## `exec_reshape`

Исполнительное изменение формы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_reshape ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_reshape`](../ml.lm2#L2988):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_reshape(input_f)
```

**Реализация C:** [reshape.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=ru#line-89)

Источник: [functions.h:2789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2789) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2790) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2790 (nnabla_c_runtime: exec_reshape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2790) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_cddc7b815cbc124f"></a>
## `exec_round`

Исполнительный раунд

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_round ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_round`](../ml.lm2#L2994):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_round(input_f)
```

**Реализация C:** [round.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=ru#line-80)

Источник: [functions.h:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2298) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2299) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: round (связанная операция C)](https://devdocs.io/c/numeric/math/round) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2299 (nnabla_c_runtime: exec_round)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2299) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_6ed9bef827618b00"></a>
## `exec_selu`

Исполнительный SELU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_selu ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_selu`](../ml.lm2#L3000):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_selu(input_f)
```

**Реализация C:** [selu.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=ru#line-45)

Источник: [functions.h:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-675) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-676) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:676 (nnabla_c_runtime: exec_selu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-676) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_04792bd241baacfe"></a>
## `exec_shift`

Исполнительная смена

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_shift ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_shift`](../ml.lm2#L3006):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_shift(input_f)
```

**Реализация C:** [shift.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=ru#line-118)

Источник: [functions.h:2747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2747) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2748) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2748 (nnabla_c_runtime: exec_shift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2748) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_6930e6513f04ad28"></a>
## `exec_sigmoid`

Исполнительный сигмовидный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_sigmoid ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_sigmoid`](../ml.lm2#L3012):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sigmoid(input_f)
```

**Реализация C:** [sigmoid.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=ru#line-83)

Источник: [functions.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-533) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-534) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:534 (nnabla_c_runtime: exec_sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-534) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_6c991cfae0edf4e1"></a>
## `exec_sign`

Знак руководителя

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_sign ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_sign`](../ml.lm2#L3018):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sign(input_f)
```

**Реализация C:** [sign.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=ru#line-45)

Источник: [functions.h:1683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1683) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1684) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1684 (nnabla_c_runtime: exec_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1684) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_8b99bffc782babe6"></a>
## `exec_slice`

Исполнительный срез

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_slice ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_slice`](../ml.lm2#L3024):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_slice(input_f)
```

<a id="worked-capi_8b99bffc782babe6"></a>
**Пример на LMX · `exec_slice`**

Вызовем `exec_slice` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_slice(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [slice.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=ru#line-106)

Источник: [functions.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2577) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2578) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2578 (nnabla_c_runtime: exec_slice)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2578) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_37a9350ce8f5a4e4"></a>
## `exec_softmax`

Исполнительный директор Softmax

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_softmax ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_softmax`](../ml.lm2#L3030):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_softmax(input_f)
```

<a id="worked-capi_37a9350ce8f5a4e4"></a>
**Пример на LMX · `exec_softmax`**

Вызовем `exec_softmax` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_softmax(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [softmax.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=ru#line-79)

Источник: [functions.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-617) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-618) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:618 (nnabla_c_runtime: exec_softmax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-618) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_24f46ad650854baa"></a>
## `exec_split`

Исполнительный Сплит

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_split ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_split`](../ml.lm2#L3036):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_split(input_f)
```

**Реализация C:** [split.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=ru#line-81)

Источник: [functions.h:2537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2537) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2538) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2538 (nnabla_c_runtime: exec_split)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2538) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_a684a1779518f0ae"></a>
## `exec_stack`

Исполнительный stack

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_stack ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_stack`](../ml.lm2#L3042):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_stack(input_f)
```

**Реализация C:** [stack.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=ru#line-78)

Источник: [functions.h:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2556) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2557) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2557 (nnabla_c_runtime: exec_stack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2557) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_9feffe6a98ea6562"></a>
## `exec_sub2`

Выполнить Sub2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_sub2 ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_sub2`](../ml.lm2#L3048):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sub2(input_f)
```

**Реализация C:** [sub2.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=ru#line-79)

Источник: [functions.h:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1471) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1472) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1472 (nnabla_c_runtime: exec_sub2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1472) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_a05a946e247687a2"></a>
## `exec_sum`

Исполнительная сумма

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_sum ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_sum`](../ml.lm2#L3054):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sum(input_f)
```

<a id="worked-capi_a05a946e247687a2"></a>
**Пример на LMX · `exec_sum`**

Вызовем `exec_sum` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\exec_sum(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [sum.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=ru#line-86)

Источник: [functions.h:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1222) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1223) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1223 (nnabla_c_runtime: exec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1223) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_db7231f3c9d87072"></a>
## `exec_sum_pooling`

Выполнить SumPooling

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_sum_pooling ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_sum_pooling`](../ml.lm2#L3060):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sum_pooling(input_f)
```

**Реализация C:** [sum_pooling.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=ru#line-42)

Источник: [functions.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-459) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-460) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:460 (nnabla_c_runtime: exec_sum_pooling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-460) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1604ca3d7fa0b3d0"></a>
## `exec_swish`

Исполнительный Свиш

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_swish ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_swish`](../ml.lm2#L3066):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_swish(input_f)
```

**Реализация C:** [swish.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=ru#line-82)

Источник: [functions.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-546) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-547) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:547 (nnabla_c_runtime: exec_swish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-547) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_e39505f7d633c434"></a>
## `exec_tanh`

Исполнительный Тан

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_tanh ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_tanh`](../ml.lm2#L3072):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_tanh(input_f)
```

**Реализация C:** [tanh.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=ru#line-77)

Источник: [functions.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-559) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-560) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:560 (nnabla_c_runtime: exec_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-560) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_0af84a6406c702bd"></a>
## `exec_transpose`

Исполнительное транспонирование

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_transpose ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_transpose`](../ml.lm2#L3078):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_transpose(input_f)
```

**Реализация C:** [transpose.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=ru#line-105)

Источник: [functions.h:2625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2625) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2626) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2626 (nnabla_c_runtime: exec_transpose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2626) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_d9343089e08687dd"></a>
## `exec_unpooling`

Эксплуатация

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_unpooling ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_unpooling`](../ml.lm2#L3084):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_unpooling(input_f)
```

**Реализация C:** [unpooling.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=ru#line-190)

Источник: [functions.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-479) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-480) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:480 (nnabla_c_runtime: exec_unpooling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-480) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_be7be342afc396bc"></a>
## `free_abs_local_context`

Свободный пресс в местном context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_abs_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_abs_local_context`](../ml.lm2#L3090):**

```lm2
ml\nnabla\nnabla_c_runtime\free_abs_local_context(input_f)
```

**Реализация C:** [abs.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=ru#line-77)

Источник: [functions.h:2223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2223) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2224) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2224 (nnabla_c_runtime: free_abs_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2224) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_ba21cadd59e5b13f"></a>
## `free_add2_local_context`

Бесплатный локальный context Add2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_add2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_add2_local_context`](../ml.lm2#L3096):**

```lm2
ml\nnabla\nnabla_c_runtime\free_add2_local_context(input_f)
```

**Реализация C:** [add2.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=ru#line-75)

Источник: [functions.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1417) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1418) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1418 (nnabla_c_runtime: free_add2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1418) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_87fc70b9849dbe57"></a>
## `free_add_scalar_local_context`

Бесплатный локальный context AddScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_add_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_add_scalar_local_context`](../ml.lm2#L3102):**

```lm2
ml\nnabla\nnabla_c_runtime\free_add_scalar_local_context(input_f)
```

**Реализация C:** [add_scalar.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=ru#line-64)

Источник: [functions.h:1558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1558) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1559) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1559 (nnabla_c_runtime: free_add_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1559) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_e08d11b10c30164e"></a>
## `free_affine_local_context`

Бесплатный аффинный локальный context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_affine_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_affine_local_context`](../ml.lm2#L3108):**

```lm2
ml\nnabla\nnabla_c_runtime\free_affine_local_context(input_f)
```

**Реализация C:** [affine.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=ru#line-114)

Источник: [functions.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-109) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-110) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:110 (nnabla_c_runtime: free_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-110) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_2353530d2f62e9c9"></a>
## `free_average_pooling_local_context`

Бесплатный локальный context AveragePooling

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_average_pooling_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_average_pooling_local_context`](../ml.lm2#L3114):**

```lm2
ml\nnabla\nnabla_c_runtime\free_average_pooling_local_context(input_f)
```

**Реализация C:** [average_pooling.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=ru#line-34)

Источник: [functions.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-419) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-420) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:420 (nnabla_c_runtime: free_average_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-420) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1bfcfd49b8dc2e26"></a>
## `free_batch_matmul_local_context`

Бесплатный локальный context BatchMatmul

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_batch_matmul_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_batch_matmul_local_context`](../ml.lm2#L3120):**

```lm2
ml\nnabla\nnabla_c_runtime\free_batch_matmul_local_context(input_f)
```

**Реализация C:** [batch_matmul.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=ru#line-110)

Источник: [functions.h:2282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2282) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2283) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2283 (nnabla_c_runtime: free_batch_matmul_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2283) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_d4d217e33bee609b"></a>
## `free_batch_normalization_local_context`

Локальный context Free BatchNormalization

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_batch_normalization_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_batch_normalization_local_context`](../ml.lm2#L3126):**

```lm2
ml\nnabla\nnabla_c_runtime\free_batch_normalization_local_context(input_f)
```

**Реализация C:** [batch_normalization.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=ru#line-94)

Источник: [functions.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-928) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-929) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:929 (nnabla_c_runtime: free_batch_normalization_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-929) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_ab8a604b82a2efcc"></a>
## `free_binary_connect_affine_local_context`

Бесплатный локальный context BinaryConnectAffine

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_connect_affine_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_connect_affine_local_context`](../ml.lm2#L3132):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_connect_affine_local_context(input_f)
```

**Реализация C:** [binary_connect_affine.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=ru#line-95)

Источник: [functions.h:3970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3970) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3971) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3971 (nnabla_c_runtime: free_binary_connect_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3971) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_f026de18208aed2d"></a>
## `free_binary_connect_convolution_local_context`

Бесплатный локальный context BinaryConnectConvolution

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_connect_convolution_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_connect_convolution_local_context`](../ml.lm2#L3138):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_connect_convolution_local_context(input_f)
```

**Реализация C:** [binary_connect_convolution.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=ru#line-53)

Источник: [functions.h:3995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3995) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3997) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3997 (nnabla_c_runtime: free_binary_connect_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3997) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1f2865b968cc3bee"></a>
## `free_binary_sigmoid_local_context`

Бесплатный локальный context BinarySigmoid

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_sigmoid_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_sigmoid_local_context`](../ml.lm2#L3144):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_sigmoid_local_context(input_f)
```

**Реализация C:** [binary_sigmoid.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=ru#line-71)

Источник: [functions.h:3936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3936) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3937) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3937 (nnabla_c_runtime: free_binary_sigmoid_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3937) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_5ecad27a81a689f9"></a>
## `free_binary_tanh_local_context`

Бесплатный локальный context BinaryTanh

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_tanh_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_tanh_local_context`](../ml.lm2#L3150):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_tanh_local_context(input_f)
```

**Реализация C:** [binary_tanh.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=ru#line-71)

Источник: [functions.h:3949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3949) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3950) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3950 (nnabla_c_runtime: free_binary_tanh_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3950) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_ed052ea6117ec483"></a>
## `free_binary_weight_affine_local_context`

Бесплатный локальный context BinaryWeightAffine

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_weight_affine_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_weight_affine_local_context`](../ml.lm2#L3156):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_weight_affine_local_context(input_f)
```

**Реализация C:** [binary_weight_affine.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=ru#line-97)

Источник: [functions.h:4017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4017) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:4018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4018) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:4018 (nnabla_c_runtime: free_binary_weight_affine_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4018) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_4b3d2f16b774a84b"></a>
## `free_binary_weight_convolution_local_context`

Бесплатный локальный context BinaryWeightConvolution

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_weight_convolution_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_weight_convolution_local_context`](../ml.lm2#L3162):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_weight_convolution_local_context(input_f)
```

**Реализация C:** [binary_weight_convolution.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=ru#line-53)

Источник: [functions.h:4042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4042) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:4044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4044) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:4044 (nnabla_c_runtime: free_binary_weight_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-4044) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_aa7c9fe455e88bd6"></a>
## `free_celu_local_context`

Бесплатный локальный context CELU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_celu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_celu_local_context`](../ml.lm2#L3168):**

```lm2
ml\nnabla\nnabla_c_runtime\free_celu_local_context(input_f)
```

**Реализация C:** [celu.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-79)

Источник: [functions.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-711) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-712) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:712 (nnabla_c_runtime: free_celu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-712) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_540975d1520f0e66"></a>
## `free_concatenate_local_context`

Свободное объединение локального context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_concatenate_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_concatenate_local_context`](../ml.lm2#L3174):**

```lm2
ml\nnabla\nnabla_c_runtime\free_concatenate_local_context(input_f)
```

**Реализация C:** [concatenate.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=ru#line-83)

Источник: [functions.h:2515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2515) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2516) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2516 (nnabla_c_runtime: free_concatenate_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2516) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_9d2e1539bfc71796"></a>
## `free_convolution_local_context`

Локальный context Free Convolution

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_convolution_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_convolution_local_context`](../ml.lm2#L3180):**

```lm2
ml\nnabla\nnabla_c_runtime\free_convolution_local_context(input_f)
```

**Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/convolution.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-52) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/convolution.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-99)

Источник: [functions.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-207) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:208 (nnabla_c_runtime: free_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_0aea2e13a9fc07a1"></a>
## `free_crelu_local_context`

Бесплатный локальный context CReLU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_crelu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_crelu_local_context`](../ml.lm2#L3186):**

```lm2
ml\nnabla\nnabla_c_runtime\free_crelu_local_context(input_f)
```

**Реализация C:** [crelu.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-80)

Источник: [functions.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-691) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-692) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:692 (nnabla_c_runtime: free_crelu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-692) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_82f07069f2a35148"></a>
## `free_deconvolution_local_context`

Локальный context свободной деконволюции

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_deconvolution_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_deconvolution_local_context`](../ml.lm2#L3192):**

```lm2
ml\nnabla\nnabla_c_runtime\free_deconvolution_local_context(input_f)
```

**Реализация C:** [deconvolution.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=ru#line-119)

Источник: [functions.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-306) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-307) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:307 (nnabla_c_runtime: free_deconvolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-307) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_d8cd9e12b8403932"></a>
## `free_depthwise_convolution_local_context`

Бесплатный локальный context DepthwiseConvolution

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_depthwise_convolution_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_depthwise_convolution_local_context`](../ml.lm2#L3198):**

```lm2
ml\nnabla\nnabla_c_runtime\free_depthwise_convolution_local_context(input_f)
```

**Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-71) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-203)

Источник: [functions.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-281) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-282) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:282 (nnabla_c_runtime: free_depthwise_convolution_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-282) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_5623847fdf52f4e7"></a>
## `free_div2_local_context`

Бесплатный локальный context Div2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_div2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_div2_local_context`](../ml.lm2#L3204):**

```lm2
ml\nnabla\nnabla_c_runtime\free_div2_local_context(input_f)
```

**Реализация C:** [div2.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=ru#line-73)

Источник: [functions.h:1519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1519) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1520) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1520 (nnabla_c_runtime: free_div2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1520) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_68eb6829d1eec359"></a>
## `free_dropout_local_context`

Локальный context Free Dropout

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_dropout_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_dropout_local_context`](../ml.lm2#L3210):**

```lm2
ml\nnabla\nnabla_c_runtime\free_dropout_local_context(input_f)
```

**Реализация C:** [dropout.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=ru#line-71)

Источник: [functions.h:3350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3350) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:3351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3351) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:3351 (nnabla_c_runtime: free_dropout_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-3351) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_870ffe1ed0e4599d"></a>
## `free_elu_local_context`

Бесплатный локальный context ELU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_elu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_elu_local_context`](../ml.lm2#L3216):**

```lm2
ml\nnabla\nnabla_c_runtime\free_elu_local_context(input_f)
```

**Реализация C:** [elu.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=ru#line-40)

Источник: [functions.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-652) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-653) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:653 (nnabla_c_runtime: free_elu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-653) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_d7291963c5aba664"></a>
## `free_exp_local_context`

Местный context свободного опыта

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_exp_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_exp_local_context`](../ml.lm2#L3222):**

```lm2
ml\nnabla\nnabla_c_runtime\free_exp_local_context(input_f)
```

**Реализация C:** [exp.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=ru#line-76)

Источник: [functions.h:2236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2236) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2237) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2237 (nnabla_c_runtime: free_exp_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2237) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_b4aaf2256969bab9"></a>
## `free_flip_local_context`

Локальный context Free Flip

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_flip_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_flip_local_context`](../ml.lm2#L3228):**

```lm2
ml\nnabla\nnabla_c_runtime\free_flip_local_context(input_f)
```

<a id="worked-capi_b4aaf2256969bab9"></a>
**Пример на LMX · `free_flip_local_context`**

Вызовем `free_flip_local_context` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnabla\nnabla_c_runtime\rt_function_error_t: observed := ml\nnabla\nnabla_c_runtime\free_flip_local_context(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [flip.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=ru#line-72)

Источник: [functions.h:2717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2717) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2718) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2718 (nnabla_c_runtime: free_flip_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2718) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_60ed00a04facc59f"></a>
## `free_identity_local_context`

Локальный context Free Identity

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_identity_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_identity_local_context`](../ml.lm2#L3234):**

```lm2
ml\nnabla\nnabla_c_runtime\free_identity_local_context(input_f)
```

**Реализация C:** [identity.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=ru#line-70)

Источник: [functions.h:2262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2262) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2263) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2263 (nnabla_c_runtime: free_identity_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2263) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_5fdf4b1547ba3f2c"></a>
## `free_leaky_relu_local_context`

Бесплатный локальный context LeakyReLU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_leaky_relu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_leaky_relu_local_context`](../ml.lm2#L3240):**

```lm2
ml\nnabla\nnabla_c_runtime\free_leaky_relu_local_context(input_f)
```

**Реализация C:** [leakyrelu.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=ru#line-57)

Источник: [functions.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-595) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-596) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:596 (nnabla_c_runtime: free_leaky_relu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-596) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1a15935e408397e4"></a>
## `free_log_local_context`

Локальный context свободного журнала

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_log_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_log_local_context`](../ml.lm2#L3246):**

```lm2
ml\nnabla\nnabla_c_runtime\free_log_local_context(input_f)
```

**Реализация C:** [log.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=ru#line-75)

Источник: [functions.h:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2249) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2250) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2250 (nnabla_c_runtime: free_log_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2250) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_8b337257f9077ac3"></a>
## `free_matrix_diag_local_context`

Бесплатный локальный context MatrixDiag

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_matrix_diag_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_matrix_diag_local_context`](../ml.lm2#L3252):**

```lm2
ml\nnabla\nnabla_c_runtime\free_matrix_diag_local_context(input_f)
```

**Реализация C:** [matrix_diag.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=ru#line-77)

Источник: [functions.h:2819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2819) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2820) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2820 (nnabla_c_runtime: free_matrix_diag_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2820) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_ce4854e8aef1266e"></a>
## `free_matrix_diag_part_local_context`

Бесплатный локальный context MatrixDiagPart

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_matrix_diag_part_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_matrix_diag_part_local_context`](../ml.lm2#L3258):**

```lm2
ml\nnabla\nnabla_c_runtime\free_matrix_diag_part_local_context(input_f)
```

**Реализация C:** [matrix_diag_part.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=ru#line-77)

Источник: [functions.h:2832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2832) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2833) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2833 (nnabla_c_runtime: free_matrix_diag_part_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2833) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_7a0cb2c764214d2d"></a>
## `free_max_pooling_local_context`

Бесплатный локальный context MaxPooling

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_max_pooling_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_max_pooling_local_context`](../ml.lm2#L3264):**

```lm2
ml\nnabla\nnabla_c_runtime\free_max_pooling_local_context(input_f)
```

**Реализация C:** [max_pooling.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=ru#line-36)

Источник: [functions.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-395) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-396) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:396 (nnabla_c_runtime: free_max_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-396) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_cf18be5fa3d7e2b9"></a>
## `free_maximum2_local_context`

Бесплатный локальный context Maximum2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_maximum2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_maximum2_local_context`](../ml.lm2#L3270):**

```lm2
ml\nnabla\nnabla_c_runtime\free_maximum2_local_context(input_f)
```

**Реализация C:** [maximum2.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=ru#line-53)

Источник: [functions.h:1706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1706) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1707) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1707 (nnabla_c_runtime: free_maximum2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1707) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_be41390369c3d5c2"></a>
## `free_maximum_scalar_local_context`

Свободный локальный context MaximumScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_maximum_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_maximum_scalar_local_context`](../ml.lm2#L3276):**

```lm2
ml\nnabla\nnabla_c_runtime\free_maximum_scalar_local_context(input_f)
```

**Реализация C:** [maximum_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=ru#line-51)

Источник: [functions.h:1744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1744) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1745) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1745 (nnabla_c_runtime: free_maximum_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1745) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_700199c3db683cfc"></a>
## `free_mean_subtraction_local_context`

Свободный локальный context MeanSubtraction

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_mean_subtraction_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_mean_subtraction_local_context`](../ml.lm2#L3282):**

```lm2
ml\nnabla\nnabla_c_runtime\free_mean_subtraction_local_context(input_f)
```

**Реализация C:** [mean_subtraction.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-53)

Источник: [functions.h:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1160) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1161) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1161 (nnabla_c_runtime: free_mean_subtraction_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1161) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_1237832555f3b29c"></a>
## `free_minimum2_local_context`

Освободить local context Minimum2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_minimum2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_minimum2_local_context`](../ml.lm2#L3288):**

```lm2
ml\nnabla\nnabla_c_runtime\free_minimum2_local_context(input_f)
```

**Реализация C:** [minimum2.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=ru#line-53)

Источник: [functions.h:1693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1693) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1694) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1694 (nnabla_c_runtime: free_minimum2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1694) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_839e38b1f7bf17a5"></a>
## `free_minimum_scalar_local_context`

Освободить локальный context MinimumScalar.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_minimum_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_minimum_scalar_local_context`](../ml.lm2#L3294):**

```lm2
ml\nnabla\nnabla_c_runtime\free_minimum_scalar_local_context(input_f)
```

**Реализация C:** [minimum_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=ru#line-51)

Источник: [functions.h:1725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1725) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1726) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1726 (nnabla_c_runtime: free_minimum_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1726) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_dd356a151a973a06"></a>
## `free_mul2_local_context`

Бесплатный локальный context Mul2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_mul2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_mul2_local_context`](../ml.lm2#L3300):**

```lm2
ml\nnabla\nnabla_c_runtime\free_mul2_local_context(input_f)
```

**Реализация C:** [mul2.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=ru#line-74)

Источник: [functions.h:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1487) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1488) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1488 (nnabla_c_runtime: free_mul2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1488) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_880b35d49d99e501"></a>
## `free_mul_scalar_local_context`

Свободный локальный context MulScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_mul_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_mul_scalar_local_context`](../ml.lm2#L3306):**

```lm2
ml\nnabla\nnabla_c_runtime\free_mul_scalar_local_context(input_f)
```

**Реализация C:** [mul_scalar.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=ru#line-69)

Источник: [functions.h:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1578) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1579) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1579 (nnabla_c_runtime: free_mul_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1579) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_94f3c3a568f8127f"></a>
## `free_pad_local_context`

Локальный context Free Pad

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_pad_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_pad_local_context`](../ml.lm2#L3312):**

```lm2
ml\nnabla\nnabla_c_runtime\free_pad_local_context(input_f)
```

**Реализация C:** [pad.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=ru#line-90)

Источник: [functions.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2603) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2604) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2604 (nnabla_c_runtime: free_pad_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2604) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_319ff3bef1fe7167"></a>
## `free_pow2_local_context`

Бесплатный локальный context Pow2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_pow2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_pow2_local_context`](../ml.lm2#L3318):**

```lm2
ml\nnabla\nnabla_c_runtime\free_pow2_local_context(input_f)
```

**Реализация C:** [pow2.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=ru#line-53)

Источник: [functions.h:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1538) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1539) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1539 (nnabla_c_runtime: free_pow2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1539) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_b216e78234a5273e"></a>
## `free_pow_scalar_local_context`

Бесплатный локальный context PowScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_pow_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_pow_scalar_local_context`](../ml.lm2#L3324):**

```lm2
ml\nnabla\nnabla_c_runtime\free_pow_scalar_local_context(input_f)
```

**Реализация C:** [pow_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=ru#line-51)

Источник: [functions.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1598) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1599) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1599 (nnabla_c_runtime: free_pow_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1599) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_af0b10a3866a2e3e"></a>
## `free_prelu_local_context`

Бесплатный локальный context PReLU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_prelu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_prelu_local_context`](../ml.lm2#L3330):**

```lm2
ml\nnabla\nnabla_c_runtime\free_prelu_local_context(input_f)
```

**Реализация C:** [prelu.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=ru#line-76)

Источник: [functions.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-730) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-731) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:731 (nnabla_c_runtime: free_prelu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-731) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_50a3385bcb5319c5"></a>
## `free_r_div_scalar_local_context`

Бесплатный локальный context RDivScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_r_div_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_r_div_scalar_local_context`](../ml.lm2#L3336):**

```lm2
ml\nnabla\nnabla_c_runtime\free_r_div_scalar_local_context(input_f)
```

**Реализация C:** [r_div_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=ru#line-51)

Источник: [functions.h:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1636) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1637) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1637 (nnabla_c_runtime: free_r_div_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1637) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_a859cc9c441bafff"></a>
## `free_r_pow_scalar_local_context`

Бесплатный локальный context RPowScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_r_pow_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_r_pow_scalar_local_context`](../ml.lm2#L3342):**

```lm2
ml\nnabla\nnabla_c_runtime\free_r_pow_scalar_local_context(input_f)
```

**Реализация C:** [r_pow_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=ru#line-51)

Источник: [functions.h:1655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1655) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1656) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1656 (nnabla_c_runtime: free_r_pow_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1656) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_08fad4a89d68eb14"></a>
## `free_r_sub_scalar_local_context`

Свободный локальный context RSubScalar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_r_sub_scalar_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_r_sub_scalar_local_context`](../ml.lm2#L3348):**

```lm2
ml\nnabla\nnabla_c_runtime\free_r_sub_scalar_local_context(input_f)
```

**Реализация C:** [r_sub_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=ru#line-51)

Источник: [functions.h:1617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1617) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1618) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1618 (nnabla_c_runtime: free_r_sub_scalar_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1618) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_4bfb250ef919b4d7"></a>
## `free_relu_local_context`

Бесплатный локальный context ReLU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_relu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_relu_local_context`](../ml.lm2#L3354):**

```lm2
ml\nnabla\nnabla_c_runtime\free_relu_local_context(input_f)
```

**Реализация C:** [relu.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=ru#line-90)

Источник: [functions.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-575) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-576) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: functions.h:576 (nnabla_c_runtime: free_relu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-576) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_a23c07afc8727176"></a>
## `free_reshape_local_context`

Бесплатное изменение локального context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_reshape_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_reshape_local_context`](../ml.lm2#L3360):**

```lm2
ml\nnabla\nnabla_c_runtime\free_reshape_local_context(input_f)
```

**Реализация C:** [reshape.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=ru#line-83)

Источник: [functions.h:2786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2786) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2787) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2787 (nnabla_c_runtime: free_reshape_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2787) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_bc59c96fa6b796dc"></a>
## `free_round_local_context`

Бесплатный раунд в местном context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_round_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_round_local_context`](../ml.lm2#L3366):**

```lm2
ml\nnabla\nnabla_c_runtime\free_round_local_context(input_f)
```

**Реализация C:** [round.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=ru#line-75)

Источник: [functions.h:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2295) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2296) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2296 (nnabla_c_runtime: free_round_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2296) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_28ed0a7a4c290114"></a>
## `free_selu_local_context`

Бесплатный локальный context SELU

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_selu_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_selu_local_context`](../ml.lm2#L3372):**

```lm2
ml\nnabla\nnabla_c_runtime\free_selu_local_context(input_f)
```

**Реализация C:** [selu.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=ru#line-40)

Источник: [functions.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-672) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-673) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:673 (nnabla_c_runtime: free_selu_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-673) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_2c523d04c5c03512"></a>
## `free_shift_local_context`

Местный context Free Shift

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_shift_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_shift_local_context`](../ml.lm2#L3378):**

```lm2
ml\nnabla\nnabla_c_runtime\free_shift_local_context(input_f)
```

**Реализация C:** [shift.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=ru#line-102)

Источник: [functions.h:2744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2744) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2745) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2745 (nnabla_c_runtime: free_shift_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2745) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_d02eb93e3da8ffd8"></a>
## `free_sigmoid_local_context`

Свободный локальный context сигмовидной кишки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_sigmoid_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_sigmoid_local_context`](../ml.lm2#L3384):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sigmoid_local_context(input_f)
```

**Реализация C:** [sigmoid.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=ru#line-78)

Источник: [functions.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-530) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-531) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:531 (nnabla_c_runtime: free_sigmoid_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-531) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_bda6fc2c0b3374dd"></a>
## `free_sign_local_context`

Бесплатный знак в местном context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_sign_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_sign_local_context`](../ml.lm2#L3390):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sign_local_context(input_f)
```

**Реализация C:** [sign.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=ru#line-40)

Источник: [functions.h:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1680) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1681) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1681 (nnabla_c_runtime: free_sign_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1681) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_2d48eaa9a8a26d7b"></a>
## `free_slice_local_context`

Локальный context Free Slice

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_slice_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_slice_local_context`](../ml.lm2#L3396):**

```lm2
ml\nnabla\nnabla_c_runtime\free_slice_local_context(input_f)
```

**Реализация C:** [slice.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=ru#line-94)

Источник: [functions.h:2574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2574) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2575) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2575 (nnabla_c_runtime: free_slice_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2575) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_86062892295d5564"></a>
## `free_softmax_local_context`

Бесплатный локальный context Softmax

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_softmax_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_softmax_local_context`](../ml.lm2#L3402):**

```lm2
ml\nnabla\nnabla_c_runtime\free_softmax_local_context(input_f)
```

**Реализация C:** [softmax.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=ru#line-73)

Источник: [functions.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-614) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-615) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:615 (nnabla_c_runtime: free_softmax_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-615) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_894a4b745a7b23c4"></a>
## `free_split_local_context`

Свободный локальный context Сплита

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_split_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_split_local_context`](../ml.lm2#L3408):**

```lm2
ml\nnabla\nnabla_c_runtime\free_split_local_context(input_f)
```

**Реализация C:** [split.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=ru#line-73)

Источник: [functions.h:2534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2534) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2535) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2535 (nnabla_c_runtime: free_split_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2535) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_b8f18d0f0f8e3606"></a>
## `free_stack_local_context`

Локальный context бесплатного stack

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_stack_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_stack_local_context`](../ml.lm2#L3414):**

```lm2
ml\nnabla\nnabla_c_runtime\free_stack_local_context(input_f)
```

**Реализация C:** [stack.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=ru#line-70)

Источник: [functions.h:2553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2553) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2554) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2554 (nnabla_c_runtime: free_stack_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2554) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_e34038c0f71440c6"></a>
## `free_sub2_local_context`

Бесплатный локальный context Sub2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_sub2_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_sub2_local_context`](../ml.lm2#L3420):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sub2_local_context(input_f)
```

**Реализация C:** [sub2.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=ru#line-74)

Источник: [functions.h:1468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1468) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1469) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1469 (nnabla_c_runtime: free_sub2_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1469) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_7ef1d0dfc98b3224"></a>
## `free_sum_local_context`

Свободная сумма в местном context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_sum_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_sum_local_context`](../ml.lm2#L3426):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sum_local_context(input_f)
```

**Реализация C:** [sum.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=ru#line-76)

Источник: [functions.h:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1219) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1220) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:1220 (nnabla_c_runtime: free_sum_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-1220) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_7742a0cef16ba174"></a>
## `free_sum_pooling_local_context`

Бесплатный локальный context SumPooling

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_sum_pooling_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_sum_pooling_local_context`](../ml.lm2#L3432):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sum_pooling_local_context(input_f)
```

**Реализация C:** [sum_pooling.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=ru#line-35)

Источник: [functions.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-456) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-457) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:457 (nnabla_c_runtime: free_sum_pooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-457) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_6b507c0e0df03c51"></a>
## `free_swish_local_context`

Бесплатный местный context Swish

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_swish_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_swish_local_context`](../ml.lm2#L3438):**

```lm2
ml\nnabla\nnabla_c_runtime\free_swish_local_context(input_f)
```

**Реализация C:** [swish.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=ru#line-77)

Источник: [functions.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-543) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-544) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:544 (nnabla_c_runtime: free_swish_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-544) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_7da2eec1b6672d88"></a>
## `free_tanh_local_context`

Свободный местный context Таня

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_tanh_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_tanh_local_context`](../ml.lm2#L3444):**

```lm2
ml\nnabla\nnabla_c_runtime\free_tanh_local_context(input_f)
```

**Реализация C:** [tanh.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=ru#line-72)

Источник: [functions.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-556) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-557) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:557 (nnabla_c_runtime: free_tanh_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-557) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_748c575bd0a6336b"></a>
## `free_transpose_local_context`

Свободное транспонирование локального context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_transpose_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_transpose_local_context`](../ml.lm2#L3450):**

```lm2
ml\nnabla\nnabla_c_runtime\free_transpose_local_context(input_f)
```

**Реализация C:** [transpose.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=ru#line-92)

Источник: [functions.h:2622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2622) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:2623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2623) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:2623 (nnabla_c_runtime: free_transpose_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-2623) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_399f79d4e4e2fe49"></a>
## `free_unpooling_local_context`

Бесплатное удаление локального context

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_unpooling_local_context ( rt_function_t * f )
```

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_unpooling_local_context`](../ml.lm2#L3456):**

```lm2
ml\nnabla\nnabla_c_runtime\free_unpooling_local_context(input_f)
```

**Реализация C:** [unpooling.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=ru#line-87)

Источник: [functions.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-476) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340) · [functions.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-477) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: functions.h:477 (nnabla_c_runtime: free_unpooling_local_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Ffunctions.h&lang=ru#line-477) · [Адаптер LMX: ml.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2340)


<a id="method-capi_8c3c01553218f5c2"></a>
## `lmx_nnabla_initialize_nnb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | Контекст среды NNabla для инициализации проверенными записями модели. † |
| `data` | `@` | Байты сериализованной модели NNB для проверки совместимости формата и инициализации среды. † |
| `size` | `size_t` | Доступный размер сериализованной модели NNB в байтах. † |

**Тип результата LMX:** `int`.

```c
int lmx_nnabla_initialize_nnb ( rt_context_pointer context , void * data , size_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_nnabla_initialize_nnb`](../ml.lm2#L2132):**

```lm2
ml\nnabla\nnabla_c_runtime\lmx_nnabla_initialize_nnb(input_context input_data input_size)
```

**Реализация C:** [nnb_checked.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fsrc%2Fnnb_checked.c&lang=ru#line-126)

Источник: [lmx_nnabla_nnb.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Finclude%2Flmx_nnabla_nnb.h&lang=ru#line-27) · [Адаптер LMX: ml.lm2:2122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2122)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime](https://github.com/sony/nnabla-c-runtime)


<a id="method-capi_bf6ef0a2670a7b10"></a>
## `lmx_nnabla_validate_nnb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Байты сериализованной модели NNB для проверки совместимости формата и инициализации среды. † |
| `size` | `size_t` | Доступный размер сериализованной модели NNB в байтах. † |

**Тип результата LMX:** `int`.

```c
int lmx_nnabla_validate_nnb ( const void * data , size_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_nnabla_validate_nnb`](../ml.lm2#L2101):**

```lm2
ml\nnabla\nnabla_c_runtime\lmx_nnabla_validate_nnb(input_data input_size)
```

**Реализация C:** [nnb_checked.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fsrc%2Fnnb_checked.c&lang=ru#line-65)

Источник: [lmx_nnabla_nnb.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Finclude%2Flmx_nnabla_nnb.h&lang=ru#line-26) · [Адаптер LMX: ml.lm2:2093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2093)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime](https://github.com/sony/nnabla-c-runtime)


<a id="method-capi_0cbb6064365e6d3c"></a>
## `rt_add_callback`

Добавьте callback в context времени выполнения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `type` | `nn_function_type_t` | [in] |
| `allocate_local_context` | `lmx_nnabla_rt_add_callback_allocate_local_context_callback` | [in] |

**Тип результата LMX:** `rt_return_value_t`.

```c
rt_return_value_t rt_add_callback ( rt_context_pointer context , nn_function_type_t type , rt_return_value_t ( * allocate_local_context ) ( nn_network_t * net , void * function_context ) )
```

**Результат:** `rt_return_value_t`

**Форма вызова [`rt_add_callback`](../ml.lm2#L2117):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_add_callback(input_context input_type input_allocate_local_context)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-44) · [nnabla_c_runtime/src/runtime/runtime.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-74)

Источник: [runtime.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-159) · [Адаптер LMX: ml.lm2:2106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2106) · [runtime.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-164) · [Адаптер LMX: ml.lm2:2106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2106)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:164 (nnabla_c_runtime: rt_add_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-164) · [Адаптер LMX: ml.lm2:2106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2106)


<a id="method-capi_a053ee6d3dfef8cb"></a>
## `rt_allocate_context`

Создайте context времени выполнения. В этой function выделяется только context времени выполнения. Вы должны инициализировать context с помощью `rt_initialize_context`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@rt_context_pointer` | [out] pointer на созданный context. Его необходимо освободить с помощью @ref rt_free_context(). |

**Тип результата LMX:** `rt_return_value_t`.

```c
rt_return_value_t rt_allocate_context ( rt_context_pointer * context )
```

**Результат:** `rt_return_value_t`

**Форма вызова [`rt_allocate_context`](../ml.lm2#L2328):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_allocate_context(input_context)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-30) · [nnabla_c_runtime/src/runtime/runtime.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-30)

Источник: [runtime.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-151) · [Адаптер LMX: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2320) · [runtime.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-157) · [Адаптер LMX: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2320)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:157 (nnabla_c_runtime: rt_allocate_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-157) · [Адаптер LMX: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2320)


<a id="method-capi_32da5c15bfc12106"></a>
## `rt_c_runtime_version`

вернуть string версии среды выполнения c

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * const rt_c_runtime_version ( void )
```

**Нативный результат:** `const char * const`.

**Форма вызова [`rt_c_runtime_version`](../ml.lm2#L2294):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_c_runtime_version()
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-237) · [nnabla_c_runtime/src/runtime/runtime.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-399)

Источник: [runtime.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-316) · [Адаптер LMX: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2288) · [runtime.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-317) · [Адаптер LMX: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2288)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:317 (nnabla_c_runtime: rt_c_runtime_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-317) · [Адаптер LMX: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2288)


<a id="method-capi_6fd75676788467ad"></a>
## `rt_forward`

Выполнить упреждающий расчет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |

**Тип результата LMX:** `rt_return_value_t`.

```c
rt_return_value_t rt_forward ( rt_context_pointer context )
```

**Результат:** `rt_return_value_t`

**Форма вызова [`rt_forward`](../ml.lm2#L3496):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_forward(input_context)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-226) · [nnabla_c_runtime/src/runtime/runtime.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-373)

Источник: [runtime.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-292) · [Адаптер LMX: ml.lm2:3489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3489) · [runtime.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-295) · [Адаптер LMX: ml.lm2:3489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3489)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:295 (nnabla_c_runtime: rt_forward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-295) · [Адаптер LMX: ml.lm2:3489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3489)


<a id="method-capi_abc7864c9fbe511f"></a>
## `rt_free_context`

Свободный context.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@rt_context_pointer` | [in] |

**Тип результата LMX:** `rt_return_value_t`.

```c
rt_return_value_t rt_free_context ( rt_context_pointer * context )
```

**Результат:** `rt_return_value_t`

**Форма вызова [`rt_free_context`](../ml.lm2#L2335):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_free_context(input_context)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-161) · [nnabla_c_runtime/src/runtime/runtime.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-248)

Источник: [runtime.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-205) · [Адаптер LMX: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2320) · [runtime.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2320)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:208 (nnabla_c_runtime: rt_free_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2320)


<a id="method-capi_995b1cfa76d1d63b"></a>
## `rt_initialize_context`

Инициализируйте context времени выполнения с помощью анализа `nn_network_t`. Инициализируйте все function в context и подготовьте прямой расчет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [out] pointer на созданный context. Его необходимо освободить с помощью @ref rt_free_context(). |
| `network` | `@nn_network_t` | [in] |

**Тип результата LMX:** `rt_return_value_t`.

```c
rt_return_value_t rt_initialize_context ( rt_context_pointer context , nn_network_t * network )
```

**Результат:** `rt_return_value_t`

**Форма вызова [`rt_initialize_context`](../ml.lm2#L2147):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_initialize_context(input_context input_network)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Правило выбора callback.

skinparam monochrome true
start

if (impl <= NN_END_OF_SYSTEM_DEFINED_FUNCTION_IMPLEMENT) then (yes)
if (Found callback->type is same as func->type) then (yes)
:Call user defined allocator;
if (return value == RT_RET_FUNCTION_MATCH) then (yes)
stop
else (no)
:Call default allocator;
stop
endif
else (no)
:Call default allocator;
stop
endif
else (no)
:Call default allocator;
stop
endif

</details>

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-61) · [nnabla_c_runtime/src/runtime/runtime.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-104)

Источник: [runtime.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-169) · [Адаптер LMX: ml.lm2:2137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2137) · [runtime.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-202) · [Адаптер LMX: ml.lm2:2137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2137)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:202 (nnabla_c_runtime: rt_initialize_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-202) · [Адаптер LMX: ml.lm2:2137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2137)


<a id="method-capi_2808dfbd7aa994bd"></a>
## `rt_input_buffer`

Получить input buffer по индексному примечанию: эту function можно использовать в целях отладки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `@`.

```c
void * rt_input_buffer ( rt_context_pointer context , size_t index )
```

**Результат:** pointer

**Форма вызова [`rt_input_buffer`](../ml.lm2#L2198):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_buffer(input_context input_index)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-215) · [nnabla_c_runtime/src/runtime/runtime.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-318)

Источник: [runtime.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-235) · [Адаптер LMX: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2189) · [runtime.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-240) · [Адаптер LMX: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2189)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:240 (nnabla_c_runtime: rt_input_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-240) · [Адаптер LMX: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2189)


<a id="method-capi_04972c92424587f8"></a>
## `rt_input_dimension`

Получить измерение входных данных по index

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_input_dimension ( rt_context_pointer context , size_t index )
```

**Результат:** Размер размера

**Форма вызова [`rt_input_dimension`](../ml.lm2#L2161):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_dimension(input_context input_index)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-211) · [nnabla_c_runtime/src/runtime/runtime.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-307)

Источник: [runtime.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-221) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152) · [runtime.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-225) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:225 (nnabla_c_runtime: rt_input_dimension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-225) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152)


<a id="method-capi_f458dc82f69b2b94"></a>
## `rt_input_shape`

Размер формы shape_index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |
| `shape_index` | `size_t` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_input_shape ( rt_context_pointer context , size_t index , size_t shape_index )
```

**Результат:** Размер

**Форма вызова [`rt_input_shape`](../ml.lm2#L2245):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_shape(input_context input_index input_shape_index)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-213) · [nnabla_c_runtime/src/runtime/runtime.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-312)

Источник: [runtime.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-227) · [Адаптер LMX: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2234) · [runtime.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-232) · [Адаптер LMX: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2234)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:232 (nnabla_c_runtime: rt_input_shape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-232) · [Адаптер LMX: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2234)


<a id="method-capi_8687f6f531099ef7"></a>
## `rt_input_size`

Размер входных данных по index

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_input_size ( rt_context_pointer context , size_t index )
```

**Результат:** Размер данных

**Форма вызова [`rt_input_size`](../ml.lm2#L2169):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_size(input_context input_index)
```

<a id="worked-capi_8687f6f531099ef7"></a>
**Пример на LMX · `rt_input_size`**

Сравним результат `rt_input_size` с порогом 16, включая саму границу.

```lm2
int: measured := ml\nnabla\nnabla_c_runtime\rt_input_size(context index)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-209) · [nnabla_c_runtime/src/runtime/runtime.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-293)

Источник: [runtime.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-215) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152) · [runtime.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-219) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:219 (nnabla_c_runtime: rt_input_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-219) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152)


<a id="method-capi_b5bcd6010ee364d7"></a>
## `rt_input_variable`

Получить описание входной переменной по index. Эта function получает описание переменной, такое как datatype, положение с плавающей запятой (например, 0.5 означает fp = 1) и т. д. Примечание. Эту function можно использовать в целях отладки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `@nn_variable_t`.

```c
nn_variable_t * rt_input_variable ( rt_context_pointer context , size_t index )
```

**Результат:** pointer на описание переменной.

**Форма вызова [`rt_input_variable`](../ml.lm2#L2220):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_variable(input_context input_index)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-224) · [nnabla_c_runtime/src/runtime/runtime.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-357)

Источник: [runtime.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-274) · [Адаптер LMX: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2210) · [runtime.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-281) · [Адаптер LMX: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2210)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:281 (nnabla_c_runtime: rt_input_variable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-281) · [Адаптер LMX: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2210)


<a id="method-capi_13c3614275336dfe"></a>
## `rt_nnabla_version`

вернуть string версии nnabla

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * const rt_nnabla_version ( void )
```

**Нативный результат:** `const char * const`.

**Форма вызова [`rt_nnabla_version`](../ml.lm2#L2300):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnabla_version()
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-236) · [nnabla_c_runtime/src/runtime/runtime.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-397)

Источник: [runtime.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-313) · [Адаптер LMX: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2288) · [runtime.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-314) · [Адаптер LMX: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2288)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:314 (nnabla_c_runtime: rt_nnabla_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-314) · [Адаптер LMX: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2288)


<a id="method-capi_bc04d706a56fdb1a"></a>
## `rt_nnb_revision`

вернуть редакцию nnb

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * const rt_nnb_revision ( void )
```

**Нативный результат:** `const char * const`.

**Форма вызова [`rt_nnb_revision`](../ml.lm2#L2306):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnb_revision()
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-242) · [nnabla_c_runtime/src/runtime/runtime.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-403)

Источник: [runtime.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-322) · [Адаптер LMX: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2288) · [runtime.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-323) · [Адаптер LMX: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2288)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:323 (nnabla_c_runtime: rt_nnb_revision)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-323) · [Адаптер LMX: ml.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2288)


<a id="method-capi_ba13fbc7a4db6d45"></a>
## `rt_nnb_version`

вернуть номер версии nnb

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: int`.

```c
const int rt_nnb_version ( void )
```

**Нативный результат:** `const int`.

**Пример LMX:**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnb_version()
```

Ожидаемый результат — `3`.

**Форма вызова [`rt_nnb_version`](../ml.lm2#L2315):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnb_version()
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-238) · [nnabla_c_runtime/src/runtime/runtime.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-401)

Источник: [runtime.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-319) · [Адаптер LMX: ml.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2309) · [runtime.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-320) · [Адаптер LMX: ml.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2309)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:320 (nnabla_c_runtime: rt_nnb_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-320) · [Адаптер LMX: ml.lm2:2309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2309)


<a id="method-capi_94f0e8bd75b127bf"></a>
## `rt_num_of_input`

Получить количество сетевых входов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_num_of_input ( rt_context_pointer context )
```

**Результат:** Количество входов

**Форма вызова [`rt_num_of_input`](../ml.lm2#L3478):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_num_of_input(input_context)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-207) · [nnabla_c_runtime/src/runtime/runtime.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-289)

Источник: [runtime.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-210) · [Адаптер LMX: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3471) · [runtime.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-213) · [Адаптер LMX: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3471)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:213 (nnabla_c_runtime: rt_num_of_input)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-213) · [Адаптер LMX: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3471)


<a id="method-capi_26cec71d738841ee"></a>
## `rt_num_of_output`

Получить количество сетевых выходов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_num_of_output ( rt_context_pointer context )
```

**Результат:** Количество выходов

**Форма вызова [`rt_num_of_output`](../ml.lm2#L3485):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_num_of_output(input_context)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-208) · [nnabla_c_runtime/src/runtime/runtime.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-323)

Источник: [runtime.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-242) · [Адаптер LMX: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3471) · [runtime.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-245) · [Адаптер LMX: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3471)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:245 (nnabla_c_runtime: rt_num_of_output)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-245) · [Адаптер LMX: ml.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3471)


<a id="method-capi_971e85d3d56dbe3c"></a>
## `rt_output_buffer`

Получить output buffer в индексном примечании: эту function можно использовать в целях отладки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `@`.

```c
void * rt_output_buffer ( rt_context_pointer context , size_t index )
```

**Результат:** pointer

**Форма вызова [`rt_output_buffer`](../ml.lm2#L2206):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_buffer(input_context input_index)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-216) · [nnabla_c_runtime/src/runtime/runtime.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-352)

Источник: [runtime.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-267) · [Адаптер LMX: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2189) · [runtime.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-272) · [Адаптер LMX: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2189)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:272 (nnabla_c_runtime: rt_output_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-272) · [Адаптер LMX: ml.lm2:2189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2189)


<a id="method-capi_a987b954dca43e9b"></a>
## `rt_output_dimension`

Получить измерение выходных данных по index

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_output_dimension ( rt_context_pointer context , size_t index )
```

**Результат:** Размер размера

**Форма вызова [`rt_output_dimension`](../ml.lm2#L2177):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_dimension(input_context input_index)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-212) · [nnabla_c_runtime/src/runtime/runtime.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-341)

Источник: [runtime.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-253) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152) · [runtime.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-257) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:257 (nnabla_c_runtime: rt_output_dimension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-257) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152)


<a id="method-capi_833c153b1de6df78"></a>
## `rt_output_shape`

Размер формы shape_index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |
| `shape_index` | `size_t` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_output_shape ( rt_context_pointer context , size_t index , size_t shape_index )
```

**Результат:** Размер

**Форма вызова [`rt_output_shape`](../ml.lm2#L2254):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_shape(input_context input_index input_shape_index)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-214) · [nnabla_c_runtime/src/runtime/runtime.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-346)

Источник: [runtime.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-259) · [Адаптер LMX: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2234) · [runtime.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-264) · [Адаптер LMX: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2234)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:264 (nnabla_c_runtime: rt_output_shape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-264) · [Адаптер LMX: ml.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2234)


<a id="method-capi_28f5bf46de8a0dfb"></a>
## `rt_output_size`

Размер выходных данных по index

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_output_size ( rt_context_pointer context , size_t index )
```

**Результат:** Размер данных

**Форма вызова [`rt_output_size`](../ml.lm2#L2185):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_size(input_context input_index)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-210) · [nnabla_c_runtime/src/runtime/runtime.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-327)

Источник: [runtime.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-247) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152) · [runtime.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-251) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:251 (nnabla_c_runtime: rt_output_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-251) · [Адаптер LMX: ml.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2152)


<a id="method-capi_ca20214b674c778e"></a>
## `rt_output_variable`

Получить описание выходной переменной по index. Эта function получает описание переменной, такое как datatype, положение с плавающей запятой (например, 0.5 означает fp=1) и т. д. Примечание. Эту function можно использовать в целях отладки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `@nn_variable_t`.

```c
nn_variable_t * rt_output_variable ( rt_context_pointer context , size_t index )
```

**Результат:** pointer на описание переменной.

**Форма вызова [`rt_output_variable`](../ml.lm2#L2229):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_variable(input_context input_index)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-225) · [nnabla_c_runtime/src/runtime/runtime.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-365)

Источник: [runtime.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-283) · [Адаптер LMX: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2210) · [runtime.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-290) · [Адаптер LMX: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2210)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:290 (nnabla_c_runtime: rt_output_variable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-290) · [Адаптер LMX: ml.lm2:2210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2210)


<a id="method-capi_8553347ed4ad0f7f"></a>
## `rt_set_free`

Пользователь устанавливает свободную функцию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `user_free` | `lmx_nnabla_rt_set_free_user_free_callback` | [in] |

```c
void rt_set_free ( void ( * user_free ) ( void * ptr ) )
```

**Нативный результат:** `void`.

**Форма вызова [`rt_set_free`](../ml.lm2#L2028):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_free(input_user_free)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-42) · [nnabla_c_runtime/src/runtime/runtime.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-66)

Источник: [runtime.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-309) · [Адаптер LMX: ml.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2023) · [runtime.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-311) · [Адаптер LMX: ml.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2023)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:311 (nnabla_c_runtime: rt_set_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-311) · [Адаптер LMX: ml.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2023)


<a id="method-capi_c43222506a7d1d2f"></a>
## `rt_set_malloc`

пользователь установил функцию malloc.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `user_malloc` | `lmx_nnabla_rt_set_malloc_user_malloc_callback` | [in] |

```c
void rt_set_malloc ( void * ( * user_malloc ) ( size_t size ) )
```

**Нативный результат:** `void`.

**Форма вызова [`rt_set_malloc`](../ml.lm2#L2048):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_malloc(input_user_malloc)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-41) · [nnabla_c_runtime/src/runtime/runtime.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-58)

Источник: [runtime.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-305) · [Адаптер LMX: ml.lm2:2043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2043) · [runtime.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-307) · [Адаптер LMX: ml.lm2:2043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2043)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:307 (nnabla_c_runtime: rt_set_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-307) · [Адаптер LMX: ml.lm2:2043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2043)


<a id="method-capi_d6bb4ddce729a7a3"></a>
## `rt_set_variable_free`

пользовательская переменная, свободная функция.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `user_free` | `lmx_nnabla_rt_set_variable_free_user_free_callback` | [in] |

```c
void rt_set_variable_free ( void ( * user_free ) ( void * ptr ) )
```

**Нативный результат:** `void`.

**Форма вызова [`rt_set_variable_free`](../ml.lm2#L2068):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_variable_free(input_user_free)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-40) · [nnabla_c_runtime/src/runtime/runtime.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-50)

Источник: [runtime.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-301) · [Адаптер LMX: ml.lm2:2063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2063) · [runtime.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-303) · [Адаптер LMX: ml.lm2:2063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2063)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:303 (nnabla_c_runtime: rt_set_variable_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-303) · [Адаптер LMX: ml.lm2:2063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2063)


<a id="method-capi_dd8fe2de86e79c30"></a>
## `rt_set_variable_malloc`

Пользователь устанавливает переменную malloc func.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `user_malloc` | `lmx_nnabla_rt_set_variable_malloc_user_malloc_callback` | [in] |

```c
void rt_set_variable_malloc ( void * ( * user_malloc ) ( size_t size ) )
```

**Нативный результат:** `void`.

**Форма вызова [`rt_set_variable_malloc`](../ml.lm2#L2088):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_variable_malloc(input_user_malloc)
```

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-39) · [nnabla_c_runtime/src/runtime/runtime.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-42)

Источник: [runtime.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-297) · [Адаптер LMX: ml.lm2:2083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2083) · [runtime.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-299) · [Адаптер LMX: ml.lm2:2083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2083)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: runtime.h:299 (nnabla_c_runtime: rt_set_variable_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Finclude%2Fnnablart%2Fruntime.h&lang=ru#line-299) · [Адаптер LMX: ml.lm2:2083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-2083)
