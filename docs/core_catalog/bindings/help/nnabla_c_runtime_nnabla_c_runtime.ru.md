# nnabla_c_runtime:nnabla_c_runtime — справка по методам

Закреплённая версия исходников: `v1.38.0 (release tag); shipped NNabla header 1.34.0.dev1; C runtime 1.2.0.dev1_c1; NNB 2–3; compiled API level 44`. Лицензия: Apache-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_5053ff09decb8782"></a>
## `allocate_abs_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_abs_local_context ( rt_function_t * f )
```

@}

пресс

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_abs_local_context`](../ml.lm2#L2358):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_abs_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [abs.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=ru#line-39)

Источник: [abs.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/abs.c#L38) · [functions.h:2215](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2215) · [functions.h:2221](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2221)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_abs_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2221)


<a id="method-capi_9ec1a82c1083b50d"></a>
## `allocate_add2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_add2_local_context ( rt_function_t * f )
```

Выделить локальный context Add2

Add2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_add2_local_context`](../ml.lm2#L2364):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_add2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [add2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=ru#line-28)

Источник: [add2.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/add2.c#L27) · [functions.h:1414](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1414) · [functions.h:1415](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1415)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_add2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1415)


<a id="method-capi_3d0e2bc3ff24ae3e"></a>
## `allocate_add_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_add_scalar_local_context ( rt_function_t * f )
```

Выделить локальный context AddScalar

AddScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_add_scalar_local_context`](../ml.lm2#L2370):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_add_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [add_scalar.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=ru#line-29)

Источник: [add_scalar.c:28](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/add_scalar.c#L28) · [functions.h:1555](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1555) · [functions.h:1556](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1556)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_add_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1556)


<a id="method-capi_2c27f6f45e1ca536"></a>
## `allocate_affine_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_affine_local_context ( rt_function_t * f )
```

Выделить аффинный локальный context

Аффинный

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_affine_local_context`](../ml.lm2#L2376):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_affine_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [affine.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=ru#line-27)

Источник: [affine.c:26](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/neural_network/affine/affine.c#L26) · [functions.h:106](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L106) · [functions.h:107](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L107)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L107)


<a id="method-capi_94cb100905f18b80"></a>
## `allocate_average_pooling_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_average_pooling_local_context ( rt_function_t * f )
```

Выделить локальный context AveragePooling

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_average_pooling_local_context`](../ml.lm2#L2382):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_average_pooling_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [average_pooling.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=ru#line-22)

Источник: [functions.h:416](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L416) · [functions.h:417](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L417)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_average_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L417)


<a id="method-capi_2e6de29dee3316fc"></a>
## `allocate_batch_matmul_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_batch_matmul_local_context ( rt_function_t * f )
```

Выделить локальный context BatchMatmul

BatchMatmul

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_batch_matmul_local_context`](../ml.lm2#L2388):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_batch_matmul_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [batch_matmul.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=ru#line-48)

Источник: [batch_matmul.c:47](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/batch_matmul.c#L47) · [functions.h:2279](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2279) · [functions.h:2280](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2280)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_batch_matmul_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2280)


<a id="method-capi_fa6fb2d6c48d434e"></a>
## `allocate_batch_normalization_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_batch_normalization_local_context ( rt_function_t * f )
```

Выделить локальный context BatchNormalization

BatchNormalization

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_batch_normalization_local_context`](../ml.lm2#L2394):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_batch_normalization_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [batch_normalization.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=ru#line-38)

Источник: [batch_normalization.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/normalization/batch_normalization.c#L36) · [functions.h:924](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L924) · [functions.h:926](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L926)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_batch_normalization_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L926)


<a id="method-capi_1ee0eaf67601c714"></a>
## `allocate_binary_connect_affine_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_connect_affine_local_context ( rt_function_t * f )
```

Выделить локальный context BinaryConnectAffine

BinaryConnectAffine

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_connect_affine_local_context`](../ml.lm2#L2400):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_connect_affine_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_connect_affine.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=ru#line-26)

Источник: [binary_connect_affine.c:24](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_connect_affine.c#L24) · [functions.h:3966](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3966) · [functions.h:3968](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3968)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_binary_connect_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3968)


<a id="method-capi_e2e3bb43d74776db"></a>
## `allocate_binary_connect_convolution_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_connect_convolution_local_context ( rt_function_t * f )
```

Выделить локальный context BinaryConnectConvolution

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_connect_convolution_local_context`](../ml.lm2#L2406):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_connect_convolution_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_connect_convolution.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=ru#line-29)

Источник: [functions.h:3991](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3991) · [functions.h:3993](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3993)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_binary_connect_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3993)


<a id="method-capi_19fb4dcc0e3a0dda"></a>
## `allocate_binary_sigmoid_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_sigmoid_local_context ( rt_function_t * f )
```

@}

@}

/////////////////////////////////////////////////////////////////////////////

BinarySigmoid

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_sigmoid_local_context`](../ml.lm2#L2412):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_sigmoid_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_sigmoid.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=ru#line-36)

Источник: [binary_sigmoid.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_sigmoid.c#L35) · [functions.h:3922](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3922) · [functions.h:3934](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3934)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_binary_sigmoid_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3934)


<a id="method-capi_c84735183e4303a9"></a>
## `allocate_binary_tanh_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_tanh_local_context ( rt_function_t * f )
```

@}

BinaryTanh

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_tanh_local_context`](../ml.lm2#L2418):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_tanh_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_tanh.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=ru#line-36)

Источник: [binary_tanh.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_tanh.c#L35) · [functions.h:3941](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3941) · [functions.h:3947](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3947)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_binary_tanh_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3947)


<a id="method-capi_9b1aee2d1821ef7f"></a>
## `allocate_binary_weight_affine_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_weight_affine_local_context ( rt_function_t * f )
```

Выделить локальный context BinaryWeightAffine

BinaryWeightAffine

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_weight_affine_local_context`](../ml.lm2#L2424):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_weight_affine_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_weight_affine.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=ru#line-27)

Источник: [binary_weight_affine.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/quantization/binary_weight_affine.c#L25) · [functions.h:4013](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4013) · [functions.h:4015](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4015)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_binary_weight_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4015)


<a id="method-capi_da2acd6ad9615584"></a>
## `allocate_binary_weight_convolution_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_binary_weight_convolution_local_context ( rt_function_t * f )
```

Выделить локальный context BinaryWeightConvolution

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_binary_weight_convolution_local_context`](../ml.lm2#L2430):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_binary_weight_convolution_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_weight_convolution.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=ru#line-29)

Источник: [functions.h:4038](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4038) · [functions.h:4040](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4040)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_binary_weight_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4040)


<a id="method-capi_27736f5621e9abb5"></a>
## `allocate_celu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_celu_local_context ( rt_function_t * f )
```

Выделить локальный context CELU

CELU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_celu_local_context`](../ml.lm2#L2436):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_celu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [celu.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-39)

Источник: [celu.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/celu.c#L38) · [functions.h:708](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L708) · [functions.h:709](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L709)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_celu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L709)


<a id="method-capi_93d71af56bc1c8e4"></a>
## `allocate_concatenate_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_concatenate_local_context ( rt_function_t * f )
```

Выделить объединение локального context

Объединить

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_concatenate_local_context`](../ml.lm2#L2442):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_concatenate_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [concatenate.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=ru#line-39)

Источник: [concatenate.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/concatenate.c#L38) · [functions.h:2512](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2512) · [functions.h:2513](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2513)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_concatenate_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2513)


<a id="method-capi_c801c84e1c7dd0a9"></a>
## `allocate_convolution_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_convolution_local_context ( rt_function_t * f )
```

Выделить локальный context свертки

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_convolution_local_context`](../ml.lm2#L2448):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_convolution_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/convolution.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-35) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/convolution.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-35)

Источник: [functions.h:204](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L204) · [functions.h:205](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L205)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L205)


<a id="method-capi_776cd883c107ccb1"></a>
## `allocate_crelu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_crelu_local_context ( rt_function_t * f )
```

Выделить локальный context CReLU

CReLU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_crelu_local_context`](../ml.lm2#L2454):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_crelu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [crelu.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-39)

Источник: [crelu.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/crelu.c#L38) · [functions.h:688](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L688) · [functions.h:689](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L689)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: allocate_crelu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L689)


<a id="method-capi_d3a6651e9f76a17c"></a>
## `allocate_deconvolution_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_deconvolution_local_context ( rt_function_t * f )
```

Выделить локальный context деконволюции

Деконволюция

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_deconvolution_local_context`](../ml.lm2#L2460):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_deconvolution_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deconvolution.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=ru#line-52)

Источник: [deconvolution.c:51](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/neural_network/deconvolution.c#L51) · [functions.h:303](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L303) · [functions.h:304](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L304)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_deconvolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L304)


<a id="method-capi_b6599fcf28bc6a07"></a>
## `allocate_depthwise_convolution_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_depthwise_convolution_local_context ( rt_function_t * f )
```

Выделить локальный context DepthwiseConvolution

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_depthwise_convolution_local_context`](../ml.lm2#L2466):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_depthwise_convolution_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-27) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-25)

Источник: [functions.h:277](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L277) · [functions.h:279](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L279)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_depthwise_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L279)


<a id="method-capi_dd05833c327893a0"></a>
## `allocate_div2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_div2_local_context ( rt_function_t * f )
```

Выделить локальный context Div2

Div2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_div2_local_context`](../ml.lm2#L2472):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_div2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [div2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=ru#line-28)

Источник: [div2.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/div2.c#L27) · [functions.h:1516](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1516) · [functions.h:1517](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1517)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_div2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1517)


<a id="method-capi_aa03fb2f4583d043"></a>
## `allocate_dropout_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_dropout_local_context ( rt_function_t * f )
```

Выделить локальный context Dropout

Отсев

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_dropout_local_context`](../ml.lm2#L2478):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_dropout_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dropout.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=ru#line-34)

Источник: [dropout.c:33](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/stochasticity/dropout.c#L33) · [functions.h:3347](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3347) · [functions.h:3348](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3348)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_dropout_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3348)


<a id="method-capi_6931f941e795126e"></a>
## `allocate_elu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_elu_local_context ( rt_function_t * f )
```

Выделить локальный context ELU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_elu_local_context`](../ml.lm2#L2484):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_elu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [elu.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=ru#line-26)

Источник: [functions.h:649](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L649) · [functions.h:650](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L650)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_elu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L650)


<a id="method-capi_435073533d505420"></a>
## `allocate_exp_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_exp_local_context ( rt_function_t * f )
```

@}

Опыт

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_exp_local_context`](../ml.lm2#L2490):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_exp_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [exp.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=ru#line-38)

Источник: [exp.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/exp.c#L37) · [functions.h:2228](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2228) · [functions.h:2234](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2234)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_exp_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2234)


<a id="method-capi_36991db850eabe56"></a>
## `allocate_flip_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_flip_local_context ( rt_function_t * f )
```

Выделить локальный context Flip

Перевернуть

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_flip_local_context`](../ml.lm2#L2496):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_flip_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [flip.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=ru#line-38)

Источник: [flip.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/flip.c#L37) · [functions.h:2714](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2714) · [functions.h:2715](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2715)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_flip_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2715)


<a id="method-capi_392539d46c2ad35a"></a>
## `allocate_identity_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_identity_local_context ( rt_function_t * f )
```

@}

идентичность

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_identity_local_context`](../ml.lm2#L2502):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_identity_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [identity.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=ru#line-35)

Источник: [identity.c:34](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/identity.c#L34) · [functions.h:2254](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2254) · [functions.h:2260](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2260)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_identity_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2260)


<a id="method-capi_9c57e20451a117c5"></a>
## `allocate_leaky_relu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_leaky_relu_local_context ( rt_function_t * f )
```

Выделить локальный context LeakyReLU

LeakyReLU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_leaky_relu_local_context`](../ml.lm2#L2508):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_leaky_relu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [leakyrelu.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=ru#line-28)

Источник: [leakyrelu.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/leakyrelu.c#L27) · [functions.h:592](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L592) · [functions.h:593](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L593)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: allocate_leaky_relu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L593)


<a id="method-capi_fc0494b0ecfa5eb2"></a>
## `allocate_log_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_log_local_context ( rt_function_t * f )
```

@}

Журнал

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_log_local_context`](../ml.lm2#L2514):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_log_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [log.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=ru#line-37)

Источник: [log.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/log.c#L36) · [functions.h:2241](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2241) · [functions.h:2247](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2247)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_log_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2247)


<a id="method-capi_acefa5d7f14cdfc5"></a>
## `allocate_matrix_diag_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_matrix_diag_local_context ( rt_function_t * f )
```

@}

MatrixDiag

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_matrix_diag_local_context`](../ml.lm2#L2520):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_matrix_diag_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matrix_diag.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=ru#line-36)

Источник: [matrix_diag.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/matrix_diag.c#L35) · [functions.h:2811](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2811) · [functions.h:2817](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2817)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_matrix_diag_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2817)


<a id="method-capi_52265642c0302fbe"></a>
## `allocate_matrix_diag_part_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_matrix_diag_part_local_context ( rt_function_t * f )
```

@}

MatrixDiag

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_matrix_diag_part_local_context`](../ml.lm2#L2526):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_matrix_diag_part_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matrix_diag_part.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=ru#line-36)

Источник: [matrix_diag_part.c:35](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/matrix_diag_part.c#L35) · [functions.h:2824](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2824) · [functions.h:2830](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2830)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_matrix_diag_part_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2830)


<a id="method-capi_6219b501b40f60ee"></a>
## `allocate_max_pooling_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_max_pooling_local_context ( rt_function_t * f )
```

Выделить локальный context MaxPooling

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_max_pooling_local_context`](../ml.lm2#L2532):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_max_pooling_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [max_pooling.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=ru#line-25)

Источник: [functions.h:392](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L392) · [functions.h:393](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L393)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_max_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L393)


<a id="method-capi_8b02b6363d60098f"></a>
## `allocate_maximum2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_maximum2_local_context ( rt_function_t * f )
```

@}

Maximum2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_maximum2_local_context`](../ml.lm2#L2538):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_maximum2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [maximum2.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=ru#line-26)

Источник: [maximum2.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/maximum2.c#L25) · [functions.h:1698](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1698) · [functions.h:1704](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1704)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_maximum2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1704)


<a id="method-capi_5518bb03eb4b9013"></a>
## `allocate_maximum_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_maximum_scalar_local_context ( rt_function_t * f )
```

Выделить локальный context MaximumScalar

MaximumScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_maximum_scalar_local_context`](../ml.lm2#L2544):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_maximum_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [maximum_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=ru#line-26)

Источник: [maximum_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/maximum_scalar.c#L25) · [functions.h:1741](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1741) · [functions.h:1742](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1742)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_maximum_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1742)


<a id="method-capi_83381025bcfbee43"></a>
## `allocate_mean_subtraction_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_mean_subtraction_local_context ( rt_function_t * f )
```

Выделить локальный context MeanSubtraction

MeanSubtraction

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_mean_subtraction_local_context`](../ml.lm2#L2550):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_mean_subtraction_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mean_subtraction.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-28)

Источник: [mean_subtraction.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/normalization/mean_subtraction.c#L27) · [functions.h:1157](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1157) · [functions.h:1158](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1158)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_mean_subtraction_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1158)


<a id="method-capi_09ed25762606e064"></a>
## `allocate_minimum2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_minimum2_local_context ( rt_function_t * f )
```

@}

Minimum2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_minimum2_local_context`](../ml.lm2#L2556):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_minimum2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minimum2.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=ru#line-26)

Источник: [minimum2.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/minimum2.c#L25) · [functions.h:1685](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1685) · [functions.h:1691](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1691)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_minimum2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1691)


<a id="method-capi_d6f7942b84dfb584"></a>
## `allocate_minimum_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_minimum_scalar_local_context ( rt_function_t * f )
```

Выделить локальный context MinimumScalar

MinimumScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_minimum_scalar_local_context`](../ml.lm2#L2562):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_minimum_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minimum_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=ru#line-26)

Источник: [minimum_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/minimum_scalar.c#L25) · [functions.h:1722](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1722) · [functions.h:1723](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1723)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_minimum_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1723)


<a id="method-capi_a07566dda4c12aa2"></a>
## `allocate_mul2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_mul2_local_context ( rt_function_t * f )
```

Выделить локальный context Mul2

Mul2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_mul2_local_context`](../ml.lm2#L2568):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_mul2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mul2.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=ru#line-29)

Источник: [mul2.c:28](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/mul2.c#L28) · [functions.h:1484](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1484) · [functions.h:1485](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1485)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_mul2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1485)


<a id="method-capi_123240844b994c0c"></a>
## `allocate_mul_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_mul_scalar_local_context ( rt_function_t * f )
```

Выделить локальный context MulScalar

MulScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_mul_scalar_local_context`](../ml.lm2#L2574):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_mul_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mul_scalar.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=ru#line-28)

Источник: [mul_scalar.c:27](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/mul_scalar.c#L27) · [functions.h:1575](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1575) · [functions.h:1576](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1576)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_mul_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1576)


<a id="method-capi_5494789656642022"></a>
## `allocate_pad_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_pad_local_context ( rt_function_t * f )
```

Выделить локальный context Pad

Подушка

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_pad_local_context`](../ml.lm2#L2580):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_pad_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pad.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=ru#line-40)

Источник: [pad.c:39](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/pad.c#L39) · [functions.h:2600](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2600) · [functions.h:2601](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2601)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_pad_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2601)


<a id="method-capi_1023a08d5cc1ee44"></a>
## `allocate_pow2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_pow2_local_context ( rt_function_t * f )
```

Выделить локальный context Pow2

Pow2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_pow2_local_context`](../ml.lm2#L2586):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_pow2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pow2.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=ru#line-26)

Источник: [pow2.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/pow2.c#L25) · [functions.h:1535](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1535) · [functions.h:1536](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1536)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_pow2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1536)


<a id="method-capi_3198bc7f2fe9668a"></a>
## `allocate_pow_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_pow_scalar_local_context ( rt_function_t * f )
```

Выделить локальный context PowScalar

PowScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_pow_scalar_local_context`](../ml.lm2#L2592):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_pow_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pow_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=ru#line-26)

Источник: [pow_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/pow_scalar.c#L25) · [functions.h:1595](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1595) · [functions.h:1596](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1596)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_pow_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1596)


<a id="method-capi_ffb17441094d1876"></a>
## `allocate_prelu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_prelu_local_context ( rt_function_t * f )
```

Выделить локальный context PReLU

PRelu

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_prelu_local_context`](../ml.lm2#L2598):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_prelu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [prelu.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=ru#line-39)

Источник: [prelu.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/prelu.c#L38) · [functions.h:727](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L727) · [functions.h:728](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L728)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: allocate_prelu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L728)


<a id="method-capi_d98103235d3fe925"></a>
## `allocate_r_div_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_r_div_scalar_local_context ( rt_function_t * f )
```

Выделить локальный context RDivScalar

RDivScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_r_div_scalar_local_context`](../ml.lm2#L2604):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_r_div_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [r_div_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=ru#line-26)

Источник: [r_div_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/r_div_scalar.c#L25) · [functions.h:1633](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1633) · [functions.h:1634](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1634)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_r_div_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1634)


<a id="method-capi_00f287e4c6a37d88"></a>
## `allocate_r_pow_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_r_pow_scalar_local_context ( rt_function_t * f )
```

Выделить локальный context RPowScalar

RPowScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_r_pow_scalar_local_context`](../ml.lm2#L2610):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_r_pow_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [r_pow_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=ru#line-26)

Источник: [r_pow_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/r_pow_scalar.c#L25) · [functions.h:1652](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1652) · [functions.h:1653](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1653)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_r_pow_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1653)


<a id="method-capi_f6199dd4e96cd374"></a>
## `allocate_r_sub_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_r_sub_scalar_local_context ( rt_function_t * f )
```

Выделить локальный context RSubScalar

RSubScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_r_sub_scalar_local_context`](../ml.lm2#L2616):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_r_sub_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [r_sub_scalar.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=ru#line-26)

Источник: [r_sub_scalar.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/r_sub_scalar.c#L25) · [functions.h:1614](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1614) · [functions.h:1615](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1615)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_r_sub_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1615)


<a id="method-capi_59c8d73901f148d4"></a>
## `allocate_relu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_relu_local_context ( rt_function_t * f )
```

Выделить локальный context ReLU

Релу

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_relu_local_context`](../ml.lm2#L2622):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_relu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [relu.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=ru#line-41)

Источник: [relu.c:40](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/relu.c#L40) · [functions.h:572](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L572) · [functions.h:573](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L573)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: allocate_relu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L573)


<a id="method-capi_7a936bd22f3e9ffe"></a>
## `allocate_reshape_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_reshape_local_context ( rt_function_t * f )
```

Выделить локальный context Reshape

Изменить форму

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_reshape_local_context`](../ml.lm2#L2628):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_reshape_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [reshape.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=ru#line-38)

Источник: [reshape.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/reshape.c#L37) · [functions.h:2783](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2783) · [functions.h:2784](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2784)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_reshape_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2784)


<a id="method-capi_d0aaf1cdda55847f"></a>
## `allocate_round_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_round_local_context ( rt_function_t * f )
```

@}

Круглый

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_round_local_context`](../ml.lm2#L2634):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_round_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [round.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=ru#line-37)

Источник: [round.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/math/round.c#L36) · [functions.h:2287](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2287) · [functions.h:2293](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2293)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_round_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2293)


<a id="method-capi_cf88b6116eb48b2e"></a>
## `allocate_selu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_selu_local_context ( rt_function_t * f )
```

Выделить локальный context SELU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_selu_local_context`](../ml.lm2#L2640):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_selu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [selu.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=ru#line-26)

Источник: [functions.h:669](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L669) · [functions.h:670](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L670)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_selu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L670)


<a id="method-capi_65b0fe3483d46ad5"></a>
## `allocate_shift_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_shift_local_context ( rt_function_t * f )
```

Выделить локальный context Shift

Сдвиг

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_shift_local_context`](../ml.lm2#L2646):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_shift_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shift.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=ru#line-45)

Источник: [shift.c:44](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/shift.c#L44) · [functions.h:2741](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2741) · [functions.h:2742](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2742)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_shift_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2742)


<a id="method-capi_c73ba4d6c315c569"></a>
## `allocate_sigmoid_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sigmoid_local_context ( rt_function_t * f )
```

@}

@}

//////////////////////////////////////////////////////////////////////////////////////////////////////////

сигмовидная

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_sigmoid_local_context`](../ml.lm2#L2652):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sigmoid_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sigmoid.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=ru#line-38)

Источник: [sigmoid.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/sigmoid.c#L37) · [functions.h:515](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L515) · [functions.h:528](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L528)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_sigmoid_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L528)


<a id="method-capi_b54a518fb8afdbd1"></a>
## `allocate_sign_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sign_local_context ( rt_function_t * f )
```

Выделить локальный context Sign

Знак

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_sign_local_context`](../ml.lm2#L2658):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sign_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sign.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=ru#line-26)

Источник: [sign.c:25](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/logical/sign.c#L25) · [functions.h:1677](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1677) · [functions.h:1678](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1678)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_sign_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1678)


<a id="method-capi_6ed5d0d6d85158e6"></a>
## `allocate_slice_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_slice_local_context ( rt_function_t * f )
```

Выделить локальный context Slice

Срез

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_slice_local_context`](../ml.lm2#L2664):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_slice_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [slice.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=ru#line-39)

Источник: [slice.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/slice.c#L38) · [functions.h:2571](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2571) · [functions.h:2572](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2572)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_slice_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2572)


<a id="method-capi_dd58b140fae6efa8"></a>
## `allocate_softmax_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_softmax_local_context ( rt_function_t * f )
```

Выделить локальный context Softmax

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_softmax_local_context`](../ml.lm2#L2670):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_softmax_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [softmax.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=ru#line-35)

Источник: [functions.h:611](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L611) · [functions.h:612](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L612)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_softmax_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L612)


<a id="method-capi_8d512ac152f0adff"></a>
## `allocate_split_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_split_local_context ( rt_function_t * f )
```

Выделить локальный context разделения

Сплит

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_split_local_context`](../ml.lm2#L2676):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_split_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [split.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=ru#line-40)

Источник: [split.c:39](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/split.c#L39) · [functions.h:2531](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2531) · [functions.h:2532](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2532)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_split_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2532)


<a id="method-capi_161513a1a42f5ec1"></a>
## `allocate_stack_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_stack_local_context ( rt_function_t * f )
```

Выделить локальный context stack

stack

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_stack_local_context`](../ml.lm2#L2682):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_stack_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stack.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=ru#line-39)

Источник: [stack.c:38](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/stack.c#L38) · [functions.h:2550](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2550) · [functions.h:2551](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2551)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_stack_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2551)


<a id="method-capi_99b20dbb724da28a"></a>
## `allocate_sub2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sub2_local_context ( rt_function_t * f )
```

Выделить локальный context Sub2

Sub2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_sub2_local_context`](../ml.lm2#L2688):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sub2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sub2.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=ru#line-29)

Источник: [sub2.c:28](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/arithmetic/sub2.c#L28) · [functions.h:1465](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1465) · [functions.h:1466](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1466)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_sub2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1466)


<a id="method-capi_bafb130cca2e6e0b"></a>
## `allocate_sum_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sum_local_context ( rt_function_t * f )
```

Выделить сумму в локальном context

Сумма

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_sum_local_context`](../ml.lm2#L2694):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sum_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sum.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=ru#line-37)

Источник: [sum.c:36](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/reduction/sum.c#L36) · [functions.h:1216](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1216) · [functions.h:1217](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1217)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_sum_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1217)


<a id="method-capi_70a43997e00a24a6"></a>
## `allocate_sum_pooling_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_sum_pooling_local_context ( rt_function_t * f )
```

Выделить локальный context SumPooling

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_sum_pooling_local_context`](../ml.lm2#L2700):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_sum_pooling_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sum_pooling.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=ru#line-24)

Источник: [functions.h:453](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L453) · [functions.h:454](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L454)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_sum_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L454)


<a id="method-capi_aaae92efb48a9079"></a>
## `allocate_swish_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_swish_local_context ( rt_function_t * f )
```

@}

Свиш

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_swish_local_context`](../ml.lm2#L2706):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_swish_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [swish.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=ru#line-38)

Источник: [swish.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/swish.c#L37) · [functions.h:535](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L535) · [functions.h:541](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L541)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_swish_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L541)


<a id="method-capi_43c5d4ac7645850c"></a>
## `allocate_tanh_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_tanh_local_context ( rt_function_t * f )
```

@}

Тань

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_tanh_local_context`](../ml.lm2#L2712):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_tanh_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tanh.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=ru#line-38)

Источник: [tanh.c:37](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/tanh.c#L37) · [functions.h:548](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L548) · [functions.h:554](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L554)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_tanh_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L554)


<a id="method-capi_840f13c0dc093370"></a>
## `allocate_transpose_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_transpose_local_context ( rt_function_t * f )
```

Выделить Транспонировать локальный context

Транспонировать

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_transpose_local_context`](../ml.lm2#L2718):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_transpose_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [transpose.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=ru#line-41)

Источник: [transpose.c:40](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/array/transpose.c#L40) · [functions.h:2619](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2619) · [functions.h:2620](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2620)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_transpose_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2620)


<a id="method-capi_1fd3b66a0b72e0d0"></a>
## `allocate_unpooling_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t allocate_unpooling_local_context ( rt_function_t * f )
```

Выделение локального context отмены пула

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`allocate_unpooling_local_context`](../ml.lm2#L2724):**

```lm2
ml\nnabla\nnabla_c_runtime\allocate_unpooling_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unpooling.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=ru#line-39)

Источник: [functions.h:473](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L473) · [functions.h:474](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L474)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: allocate_unpooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L474)


<a id="method-capi_7086e769364ea4bd"></a>
## `exec_abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_abs ( rt_function_t * f )
```

Исполнительный пресс

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_abs`](../ml.lm2#L2730):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_abs(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [abs.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=ru#line-82)

Источник: [functions.h:2226](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2226) · [functions.h:2227](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2227)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_abs](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2227)


<a id="method-capi_282e273706882684"></a>
## `exec_add2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_add2 ( rt_function_t * f )
```

Руководитель Add2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_add2`](../ml.lm2#L2736):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_add2(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [add2.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=ru#line-80)

Источник: [functions.h:1420](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1420) · [functions.h:1421](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1421)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_add2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1421)


<a id="method-capi_1def07b87fadd859"></a>
## `exec_add_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_add_scalar ( rt_function_t * f )
```

Выполнить AddScalar.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_add_scalar`](../ml.lm2#L2742):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_add_scalar(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [add_scalar.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=ru#line-69)

Источник: [functions.h:1561](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1561) · [functions.h:1562](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1562)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_add_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1562)


<a id="method-capi_0a5ae4b46a0a9063"></a>
## `exec_affine`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_affine ( rt_function_t * f )
```

Исполнительный Аффин

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_affine`](../ml.lm2#L2748):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_affine(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [affine.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=ru#line-119)

Источник: [functions.h:112](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L112) · [functions.h:113](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L113)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_affine](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L113)


<a id="method-capi_1c74c741a4cf3ecb"></a>
## `exec_average_pooling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_average_pooling ( rt_function_t * f )
```

Exec AveragePooling

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_average_pooling`](../ml.lm2#L2754):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_average_pooling(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [average_pooling.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=ru#line-41)

Источник: [functions.h:422](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L422) · [functions.h:423](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L423)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_average_pooling](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L423)


<a id="method-capi_1af3c3f7fbccb42f"></a>
## `exec_batch_matmul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_batch_matmul ( rt_function_t * f )
```

Exec BatchMatmul

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_batch_matmul`](../ml.lm2#L2760):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_batch_matmul(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [batch_matmul.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=ru#line-142)

Источник: [functions.h:2285](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2285) · [functions.h:2286](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2286)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_batch_matmul](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2286)


<a id="method-capi_1c38ae42c07e6d5a"></a>
## `exec_batch_normalization`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_batch_normalization ( rt_function_t * f )
```

Выполнить BatchNormalization.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_batch_normalization`](../ml.lm2#L2766):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_batch_normalization(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [batch_normalization.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=ru#line-191)

Источник: [functions.h:931](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L931) · [functions.h:932](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L932)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_batch_normalization](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L932)


<a id="method-capi_c7ea6674a7229b3b"></a>
## `exec_binary_connect_affine`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_connect_affine ( rt_function_t * f )
```

Exec BinaryConnectAffine

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_connect_affine`](../ml.lm2#L2772):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_connect_affine(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_connect_affine.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=ru#line-101)

Источник: [functions.h:3973](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3973) · [functions.h:3974](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3974)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_binary_connect_affine](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3974)


<a id="method-capi_db6daca4fa240ad8"></a>
## `exec_binary_connect_convolution`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_connect_convolution ( rt_function_t * f )
```

Exec BinaryConnectConvolution

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_connect_convolution`](../ml.lm2#L2778):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_connect_convolution(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_connect_convolution.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=ru#line-58)

Источник: [functions.h:3999](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3999) · [functions.h:4000](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4000)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_binary_connect_convolution](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4000)


<a id="method-capi_c87603918a2192b3"></a>
## `exec_binary_sigmoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_sigmoid ( rt_function_t * f )
```

Выполнить BinarySigmoid.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_sigmoid`](../ml.lm2#L2784):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_sigmoid(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_sigmoid.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=ru#line-76)

Источник: [functions.h:3939](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3939) · [functions.h:3940](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3940)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_binary_sigmoid](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3940)


<a id="method-capi_80ac6c33a35b36e1"></a>
## `exec_binary_tanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_tanh ( rt_function_t * f )
```

Выполнить BinaryTanh.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_tanh`](../ml.lm2#L2790):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_tanh(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_tanh.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=ru#line-76)

Источник: [functions.h:3952](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3952) · [functions.h:3953](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3953)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_binary_tanh](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3953)


<a id="method-capi_e7e3a6fbbb715b27"></a>
## `exec_binary_weight_affine`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_weight_affine ( rt_function_t * f )
```

Выполнить BinaryWeightAffine

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_weight_affine`](../ml.lm2#L2796):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_weight_affine(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_weight_affine.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=ru#line-103)

Источник: [functions.h:4020](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4020) · [functions.h:4021](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4021)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_binary_weight_affine](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4021)


<a id="method-capi_e9f270b5743180a7"></a>
## `exec_binary_weight_convolution`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_binary_weight_convolution ( rt_function_t * f )
```

Exec BinaryWeightConvolution

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_binary_weight_convolution`](../ml.lm2#L2802):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_binary_weight_convolution(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_weight_convolution.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=ru#line-58)

Источник: [functions.h:4046](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4046) · [functions.h:4047](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4047)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_binary_weight_convolution](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4047)


<a id="method-capi_b3f07a8d2e83b1a3"></a>
## `exec_celu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_celu ( rt_function_t * f )
```

Исполнительный CELU

https://arxiv.org/pdf/1603.05201.pdf Определение 2.1. Активация CReLU, обозначаемая ρc: R →R2,* определяется следующим образом: ∀x ∈ R, ρc(x) = ([x]+, [−x]+).

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_celu`](../ml.lm2#L2808):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_celu(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [celu.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-93)

Источник: [celu.c:88](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/celu.c#L88) · [functions.h:714](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L714) · [functions.h:715](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L715)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_celu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L715)


<a id="method-capi_7cc570286eb08c33"></a>
## `exec_concatenate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_concatenate ( rt_function_t * f )
```

Объединение руководителей

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_concatenate`](../ml.lm2#L2814):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_concatenate(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [concatenate.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=ru#line-96)

Источник: [functions.h:2518](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2518) · [functions.h:2519](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2519)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_concatenate](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2519)


<a id="method-capi_02ccca4aec0d4641"></a>
## `exec_convolution`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_convolution ( rt_function_t * f )
```

Исполнительная свертка

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_convolution`](../ml.lm2#L2820):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_convolution(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [convolution_float.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution_float.c&lang=ru#line-143)

Источник: [functions.h:210](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L210) · [functions.h:211](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L211)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_convolution](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L211)


<a id="method-capi_aeb08e320766394f"></a>
## `exec_crelu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_crelu ( rt_function_t * f )
```

Исполнительный директор CReLU

https://arxiv.org/pdf/1603.05201.pdf Определение 2.1. Активация CReLU, обозначаемая ρc: R →R2,* определяется следующим образом: ∀x ∈ R, ρc(x) = ([x]+, [−x]+).

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_crelu`](../ml.lm2#L2826):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_crelu(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [crelu.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-94)

Источник: [crelu.c:89](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/activation/crelu.c#L89) · [functions.h:694](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L694) · [functions.h:695](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L695)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: exec_crelu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L695)


<a id="method-capi_22428a19631acee5"></a>
## `exec_deconvolution`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_deconvolution ( rt_function_t * f )
```

Исполнительная деконволюция

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_deconvolution`](../ml.lm2#L2832):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_deconvolution(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deconvolution.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=ru#line-133)

Источник: [functions.h:309](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L309) · [functions.h:310](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L310)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_deconvolution](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L310)


<a id="method-capi_f4615defc46f9b8a"></a>
## `exec_depthwise_convolution`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_depthwise_convolution ( rt_function_t * f )
```

Exec DepthwiseConvolution

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_depthwise_convolution`](../ml.lm2#L2838):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_depthwise_convolution(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-81) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-224)

Источник: [functions.h:284](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L284) · [functions.h:285](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L285)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_depthwise_convolution](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L285)


<a id="method-capi_449b35d5af6a5bfa"></a>
## `exec_div2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_div2 ( rt_function_t * f )
```

Выполнить Div2.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_div2`](../ml.lm2#L2844):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_div2(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [div2.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=ru#line-78)

Источник: [functions.h:1522](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1522) · [functions.h:1523](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1523)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_div2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1523)


<a id="method-capi_f861907d1a7d3a43"></a>
## `exec_dropout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_dropout ( rt_function_t * f )
```

Отсев руководителя

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_dropout`](../ml.lm2#L2850):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_dropout(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dropout.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=ru#line-76)

Источник: [functions.h:3353](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3353) · [functions.h:3354](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3354)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_dropout](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3354)


<a id="method-capi_553420b88ae17257"></a>
## `exec_elu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_elu ( rt_function_t * f )
```

Исполнительный ELU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_elu`](../ml.lm2#L2856):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_elu(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [elu.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=ru#line-45)

Источник: [functions.h:655](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L655) · [functions.h:656](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L656)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_elu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L656)


<a id="method-capi_ced020ad915caba8"></a>
## `exec_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_exp ( rt_function_t * f )
```

Опыт руководителя

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_exp`](../ml.lm2#L2862):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_exp(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [exp.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=ru#line-81)

Источник: [functions.h:2239](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2239) · [functions.h:2240](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2240)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_exp](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2240)


<a id="method-capi_aef941bbf596908e"></a>
## `exec_flip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_flip ( rt_function_t * f )
```

Исполнительный флип

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_flip`](../ml.lm2#L2868):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_flip(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [flip.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=ru#line-83)

Источник: [functions.h:2720](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2720) · [functions.h:2721](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2721)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_flip](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2721)


<a id="method-capi_3028934063a2c1c5"></a>
## `exec_identity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_identity ( rt_function_t * f )
```

Личность руководителя

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_identity`](../ml.lm2#L2874):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_identity(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [identity.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=ru#line-75)

Источник: [functions.h:2265](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2265) · [functions.h:2266](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2266)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_identity](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2266)


<a id="method-capi_1f267960f1fa1ea8"></a>
## `exec_leaky_relu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_leaky_relu ( rt_function_t * f )
```

Исполнительный директор LeakyReLU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_leaky_relu`](../ml.lm2#L2880):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_leaky_relu(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [leakyrelu.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=ru#line-62)

Источник: [functions.h:598](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L598) · [functions.h:599](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L599)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: exec_leaky_relu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L599)


<a id="method-capi_23fbc208d4c2274d"></a>
## `exec_log`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_log ( rt_function_t * f )
```

Журнал руководителей

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_log`](../ml.lm2#L2886):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_log(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [log.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=ru#line-80)

Источник: [functions.h:2252](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2252) · [functions.h:2253](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2253)

**По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_log](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2253)


<a id="method-capi_5e1738fc705217f3"></a>
## `exec_matrix_diag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_matrix_diag ( rt_function_t * f )
```

Exec MatrixDiag

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_matrix_diag`](../ml.lm2#L2892):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_matrix_diag(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matrix_diag.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=ru#line-82)

Источник: [functions.h:2822](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2822) · [functions.h:2823](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2823)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_matrix_diag](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2823)


<a id="method-capi_426f22462c2d059c"></a>
## `exec_matrix_diag_part`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_matrix_diag_part ( rt_function_t * f )
```

Exec MatrixDiagPart

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_matrix_diag_part`](../ml.lm2#L2898):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_matrix_diag_part(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matrix_diag_part.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=ru#line-82)

Источник: [functions.h:2835](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2835) · [functions.h:2836](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2836)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_matrix_diag_part](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2836)


<a id="method-capi_b530a8ad3d9cbf62"></a>
## `exec_max_pooling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_max_pooling ( rt_function_t * f )
```

Выполнить MaxPooling.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_max_pooling`](../ml.lm2#L2904):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_max_pooling(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [max_pooling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=ru#line-43)

Источник: [functions.h:398](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L398) · [functions.h:399](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L399)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_max_pooling](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L399)


<a id="method-capi_83ed4eaf01ca6c88"></a>
## `exec_maximum2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_maximum2 ( rt_function_t * f )
```

Выполнить Maximum2.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_maximum2`](../ml.lm2#L2910):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_maximum2(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [maximum2.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=ru#line-58)

Источник: [functions.h:1709](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1709) · [functions.h:1710](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1710)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_maximum2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1710)


<a id="method-capi_734d8e4cf305d6a9"></a>
## `exec_maximum_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_maximum_scalar ( rt_function_t * f )
```

Выполнить MaximumScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_maximum_scalar`](../ml.lm2#L2916):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_maximum_scalar(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [maximum_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=ru#line-56)

Источник: [functions.h:1747](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1747) · [functions.h:1748](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1748)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_maximum_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1748)


<a id="method-capi_b63a70e5b2148838"></a>
## `exec_mean_subtraction`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_mean_subtraction ( rt_function_t * f )
```

Выполнить MeanSubtraction.

ctx->update_running_mean опускается, поскольку во время вывода мы больше не обновляем текущее среднее значение.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_mean_subtraction`](../ml.lm2#L2922):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_mean_subtraction(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mean_subtraction.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-62)

Источник: [mean_subtraction.c:58](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/src/functions/implements/normalization/mean_subtraction.c#L58) · [functions.h:1163](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1163) · [functions.h:1164](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1164)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_mean_subtraction](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1164)


<a id="method-capi_9bd220bceeb570ba"></a>
## `exec_minimum2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_minimum2 ( rt_function_t * f )
```

Выполнить Minimum2.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_minimum2`](../ml.lm2#L2928):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_minimum2(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minimum2.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=ru#line-58)

Источник: [functions.h:1696](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1696) · [functions.h:1697](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1697)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_minimum2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1697)


<a id="method-capi_eb5e6aa8b44ec3c5"></a>
## `exec_minimum_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_minimum_scalar ( rt_function_t * f )
```

Выполнить MinimumScalar.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_minimum_scalar`](../ml.lm2#L2934):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_minimum_scalar(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minimum_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=ru#line-56)

Источник: [functions.h:1728](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1728) · [functions.h:1729](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1729)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_minimum_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1729)


<a id="method-capi_1d897cd503289f85"></a>
## `exec_mul2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_mul2 ( rt_function_t * f )
```

Выполнить Mul2.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_mul2`](../ml.lm2#L2940):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_mul2(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mul2.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=ru#line-79)

Источник: [functions.h:1490](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1490) · [functions.h:1491](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1491)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_mul2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1491)


<a id="method-capi_bdc2e9efd03a3ebf"></a>
## `exec_mul_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_mul_scalar ( rt_function_t * f )
```

Исполнительный директор MulScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_mul_scalar`](../ml.lm2#L2946):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_mul_scalar(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mul_scalar.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=ru#line-74)

Источник: [functions.h:1581](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1581) · [functions.h:1582](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1582)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_mul_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1582)


<a id="method-capi_4d1bf3072e26bec3"></a>
## `exec_pad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_pad ( rt_function_t * f )
```

Исполнительный блокнот

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_pad`](../ml.lm2#L2952):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_pad(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pad.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=ru#line-108)

Источник: [functions.h:2606](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2606) · [functions.h:2607](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2607)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_pad](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2607)


<a id="method-capi_698f22ad4c64d7a4"></a>
## `exec_pow2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_pow2 ( rt_function_t * f )
```

Исполнительный Pow2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_pow2`](../ml.lm2#L2958):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_pow2(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pow2.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=ru#line-58)

Источник: [functions.h:1541](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1541) · [functions.h:1542](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1542)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_pow2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1542)


<a id="method-capi_9f37e5d84d429d91"></a>
## `exec_pow_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_pow_scalar ( rt_function_t * f )
```

Исполнительный PowScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_pow_scalar`](../ml.lm2#L2964):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_pow_scalar(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pow_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=ru#line-56)

Источник: [functions.h:1601](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1601) · [functions.h:1602](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1602)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_pow_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1602)


<a id="method-capi_e270ea391425ce7e"></a>
## `exec_prelu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_prelu ( rt_function_t * f )
```

Выполнить PReLU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_prelu`](../ml.lm2#L2970):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_prelu(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [prelu.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=ru#line-86)

Источник: [functions.h:733](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L733) · [functions.h:734](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L734)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: exec_prelu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L734)


<a id="method-capi_63a0453383b93ed3"></a>
## `exec_r_div_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_r_div_scalar ( rt_function_t * f )
```

Исполнительный RDivScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_r_div_scalar`](../ml.lm2#L2976):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_r_div_scalar(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [r_div_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=ru#line-56)

Источник: [functions.h:1639](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1639) · [functions.h:1640](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1640)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_r_div_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1640)


<a id="method-capi_6f7712bdf7003dea"></a>
## `exec_r_pow_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_r_pow_scalar ( rt_function_t * f )
```

Исполнительный RPowScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_r_pow_scalar`](../ml.lm2#L2982):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_r_pow_scalar(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [r_pow_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=ru#line-56)

Источник: [functions.h:1658](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1658) · [functions.h:1659](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1659)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_r_pow_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1659)


<a id="method-capi_f4ec30306c760845"></a>
## `exec_r_sub_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_r_sub_scalar ( rt_function_t * f )
```

Исполнительный RSubScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_r_sub_scalar`](../ml.lm2#L2988):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_r_sub_scalar(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [r_sub_scalar.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=ru#line-56)

Источник: [functions.h:1620](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1620) · [functions.h:1621](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1621)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_r_sub_scalar](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1621)


<a id="method-capi_042a9c4f38cc5ef9"></a>
## `exec_relu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_relu ( rt_function_t * f )
```

Выполнить ReLU.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_relu`](../ml.lm2#L2994):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_relu(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [relu.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=ru#line-96)

Источник: [functions.h:578](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L578) · [functions.h:579](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L579)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: exec_relu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L579)


<a id="method-capi_8c37f9962ab6d4f4"></a>
## `exec_reshape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_reshape ( rt_function_t * f )
```

Исполнительное изменение формы

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_reshape`](../ml.lm2#L3000):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_reshape(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [reshape.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=ru#line-89)

Источник: [functions.h:2789](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2789) · [functions.h:2790](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2790)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_reshape](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2790)


<a id="method-capi_cddc7b815cbc124f"></a>
## `exec_round`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_round ( rt_function_t * f )
```

Исполнительный раунд

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_round`](../ml.lm2#L3006):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_round(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [round.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=ru#line-80)

Источник: [functions.h:2298](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2298) · [functions.h:2299](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2299)

**По теме:** [DevDocs: round (связанная операция C)](https://devdocs.io/c/numeric/math/round) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_round](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2299)


<a id="method-capi_6ed9bef827618b00"></a>
## `exec_selu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_selu ( rt_function_t * f )
```

Исполнительный SELU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_selu`](../ml.lm2#L3012):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_selu(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [selu.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=ru#line-45)

Источник: [functions.h:675](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L675) · [functions.h:676](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L676)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_selu](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L676)


<a id="method-capi_04792bd241baacfe"></a>
## `exec_shift`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_shift ( rt_function_t * f )
```

Исполнительная смена

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_shift`](../ml.lm2#L3018):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_shift(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shift.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=ru#line-118)

Источник: [functions.h:2747](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2747) · [functions.h:2748](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2748)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_shift](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2748)


<a id="method-capi_6930e6513f04ad28"></a>
## `exec_sigmoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_sigmoid ( rt_function_t * f )
```

Исполнительный сигмовидный

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_sigmoid`](../ml.lm2#L3024):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sigmoid(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sigmoid.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=ru#line-83)

Источник: [functions.h:533](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L533) · [functions.h:534](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L534)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_sigmoid](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L534)


<a id="method-capi_6c991cfae0edf4e1"></a>
## `exec_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_sign ( rt_function_t * f )
```

Знак руководителя

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_sign`](../ml.lm2#L3030):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sign(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sign.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=ru#line-45)

Источник: [functions.h:1683](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1683) · [functions.h:1684](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1684)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_sign](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1684)


<a id="method-capi_8b99bffc782babe6"></a>
## `exec_slice`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_slice ( rt_function_t * f )
```

Исполнительный срез

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_slice`](../ml.lm2#L3036):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_slice(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [slice.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=ru#line-106)

Источник: [functions.h:2577](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2577) · [functions.h:2578](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2578)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_slice](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2578)


<a id="method-capi_37a9350ce8f5a4e4"></a>
## `exec_softmax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_softmax ( rt_function_t * f )
```

Исполнительный директор Softmax

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_softmax`](../ml.lm2#L3042):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_softmax(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [softmax.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=ru#line-79)

Источник: [functions.h:617](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L617) · [functions.h:618](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L618)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_softmax](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L618)


<a id="method-capi_24f46ad650854baa"></a>
## `exec_split`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_split ( rt_function_t * f )
```

Исполнительный Сплит

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_split`](../ml.lm2#L3048):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_split(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [split.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=ru#line-81)

Источник: [functions.h:2537](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2537) · [functions.h:2538](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2538)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_split](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2538)


<a id="method-capi_a684a1779518f0ae"></a>
## `exec_stack`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_stack ( rt_function_t * f )
```

Исполнительный stack

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_stack`](../ml.lm2#L3054):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_stack(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stack.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=ru#line-78)

Источник: [functions.h:2556](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2556) · [functions.h:2557](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2557)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_stack](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2557)


<a id="method-capi_9feffe6a98ea6562"></a>
## `exec_sub2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_sub2 ( rt_function_t * f )
```

Выполнить Sub2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_sub2`](../ml.lm2#L3060):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sub2(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sub2.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=ru#line-79)

Источник: [functions.h:1471](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1471) · [functions.h:1472](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1472)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_sub2](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1472)


<a id="method-capi_a05a946e247687a2"></a>
## `exec_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_sum ( rt_function_t * f )
```

Исполнительная сумма

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_sum`](../ml.lm2#L3066):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sum(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sum.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=ru#line-86)

Источник: [functions.h:1222](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1222) · [functions.h:1223](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1223)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_sum](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1223)


<a id="method-capi_db7231f3c9d87072"></a>
## `exec_sum_pooling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_sum_pooling ( rt_function_t * f )
```

Выполнить SumPooling

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_sum_pooling`](../ml.lm2#L3072):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_sum_pooling(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sum_pooling.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=ru#line-42)

Источник: [functions.h:459](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L459) · [functions.h:460](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L460)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_sum_pooling](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L460)


<a id="method-capi_1604ca3d7fa0b3d0"></a>
## `exec_swish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_swish ( rt_function_t * f )
```

Исполнительный Свиш

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_swish`](../ml.lm2#L3078):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_swish(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [swish.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=ru#line-82)

Источник: [functions.h:546](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L546) · [functions.h:547](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L547)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_swish](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L547)


<a id="method-capi_e39505f7d633c434"></a>
## `exec_tanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_tanh ( rt_function_t * f )
```

Исполнительный Тан

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_tanh`](../ml.lm2#L3084):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_tanh(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tanh.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=ru#line-77)

Источник: [functions.h:559](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L559) · [functions.h:560](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L560)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_tanh](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L560)


<a id="method-capi_0af84a6406c702bd"></a>
## `exec_transpose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_transpose ( rt_function_t * f )
```

Исполнительное транспонирование

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_transpose`](../ml.lm2#L3090):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_transpose(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [transpose.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=ru#line-105)

Источник: [functions.h:2625](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2625) · [functions.h:2626](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2626)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_transpose](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2626)


<a id="method-capi_d9343089e08687dd"></a>
## `exec_unpooling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t exec_unpooling ( rt_function_t * f )
```

Эксплуатация

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`exec_unpooling`](../ml.lm2#L3096):**

```lm2
ml\nnabla\nnabla_c_runtime\exec_unpooling(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unpooling.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=ru#line-190)

Источник: [functions.h:479](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L479) · [functions.h:480](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L480)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: exec_unpooling](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L480)


<a id="method-capi_be7be342afc396bc"></a>
## `free_abs_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_abs_local_context ( rt_function_t * f )
```

Свободный пресс в местном context

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_abs_local_context`](../ml.lm2#L3102):**

```lm2
ml\nnabla\nnabla_c_runtime\free_abs_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [abs.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fabs.c&lang=ru#line-77)

Источник: [functions.h:2223](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2223) · [functions.h:2224](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2224)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_abs_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2224)


<a id="method-capi_ba21cadd59e5b13f"></a>
## `free_add2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_add2_local_context ( rt_function_t * f )
```

Бесплатный локальный context Add2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_add2_local_context`](../ml.lm2#L3108):**

```lm2
ml\nnabla\nnabla_c_runtime\free_add2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [add2.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd2.c&lang=ru#line-75)

Источник: [functions.h:1417](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1417) · [functions.h:1418](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1418)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_add2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1418)


<a id="method-capi_87fc70b9849dbe57"></a>
## `free_add_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_add_scalar_local_context ( rt_function_t * f )
```

Бесплатный локальный context AddScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_add_scalar_local_context`](../ml.lm2#L3114):**

```lm2
ml\nnabla\nnabla_c_runtime\free_add_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [add_scalar.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fadd_scalar.c&lang=ru#line-64)

Источник: [functions.h:1558](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1558) · [functions.h:1559](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1559)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_add_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1559)


<a id="method-capi_e08d11b10c30164e"></a>
## `free_affine_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_affine_local_context ( rt_function_t * f )
```

Бесплатный аффинный локальный context

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_affine_local_context`](../ml.lm2#L3120):**

```lm2
ml\nnabla\nnabla_c_runtime\free_affine_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [affine.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faffine%2Faffine.c&lang=ru#line-114)

Источник: [functions.h:109](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L109) · [functions.h:110](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L110)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L110)


<a id="method-capi_2353530d2f62e9c9"></a>
## `free_average_pooling_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_average_pooling_local_context ( rt_function_t * f )
```

Бесплатный локальный context AveragePooling

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_average_pooling_local_context`](../ml.lm2#L3126):**

```lm2
ml\nnabla\nnabla_c_runtime\free_average_pooling_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [average_pooling.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Faverage_pooling.c&lang=ru#line-34)

Источник: [functions.h:419](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L419) · [functions.h:420](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L420)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_average_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L420)


<a id="method-capi_1bfcfd49b8dc2e26"></a>
## `free_batch_matmul_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_batch_matmul_local_context ( rt_function_t * f )
```

Бесплатный локальный context BatchMatmul

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_batch_matmul_local_context`](../ml.lm2#L3132):**

```lm2
ml\nnabla\nnabla_c_runtime\free_batch_matmul_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [batch_matmul.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fbatch_matmul.c&lang=ru#line-110)

Источник: [functions.h:2282](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2282) · [functions.h:2283](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2283)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_batch_matmul_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2283)


<a id="method-capi_d4d217e33bee609b"></a>
## `free_batch_normalization_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_batch_normalization_local_context ( rt_function_t * f )
```

Локальный context Free BatchNormalization

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_batch_normalization_local_context`](../ml.lm2#L3138):**

```lm2
ml\nnabla\nnabla_c_runtime\free_batch_normalization_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [batch_normalization.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fbatch_normalization.c&lang=ru#line-94)

Источник: [functions.h:928](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L928) · [functions.h:929](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L929)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_batch_normalization_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L929)


<a id="method-capi_ab8a604b82a2efcc"></a>
## `free_binary_connect_affine_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_connect_affine_local_context ( rt_function_t * f )
```

Бесплатный локальный context BinaryConnectAffine

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_connect_affine_local_context`](../ml.lm2#L3144):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_connect_affine_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_connect_affine.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_connect_affine.c&lang=ru#line-95)

Источник: [functions.h:3970](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3970) · [functions.h:3971](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3971)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_binary_connect_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3971)


<a id="method-capi_f026de18208aed2d"></a>
## `free_binary_connect_convolution_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_connect_convolution_local_context ( rt_function_t * f )
```

Бесплатный локальный context BinaryConnectConvolution

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_connect_convolution_local_context`](../ml.lm2#L3150):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_connect_convolution_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_connect_convolution.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_connect_convolution.c&lang=ru#line-53)

Источник: [functions.h:3995](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3995) · [functions.h:3997](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3997)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_binary_connect_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3997)


<a id="method-capi_1f2865b968cc3bee"></a>
## `free_binary_sigmoid_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_sigmoid_local_context ( rt_function_t * f )
```

Бесплатный локальный context BinarySigmoid

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_sigmoid_local_context`](../ml.lm2#L3156):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_sigmoid_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_sigmoid.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_sigmoid.c&lang=ru#line-71)

Источник: [functions.h:3936](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3936) · [functions.h:3937](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3937)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_binary_sigmoid_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3937)


<a id="method-capi_5ecad27a81a689f9"></a>
## `free_binary_tanh_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_tanh_local_context ( rt_function_t * f )
```

Бесплатный локальный context BinaryTanh

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_tanh_local_context`](../ml.lm2#L3162):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_tanh_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_tanh.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_tanh.c&lang=ru#line-71)

Источник: [functions.h:3949](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3949) · [functions.h:3950](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3950)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_binary_tanh_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3950)


<a id="method-capi_ed052ea6117ec483"></a>
## `free_binary_weight_affine_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_weight_affine_local_context ( rt_function_t * f )
```

Бесплатный локальный context BinaryWeightAffine

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_weight_affine_local_context`](../ml.lm2#L3168):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_weight_affine_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_weight_affine.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fquantization%2Fbinary_weight_affine.c&lang=ru#line-97)

Источник: [functions.h:4017](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4017) · [functions.h:4018](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4018)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_binary_weight_affine_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4018)


<a id="method-capi_4b3d2f16b774a84b"></a>
## `free_binary_weight_convolution_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_binary_weight_convolution_local_context ( rt_function_t * f )
```

Бесплатный локальный context BinaryWeightConvolution

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_binary_weight_convolution_local_context`](../ml.lm2#L3174):**

```lm2
ml\nnabla\nnabla_c_runtime\free_binary_weight_convolution_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [binary_weight_convolution.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fbinary_weight_convolution.c&lang=ru#line-53)

Источник: [functions.h:4042](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4042) · [functions.h:4044](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4044)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_binary_weight_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L4044)


<a id="method-capi_aa7c9fe455e88bd6"></a>
## `free_celu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_celu_local_context ( rt_function_t * f )
```

Бесплатный локальный context CELU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_celu_local_context`](../ml.lm2#L3180):**

```lm2
ml\nnabla\nnabla_c_runtime\free_celu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [celu.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcelu.c&lang=ru#line-79)

Источник: [functions.h:711](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L711) · [functions.h:712](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L712)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_celu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L712)


<a id="method-capi_540975d1520f0e66"></a>
## `free_concatenate_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_concatenate_local_context ( rt_function_t * f )
```

Свободное объединение локального context

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_concatenate_local_context`](../ml.lm2#L3186):**

```lm2
ml\nnabla\nnabla_c_runtime\free_concatenate_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [concatenate.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fconcatenate.c&lang=ru#line-83)

Источник: [functions.h:2515](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2515) · [functions.h:2516](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2516)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_concatenate_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2516)


<a id="method-capi_9d2e1539bfc71796"></a>
## `free_convolution_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_convolution_local_context ( rt_function_t * f )
```

Локальный context Free Convolution

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_convolution_local_context`](../ml.lm2#L3192):**

```lm2
ml\nnabla\nnabla_c_runtime\free_convolution_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/convolution.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-52) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/convolution.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fconvolution.c&lang=ru#line-99)

Источник: [functions.h:207](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L207) · [functions.h:208](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L208)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L208)


<a id="method-capi_0aea2e13a9fc07a1"></a>
## `free_crelu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_crelu_local_context ( rt_function_t * f )
```

Бесплатный локальный context CReLU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_crelu_local_context`](../ml.lm2#L3198):**

```lm2
ml\nnabla\nnabla_c_runtime\free_crelu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [crelu.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fcrelu.c&lang=ru#line-80)

Источник: [functions.h:691](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L691) · [functions.h:692](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L692)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: free_crelu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L692)


<a id="method-capi_82f07069f2a35148"></a>
## `free_deconvolution_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_deconvolution_local_context ( rt_function_t * f )
```

Локальный context свободной деконволюции

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_deconvolution_local_context`](../ml.lm2#L3204):**

```lm2
ml\nnabla\nnabla_c_runtime\free_deconvolution_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [deconvolution.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fdeconvolution.c&lang=ru#line-119)

Источник: [functions.h:306](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L306) · [functions.h:307](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L307)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_deconvolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L307)


<a id="method-capi_d8cd9e12b8403932"></a>
## `free_depthwise_convolution_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_depthwise_convolution_local_context ( rt_function_t * f )
```

Бесплатный локальный context DepthwiseConvolution

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_depthwise_convolution_local_context`](../ml.lm2#L3210):**

```lm2
ml\nnabla\nnabla_c_runtime\free_depthwise_convolution_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/functions/implements/neural_network/convolution/depthwise_convolution.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-71) · [nnabla_c_runtime/src/functions/implements/neural_network/convolution/depthwise_convolution.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fconvolution%2Fdepthwise_convolution.c&lang=ru#line-203)

Источник: [functions.h:281](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L281) · [functions.h:282](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L282)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_depthwise_convolution_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L282)


<a id="method-capi_5623847fdf52f4e7"></a>
## `free_div2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_div2_local_context ( rt_function_t * f )
```

Бесплатный локальный context Div2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_div2_local_context`](../ml.lm2#L3216):**

```lm2
ml\nnabla\nnabla_c_runtime\free_div2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [div2.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fdiv2.c&lang=ru#line-73)

Источник: [functions.h:1519](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1519) · [functions.h:1520](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1520)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_div2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1520)


<a id="method-capi_68eb6829d1eec359"></a>
## `free_dropout_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_dropout_local_context ( rt_function_t * f )
```

Локальный context Free Dropout

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_dropout_local_context`](../ml.lm2#L3222):**

```lm2
ml\nnabla\nnabla_c_runtime\free_dropout_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dropout.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fstochasticity%2Fdropout.c&lang=ru#line-71)

Источник: [functions.h:3350](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3350) · [functions.h:3351](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3351)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_dropout_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L3351)


<a id="method-capi_870ffe1ed0e4599d"></a>
## `free_elu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_elu_local_context ( rt_function_t * f )
```

Бесплатный локальный context ELU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_elu_local_context`](../ml.lm2#L3228):**

```lm2
ml\nnabla\nnabla_c_runtime\free_elu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [elu.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Felu.c&lang=ru#line-40)

Источник: [functions.h:652](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L652) · [functions.h:653](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L653)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_elu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L653)


<a id="method-capi_d7291963c5aba664"></a>
## `free_exp_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_exp_local_context ( rt_function_t * f )
```

Местный context свободного опыта

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_exp_local_context`](../ml.lm2#L3234):**

```lm2
ml\nnabla\nnabla_c_runtime\free_exp_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [exp.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fexp.c&lang=ru#line-76)

Источник: [functions.h:2236](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2236) · [functions.h:2237](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2237)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_exp_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2237)


<a id="method-capi_b4aaf2256969bab9"></a>
## `free_flip_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_flip_local_context ( rt_function_t * f )
```

Локальный context Free Flip

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_flip_local_context`](../ml.lm2#L3240):**

```lm2
ml\nnabla\nnabla_c_runtime\free_flip_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [flip.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fflip.c&lang=ru#line-72)

Источник: [functions.h:2717](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2717) · [functions.h:2718](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2718)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_flip_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2718)


<a id="method-capi_60ed00a04facc59f"></a>
## `free_identity_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_identity_local_context ( rt_function_t * f )
```

Локальный context Free Identity

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_identity_local_context`](../ml.lm2#L3246):**

```lm2
ml\nnabla\nnabla_c_runtime\free_identity_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [identity.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fidentity.c&lang=ru#line-70)

Источник: [functions.h:2262](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2262) · [functions.h:2263](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2263)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_identity_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2263)


<a id="method-capi_5fdf4b1547ba3f2c"></a>
## `free_leaky_relu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_leaky_relu_local_context ( rt_function_t * f )
```

Бесплатный локальный context LeakyReLU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_leaky_relu_local_context`](../ml.lm2#L3252):**

```lm2
ml\nnabla\nnabla_c_runtime\free_leaky_relu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [leakyrelu.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fleakyrelu.c&lang=ru#line-57)

Источник: [functions.h:595](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L595) · [functions.h:596](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L596)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: free_leaky_relu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L596)


<a id="method-capi_1a15935e408397e4"></a>
## `free_log_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_log_local_context ( rt_function_t * f )
```

Локальный context свободного журнала

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_log_local_context`](../ml.lm2#L3258):**

```lm2
ml\nnabla\nnabla_c_runtime\free_log_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [log.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Flog.c&lang=ru#line-75)

Источник: [functions.h:2249](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2249) · [functions.h:2250](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2250)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_log_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2250)


<a id="method-capi_8b337257f9077ac3"></a>
## `free_matrix_diag_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_matrix_diag_local_context ( rt_function_t * f )
```

Бесплатный локальный context MatrixDiag

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_matrix_diag_local_context`](../ml.lm2#L3264):**

```lm2
ml\nnabla\nnabla_c_runtime\free_matrix_diag_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matrix_diag.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag.c&lang=ru#line-77)

Источник: [functions.h:2819](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2819) · [functions.h:2820](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2820)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_matrix_diag_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2820)


<a id="method-capi_ce4854e8aef1266e"></a>
## `free_matrix_diag_part_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_matrix_diag_part_local_context ( rt_function_t * f )
```

Бесплатный локальный context MatrixDiagPart

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_matrix_diag_part_local_context`](../ml.lm2#L3270):**

```lm2
ml\nnabla\nnabla_c_runtime\free_matrix_diag_part_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matrix_diag_part.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fmatrix_diag_part.c&lang=ru#line-77)

Источник: [functions.h:2832](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2832) · [functions.h:2833](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2833)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_matrix_diag_part_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2833)


<a id="method-capi_7a0cb2c764214d2d"></a>
## `free_max_pooling_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_max_pooling_local_context ( rt_function_t * f )
```

Бесплатный локальный context MaxPooling

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_max_pooling_local_context`](../ml.lm2#L3276):**

```lm2
ml\nnabla\nnabla_c_runtime\free_max_pooling_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [max_pooling.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fmax_pooling.c&lang=ru#line-36)

Источник: [functions.h:395](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L395) · [functions.h:396](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L396)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_max_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L396)


<a id="method-capi_cf18be5fa3d7e2b9"></a>
## `free_maximum2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_maximum2_local_context ( rt_function_t * f )
```

Бесплатный локальный context Maximum2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_maximum2_local_context`](../ml.lm2#L3282):**

```lm2
ml\nnabla\nnabla_c_runtime\free_maximum2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [maximum2.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum2.c&lang=ru#line-53)

Источник: [functions.h:1706](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1706) · [functions.h:1707](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1707)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_maximum2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1707)


<a id="method-capi_be41390369c3d5c2"></a>
## `free_maximum_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_maximum_scalar_local_context ( rt_function_t * f )
```

Свободный локальный context MaximumScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_maximum_scalar_local_context`](../ml.lm2#L3288):**

```lm2
ml\nnabla\nnabla_c_runtime\free_maximum_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [maximum_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fmaximum_scalar.c&lang=ru#line-51)

Источник: [functions.h:1744](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1744) · [functions.h:1745](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1745)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_maximum_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1745)


<a id="method-capi_700199c3db683cfc"></a>
## `free_mean_subtraction_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_mean_subtraction_local_context ( rt_function_t * f )
```

Свободный локальный context MeanSubtraction

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_mean_subtraction_local_context`](../ml.lm2#L3294):**

```lm2
ml\nnabla\nnabla_c_runtime\free_mean_subtraction_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mean_subtraction.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fnormalization%2Fmean_subtraction.c&lang=ru#line-53)

Источник: [functions.h:1160](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1160) · [functions.h:1161](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1161)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_mean_subtraction_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1161)


<a id="method-capi_1237832555f3b29c"></a>
## `free_minimum2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_minimum2_local_context ( rt_function_t * f )
```

Освободить local context Minimum2.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_minimum2_local_context`](../ml.lm2#L3300):**

```lm2
ml\nnabla\nnabla_c_runtime\free_minimum2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minimum2.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum2.c&lang=ru#line-53)

Источник: [functions.h:1693](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1693) · [functions.h:1694](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1694)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_minimum2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1694)


<a id="method-capi_839e38b1f7bf17a5"></a>
## `free_minimum_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_minimum_scalar_local_context ( rt_function_t * f )
```

Освободить локальный context MinimumScalar.

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_minimum_scalar_local_context`](../ml.lm2#L3306):**

```lm2
ml\nnabla\nnabla_c_runtime\free_minimum_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [minimum_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fminimum_scalar.c&lang=ru#line-51)

Источник: [functions.h:1725](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1725) · [functions.h:1726](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1726)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_minimum_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1726)


<a id="method-capi_dd356a151a973a06"></a>
## `free_mul2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_mul2_local_context ( rt_function_t * f )
```

Бесплатный локальный context Mul2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_mul2_local_context`](../ml.lm2#L3312):**

```lm2
ml\nnabla\nnabla_c_runtime\free_mul2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mul2.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul2.c&lang=ru#line-74)

Источник: [functions.h:1487](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1487) · [functions.h:1488](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1488)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_mul2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1488)


<a id="method-capi_880b35d49d99e501"></a>
## `free_mul_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_mul_scalar_local_context ( rt_function_t * f )
```

Свободный локальный context MulScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_mul_scalar_local_context`](../ml.lm2#L3318):**

```lm2
ml\nnabla\nnabla_c_runtime\free_mul_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mul_scalar.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fmul_scalar.c&lang=ru#line-69)

Источник: [functions.h:1578](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1578) · [functions.h:1579](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1579)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_mul_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1579)


<a id="method-capi_94f3c3a568f8127f"></a>
## `free_pad_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_pad_local_context ( rt_function_t * f )
```

Локальный context Free Pad

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_pad_local_context`](../ml.lm2#L3324):**

```lm2
ml\nnabla\nnabla_c_runtime\free_pad_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pad.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fpad.c&lang=ru#line-90)

Источник: [functions.h:2603](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2603) · [functions.h:2604](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2604)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_pad_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2604)


<a id="method-capi_319ff3bef1fe7167"></a>
## `free_pow2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_pow2_local_context ( rt_function_t * f )
```

Бесплатный локальный context Pow2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_pow2_local_context`](../ml.lm2#L3330):**

```lm2
ml\nnabla\nnabla_c_runtime\free_pow2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pow2.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow2.c&lang=ru#line-53)

Источник: [functions.h:1538](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1538) · [functions.h:1539](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1539)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_pow2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1539)


<a id="method-capi_b216e78234a5273e"></a>
## `free_pow_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_pow_scalar_local_context ( rt_function_t * f )
```

Бесплатный локальный context PowScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_pow_scalar_local_context`](../ml.lm2#L3336):**

```lm2
ml\nnabla\nnabla_c_runtime\free_pow_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pow_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fpow_scalar.c&lang=ru#line-51)

Источник: [functions.h:1598](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1598) · [functions.h:1599](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1599)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_pow_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1599)


<a id="method-capi_af0b10a3866a2e3e"></a>
## `free_prelu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_prelu_local_context ( rt_function_t * f )
```

Бесплатный локальный context PReLU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_prelu_local_context`](../ml.lm2#L3342):**

```lm2
ml\nnabla\nnabla_c_runtime\free_prelu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [prelu.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fprelu.c&lang=ru#line-76)

Источник: [functions.h:730](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L730) · [functions.h:731](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L731)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: free_prelu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L731)


<a id="method-capi_50a3385bcb5319c5"></a>
## `free_r_div_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_r_div_scalar_local_context ( rt_function_t * f )
```

Бесплатный локальный context RDivScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_r_div_scalar_local_context`](../ml.lm2#L3348):**

```lm2
ml\nnabla\nnabla_c_runtime\free_r_div_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [r_div_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_div_scalar.c&lang=ru#line-51)

Источник: [functions.h:1636](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1636) · [functions.h:1637](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1637)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_r_div_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1637)


<a id="method-capi_a859cc9c441bafff"></a>
## `free_r_pow_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_r_pow_scalar_local_context ( rt_function_t * f )
```

Бесплатный локальный context RPowScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_r_pow_scalar_local_context`](../ml.lm2#L3354):**

```lm2
ml\nnabla\nnabla_c_runtime\free_r_pow_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [r_pow_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_pow_scalar.c&lang=ru#line-51)

Источник: [functions.h:1655](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1655) · [functions.h:1656](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1656)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_r_pow_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1656)


<a id="method-capi_08fad4a89d68eb14"></a>
## `free_r_sub_scalar_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_r_sub_scalar_local_context ( rt_function_t * f )
```

Свободный локальный context RSubScalar

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_r_sub_scalar_local_context`](../ml.lm2#L3360):**

```lm2
ml\nnabla\nnabla_c_runtime\free_r_sub_scalar_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [r_sub_scalar.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fr_sub_scalar.c&lang=ru#line-51)

Источник: [functions.h:1617](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1617) · [functions.h:1618](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1618)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_r_sub_scalar_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1618)


<a id="method-capi_4bfb250ef919b4d7"></a>
## `free_relu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_relu_local_context ( rt_function_t * f )
```

Бесплатный локальный context ReLU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_relu_local_context`](../ml.lm2#L3366):**

```lm2
ml\nnabla\nnabla_c_runtime\free_relu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [relu.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Frelu.c&lang=ru#line-90)

Источник: [functions.h:575](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L575) · [functions.h:576](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L576)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnabla_c_runtime: free_relu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L576)


<a id="method-capi_a23c07afc8727176"></a>
## `free_reshape_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_reshape_local_context ( rt_function_t * f )
```

Бесплатное изменение локального context

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_reshape_local_context`](../ml.lm2#L3372):**

```lm2
ml\nnabla\nnabla_c_runtime\free_reshape_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [reshape.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Freshape.c&lang=ru#line-83)

Источник: [functions.h:2786](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2786) · [functions.h:2787](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2787)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_reshape_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2787)


<a id="method-capi_bc59c96fa6b796dc"></a>
## `free_round_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_round_local_context ( rt_function_t * f )
```

Бесплатный раунд в местном context

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_round_local_context`](../ml.lm2#L3378):**

```lm2
ml\nnabla\nnabla_c_runtime\free_round_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [round.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fmath%2Fround.c&lang=ru#line-75)

Источник: [functions.h:2295](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2295) · [functions.h:2296](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2296)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_round_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2296)


<a id="method-capi_28ed0a7a4c290114"></a>
## `free_selu_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_selu_local_context ( rt_function_t * f )
```

Бесплатный локальный context SELU

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_selu_local_context`](../ml.lm2#L3384):**

```lm2
ml\nnabla\nnabla_c_runtime\free_selu_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [selu.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fselu.c&lang=ru#line-40)

Источник: [functions.h:672](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L672) · [functions.h:673](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L673)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_selu_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L673)


<a id="method-capi_2c523d04c5c03512"></a>
## `free_shift_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_shift_local_context ( rt_function_t * f )
```

Местный context Free Shift

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_shift_local_context`](../ml.lm2#L3390):**

```lm2
ml\nnabla\nnabla_c_runtime\free_shift_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [shift.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fshift.c&lang=ru#line-102)

Источник: [functions.h:2744](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2744) · [functions.h:2745](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2745)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_shift_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2745)


<a id="method-capi_d02eb93e3da8ffd8"></a>
## `free_sigmoid_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_sigmoid_local_context ( rt_function_t * f )
```

Свободный локальный context сигмовидной кишки

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_sigmoid_local_context`](../ml.lm2#L3396):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sigmoid_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sigmoid.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsigmoid.c&lang=ru#line-78)

Источник: [functions.h:530](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L530) · [functions.h:531](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L531)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_sigmoid_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L531)


<a id="method-capi_bda6fc2c0b3374dd"></a>
## `free_sign_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_sign_local_context ( rt_function_t * f )
```

Бесплатный знак в местном context

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_sign_local_context`](../ml.lm2#L3402):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sign_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sign.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Flogical%2Fsign.c&lang=ru#line-40)

Источник: [functions.h:1680](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1680) · [functions.h:1681](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1681)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_sign_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1681)


<a id="method-capi_2d48eaa9a8a26d7b"></a>
## `free_slice_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_slice_local_context ( rt_function_t * f )
```

Локальный context Free Slice

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_slice_local_context`](../ml.lm2#L3408):**

```lm2
ml\nnabla\nnabla_c_runtime\free_slice_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [slice.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fslice.c&lang=ru#line-94)

Источник: [functions.h:2574](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2574) · [functions.h:2575](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2575)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_slice_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2575)


<a id="method-capi_86062892295d5564"></a>
## `free_softmax_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_softmax_local_context ( rt_function_t * f )
```

Бесплатный локальный context Softmax

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_softmax_local_context`](../ml.lm2#L3414):**

```lm2
ml\nnabla\nnabla_c_runtime\free_softmax_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [softmax.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fsoftmax.c&lang=ru#line-73)

Источник: [functions.h:614](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L614) · [functions.h:615](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L615)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_softmax_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L615)


<a id="method-capi_894a4b745a7b23c4"></a>
## `free_split_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_split_local_context ( rt_function_t * f )
```

Свободный локальный context Сплита

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_split_local_context`](../ml.lm2#L3420):**

```lm2
ml\nnabla\nnabla_c_runtime\free_split_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [split.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fsplit.c&lang=ru#line-73)

Источник: [functions.h:2534](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2534) · [functions.h:2535](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2535)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_split_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2535)


<a id="method-capi_b8f18d0f0f8e3606"></a>
## `free_stack_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_stack_local_context ( rt_function_t * f )
```

Локальный context бесплатного stack

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_stack_local_context`](../ml.lm2#L3426):**

```lm2
ml\nnabla\nnabla_c_runtime\free_stack_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stack.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Fstack.c&lang=ru#line-70)

Источник: [functions.h:2553](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2553) · [functions.h:2554](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2554)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_stack_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2554)


<a id="method-capi_e34038c0f71440c6"></a>
## `free_sub2_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_sub2_local_context ( rt_function_t * f )
```

Бесплатный локальный context Sub2

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_sub2_local_context`](../ml.lm2#L3432):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sub2_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sub2.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farithmetic%2Fsub2.c&lang=ru#line-74)

Источник: [functions.h:1468](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1468) · [functions.h:1469](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1469)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_sub2_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1469)


<a id="method-capi_7ef1d0dfc98b3224"></a>
## `free_sum_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_sum_local_context ( rt_function_t * f )
```

Свободная сумма в местном context

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_sum_local_context`](../ml.lm2#L3438):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sum_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sum.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Freduction%2Fsum.c&lang=ru#line-76)

Источник: [functions.h:1219](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1219) · [functions.h:1220](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1220)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_sum_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L1220)


<a id="method-capi_7742a0cef16ba174"></a>
## `free_sum_pooling_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_sum_pooling_local_context ( rt_function_t * f )
```

Бесплатный локальный context SumPooling

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_sum_pooling_local_context`](../ml.lm2#L3444):**

```lm2
ml\nnabla\nnabla_c_runtime\free_sum_pooling_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sum_pooling.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Fsum_pooling.c&lang=ru#line-35)

Источник: [functions.h:456](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L456) · [functions.h:457](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L457)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_sum_pooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L457)


<a id="method-capi_6b507c0e0df03c51"></a>
## `free_swish_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_swish_local_context ( rt_function_t * f )
```

Бесплатный местный context Swish

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_swish_local_context`](../ml.lm2#L3450):**

```lm2
ml\nnabla\nnabla_c_runtime\free_swish_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [swish.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Fswish.c&lang=ru#line-77)

Источник: [functions.h:543](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L543) · [functions.h:544](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L544)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_swish_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L544)


<a id="method-capi_7da2eec1b6672d88"></a>
## `free_tanh_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_tanh_local_context ( rt_function_t * f )
```

Свободный местный context Таня

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_tanh_local_context`](../ml.lm2#L3456):**

```lm2
ml\nnabla\nnabla_c_runtime\free_tanh_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tanh.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Factivation%2Ftanh.c&lang=ru#line-72)

Источник: [functions.h:556](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L556) · [functions.h:557](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L557)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_tanh_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L557)


<a id="method-capi_748c575bd0a6336b"></a>
## `free_transpose_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_transpose_local_context ( rt_function_t * f )
```

Свободное транспонирование локального context

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_transpose_local_context`](../ml.lm2#L3462):**

```lm2
ml\nnabla\nnabla_c_runtime\free_transpose_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [transpose.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Farray%2Ftranspose.c&lang=ru#line-92)

Источник: [functions.h:2622](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2622) · [functions.h:2623](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2623)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_transpose_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L2623)


<a id="method-capi_399f79d4e4e2fe49"></a>
## `free_unpooling_local_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@rt_function_t` | Экземпляр операции нейросети с аргументами и состоянием выполнения. † |

**Тип результата LMX:** `rt_function_error_t`.

```c
rt_function_error_t free_unpooling_local_context ( rt_function_t * f )
```

Бесплатное удаление локального context

**Нативный результат:** `rt_function_error_t`.

**Форма вызова [`free_unpooling_local_context`](../ml.lm2#L3468):**

```lm2
ml\nnabla\nnabla_c_runtime\free_unpooling_local_context(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unpooling.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Ffunctions%2Fimplements%2Fneural_network%2Funpooling.c&lang=ru#line-87)

Источник: [functions.h:476](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L476) · [functions.h:477](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L477)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: free_unpooling_local_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/functions.h#L477)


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

**Форма вызова [`lmx_nnabla_initialize_nnb`](../ml.lm2#L2144):**

```lm2
ml\nnabla\nnabla_c_runtime\lmx_nnabla_initialize_nnb(input_context input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nnb_checked.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fsrc%2Fnnb_checked.c&lang=ru#line-126)

Источник: [lmx_nnabla_nnb.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/nnabla_c_runtime/include/lmx_nnabla_nnb.h#L27)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime](https://github.com/sony/nnabla-c-runtime)


<a id="method-capi_bf6ef0a2670a7b10"></a>
## `lmx_nnabla_validate_nnb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Байты сериализованной модели NNB для проверки совместимости формата и инициализации среды. † |
| `size` | `size_t` | Доступный размер сериализованной модели NNB в байтах. † |

**Тип результата LMX:** `int`.

```c
int lmx_nnabla_validate_nnb ( const void * data , size_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_nnabla_validate_nnb`](../ml.lm2#L2114):**

```lm2
ml\nnabla\nnabla_c_runtime\lmx_nnabla_validate_nnb(input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nnb_checked.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fsrc%2Fnnb_checked.c&lang=ru#line-65)

Источник: [lmx_nnabla_nnb.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/nnabla_c_runtime/include/lmx_nnabla_nnb.h#L26)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime](https://github.com/sony/nnabla-c-runtime)


<a id="method-capi_0cbb6064365e6d3c"></a>
## `rt_add_callback`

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

Добавьте callback в context времени выполнения.

**Результат:** `rt_return_value_t`

**Форма вызова [`rt_add_callback`](../ml.lm2#L2130):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_add_callback(input_context input_type input_allocate_local_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-44) · [nnabla_c_runtime/src/runtime/runtime.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-74)

Источник: [runtime.h:159](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L159) · [runtime.h:164](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L164)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_add_callback](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L164)


<a id="method-capi_a053ee6d3dfef8cb"></a>
## `rt_allocate_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@rt_context_pointer` | [out] pointer на созданный context. Его необходимо освободить с помощью @ref rt_free_context(). |

**Тип результата LMX:** `rt_return_value_t`.

```c
rt_return_value_t rt_allocate_context ( rt_context_pointer * context )
```

Создайте context времени выполнения. В этой function выделяется только context времени выполнения. Вы должны инициализировать context с помощью `rt_initialize_context`.

**Результат:** `rt_return_value_t`

**Форма вызова [`rt_allocate_context`](../ml.lm2#L2340):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_allocate_context(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-30) · [nnabla_c_runtime/src/runtime/runtime.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-30)

Источник: [runtime.h:151](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L151) · [runtime.h:157](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L157)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_allocate_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L157)


<a id="method-capi_32da5c15bfc12106"></a>
## `rt_c_runtime_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr_const`.

```c
const char * const rt_c_runtime_version ( void )
```

вернуть string версии среды выполнения c

**Нативный результат:** `const char * const`.

**Форма вызова [`rt_c_runtime_version`](../ml.lm2#L2306):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_c_runtime_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-237) · [nnabla_c_runtime/src/runtime/runtime.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-399)

Источник: [runtime.h:316](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L316) · [runtime.h:317](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L317)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_c_runtime_version](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L317)


<a id="method-capi_6fd75676788467ad"></a>
## `rt_forward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |

**Тип результата LMX:** `rt_return_value_t`.

```c
rt_return_value_t rt_forward ( rt_context_pointer context )
```

Выполнить упреждающий расчет.

**Результат:** `rt_return_value_t`

**Форма вызова [`rt_forward`](../ml.lm2#L3508):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_forward(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-226) · [nnabla_c_runtime/src/runtime/runtime.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-373)

Источник: [runtime.h:292](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L292) · [runtime.h:295](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L295)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_forward](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L295)


<a id="method-capi_abc7864c9fbe511f"></a>
## `rt_free_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@rt_context_pointer` | [in] |

**Тип результата LMX:** `rt_return_value_t`.

```c
rt_return_value_t rt_free_context ( rt_context_pointer * context )
```

Свободный context.

**Результат:** `rt_return_value_t`

**Форма вызова [`rt_free_context`](../ml.lm2#L2347):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_free_context(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-161) · [nnabla_c_runtime/src/runtime/runtime.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-248)

Источник: [runtime.h:205](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L205) · [runtime.h:208](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L208)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_free_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L208)


<a id="method-capi_995b1cfa76d1d63b"></a>
## `rt_initialize_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [out] pointer на созданный context. Его необходимо освободить с помощью @ref rt_free_context(). |
| `network` | `@nn_network_t` | [in] |

**Тип результата LMX:** `rt_return_value_t`.

```c
rt_return_value_t rt_initialize_context ( rt_context_pointer context , nn_network_t * network )
```

Инициализируйте context времени выполнения с помощью анализа `nn_network_t`. Инициализируйте все function в context и подготовьте прямой расчет.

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

**Результат:** `rt_return_value_t`

**Форма вызова [`rt_initialize_context`](../ml.lm2#L2159):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_initialize_context(input_context input_network)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-61) · [nnabla_c_runtime/src/runtime/runtime.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-104)

Источник: [runtime.h:169](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L169) · [runtime.h:202](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L202)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_initialize_context](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L202)


<a id="method-capi_2808dfbd7aa994bd"></a>
## `rt_input_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `@`.

```c
void * rt_input_buffer ( rt_context_pointer context , size_t index )
```

Получить input buffer по индексному примечанию: эту function можно использовать в целях отладки.

**Результат:** pointer

**Форма вызова [`rt_input_buffer`](../ml.lm2#L2210):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_buffer(input_context input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-215) · [nnabla_c_runtime/src/runtime/runtime.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-318)

Источник: [runtime.h:235](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L235) · [runtime.h:240](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L240)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_input_buffer](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L240)


<a id="method-capi_04972c92424587f8"></a>
## `rt_input_dimension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_input_dimension ( rt_context_pointer context , size_t index )
```

Получить измерение входных данных по index

**Результат:** Размер размера

**Форма вызова [`rt_input_dimension`](../ml.lm2#L2173):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_dimension(input_context input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-211) · [nnabla_c_runtime/src/runtime/runtime.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-307)

Источник: [runtime.h:221](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L221) · [runtime.h:225](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L225)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_input_dimension](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L225)


<a id="method-capi_f458dc82f69b2b94"></a>
## `rt_input_shape`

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

Размер формы shape_index.

**Результат:** Размер

**Форма вызова [`rt_input_shape`](../ml.lm2#L2257):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_shape(input_context input_index input_shape_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-213) · [nnabla_c_runtime/src/runtime/runtime.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-312)

Источник: [runtime.h:227](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L227) · [runtime.h:232](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L232)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_input_shape](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L232)


<a id="method-capi_8687f6f531099ef7"></a>
## `rt_input_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_input_size ( rt_context_pointer context , size_t index )
```

Размер входных данных по index

**Результат:** Размер данных

**Форма вызова [`rt_input_size`](../ml.lm2#L2181):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_size(input_context input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-209) · [nnabla_c_runtime/src/runtime/runtime.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-293)

Источник: [runtime.h:215](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L215) · [runtime.h:219](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L219)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_input_size](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L219)


<a id="method-capi_b5bcd6010ee364d7"></a>
## `rt_input_variable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `@nn_variable_t`.

```c
nn_variable_t * rt_input_variable ( rt_context_pointer context , size_t index )
```

Получить описание входной переменной по index. Эта function получает описание переменной, такое как datatype, положение с плавающей запятой (например, 0.5 означает fp = 1) и т. д. Примечание. Эту function можно использовать в целях отладки.

**Результат:** pointer на описание переменной.

**Форма вызова [`rt_input_variable`](../ml.lm2#L2232):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_input_variable(input_context input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-224) · [nnabla_c_runtime/src/runtime/runtime.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-357)

Источник: [runtime.h:274](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L274) · [runtime.h:281](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L281)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_input_variable](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L281)


<a id="method-capi_13c3614275336dfe"></a>
## `rt_nnabla_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr_const`.

```c
const char * const rt_nnabla_version ( void )
```

вернуть string версии nnabla

**Нативный результат:** `const char * const`.

**Форма вызова [`rt_nnabla_version`](../ml.lm2#L2312):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnabla_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-236) · [nnabla_c_runtime/src/runtime/runtime.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-397)

Источник: [runtime.h:313](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L313) · [runtime.h:314](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L314)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_nnabla_version](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L314)


<a id="method-capi_bc04d706a56fdb1a"></a>
## `rt_nnb_revision`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr_const`.

```c
const char * const rt_nnb_revision ( void )
```

вернуть редакцию nnb

**Нативный результат:** `const char * const`.

**Форма вызова [`rt_nnb_revision`](../ml.lm2#L2318):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnb_revision()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-242) · [nnabla_c_runtime/src/runtime/runtime.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-403)

Источник: [runtime.h:322](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L322) · [runtime.h:323](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L323)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_nnb_revision](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L323)


<a id="method-capi_ba13fbc7a4db6d45"></a>
## `rt_nnb_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_int`.

```c
const int rt_nnb_version ( void )
```

вернуть номер версии nnb

**Нативный результат:** `const int`.

**Пример LMX:**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnb_version()
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 3. Пример не запускался (NOT_RUN).

**Форма вызова [`rt_nnb_version`](../ml.lm2#L2327):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnb_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-238) · [nnabla_c_runtime/src/runtime/runtime.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-401)

Источник: [runtime.h:319](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L319) · [runtime.h:320](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L320)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_nnb_version](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L320)


<a id="method-capi_94f0e8bd75b127bf"></a>
## `rt_num_of_input`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_num_of_input ( rt_context_pointer context )
```

Получить количество сетевых входов.

**Результат:** Количество входов

**Форма вызова [`rt_num_of_input`](../ml.lm2#L3490):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_num_of_input(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-207) · [nnabla_c_runtime/src/runtime/runtime.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-289)

Источник: [runtime.h:210](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L210) · [runtime.h:213](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L213)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_num_of_input](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L213)


<a id="method-capi_26cec71d738841ee"></a>
## `rt_num_of_output`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_num_of_output ( rt_context_pointer context )
```

Получить количество сетевых выходов.

**Результат:** Количество выходов

**Форма вызова [`rt_num_of_output`](../ml.lm2#L3497):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_num_of_output(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-208) · [nnabla_c_runtime/src/runtime/runtime.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-323)

Источник: [runtime.h:242](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L242) · [runtime.h:245](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L245)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_num_of_output](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L245)


<a id="method-capi_971e85d3d56dbe3c"></a>
## `rt_output_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `@`.

```c
void * rt_output_buffer ( rt_context_pointer context , size_t index )
```

Получить output buffer в индексном примечании: эту function можно использовать в целях отладки.

**Результат:** pointer

**Форма вызова [`rt_output_buffer`](../ml.lm2#L2218):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_buffer(input_context input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-216) · [nnabla_c_runtime/src/runtime/runtime.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-352)

Источник: [runtime.h:267](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L267) · [runtime.h:272](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L272)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_output_buffer](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L272)


<a id="method-capi_a987b954dca43e9b"></a>
## `rt_output_dimension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_output_dimension ( rt_context_pointer context , size_t index )
```

Получить измерение выходных данных по index

**Результат:** Размер размера

**Форма вызова [`rt_output_dimension`](../ml.lm2#L2189):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_dimension(input_context input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-212) · [nnabla_c_runtime/src/runtime/runtime.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-341)

Источник: [runtime.h:253](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L253) · [runtime.h:257](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L257)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_output_dimension](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L257)


<a id="method-capi_833c153b1de6df78"></a>
## `rt_output_shape`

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

Размер формы shape_index.

**Результат:** Размер

**Форма вызова [`rt_output_shape`](../ml.lm2#L2266):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_shape(input_context input_index input_shape_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-214) · [nnabla_c_runtime/src/runtime/runtime.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-346)

Источник: [runtime.h:259](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L259) · [runtime.h:264](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L264)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_output_shape](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L264)


<a id="method-capi_28f5bf46de8a0dfb"></a>
## `rt_output_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `int`.

```c
int rt_output_size ( rt_context_pointer context , size_t index )
```

Размер выходных данных по index

**Результат:** Размер данных

**Форма вызова [`rt_output_size`](../ml.lm2#L2197):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_size(input_context input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-210) · [nnabla_c_runtime/src/runtime/runtime.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-327)

Источник: [runtime.h:247](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L247) · [runtime.h:251](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L251)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_output_size](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L251)


<a id="method-capi_ca20214b674c778e"></a>
## `rt_output_variable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `rt_context_pointer` | [in] |
| `index` | `size_t` | [in] |

**Тип результата LMX:** `@nn_variable_t`.

```c
nn_variable_t * rt_output_variable ( rt_context_pointer context , size_t index )
```

Получить описание выходной переменной по index. Эта function получает описание переменной, такое как datatype, положение с плавающей запятой (например, 0.5 означает fp=1) и т. д. Примечание. Эту function можно использовать в целях отладки.

**Результат:** pointer на описание переменной.

**Форма вызова [`rt_output_variable`](../ml.lm2#L2241):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_output_variable(input_context input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-225) · [nnabla_c_runtime/src/runtime/runtime.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-365)

Источник: [runtime.h:283](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L283) · [runtime.h:290](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L290)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_output_variable](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L290)


<a id="method-capi_8553347ed4ad0f7f"></a>
## `rt_set_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `user_free` | `lmx_nnabla_rt_set_free_user_free_callback` | [in] |

```c
void rt_set_free ( void ( * user_free ) ( void * ptr ) )
```

Пользователь устанавливает свободную функцию.

**Нативный результат:** `void`.

**Форма вызова [`rt_set_free`](../ml.lm2#L2042):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_free(input_user_free)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-42) · [nnabla_c_runtime/src/runtime/runtime.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-66)

Источник: [runtime.h:309](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L309) · [runtime.h:311](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L311)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_set_free](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L311)


<a id="method-capi_c43222506a7d1d2f"></a>
## `rt_set_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `user_malloc` | `lmx_nnabla_rt_set_malloc_user_malloc_callback` | [in] |

```c
void rt_set_malloc ( void * ( * user_malloc ) ( size_t size ) )
```

пользователь установил функцию malloc.

**Нативный результат:** `void`.

**Форма вызова [`rt_set_malloc`](../ml.lm2#L2062):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_malloc(input_user_malloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-41) · [nnabla_c_runtime/src/runtime/runtime.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-58)

Источник: [runtime.h:305](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L305) · [runtime.h:307](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L307)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_set_malloc](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L307)


<a id="method-capi_d6bb4ddce729a7a3"></a>
## `rt_set_variable_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `user_free` | `lmx_nnabla_rt_set_variable_free_user_free_callback` | [in] |

```c
void rt_set_variable_free ( void ( * user_free ) ( void * ptr ) )
```

пользовательская переменная, свободная функция.

**Нативный результат:** `void`.

**Форма вызова [`rt_set_variable_free`](../ml.lm2#L2082):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_variable_free(input_user_free)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-40) · [nnabla_c_runtime/src/runtime/runtime.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-50)

Источник: [runtime.h:301](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L301) · [runtime.h:303](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L303)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_set_variable_free](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L303)


<a id="method-capi_dd8fe2de86e79c30"></a>
## `rt_set_variable_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `user_malloc` | `lmx_nnabla_rt_set_variable_malloc_user_malloc_callback` | [in] |

```c
void rt_set_variable_malloc ( void * ( * user_malloc ) ( size_t size ) )
```

Пользователь устанавливает переменную malloc func.

**Нативный результат:** `void`.

**Форма вызова [`rt_set_variable_malloc`](../ml.lm2#L2102):**

```lm2
ml\nnabla\nnabla_c_runtime\rt_set_variable_malloc(input_user_malloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [compat/src/runtime/runtime.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Fcompat%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-39) · [nnabla_c_runtime/src/runtime/runtime.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnabla_c_runtime%2Fsrc%2Fruntime%2Fruntime.c&lang=ru#line-42)

Источник: [runtime.h:297](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L297) · [runtime.h:299](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L299)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnabla_c_runtime: rt_set_variable_malloc](https://github.com/sony/nnabla-c-runtime/blob/8ca090d0ca3e1bf36beec897bde83872ff8f438d/include/nnablart/runtime.h#L299)
