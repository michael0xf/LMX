# tensors:utensil — справка по методам

Закреплённая версия исходников: `pinned upstream snapshot 2026-07-13`. Лицензия: Apache-2.0.

<a id="example"></a>
## Пример на LMX · `ut_mse`

В тензоре прогноза лежат 1 и 3, в целевом тензоре — 1 и 1. Оценим средний квадрат ошибки. Градиент не нужен, передадим для него пустой указатель.

```lm2
MeanSquareLoss:
    prediction :@tensor.utensil\ut_tensor
    target :@tensor.utensil\ut_tensor
    gradient :@tensor.utensil\ut_tensor
    return: float
    run:
        return: tensor.utensil\ut_mse(prediction target gradient)
```

Квадраты разностей равны 0 и 4. Их среднее равно 2.

[`ut_mse`](#method-capi_39f1c95ba963d9cb)

## Практические примеры

- [Произведение матриц Utensil](#scenario-more_science_utensil_matrix_product)

## Примеры вызовов

[`ut_clone`](#worked-capi_8dbff3b9f9b59fd7) · [`ut_global_avgpool2d`](#worked-capi_5c1951294be48454) · [`ut_layernorm_alloc`](#worked-capi_8149f5151d020171) · [`ut_linear_forward`](#worked-capi_8f9847aea7bbb0c2)

[`ut_lstm_free`](#worked-capi_92ec5eff87bb8ad3) · [`ut_randn`](#worked-capi_b6beaacb0d6c64bb) · [`ut_sgd_free`](#worked-capi_3272f0466d3f1099)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_e871f22b6286960e"></a>
## `ew_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Место для результата операции. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `b` | `const: @float` | Второй входной массив float; вычитание и деление вычисляют a минус b и a, делённое на b. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_add ( float * out , const float * a , const float * b , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_add`](../tensor.lm2#L1236):**

```lm2
tensor.utensil\ew_add(input_out input_a input_b input_n)
```

**Реализация в заголовке:** [utensil.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1155) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

Источник: [utensil.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1155) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_085c65e734954d94"></a>
## `ew_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `b` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `kern` | `const: @char` | Имя вычислительного ядра Metal для реализации поэлементной операции на GPU. † |
| `fn` | `ew_binary_fn_callback` | Функция CPU, получающая выход, входной массив или массивы и число элементов. † |

**Тип результата LMX:** `@ut_tensor`.

```c
static ut_tensor * ew_binary ( ut_tensor * a , ut_tensor * b , const char * kern , void ( * fn ) ( float * , const float * , const float * , int ) )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ew_binary`](../tensor.lm2#L2061):**

```lm2
tensor.utensil\ew_binary(input_a input_b input_kern input_fn)
```

**Реализация в заголовке:** [utensil.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1182) · [LMX adapter: tensor.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2046)

Источник: [utensil.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1182) · [LMX adapter: tensor.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2046)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_4fd522c4c1c363b1"></a>
## `ew_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Место для результата операции. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `b` | `const: @float` | Второй входной массив float; вычитание и деление вычисляют a минус b и a, делённое на b. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_div ( float * out , const float * a , const float * b , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_div`](../tensor.lm2#L1248):**

```lm2
tensor.utensil\ew_div(input_out input_a input_b input_n)
```

**Реализация в заголовке:** [utensil.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1164) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

Источник: [utensil.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1164) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_6dd67b0735212499"></a>
## `ew_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Массив назначения для поэлементно преобразованных значений. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_exp ( float * out , const float * a , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_exp`](../tensor.lm2#L1289):**

```lm2
tensor.utensil\ew_exp(input_out input_a input_n)
```

**Реализация в заголовке:** [utensil.h:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1134) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

Источник: [utensil.h:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1134) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_865df414a4cd29bf"></a>
## `ew_hardsigmoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Массив назначения для поэлементно преобразованных значений. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_hardsigmoid ( float * out , const float * a , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_hardsigmoid`](../tensor.lm2#L1300):**

```lm2
tensor.utensil\ew_hardsigmoid(input_out input_a input_n)
```

**Реализация в заголовке:** [utensil.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1149) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

Источник: [utensil.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1149) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_2d6ff3fb9a1a2678"></a>
## `ew_hardswish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Массив назначения для поэлементно преобразованных значений. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_hardswish ( float * out , const float * a , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_hardswish`](../tensor.lm2#L1311):**

```lm2
tensor.utensil\ew_hardswish(input_out input_a input_n)
```

**Реализация в заголовке:** [utensil.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1152) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

Источник: [utensil.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1152) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_02ce32afc8026286"></a>
## `ew_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Место для результата операции. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `b` | `const: @float` | Второй входной массив float; вычитание и деление вычисляют a минус b и a, делённое на b. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_mul ( float * out , const float * a , const float * b , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_mul`](../tensor.lm2#L1260):**

```lm2
tensor.utensil\ew_mul(input_out input_a input_b input_n)
```

**Реализация в заголовке:** [utensil.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1161) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

Источник: [utensil.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1161) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_267b0ee571ca14e8"></a>
## `ew_neg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Массив назначения для поэлементно преобразованных значений. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_neg ( float * out , const float * a , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_neg`](../tensor.lm2#L1322):**

```lm2
tensor.utensil\ew_neg(input_out input_a input_n)
```

**Реализация в заголовке:** [utensil.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1131) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

Источник: [utensil.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1131) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_cc68fae88512fecc"></a>
## `ew_relu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Массив назначения для поэлементно преобразованных значений. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_relu ( float * out , const float * a , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_relu`](../tensor.lm2#L1333):**

```lm2
tensor.utensil\ew_relu(input_out input_a input_n)
```

**Реализация в заголовке:** [utensil.h:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1143) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

Источник: [utensil.h:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1143) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_0ad7f5b083f9a609"></a>
## `ew_relu6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Массив назначения для поэлементно преобразованных значений. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_relu6 ( float * out , const float * a , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_relu6`](../tensor.lm2#L1344):**

```lm2
tensor.utensil\ew_relu6(input_out input_a input_n)
```

**Реализация в заголовке:** [utensil.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1146) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

Источник: [utensil.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1146) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_0c60b894c8c18922"></a>
## `ew_sigmoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Массив назначения для поэлементно преобразованных значений. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_sigmoid ( float * out , const float * a , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_sigmoid`](../tensor.lm2#L1355):**

```lm2
tensor.utensil\ew_sigmoid(input_out input_a input_n)
```

**Реализация в заголовке:** [utensil.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1137) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

Источник: [utensil.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1137) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_6f1f2850407cd481"></a>
## `ew_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Место для результата операции. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `b` | `const: @float` | Второй входной массив float; вычитание и деление вычисляют a минус b и a, делённое на b. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_sub ( float * out , const float * a , const float * b , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_sub`](../tensor.lm2#L1272):**

```lm2
tensor.utensil\ew_sub(input_out input_a input_b input_n)
```

**Реализация в заголовке:** [utensil.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1158) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

Источник: [utensil.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1158) · [LMX adapter: tensor.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1223)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_c105a1a0a4fdc4f8"></a>
## `ew_tanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@float` | Массив назначения для поэлементно преобразованных значений. † |
| `a` | `const: @float` | Первый или единственный входной массив float для поэлементной операции. † |
| `n` | `int` | Число обрабатываемых элементов float. † |

```c
static void ew_tanh ( float * out , const float * a , int n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ew_tanh`](../tensor.lm2#L1366):**

```lm2
tensor.utensil\ew_tanh(input_out input_a input_n)
```

**Реализация в заголовке:** [utensil.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1140) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

Источник: [utensil.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1140) · [LMX adapter: tensor.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1277)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_2b46ff4a774d494d"></a>
## `ew_unary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `kern` | `const: @char` | Имя вычислительного ядра Metal для реализации поэлементной операции на GPU. † |
| `fn` | `ew_unary_fn_callback` | Функция CPU, получающая выход, входной массив или массивы и число элементов. † |

**Тип результата LMX:** `@ut_tensor`.

```c
static ut_tensor * ew_unary ( ut_tensor * a , const char * kern , void ( * fn ) ( float * , const float * , int ) )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ew_unary`](../tensor.lm2#L1824):**

```lm2
tensor.utensil\ew_unary(input_a input_kern input_fn)
```

**Реализация в заголовке:** [utensil.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1167) · [LMX adapter: tensor.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1810)

Источник: [utensil.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1167) · [LMX adapter: tensor.lm2:1810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1810)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_0b91f3608b77d01b"></a>
## `gemm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @float` | Левая матрица в C = op(A) × op(B). † |
| `b` | `const: @float` | Правая матрица в C = op(A) × op(B). † |
| `c` | `@float` | Матрица назначения для произведения. † |
| `m` | `int` | Число строк выходной матрицы. † |
| `n` | `int` | Число столбцов выходной матрицы. † |
| `k` | `int` | Общее внутреннее измерение произведения матриц. † |
| `ta` | `native_bool` | Использовать транспонированную форму левой матрицы. † |
| `tb` | `native_bool` | Использовать транспонированную форму правой матрицы. † |

```c
static void gemm ( const float * a , const float * b , float * c , int m , int n , int k , bool ta , bool tb )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`gemm`](../tensor.lm2#L1006):**

```lm2
tensor.utensil\gemm(input_a input_b input_c input_m input_n input_k input_ta input_tb)
```

**Реализация в заголовке:** [utensil.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1235) · [LMX adapter: tensor.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-988)

Источник: [utensil.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1235) · [LMX adapter: tensor.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-988)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_e73600adbdf136ec"></a>
## `ut_adam_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `@@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `n` | `int` | Число тензоров параметров, подключённых к оптимизатору. † |
| `lr` | `float` | Размер шага, масштабирующий обновления параметров оптимизатором. † |
| `beta1` | `float` | Коэффициент экспоненциального усреднения первого момента градиента. † |
| `beta2` | `float` | Коэффициент экспоненциального усреднения второго момента квадрата градиента. † |
| `eps` | `float` | Стабилизирующее слагаемое знаменателя адаптивного обновления. † |
| `wd` | `float` | Коэффициент независимого затухания весов в обновлении AdamW. † |

**Тип результата LMX:** `ut_adam`.

```c
ut_adam ut_adam_alloc ( ut_tensor * * params , int n , float lr , float beta1 , float beta2 , float eps , float wd )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_adam`.

**Форма вызова [`ut_adam_alloc`](../tensor.lm2#L1407):**

```lm2
tensor.utensil\ut_adam_alloc(input_params input_n input_lr input_beta1 input_beta2 input_eps input_wd)
```

**Реализация в заголовке:** [utensil.h:2879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2879) · [LMX adapter: tensor.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1390)

Источник: [utensil.h:2879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2879) · [LMX adapter: tensor.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1390)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_aa9ef598a469c5a3"></a>
## `ut_adam_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `o` | `@ut_adam` | Оптимизатор Adam с параметрами, аккумуляторами градиентов, первыми/вторыми моментами, настройками обучения и счётчиком шагов. † |

```c
void ut_adam_free ( ut_adam * o )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_adam_free`](../tensor.lm2#L2133):**

```lm2
tensor.utensil\ut_adam_free(input_o)
```

**Реализация в заголовке:** [utensil.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2924) · [LMX adapter: tensor.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2124)

Источник: [utensil.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2924) · [LMX adapter: tensor.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2124)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_9e39a0f2c0dd62a4"></a>
## `ut_adam_step`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `o` | `@ut_adam` | Оптимизатор Adam с параметрами, аккумуляторами градиентов, первыми/вторыми моментами, настройками обучения и счётчиком шагов. † |
| `clip` | `float` | Предел абсолютной величины каждого элемента градиента перед обновлением параметров. † |

```c
void ut_adam_step ( ut_adam * o , float clip )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_adam_step`](../tensor.lm2#L1423):**

```lm2
tensor.utensil\ut_adam_step(input_o input_clip)
```

**Реализация в заголовке:** [utensil.h:2898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2898) · [LMX adapter: tensor.lm2:1412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1412)

Источник: [utensil.h:2898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2898) · [LMX adapter: tensor.lm2:1412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1412)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_52be36968b5e4ae4"></a>
## `ut_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `b` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_add ( ut_tensor * a , ut_tensor * b )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_add`](../tensor.lm2#L2451):**

```lm2
tensor.utensil\ut_add(input_a input_b)
```

**Реализация в заголовке:** [utensil.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1209) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

Источник: [utensil.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1209) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_59c8723362d40f5e"></a>
## `ut_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndim` | `int` | Количество элементов `dim`. † |
| `dim` | `const: @int` | Массив длин измерений тензора. † |
| `dev` | `ut_dev` | Устройство вычислений и хранения: CPU либо GPU Metal. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_alloc ( int ndim , const int * dim , ut_dev dev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_alloc`](../tensor.lm2#L1060):**

```lm2
tensor.utensil\ut_alloc(input_ndim input_dim input_dev)
```

**Реализация в заголовке:** [utensil.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-993) · [LMX adapter: tensor.lm2:1047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1047)

Источник: [utensil.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-993) · [LMX adapter: tensor.lm2:1047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1047)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_34f7cef6fb928adb"></a>
## `ut_avgpool2d`

(заполнение считается нулевым, что соответствует count_include_pad = True по умолчанию PyTorch)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@ut_tensor` | [N,C,H,W] -> [N,C,Ho,Wo], среднее значение для каждого окна kh x kw на канал |
| `kh` | `int` | Высота ядра свёртки или усреднения в пространственных элементах. † |
| `kw` | `int` | Ширина ядра свёртки или усреднения в пространственных элементах. † |
| `stride` | `int` | Пространственный шаг между соседними окнами. † |
| `pad` | `int` | Ширина симметричного нулевого дополнения с каждой пространственной стороны. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_avgpool2d ( ut_tensor * x , int kh , int kw , int stride , int pad )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_avgpool2d`](../tensor.lm2#L1961):**

```lm2
tensor.utensil\ut_avgpool2d(input_x input_kh input_kw input_stride input_pad)
```

**Реализация в заголовке:** [utensil.h:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2691) · [LMX adapter: tensor.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1946)

Источник: [utensil.h:2689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2689) · [LMX adapter: tensor.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1946) · [utensil.h:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2691) · [LMX adapter: tensor.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1946)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_4da17210055bc61b"></a>
## `ut_avgpool2d_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `grad_out` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `N` | `int` | Число элементов пакета. † |
| `C` | `int` | Число входных каналов. † |
| `H` | `int` | Высота входного изображения в пространственных элементах. † |
| `W` | `int` | Ширина входного изображения в пространственных элементах. † |
| `kh` | `int` | Высота ядра свёртки или усреднения в пространственных элементах. † |
| `kw` | `int` | Ширина ядра свёртки или усреднения в пространственных элементах. † |
| `stride` | `int` | Пространственный шаг между соседними окнами. † |
| `pad` | `int` | Ширина симметричного нулевого дополнения с каждой пространственной стороны. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_avgpool2d_backward ( ut_tensor * grad_out , int N , int C , int H , int W , int kh , int kw , int stride , int pad )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_avgpool2d_backward`](../tensor.lm2#L2019):**

```lm2
tensor.utensil\ut_avgpool2d_backward(input_grad_out input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
```

**Реализация в заголовке:** [utensil.h:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2713) · [LMX adapter: tensor.lm2:2001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2001)

Источник: [utensil.h:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2713) · [LMX adapter: tensor.lm2:2001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2001)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_9455cd4b18870b14"></a>
## `ut_batchnorm2d_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `int` | Число независимо обрабатываемых каналов слоя. † |
| `dev` | `ut_dev` | Устройство вычислений и хранения: CPU либо GPU Metal. † |

**Тип результата LMX:** `ut_batchnorm2d`.

```c
ut_batchnorm2d ut_batchnorm2d_alloc ( int c , ut_dev dev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_batchnorm2d`.

**Форма вызова [`ut_batchnorm2d_alloc`](../tensor.lm2#L1203):**

```lm2
tensor.utensil\ut_batchnorm2d_alloc(input_c input_dev)
```

**Реализация в заголовке:** [utensil.h:2373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2373) · [LMX adapter: tensor.lm2:1192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1192)

Источник: [utensil.h:2373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2373) · [LMX adapter: tensor.lm2:1192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1192)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_95f7ded0bddf847a"></a>
## `ut_batchnorm2d_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_batchnorm2d` | Параметры нормализации каналов: масштаб, смещение, накопленные среднее/дисперсия, epsilon и momentum. † |
| `cache` | `@ut_batchnorm2d_cache` | Нормализованные значения каналов и обратные стандартные отклонения для обратного распространения. † |
| `grad_out` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dW` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `db` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_batchnorm2d_backward ( ut_batchnorm2d * l , ut_batchnorm2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_batchnorm2d_backward`](../tensor.lm2#L1445):**

```lm2
tensor.utensil\ut_batchnorm2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Реализация в заголовке:** [utensil.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2497) · [LMX adapter: tensor.lm2:1428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1428)

Источник: [utensil.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2497) · [LMX adapter: tensor.lm2:1428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1428) · [utensil.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-112) · [LMX adapter: tensor.lm2:1428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1428) · [utensil.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-103) · [LMX adapter: tensor.lm2:1428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1428)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_9e0f2c10238c9127"></a>
## `ut_batchnorm2d_cache_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@ut_batchnorm2d_cache` | Нормализованные значения каналов и обратные стандартные отклонения для обратного распространения. † |

```c
void ut_batchnorm2d_cache_free ( ut_batchnorm2d_cache * c )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_batchnorm2d_cache_free`](../tensor.lm2#L2161):**

```lm2
tensor.utensil\ut_batchnorm2d_cache_free(input_c)
```

**Реализация в заголовке:** [utensil.h:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2573) · [LMX adapter: tensor.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2152)

Источник: [utensil.h:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2573) · [LMX adapter: tensor.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2152) · [utensil.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-112) · [LMX adapter: tensor.lm2:2152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2152)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_1b32303707fde3df"></a>
## `ut_batchnorm2d_forward`

stats and update running_mean/running_var (EMA); training=false вместо этого нормализуется с текущей статистикой (оценка/вывод), что соответствует nn.BatchNorm2d.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_batchnorm2d` | Параметры нормализации каналов: масштаб, смещение, накопленные среднее/дисперсия, epsilon и momentum. † |
| `x` | `@ut_tensor` | [N,C,H,W] — нормализует каждый канал по N,H,W. Training=true использует пакетный режим |
| `training` | `native_bool` | При true используются статистики текущего пакета и обновляются накопленные; иначе используются сохранённые статистики. † |
| `cache` | `@ut_batchnorm2d_cache` | Нормализованные значения каналов и обратные стандартные отклонения для обратного распространения. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_batchnorm2d_forward ( ut_batchnorm2d * l , ut_tensor * x , bool training , ut_batchnorm2d_cache * cache )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_batchnorm2d_forward`](../tensor.lm2#L1470):**

```lm2
tensor.utensil\ut_batchnorm2d_forward(input_l input_x input_training input_cache)
```

**Реализация в заголовке:** [utensil.h:2392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2392) · [LMX adapter: tensor.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1450)

Источник: [utensil.h:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2389) · [LMX adapter: tensor.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1450) · [utensil.h:2392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2392) · [LMX adapter: tensor.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1450) · [utensil.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-112) · [LMX adapter: tensor.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1450) · [utensil.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-103) · [LMX adapter: tensor.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1450)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_92d0513e387a6138"></a>
## `ut_batchnorm2d_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_batchnorm2d` | Параметры нормализации каналов: масштаб, смещение, накопленные среднее/дисперсия, epsilon и momentum. † |

```c
void ut_batchnorm2d_free ( ut_batchnorm2d * l )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_batchnorm2d_free`](../tensor.lm2#L2147):**

```lm2
tensor.utensil\ut_batchnorm2d_free(input_l)
```

**Реализация в заголовке:** [utensil.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2577) · [LMX adapter: tensor.lm2:2138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2138)

Источник: [utensil.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2577) · [LMX adapter: tensor.lm2:2138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2138) · [utensil.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-103) · [LMX adapter: tensor.lm2:2138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2138)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_8dbff3b9f9b59fd7"></a>
## `ut_clone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_clone ( ut_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_clone`](../tensor.lm2#L2543):**

```lm2
tensor.utensil\ut_clone(input_t)
```

<a id="worked-capi_8dbff3b9f9b59fd7"></a>
**Пример на LMX · `ut_clone`**

Сохраним адрес, возвращённый `ut_clone`, и проверим его перед обращением к данным.

```lm2
address :@tensor.utensil\ut_tensor tensor.utensil\ut_clone(t)
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [utensil.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1027) · [LMX adapter: tensor.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2534)

Источник: [utensil.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1027) · [LMX adapter: tensor.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2534)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_ee8ebacd9ad53d8f"></a>
## `ut_col2im`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `N` | `int` | Число элементов пакета. † |
| `C` | `int` | Число входных каналов. † |
| `H` | `int` | Высота входного изображения в пространственных элементах. † |
| `W` | `int` | Ширина входного изображения в пространственных элементах. † |
| `kh` | `int` | Высота ядра свёртки или усреднения в пространственных элементах. † |
| `kw` | `int` | Ширина ядра свёртки или усреднения в пространственных элементах. † |
| `stride` | `int` | Пространственный шаг между соседними окнами. † |
| `pad` | `int` | Ширина симметричного нулевого дополнения с каждой пространственной стороны. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_col2im ( ut_tensor * col , int N , int C , int H , int W , int kh , int kw , int stride , int pad )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_col2im`](../tensor.lm2#L1997):**

```lm2
tensor.utensil\ut_col2im(input_col input_N input_C input_H input_W input_kh input_kw input_stride input_pad)
```

**Реализация в заголовке:** [utensil.h:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1636) · [LMX adapter: tensor.lm2:1979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1979)

Источник: [utensil.h:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1636) · [LMX adapter: tensor.lm2:1979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1979)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_557e3be547b1ed3f"></a>
## `ut_conv1d_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in_c` | `int` | Число каналов на входе свёртки. † |
| `out_c` | `int` | Число обучаемых фильтров и выходных каналов. † |
| `kw` | `int` | Ширина ядра свёртки или усреднения в пространственных элементах. † |
| `stride` | `int` | Пространственный шаг между соседними окнами. † |
| `pad` | `int` | Ширина симметричного нулевого дополнения с каждой пространственной стороны. † |
| `bias` | `native_bool` | Нужно ли выделять обучаемое слагаемое смещения. † |
| `dev` | `ut_dev` | Устройство вычислений и хранения: CPU либо GPU Metal. † |

**Тип результата LMX:** `ut_conv1d`.

```c
ut_conv1d ut_conv1d_alloc ( int in_c , int out_c , int kw , int stride , int pad , bool bias , ut_dev dev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_conv1d`.

**Форма вызова [`ut_conv1d_alloc`](../tensor.lm2#L1126):**

```lm2
tensor.utensil\ut_conv1d_alloc(input_in_c input_out_c input_kw input_stride input_pad input_bias input_dev)
```

**Реализация в заголовке:** [utensil.h:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1676) · [LMX adapter: tensor.lm2:1109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1109)

Источник: [utensil.h:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1676) · [LMX adapter: tensor.lm2:1109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1109)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_8b44ac173c4d995f"></a>
## `ut_conv1d_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_conv1d` | Одномерный свёрточный слой с весами ядра, смещением, каналами, шагом и дополнением. † |
| `cache` | `@ut_conv1d_cache` | Сохранённые вход и его разложение в столбцы для обратного распространения свёртки. † |
| `grad_out` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dW` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `db` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_conv1d_backward ( ut_conv1d * l , ut_conv1d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_conv1d_backward`](../tensor.lm2#L1491):**

```lm2
tensor.utensil\ut_conv1d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Реализация в заголовке:** [utensil.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1723) · [LMX adapter: tensor.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1475)

Источник: [utensil.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1723) · [LMX adapter: tensor.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1475) · [utensil.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-57) · [LMX adapter: tensor.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1475) · [utensil.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-51) · [LMX adapter: tensor.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1475)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_0d8abb8b15a44573"></a>
## `ut_conv1d_cache_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@ut_conv1d_cache` | Сохранённые вход и его разложение в столбцы для обратного распространения свёртки. † |

```c
void ut_conv1d_cache_free ( ut_conv1d_cache * c )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_conv1d_cache_free`](../tensor.lm2#L2188):**

```lm2
tensor.utensil\ut_conv1d_cache_free(input_c)
```

**Реализация в заголовке:** [utensil.h:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1768) · [LMX adapter: tensor.lm2:2180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2180)

Источник: [utensil.h:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1768) · [LMX adapter: tensor.lm2:2180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2180) · [utensil.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-57) · [LMX adapter: tensor.lm2:2180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2180)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_3eddd40cbd8da0e2"></a>
## `ut_conv1d_forward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_conv1d` | Одномерный свёрточный слой с весами ядра, смещением, каналами, шагом и дополнением. † |
| `x` | `@ut_tensor` | [N, C, L] — рассматривать как [N, C, 1, L] для conv2d im2col |
| `cache` | `@ut_conv1d_cache` | Сохранённые вход и его разложение в столбцы для обратного распространения свёртки. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_conv1d_forward ( ut_conv1d * l , ut_tensor * x , ut_conv1d_cache * cache )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_conv1d_forward`](../tensor.lm2#L1510):**

```lm2
tensor.utensil\ut_conv1d_forward(input_l input_x input_cache)
```

**Реализация в заголовке:** [utensil.h:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1685) · [LMX adapter: tensor.lm2:1496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1496)

Источник: [utensil.h:1684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1684) · [LMX adapter: tensor.lm2:1496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1496) · [utensil.h:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1685) · [LMX adapter: tensor.lm2:1496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1496) · [utensil.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-57) · [LMX adapter: tensor.lm2:1496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1496) · [utensil.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-51) · [LMX adapter: tensor.lm2:1496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1496)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_47ec9aefa7976e52"></a>
## `ut_conv1d_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_conv1d` | Одномерный свёрточный слой с весами ядра, смещением, каналами, шагом и дополнением. † |

```c
void ut_conv1d_free ( ut_conv1d * l )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_conv1d_free`](../tensor.lm2#L2175):**

```lm2
tensor.utensil\ut_conv1d_free(input_l)
```

**Реализация в заголовке:** [utensil.h:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1772) · [LMX adapter: tensor.lm2:2166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2166)

Источник: [utensil.h:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1772) · [LMX adapter: tensor.lm2:2166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2166) · [utensil.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-51) · [LMX adapter: tensor.lm2:2166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2166)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_fe64cd1b5f868859"></a>
## `ut_conv2d_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in_c` | `int` | Число каналов на входе свёртки. † |
| `out_c` | `int` | Число обучаемых фильтров и выходных каналов. † |
| `kh` | `int` | Высота ядра свёртки или усреднения в пространственных элементах. † |
| `kw` | `int` | Ширина ядра свёртки или усреднения в пространственных элементах. † |
| `stride` | `int` | Пространственный шаг между соседними окнами. † |
| `pad` | `int` | Ширина симметричного нулевого дополнения с каждой пространственной стороны. † |
| `bias` | `native_bool` | Нужно ли выделять обучаемое слагаемое смещения. † |
| `dev` | `ut_dev` | Устройство вычислений и хранения: CPU либо GPU Metal. † |

**Тип результата LMX:** `ut_conv2d`.

```c
ut_conv2d ut_conv2d_alloc ( int in_c , int out_c , int kh , int kw , int stride , int pad , bool bias , ut_dev dev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_conv2d`.

**Форма вызова [`ut_conv2d_alloc`](../tensor.lm2#L1083):**

```lm2
tensor.utensil\ut_conv2d_alloc(input_in_c input_out_c input_kh input_kw input_stride input_pad input_bias input_dev)
```

**Реализация в заголовке:** [utensil.h:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2023) · [LMX adapter: tensor.lm2:1065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1065)

Источник: [utensil.h:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2023) · [LMX adapter: tensor.lm2:1065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1065)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_502e0fcc8455fd43"></a>
## `ut_conv2d_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_conv2d` | Двумерный свёрточный слой с весами ядра, смещением, пространственными размерами, шагом и дополнением. † |
| `cache` | `@ut_conv2d_cache` | Сохранённые вход и его разложение в столбцы для обратного распространения свёртки. † |
| `grad_out` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dW` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `db` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_conv2d_backward ( ut_conv2d * l , ut_conv2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_conv2d_backward`](../tensor.lm2#L1531):**

```lm2
tensor.utensil\ut_conv2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Реализация в заголовке:** [utensil.h:2110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2110) · [LMX adapter: tensor.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1515)

Источник: [utensil.h:2110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2110) · [LMX adapter: tensor.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1515) · [utensil.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-88) · [LMX adapter: tensor.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1515) · [utensil.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-81) · [LMX adapter: tensor.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1515)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_420418002bd240ae"></a>
## `ut_conv2d_cache_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@ut_conv2d_cache` | Сохранённые вход и его разложение в столбцы для обратного распространения свёртки. † |

```c
void ut_conv2d_cache_free ( ut_conv2d_cache * c )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_conv2d_cache_free`](../tensor.lm2#L2215):**

```lm2
tensor.utensil\ut_conv2d_cache_free(input_c)
```

**Реализация в заголовке:** [utensil.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2196) · [LMX adapter: tensor.lm2:2207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2207)

Источник: [utensil.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2196) · [LMX adapter: tensor.lm2:2207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2207) · [utensil.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-88) · [LMX adapter: tensor.lm2:2207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2207)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_b77568783e1ab562"></a>
## `ut_conv2d_forward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_conv2d` | Двумерный свёрточный слой с весами ядра, смещением, пространственными размерами, шагом и дополнением. † |
| `x` | `@ut_tensor` | [Н, in_c, Ч, Ш] |
| `cache` | `@ut_conv2d_cache` | Сохранённые вход и его разложение в столбцы для обратного распространения свёртки. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_conv2d_forward ( ut_conv2d * l , ut_tensor * x , ut_conv2d_cache * cache )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_conv2d_forward`](../tensor.lm2#L1550):**

```lm2
tensor.utensil\ut_conv2d_forward(input_l input_x input_cache)
```

**Реализация в заголовке:** [utensil.h:2033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2033) · [LMX adapter: tensor.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1536)

Источник: [utensil.h:2032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2032) · [LMX adapter: tensor.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1536) · [utensil.h:2033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2033) · [LMX adapter: tensor.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1536) · [utensil.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-88) · [LMX adapter: tensor.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1536) · [utensil.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-81) · [LMX adapter: tensor.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1536)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_7ec4c9b337a87d2c"></a>
## `ut_conv2d_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_conv2d` | Двумерный свёрточный слой с весами ядра, смещением, пространственными размерами, шагом и дополнением. † |

```c
void ut_conv2d_free ( ut_conv2d * l )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_conv2d_free`](../tensor.lm2#L2202):**

```lm2
tensor.utensil\ut_conv2d_free(input_l)
```

**Реализация в заголовке:** [utensil.h:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2201) · [LMX adapter: tensor.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2193)

Источник: [utensil.h:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2201) · [LMX adapter: tensor.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2193) · [utensil.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-81) · [LMX adapter: tensor.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2193)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_856e80e7a2f7330e"></a>
## `ut_cross_entropy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `logits` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `labels` | `const: @int` | Целочисленный индекс целевого класса для каждого элемента пакета. † |
| `grad_in` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `float`.

```c
float ut_cross_entropy ( ut_tensor * logits , const int * labels , ut_tensor * grad_in )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `float`.

**Форма вызова [`ut_cross_entropy`](../tensor.lm2#L1842):**

```lm2
tensor.utensil\ut_cross_entropy(input_logits input_labels input_grad_in)
```

**Реализация в заголовке:** [utensil.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2784) · [LMX adapter: tensor.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1829)

Источник: [utensil.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2784) · [LMX adapter: tensor.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1829)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_45efe6caa18951e8"></a>
## `ut_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `b` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_div ( ut_tensor * a , ut_tensor * b )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_div`](../tensor.lm2#L2461):**

```lm2
tensor.utensil\ut_div(input_a input_b)
```

**Реализация в заголовке:** [utensil.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1212) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

Источник: [utensil.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1212) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_118ec78122f0629f"></a>
## `ut_dwconv2d_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `int` | Число независимо обрабатываемых каналов слоя. † |
| `kh` | `int` | Высота ядра свёртки или усреднения в пространственных элементах. † |
| `kw` | `int` | Ширина ядра свёртки или усреднения в пространственных элементах. † |
| `stride` | `int` | Пространственный шаг между соседними окнами. † |
| `pad` | `int` | Ширина симметричного нулевого дополнения с каждой пространственной стороны. † |
| `bias` | `native_bool` | Нужно ли выделять обучаемое слагаемое смещения. † |
| `dev` | `ut_dev` | Устройство вычислений и хранения: CPU либо GPU Metal. † |

**Тип результата LMX:** `ut_dwconv2d`.

```c
ut_dwconv2d ut_dwconv2d_alloc ( int c , int kh , int kw , int stride , int pad , bool bias , ut_dev dev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_dwconv2d`.

**Форма вызова [`ut_dwconv2d_alloc`](../tensor.lm2#L1105):**

```lm2
tensor.utensil\ut_dwconv2d_alloc(input_c input_kh input_kw input_stride input_pad input_bias input_dev)
```

**Реализация в заголовке:** [utensil.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2213) · [LMX adapter: tensor.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1088)

Источник: [utensil.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2213) · [LMX adapter: tensor.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1088)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_4d4dbabf530717a9"></a>
## `ut_dwconv2d_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_dwconv2d` | Глубинная свёртка с отдельным пространственным фильтром и смещением каждого канала. † |
| `cache` | `@ut_dwconv2d_cache` | Сохранённый вход прямого прохода для градиентов глубинной свёртки. † |
| `grad_out` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dW` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `db` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_dwconv2d_backward ( ut_dwconv2d * l , ut_dwconv2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_dwconv2d_backward`](../tensor.lm2#L1570):**

```lm2
tensor.utensil\ut_dwconv2d_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Реализация в заголовке:** [utensil.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2283) · [LMX adapter: tensor.lm2:1555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1555)

Источник: [utensil.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2283) · [LMX adapter: tensor.lm2:1555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1555) · [utensil.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-99) · [LMX adapter: tensor.lm2:1555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1555) · [utensil.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-93) · [LMX adapter: tensor.lm2:1555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1555)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_cfc95059a5a34f0b"></a>
## `ut_dwconv2d_cache_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@ut_dwconv2d_cache` | Сохранённый вход прямого прохода для градиентов глубинной свёртки. † |

```c
void ut_dwconv2d_cache_free ( ut_dwconv2d_cache * c )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_dwconv2d_cache_free`](../tensor.lm2#L2241):**

```lm2
tensor.utensil\ut_dwconv2d_cache_free(input_c)
```

**Реализация в заголовке:** [utensil.h:2361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2361) · [LMX adapter: tensor.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2233)

Источник: [utensil.h:2361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2361) · [LMX adapter: tensor.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2233) · [utensil.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-99) · [LMX adapter: tensor.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2233)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_fcf75e38df77fecc"></a>
## `ut_dwconv2d_forward`

фильтр (без межканального смешивания) — половина по глубине разделяемого по глубине преобразования; затем введите 1x1 ut_conv2d для поточечной половины.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_dwconv2d` | Глубинная свёртка с отдельным пространственным фильтром и смещением каждого канала. † |
| `x` | `@ut_tensor` | [N,C,H,W] -> [N,C,Ho,Wo], каждый канал свернут со своим собственным kh x kw |
| `cache` | `@ut_dwconv2d_cache` | Сохранённый вход прямого прохода для градиентов глубинной свёртки. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_dwconv2d_forward ( ut_dwconv2d * l , ut_tensor * x , ut_dwconv2d_cache * cache )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_dwconv2d_forward`](../tensor.lm2#L1590):**

```lm2
tensor.utensil\ut_dwconv2d_forward(input_l input_x input_cache)
```

**Реализация в заголовке:** [utensil.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2224) · [LMX adapter: tensor.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1575)

Источник: [utensil.h:2221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2221) · [LMX adapter: tensor.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1575) · [utensil.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2224) · [LMX adapter: tensor.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1575) · [utensil.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-99) · [LMX adapter: tensor.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1575) · [utensil.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-93) · [LMX adapter: tensor.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1575)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_e9fd67eabb07f27e"></a>
## `ut_dwconv2d_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_dwconv2d` | Глубинная свёртка с отдельным пространственным фильтром и смещением каждого канала. † |

```c
void ut_dwconv2d_free ( ut_dwconv2d * l )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_dwconv2d_free`](../tensor.lm2#L2228):**

```lm2
tensor.utensil\ut_dwconv2d_free(input_l)
```

**Реализация в заголовке:** [utensil.h:2365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2365) · [LMX adapter: tensor.lm2:2220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2220)

Источник: [utensil.h:2365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2365) · [LMX adapter: tensor.lm2:2220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2220) · [utensil.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-93) · [LMX adapter: tensor.lm2:2220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2220)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_f00218bf6cf6b71e"></a>
## `ut_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_exp ( ut_tensor * a )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_exp`](../tensor.lm2#L2374):**

```lm2
tensor.utensil\ut_exp(input_a)
```

**Реализация в заголовке:** [utensil.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1202) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

Источник: [utensil.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1202) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_14e57780f153cdb9"></a>
## `ut_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

```c
void ut_free ( ut_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_free`](../tensor.lm2#L2564):**

```lm2
tensor.utensil\ut_free(input_t)
```

**Реализация в заголовке:** [utensil.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1035) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

Источник: [utensil.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1035) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_9c43ada477b4cb96"></a>
## `ut_from_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndim` | `int` | Количество элементов `dim`. † |
| `dim` | `const: @int` | Массив длин измерений тензора. † |
| `data` | `const: @float` | Значения float для копирования в новый тензор. † |
| `dev` | `ut_dev` | Устройство вычислений и хранения: CPU либо GPU Metal. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_from_data ( int ndim , const int * dim , const float * data , ut_dev dev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_from_data`](../tensor.lm2#L1042):**

```lm2
tensor.utensil\ut_from_data(input_ndim input_dim input_data input_dev)
```

**Реализация в заголовке:** [utensil.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1020) · [LMX adapter: tensor.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1027)

Источник: [utensil.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1020) · [LMX adapter: tensor.lm2:1027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1027)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_5c1951294be48454"></a>
## `ut_global_avgpool2d`

===================================================== Пулинг ====================================================

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@ut_tensor` | [N,C,H,W] -> [N,C], усредняя каждый канал по H,W. Нет cache: назад |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_global_avgpool2d ( ut_tensor * x )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_global_avgpool2d`](../tensor.lm2#L2597):**

```lm2
tensor.utensil\ut_global_avgpool2d(input_x)
```

<a id="worked-capi_5c1951294be48454"></a>
**Пример на LMX · `ut_global_avgpool2d`**

Сохраним адрес, возвращённый `ut_global_avgpool2d`, и проверим его перед обращением к данным.

```lm2
address :@tensor.utensil\ut_tensor tensor.utensil\ut_global_avgpool2d(x)
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

нужны только H,W, которые у вызывающего объекта уже есть из собственной формы x.

</details>

**Реализация в заголовке:** [utensil.h:2588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2588) · [LMX adapter: tensor.lm2:2586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2586)

Источник: [utensil.h:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2582) · [LMX adapter: tensor.lm2:2586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2586) · [utensil.h:2588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2588) · [LMX adapter: tensor.lm2:2586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2586)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_9c242de238dfd36b"></a>
## `ut_global_avgpool2d_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `grad_out` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `H` | `int` | Высота входного изображения в пространственных элементах. † |
| `W` | `int` | Ширина входного изображения в пространственных элементах. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_global_avgpool2d_backward ( ut_tensor * grad_out , int H , int W )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_global_avgpool2d_backward`](../tensor.lm2#L1925):**

```lm2
tensor.utensil\ut_global_avgpool2d_backward(input_grad_out input_H input_W)
```

**Реализация в заголовке:** [utensil.h:2615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2615) · [LMX adapter: tensor.lm2:1913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1913)

Источник: [utensil.h:2615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2615) · [LMX adapter: tensor.lm2:1913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1913)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_ba790c753ff5b3f2"></a>
## `ut_hardsigmoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_hardsigmoid ( ut_tensor * a )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_hardsigmoid`](../tensor.lm2#L2383):**

```lm2
tensor.utensil\ut_hardsigmoid(input_a)
```

**Реализация в заголовке:** [utensil.h:1207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1207) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

Источник: [utensil.h:1207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1207) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_e65bfe2bdcff6716"></a>
## `ut_hardswish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_hardswish ( ut_tensor * a )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_hardswish`](../tensor.lm2#L2392):**

```lm2
tensor.utensil\ut_hardswish(input_a)
```

**Реализация в заголовке:** [utensil.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1208) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

Источник: [utensil.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1208) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_671ce4019116b561"></a>
## `ut_im2col`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `kh` | `int` | Высота ядра свёртки или усреднения в пространственных элементах. † |
| `kw` | `int` | Ширина ядра свёртки или усреднения в пространственных элементах. † |
| `stride` | `int` | Пространственный шаг между соседними окнами. † |
| `pad` | `int` | Ширина симметричного нулевого дополнения с каждой пространственной стороны. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_im2col ( ut_tensor * x , int kh , int kw , int stride , int pad )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_im2col`](../tensor.lm2#L1974):**

```lm2
tensor.utensil\ut_im2col(input_x input_kh input_kw input_stride input_pad)
```

**Реализация в заголовке:** [utensil.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1598) · [LMX adapter: tensor.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1946)

Источник: [utensil.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1598) · [LMX adapter: tensor.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1946)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_14388960473b2af6"></a>
## `ut_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `ut_shape` | Форма и шаги для преобразования многомерных координат в линейный индекс. † |
| `idx` | `const: @int` | Координатный индекс по каждому измерению тензора. † |

**Тип результата LMX:** `int`.

```c
int ut_index ( ut_shape s , const int * idx )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `int`.

**Форма вызова [`ut_index`](../tensor.lm2#L2110):**

```lm2
tensor.utensil\ut_index(input_s input_idx)
```

**Реализация в заголовке:** [utensil.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-938) · [LMX adapter: tensor.lm2:2099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2099)

Источник: [utensil.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-938) · [LMX adapter: tensor.lm2:2099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2099)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_8149f5151d020171"></a>
## `ut_layernorm_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | Длина последнего измерения, независимо нормализуемого в каждой строке. † |
| `dev` | `ut_dev` | Устройство вычислений и хранения: CPU либо GPU Metal. † |

**Тип результата LMX:** `ut_layernorm`.

```c
ut_layernorm ut_layernorm_alloc ( int d , ut_dev dev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_layernorm`.

**Форма вызова [`ut_layernorm_alloc`](../tensor.lm2#L1218):**

```lm2
tensor.utensil\ut_layernorm_alloc(input_d input_dev)
```

<a id="worked-capi_8149f5151d020171"></a>
**Пример на LMX · `ut_layernorm_alloc`**

Соберём входные данные для `ut_layernorm_alloc` в одном описании метода.

```lm2
ReadUtLayernormAlloc:
    d :int
    dev :tensor.utensil\ut_dev
    return: tensor.utensil\ut_layernorm
    run:
        return: tensor.utensil\ut_layernorm_alloc(d dev)
```

При вызове `run` получим значение типа `ut_layernorm`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [utensil.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1430) · [LMX adapter: tensor.lm2:1207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1207)

Источник: [utensil.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1430) · [LMX adapter: tensor.lm2:1207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1207)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_2c490674af9c2e3a"></a>
## `ut_layernorm_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_layernorm` | Параметры нормализации слоя: масштаб, смещение, длина измерения и стабилизирующая epsilon. † |
| `cache` | `@ut_layernorm_cache` | Нормализованные значения, средние и обратные стандартные отклонения для обратного распространения. † |
| `grad_out` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dW` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `db` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_layernorm_backward ( ut_layernorm * l , ut_layernorm_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_layernorm_backward`](../tensor.lm2#L1612):**

```lm2
tensor.utensil\ut_layernorm_backward(input_l input_cache input_grad_out input_dW input_db)
```

**Реализация в заголовке:** [utensil.h:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1526) · [LMX adapter: tensor.lm2:1595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1595)

Источник: [utensil.h:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1526) · [LMX adapter: tensor.lm2:1595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1595) · [utensil.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-45) · [LMX adapter: tensor.lm2:1595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1595) · [utensil.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-38) · [LMX adapter: tensor.lm2:1595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1595)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_458ae397d6beaa55"></a>
## `ut_layernorm_cache_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@ut_layernorm_cache` | Нормализованные значения, средние и обратные стандартные отклонения для обратного распространения. † |

```c
void ut_layernorm_cache_free ( ut_layernorm_cache * c )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_layernorm_cache_free`](../tensor.lm2#L2269):**

```lm2
tensor.utensil\ut_layernorm_cache_free(input_c)
```

**Реализация в заголовке:** [utensil.h:1585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1585) · [LMX adapter: tensor.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2260)

Источник: [utensil.h:1585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1585) · [LMX adapter: tensor.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2260) · [utensil.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-45) · [LMX adapter: tensor.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2260)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_2fb3e217e8d528e9"></a>
## `ut_layernorm_forward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_layernorm` | Параметры нормализации слоя: масштаб, смещение, длина измерения и стабилизирующая epsilon. † |
| `x` | `@ut_tensor` | [..., d] — нормализует последнее измерение |
| `cache` | `@ut_layernorm_cache` | Нормализованные значения, средние и обратные стандартные отклонения для обратного распространения. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_layernorm_forward ( ut_layernorm * l , ut_tensor * x , ut_layernorm_cache * cache )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_layernorm_forward`](../tensor.lm2#L1632):**

```lm2
tensor.utensil\ut_layernorm_forward(input_l input_x input_cache)
```

**Реализация в заголовке:** [utensil.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1446) · [LMX adapter: tensor.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1617)

Источник: [utensil.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1445) · [LMX adapter: tensor.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1617) · [utensil.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1446) · [LMX adapter: tensor.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1617) · [utensil.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-45) · [LMX adapter: tensor.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1617) · [utensil.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-38) · [LMX adapter: tensor.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1617)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_57c2ad3a41a5a528"></a>
## `ut_layernorm_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_layernorm` | Параметры нормализации слоя: масштаб, смещение, длина измерения и стабилизирующая epsilon. † |

```c
void ut_layernorm_free ( ut_layernorm * l )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_layernorm_free`](../tensor.lm2#L2255):**

```lm2
tensor.utensil\ut_layernorm_free(input_l)
```

**Реализация в заголовке:** [utensil.h:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1589) · [LMX adapter: tensor.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2246)

Источник: [utensil.h:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1589) · [LMX adapter: tensor.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2246) · [utensil.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-38) · [LMX adapter: tensor.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2246)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_c3b73b76ae911add"></a>
## `ut_linear_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `int` | Число входных признаков элемента или временного шага. † |
| `out` | `int` | Число выходных признаков аффинного слоя. † |
| `bias` | `native_bool` | Нужно ли выделять обучаемое слагаемое смещения. † |
| `dev` | `ut_dev` | Устройство вычислений и хранения: CPU либо GPU Metal. † |

**Тип результата LMX:** `ut_linear`.

```c
ut_linear ut_linear_alloc ( int in , int out , bool bias , ut_dev dev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_linear`.

**Форма вызова [`ut_linear_alloc`](../tensor.lm2#L1145):**

```lm2
tensor.utensil\ut_linear_alloc(input_in input_out input_bias input_dev)
```

**Реализация в заголовке:** [utensil.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1330) · [LMX adapter: tensor.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1131)

Источник: [utensil.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1330) · [LMX adapter: tensor.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1131)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_6eb76c8d41b7d9f8"></a>
## `ut_linear_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_linear` | Аффинный слой с размерами входа/выхода, весами и необязательным смещением. † |
| `x` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `grad_out` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dW` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `db` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_linear_backward ( ut_linear * l , ut_tensor * x , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_linear_backward`](../tensor.lm2#L1668):**

```lm2
tensor.utensil\ut_linear_backward(input_l input_x input_grad_out input_dW input_db)
```

**Реализация в заголовке:** [utensil.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1362) · [LMX adapter: tensor.lm2:1654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1654)

Источник: [utensil.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1362) · [LMX adapter: tensor.lm2:1654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1654) · [utensil.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-32) · [LMX adapter: tensor.lm2:1654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1654)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_8f9847aea7bbb0c2"></a>
## `ut_linear_forward`

выход = x@W + смещение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_linear` | Аффинный слой с размерами входа/выхода, весами и необязательным смещением. † |
| `x` | `@ut_tensor` | [B,вход], W:[in,out] → выход:[B,выход] |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_linear_forward ( ut_linear * l , ut_tensor * x )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_linear_forward`](../tensor.lm2#L1649):**

```lm2
tensor.utensil\ut_linear_forward(input_l input_x)
```

<a id="worked-capi_8f9847aea7bbb0c2"></a>
**Пример на LMX · `ut_linear_forward`**

Сохраним адрес, возвращённый `ut_linear_forward`, и проверим его перед обращением к данным.

```lm2
address :@tensor.utensil\ut_tensor tensor.utensil\ut_linear_forward(l x)
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [utensil.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1339) · [LMX adapter: tensor.lm2:1637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1637)

Источник: [utensil.h:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1337) · [LMX adapter: tensor.lm2:1637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1637) · [utensil.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1339) · [LMX adapter: tensor.lm2:1637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1637) · [utensil.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-32) · [LMX adapter: tensor.lm2:1637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1637)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_11f1a742d3eaf85c"></a>
## `ut_linear_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_linear` | Аффинный слой с размерами входа/выхода, весами и необязательным смещением. † |

```c
void ut_linear_free ( ut_linear * l )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_linear_free`](../tensor.lm2#L2282):**

```lm2
tensor.utensil\ut_linear_free(input_l)
```

**Реализация в заголовке:** [utensil.h:1385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1385) · [LMX adapter: tensor.lm2:2274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2274)

Источник: [utensil.h:1385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1385) · [LMX adapter: tensor.lm2:2274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2274) · [utensil.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-32) · [LMX adapter: tensor.lm2:2274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2274)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_59216c3c357f44e1"></a>
## `ut_lstm_alloc`

===================================================== LSTM ===================================================== Ванильный однослойный LSTM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `int` | Число входных признаков элемента или временного шага. † |
| `hidden` | `int` | Число компонент скрытого состояния и памяти каждого шага LSTM. † |
| `dev` | `ut_dev` | Устройство вычислений и хранения: CPU либо GPU Metal. † |

**Тип результата LMX:** `ut_lstm`.

```c
ut_lstm ut_lstm_alloc ( int in , int hidden , ut_dev dev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_lstm`.

**Форма вызова [`ut_lstm_alloc`](../tensor.lm2#L1166):**

```lm2
tensor.utensil\ut_lstm_alloc(input_in input_hidden input_dev)
```

<details>
<summary>Подробности из документации библиотеки</summary>

===================================================== LSTM ===================================================== Ванильный однослойный LSTM. Два больших matmuls на каждый шаг (x@W_ih, h@W_hh) проходят через ut_matmul, поэтому они выполняются на любом устройстве, на котором указаны веса/входы; Нелинейность стробирования и обновление состояния представляют собой простой цикл CPU, точно так же, как conv1d/conv2d завершают добавление смещения, а Layernorm/batchnorm2d вычисляют свою статистику. Укладка слоев или двунаправленная работа остается на усмотрение вызывающей стороны — соедините два instance ut_lstm вместе.

</details>

**Реализация в заголовке:** [utensil.h:1787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1787) · [LMX adapter: tensor.lm2:1150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1150)

Источник: [utensil.h:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1777) · [LMX adapter: tensor.lm2:1150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1150) · [utensil.h:1787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1787) · [LMX adapter: tensor.lm2:1150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1150)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_86807652916e09e0"></a>
## `ut_lstm_backward`

обнуленный [B,hidden] тензор на последнем шаге последовательности). Накапливается в dW_ih/dW_hh/db (аккумуляторы, принадлежащие вызывающему абоненту, как и любой другой _backward в этом файле); пишет свежее *dx/*dh_prev/*dc_prev.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_lstm` | Параметры LSTM: входные и рекуррентные веса вентилей, смещения и размеры входа/скрытого состояния. † |
| `c` | `@ut_lstm_cache` | Сохранённые для шага вход, прежние скрытое состояние и память, активации вентилей и новая память. † |
| `dh` | `@ut_tensor` | градиент относительно h этого шага (рекуррентный + любой прямой потребитель). |
| `dc` | `@ut_tensor` | градиент относительно c этого шага вытекает из следующего шага (передайте |
| `dW_ih` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dW_hh` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `db` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dx` | `@@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dh_prev` | `@@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dc_prev` | `@@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

```c
void ut_lstm_backward ( ut_lstm * l , ut_lstm_cache * c , ut_tensor * dh , ut_tensor * dc , ut_tensor * dW_ih , ut_tensor * dW_hh , ut_tensor * db , ut_tensor * * dx , ut_tensor * * dh_prev , ut_tensor * * dc_prev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_lstm_backward`](../tensor.lm2#L1696):**

```lm2
tensor.utensil\ut_lstm_backward(input_l input_c input_dh input_dc input_dW_ih input_dW_hh input_db input_dx input_dh_prev input_dc_prev)
```

**Реализация в заголовке:** [utensil.h:1864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1864) · [LMX adapter: tensor.lm2:1673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1673)

Источник: [utensil.h:1859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1859) · [LMX adapter: tensor.lm2:1673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1673) · [utensil.h:1864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1864) · [LMX adapter: tensor.lm2:1673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1673) · [utensil.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-71) · [LMX adapter: tensor.lm2:1673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1673) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-62) · [LMX adapter: tensor.lm2:1673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1673)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_a6c1bf189d0b1acc"></a>
## `ut_lstm_backward_seq`

временной шаг (ноль везде, кроме тех случаев, где фактически используется h_t — например, заполняется только последний срез для классификатора «многие к одному», который читает h_n). Накапливается в dW_ih/dW_hh/db; возвращает dx_seq [T,B,in].

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_lstm` | Параметры LSTM: входные и рекуррентные веса вентилей, смещения и размеры входа/скрытого состояния. † |
| `cache` | `@ut_lstm_seq_cache` | Массив сохранённых состояний шагов LSTM и число временных шагов. † |
| `grad_h_seq` | `@ut_tensor` | [T,B,hidden], вклад внешнего градиента в h в каждом |
| `dW_ih` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dW_hh` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `db` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_lstm_backward_seq ( ut_lstm * l , ut_lstm_seq_cache * cache , ut_tensor * grad_h_seq , ut_tensor * dW_ih , ut_tensor * dW_hh , ut_tensor * db )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_lstm_backward_seq`](../tensor.lm2#L1720):**

```lm2
tensor.utensil\ut_lstm_backward_seq(input_l input_cache input_grad_h_seq input_dW_ih input_dW_hh input_db)
```

**Реализация в заголовке:** [utensil.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1985) · [LMX adapter: tensor.lm2:1701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1701)

Источник: [utensil.h:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1981) · [LMX adapter: tensor.lm2:1701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1701) · [utensil.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1985) · [LMX adapter: tensor.lm2:1701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1701) · [utensil.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-76) · [LMX adapter: tensor.lm2:1701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1701) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-62) · [LMX adapter: tensor.lm2:1701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1701)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_7bc12295fea6f554"></a>
## `ut_lstm_cache_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@ut_lstm_cache` | Сохранённые для шага вход, прежние скрытое состояние и память, активации вентилей и новая память. † |

```c
void ut_lstm_cache_free ( ut_lstm_cache * c )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_lstm_cache_free`](../tensor.lm2#L2309):**

```lm2
tensor.utensil\ut_lstm_cache_free(input_c)
```

**Реализация в заголовке:** [utensil.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1931) · [LMX adapter: tensor.lm2:2301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2301)

Источник: [utensil.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1931) · [LMX adapter: tensor.lm2:2301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2301) · [utensil.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-71) · [LMX adapter: tensor.lm2:2301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2301)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_a4d096f293fd92fe"></a>
## `ut_lstm_forward_seq`

cache может быть NULL для прохода только для вывода (состояние шлюза для каждого шага не сохраняется, так же, как и передача NULL в _forward любого другого уровня в этом файле). Возвращает h_seq [T,B,скрытый]; записывает конечное состояние в *h_n/*c_n , если задано (оба новых тензора, которые вызывающий абонент должен освободить).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_lstm` | Параметры LSTM: входные и рекуррентные веса вентилей, смещения и размеры входа/скрытого состояния. † |
| `x_seq` | `@ut_tensor` | [Т, Б, ин]. h0/c0: [B,скрытый] или NULL для нулевого начального состояния. |
| `h0` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `c0` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `cache` | `@ut_lstm_seq_cache` | Массив сохранённых состояний шагов LSTM и число временных шагов. † |
| `h_n` | `@@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `c_n` | `@@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_lstm_forward_seq ( ut_lstm * l , ut_tensor * x_seq , ut_tensor * h0 , ut_tensor * c0 , ut_lstm_seq_cache * cache , ut_tensor * * h_n , ut_tensor * * c_n )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_lstm_forward_seq`](../tensor.lm2#L1772):**

```lm2
tensor.utensil\ut_lstm_forward_seq(input_l input_x_seq input_h0 input_c0 input_cache input_h_n input_c_n)
```

**Реализация в заголовке:** [utensil.h:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1946) · [LMX adapter: tensor.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1750)

Источник: [utensil.h:1941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1941) · [LMX adapter: tensor.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1750) · [utensil.h:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1946) · [LMX adapter: tensor.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1750) · [utensil.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-76) · [LMX adapter: tensor.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1750) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-62) · [LMX adapter: tensor.lm2:1750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1750)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_92ec5eff87bb8ad3"></a>
## `ut_lstm_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_lstm` | Параметры LSTM: входные и рекуррентные веса вентилей, смещения и размеры входа/скрытого состояния. † |

```c
void ut_lstm_free ( ut_lstm * l )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_lstm_free`](../tensor.lm2#L2296):**

```lm2
tensor.utensil\ut_lstm_free(input_l)
```

<a id="worked-capi_92ec5eff87bb8ad3"></a>
**Пример на LMX · `ut_lstm_free`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    tensor.utensil\ut_lstm_free(l)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ut_lstm_free`.

**Реализация в заголовке:** [utensil.h:1936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1936) · [LMX adapter: tensor.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2287)

Источник: [utensil.h:1936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1936) · [LMX adapter: tensor.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2287) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-62) · [LMX adapter: tensor.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2287)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_9825136145cf75b9"></a>
## `ut_lstm_seq_cache_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@ut_lstm_seq_cache` | Массив сохранённых состояний шагов LSTM и число временных шагов. † |

```c
void ut_lstm_seq_cache_free ( ut_lstm_seq_cache * c )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_lstm_seq_cache_free`](../tensor.lm2#L2322):**

```lm2
tensor.utensil\ut_lstm_seq_cache_free(input_c)
```

**Реализация в заголовке:** [utensil.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2013) · [LMX adapter: tensor.lm2:2314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2314)

Источник: [utensil.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2013) · [LMX adapter: tensor.lm2:2314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2314) · [utensil.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-76) · [LMX adapter: tensor.lm2:2314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2314)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_8122b140bc2822c5"></a>
## `ut_lstm_step`

состояние в *c_out:[B,hidden] (обязательно; вызывающая сторона владеет возвращенным тензором и обычно передает его обратно как c_prev на следующем шаге).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@ut_lstm` | Параметры LSTM: входные и рекуррентные веса вентилей, смещения и размеры входа/скрытого состояния. † |
| `x` | `@ut_tensor` | [B,in], h_prev/c_prev:[B,hidden] -> возвращает h:[B,hidden], записывает новую ячейку |
| `h_prev` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `c_prev` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `c_out` | `@@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `cache` | `@ut_lstm_cache` | Сохранённые для шага вход, прежние скрытое состояние и память, активации вентилей и новая память. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_lstm_step ( ut_lstm * l , ut_tensor * x , ut_tensor * h_prev , ut_tensor * c_prev , ut_tensor * * c_out , ut_lstm_cache * cache )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_lstm_step`](../tensor.lm2#L1745):**

```lm2
tensor.utensil\ut_lstm_step(input_l input_x input_h_prev input_c_prev input_c_out input_cache)
```

**Реализация в заголовке:** [utensil.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1804) · [LMX adapter: tensor.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1725)

Источник: [utensil.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1801) · [LMX adapter: tensor.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1725) · [utensil.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1804) · [LMX adapter: tensor.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1725) · [utensil.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-71) · [LMX adapter: tensor.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1725) · [utensil.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-62) · [LMX adapter: tensor.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1725)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_e277d14a04d4b4e4"></a>
## `ut_matmul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `b` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_matmul ( ut_tensor * a , ut_tensor * b )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_matmul`](../tensor.lm2#L2471):**

```lm2
tensor.utensil\ut_matmul(input_a input_b)
```

**Реализация в заголовке:** [utensil.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1250) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

Источник: [utensil.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1250) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="scenario-more_science_utensil_matrix_product"></a>
**Произведение матриц Utensil**

Перемножим матрицы [[1,2],[3,4]] и [[2,0],[1,2]], обе размером 2×2. Их элементы записаны по строкам.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/tensors_utensil.lm2"

UtensilMatrixProduct:
    return: int
    run:
        shape :[2]int [2, 2]
        [4]float:
            av := [1, 2, 3, 4]
            bv := [2, 0, 1, 2]
            expected := [4, 4, 10, 8]
        @tensor.utensil\ut_tensor:
            a := tensor.ut_from_data(2 @shape[0] @av[0] tensors_utensil.cpuDevice())
            b := tensor.ut_from_data(2 @shape[0] @bv[0] tensors_utensil.cpuDevice())
        standard.assert(a != 0 && b != 0)
        out :@tensor.utensil\ut_tensor tensor.ut_matmul(a b)
        standard.assert(out != 0)
        standard.assert(out\shape\ndim = 2 && out\shape\shape[0] = 2 && out\shape\shape[1] = 2)
        i :int 0
        while: i < 4
            standard.assert(out\data[i] = expected[i])
            i := i + 1
        tensor.ut_free(out)
        tensor.ut_free(b)
        tensor.ut_free(a)
        standard.puts("matrix product = [[4, 4], [10, 8]]")
        return: 0
```

Получаем [[4,4],[10,8]]. Проверим каждую координату и освободим оба входных тензора и отдельный результат.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_utensil_matrix_product.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_utensil_matrix_product.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_adbce6f8dc6ef61d"></a>
## `ut_matmul_t`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `b` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `ta` | `native_bool` | Использовать транспонированную форму левой матрицы. † |
| `tb` | `native_bool` | Использовать транспонированную форму правой матрицы. † |

**Тип результата LMX:** `@ut_tensor`.

```c
static ut_tensor * ut_matmul_t ( ut_tensor * a , ut_tensor * b , bool ta , bool tb )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_matmul_t`](../tensor.lm2#L2079):**

```lm2
tensor.utensil\ut_matmul_t(input_a input_b input_ta input_tb)
```

**Реализация в заголовке:** [utensil.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1301) · [LMX adapter: tensor.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2066)

Источник: [utensil.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1301) · [LMX adapter: tensor.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2066)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_e8dccb2903cea976"></a>
## `ut_maxpool2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@ut_tensor` | [N,C,H,W] -> [N,C,Ho,Wo], максимум в каждом окне kh x kw на канал |
| `kh` | `int` | Высота ядра свёртки или усреднения в пространственных элементах. † |
| `kw` | `int` | Ширина ядра свёртки или усреднения в пространственных элементах. † |
| `stride` | `int` | Пространственный шаг между соседними окнами. † |
| `pad` | `int` | Ширина симметричного нулевого дополнения с каждой пространственной стороны. † |
| `cache` | `@ut_maxpool2d_cache` | Индексы выбранных максимумов и исходные размеры входа для направления обратных градиентов. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_maxpool2d ( ut_tensor * x , int kh , int kw , int stride , int pad , ut_maxpool2d_cache * cache )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_maxpool2d`](../tensor.lm2#L2041):**

```lm2
tensor.utensil\ut_maxpool2d(input_x input_kh input_kw input_stride input_pad input_cache)
```

**Реализация в заголовке:** [utensil.h:2643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2643) · [LMX adapter: tensor.lm2:2024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2024)

Источник: [utensil.h:2642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2642) · [LMX adapter: tensor.lm2:2024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2024) · [utensil.h:2643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2643) · [LMX adapter: tensor.lm2:2024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2024) · [utensil.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-117) · [LMX adapter: tensor.lm2:2024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2024)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_ba29f2833046dda4"></a>
## `ut_maxpool2d_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cache` | `@ut_maxpool2d_cache` | Индексы выбранных максимумов и исходные размеры входа для направления обратных градиентов. † |
| `grad_out` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_maxpool2d_backward ( ut_maxpool2d_cache * cache , ut_tensor * grad_out )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_maxpool2d_backward`](../tensor.lm2#L1789):**

```lm2
tensor.utensil\ut_maxpool2d_backward(input_cache input_grad_out)
```

**Реализация в заголовке:** [utensil.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2675) · [LMX adapter: tensor.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1777)

Источник: [utensil.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2675) · [LMX adapter: tensor.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1777) · [utensil.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-117) · [LMX adapter: tensor.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1777)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_2da7a865648580f4"></a>
## `ut_maxpool2d_cache_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@ut_maxpool2d_cache` | Индексы выбранных максимумов и исходные размеры входа для направления обратных градиентов. † |

```c
void ut_maxpool2d_cache_free ( ut_maxpool2d_cache * c )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_maxpool2d_cache_free`](../tensor.lm2#L2336):**

```lm2
tensor.utensil\ut_maxpool2d_cache_free(input_c)
```

**Реализация в заголовке:** [utensil.h:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2684) · [LMX adapter: tensor.lm2:2327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2327)

Источник: [utensil.h:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2684) · [LMX adapter: tensor.lm2:2327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2327) · [utensil.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-117) · [LMX adapter: tensor.lm2:2327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2327)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_91e37f5c9f132766"></a>
## `ut_metal_ctx`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@`.

```c
void * ut_metal_ctx ( void )
```

**Нативный результат:** `void *`.

**Форма вызова [`ut_metal_ctx`](../tensor.lm2#L2119):**

```lm2
tensor.utensil\ut_metal_ctx()
```

**Реализация в заголовке — варианты исходников:** [utensil.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-887) · [LMX adapter: tensor.lm2:2114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2114) · [utensil.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-904) · [LMX adapter: tensor.lm2:2114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2114)

Источник: [utensil.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-887) · [LMX adapter: tensor.lm2:2114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2114)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_39f1c95ba963d9cb"></a>
## `ut_mse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pred` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `target` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `grad_in` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `float`.

```c
float ut_mse ( ut_tensor * pred , ut_tensor * target , ut_tensor * grad_in )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `float`.

**Форма вызова [`ut_mse`](../tensor.lm2#L2530):**

```lm2
tensor.utensil\ut_mse(input_pred input_target input_grad_in)
```

**Реализация в заголовке:** [utensil.h:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2808) · [LMX adapter: tensor.lm2:2519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2519)

Источник: [utensil.h:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2808) · [LMX adapter: tensor.lm2:2519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2519)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_c7ddaab11bb2a9e5"></a>
## `ut_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `b` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_mul ( ut_tensor * a , ut_tensor * b )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_mul`](../tensor.lm2#L2481):**

```lm2
tensor.utensil\ut_mul(input_a input_b)
```

**Реализация в заголовке:** [utensil.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1211) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

Источник: [utensil.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1211) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_09ef332fb7fb77ea"></a>
## `ut_neg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_neg ( ut_tensor * a )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_neg`](../tensor.lm2#L2401):**

```lm2
tensor.utensil\ut_neg(input_a)
```

**Реализация в заголовке:** [utensil.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1201) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

Источник: [utensil.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1201) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_b6beaacb0d6c64bb"></a>
## `ut_randn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndim` | `int` | Количество элементов `dim`. † |
| `dim` | `@int` | Массив длин измерений тензора. † |
| `mean` | `float` | Среднее нормального распределения для начальных значений тензора. † |
| `stddev` | `float` | Стандартное отклонение нормального распределения инициализации. † |
| `dev` | `ut_dev` | Устройство вычислений и хранения: CPU либо GPU Metal. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_randn ( int ndim , int * dim , float mean , float stddev , ut_dev dev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_randn`](../tensor.lm2#L1187):**

```lm2
tensor.utensil\ut_randn(input_ndim input_dim input_mean input_stddev input_dev)
```

<a id="worked-capi_b6beaacb0d6c64bb"></a>
**Пример на LMX · `ut_randn`**

Сохраним адрес, возвращённый `ut_randn`, и проверим его перед обращением к данным.

```lm2
address :@tensor.utensil\ut_tensor tensor.utensil\ut_randn(ndim dim mean stddev dev)
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [utensil.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1007) · [LMX adapter: tensor.lm2:1171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1171)

Источник: [utensil.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1007) · [LMX adapter: tensor.lm2:1171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1171)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_0311d7424c879691"></a>
## `ut_relu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_relu ( ut_tensor * a )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_relu`](../tensor.lm2#L2410):**

```lm2
tensor.utensil\ut_relu(input_a)
```

**Реализация в заголовке:** [utensil.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1205) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

Источник: [utensil.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1205) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_1b06f42dcac6781d"></a>
## `ut_relu6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_relu6 ( ut_tensor * a )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_relu6`](../tensor.lm2#L2419):**

```lm2
tensor.utensil\ut_relu6(input_a)
```

**Реализация в заголовке:** [utensil.h:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1206) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

Источник: [utensil.h:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1206) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_7415e2194fd7b8de"></a>
## `ut_relu6_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `grad_out` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `fwd_input` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_relu6_backward ( ut_tensor * grad_out , ut_tensor * fwd_input )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_relu6_backward`](../tensor.lm2#L2505):**

```lm2
tensor.utensil\ut_relu6_backward(input_grad_out input_fwd_input)
```

**Реализация в заголовке:** [utensil.h:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1409) · [LMX adapter: tensor.lm2:2495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2495)

Источник: [utensil.h:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1409) · [LMX adapter: tensor.lm2:2495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2495)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_971eb252d9239dbf"></a>
## `ut_relu_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `grad_out` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `fwd_input` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_relu_backward ( ut_tensor * grad_out , ut_tensor * fwd_input )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_relu_backward`](../tensor.lm2#L2515):**

```lm2
tensor.utensil\ut_relu_backward(input_grad_out input_fwd_input)
```

**Реализация в заголовке:** [utensil.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1390) · [LMX adapter: tensor.lm2:2495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2495)

Источник: [utensil.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1390) · [LMX adapter: tensor.lm2:2495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2495)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_37b2071d37fb5f49"></a>
## `ut_reshape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `ndim` | `int` | Количество элементов `dims`. † |
| `dims` | `const: @int` | Новые длины измерений с сохранением числа элементов тензора. † |

```c
void ut_reshape ( ut_tensor * t , int ndim , const int * dims )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_reshape`](../tensor.lm2#L1908):**

```lm2
tensor.utensil\ut_reshape(input_t input_ndim input_dims)
```

**Реализация в заголовке:** [utensil.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1067) · [LMX adapter: tensor.lm2:1896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1896)

Источник: [utensil.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1067) · [LMX adapter: tensor.lm2:1896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1896)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_e856da260d74f016"></a>
## `ut_retain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_retain ( ut_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_retain`](../tensor.lm2#L2552):**

```lm2
tensor.utensil\ut_retain(input_t)
```

**Реализация в заголовке:** [utensil.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1052) · [LMX adapter: tensor.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2534)

Источник: [utensil.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1052) · [LMX adapter: tensor.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2534)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_baa56d9d476e3853"></a>
## `ut_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `s` | `float` | Скалярный множитель каждого элемента тензора. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_scale ( ut_tensor * a , float s )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_scale`](../tensor.lm2#L1858):**

```lm2
tensor.utensil\ut_scale(input_a input_s)
```

**Реализация в заголовке:** [utensil.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1213) · [LMX adapter: tensor.lm2:1847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1847)

Источник: [utensil.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1213) · [LMX adapter: tensor.lm2:1847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1847)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_5512d57b6417827d"></a>
## `ut_sgd_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `params` | `@@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `n` | `int` | Число тензоров параметров, подключённых к оптимизатору. † |
| `lr` | `float` | Размер шага, масштабирующий обновления параметров оптимизатором. † |
| `mom` | `float` | Коэффициент импульса, объединяющий предыдущее обновление с текущим градиентом. † |

**Тип результата LMX:** `ut_sgd`.

```c
ut_sgd ut_sgd_alloc ( ut_tensor * * params , int n , float lr , float mom )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_sgd`.

**Форма вызова [`ut_sgd_alloc`](../tensor.lm2#L1385):**

```lm2
tensor.utensil\ut_sgd_alloc(input_params input_n input_lr input_mom)
```

**Реализация в заголовке:** [utensil.h:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2826) · [LMX adapter: tensor.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1371)

Источник: [utensil.h:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2826) · [LMX adapter: tensor.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1371)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_3272f0466d3f1099"></a>
## `ut_sgd_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `o` | `@ut_sgd` | Оптимизатор SGD с параметрами, аккумуляторами градиентов, необязательными буферами импульса и скоростью обучения. † |

```c
void ut_sgd_free ( ut_sgd * o )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_sgd_free`](../tensor.lm2#L2350):**

```lm2
tensor.utensil\ut_sgd_free(input_o)
```

<a id="worked-capi_3272f0466d3f1099"></a>
**Пример на LMX · `ut_sgd_free`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    tensor.utensil\ut_sgd_free(o)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ut_sgd_free`.

**Реализация в заголовке:** [utensil.h:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2869) · [LMX adapter: tensor.lm2:2341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2341)

Источник: [utensil.h:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2869) · [LMX adapter: tensor.lm2:2341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2341)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_c74cadd544333d6f"></a>
## `ut_sgd_step`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `o` | `@ut_sgd` | Оптимизатор SGD с параметрами, аккумуляторами градиентов, необязательными буферами импульса и скоростью обучения. † |
| `clip` | `float` | Предел абсолютной величины каждого элемента градиента перед обновлением параметров. † |

```c
void ut_sgd_step ( ut_sgd * o , float clip )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_sgd_step`](../tensor.lm2#L1805):**

```lm2
tensor.utensil\ut_sgd_step(input_o input_clip)
```

**Реализация в заголовке:** [utensil.h:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2849) · [LMX adapter: tensor.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1794)

Источник: [utensil.h:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2849) · [LMX adapter: tensor.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1794)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_c623ee54b426341b"></a>
## `ut_sgd_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `o` | `@ut_sgd` | Оптимизатор SGD с параметрами, аккумуляторами градиентов, необязательными буферами импульса и скоростью обучения. † |

```c
void ut_sgd_zero ( ut_sgd * o )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_sgd_zero`](../tensor.lm2#L2360):**

```lm2
tensor.utensil\ut_sgd_zero(input_o)
```

**Реализация в заголовке:** [utensil.h:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2844) · [LMX adapter: tensor.lm2:2341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2341)

Источник: [utensil.h:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2844) · [LMX adapter: tensor.lm2:2341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2341)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_dcdb4f3d7d3283e1"></a>
## `ut_shape_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndim` | `int` | Количество элементов `dim`. † |
| `dim` | `const: @int` | Массив длин измерений тензора. † |

**Тип результата LMX:** `ut_shape`.

```c
ut_shape ut_shape_new ( int ndim , const int * dim )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_shape`.

**Форма вызова [`ut_shape_new`](../tensor.lm2#L1022):**

```lm2
tensor.utensil\ut_shape_new(input_ndim input_dim)
```

**Реализация в заголовке:** [utensil.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-932) · [LMX adapter: tensor.lm2:1011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1011)

Источник: [utensil.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-932) · [LMX adapter: tensor.lm2:1011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1011)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_ca8baa0b3489ccb5"></a>
## `ut_sigmoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_sigmoid ( ut_tensor * a )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_sigmoid`](../tensor.lm2#L2428):**

```lm2
tensor.utensil\ut_sigmoid(input_a)
```

**Реализация в заголовке:** [utensil.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1203) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

Источник: [utensil.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1203) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_6b31a9e74566d319"></a>
## `ut_softmax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dim` | `int` | Измерение тензора, по которому выполняется нормализация softmax. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_softmax ( ut_tensor * t , int dim )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_softmax`](../tensor.lm2#L1874):**

```lm2
tensor.utensil\ut_softmax(input_t input_dim)
```

**Реализация в заголовке:** [utensil.h:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2739) · [LMX adapter: tensor.lm2:1863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1863)

Источник: [utensil.h:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-2739) · [LMX adapter: tensor.lm2:1863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1863)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_cc64f09763cab961"></a>
## `ut_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `b` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_sub ( ut_tensor * a , ut_tensor * b )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_sub`](../tensor.lm2#L2491):**

```lm2
tensor.utensil\ut_sub(input_a input_b)
```

**Реализация в заголовке:** [utensil.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1210) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

Источник: [utensil.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1210) · [LMX adapter: tensor.lm2:2441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2441)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_16a0c5871a4194d9"></a>
## `ut_sync_cpu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

```c
void ut_sync_cpu ( ut_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_sync_cpu`](../tensor.lm2#L2573):**

```lm2
tensor.utensil\ut_sync_cpu(input_t)
```

**Реализация в заголовке:** [utensil.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-944) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

Источник: [utensil.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-944) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_f86d061c889c1f2e"></a>
## `ut_sync_gpu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

```c
void ut_sync_gpu ( ut_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_sync_gpu`](../tensor.lm2#L2582):**

```lm2
tensor.utensil\ut_sync_gpu(input_t)
```

**Реализация в заголовке:** [utensil.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-959) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

Источник: [utensil.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-959) · [LMX adapter: tensor.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2556)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_702e99d31a2cff30"></a>
## `ut_tanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_tanh ( ut_tensor * a )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_tanh`](../tensor.lm2#L2437):**

```lm2
tensor.utensil\ut_tanh(input_a)
```

**Реализация в заголовке:** [utensil.h:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1204) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

Источник: [utensil.h:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1204) · [LMX adapter: tensor.lm2:2365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2365)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_67a6f7bf3b9345ba"></a>
## `ut_to_device`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dev` | `ut_dev` | Устройство вычислений и хранения: CPU либо GPU Metal. † |

```c
void ut_to_device ( ut_tensor * t , ut_dev dev )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`ut_to_device`](../tensor.lm2#L2094):**

```lm2
tensor.utensil\ut_to_device(input_t input_dev)
```

**Реализация в заголовке:** [utensil.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-965) · [LMX adapter: tensor.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2084)

Источник: [utensil.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-965) · [LMX adapter: tensor.lm2:2084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-2084)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_9f400dfdb6cb70cf"></a>
## `ut_transpose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `dim0` | `int` | Одно из двух измерений тензора, меняемых местами при транспонировании. † |
| `dim1` | `int` | Одно из двух измерений тензора, меняемых местами при транспонировании. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_transpose ( ut_tensor * t , int dim0 , int dim1 )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_transpose`](../tensor.lm2#L1941):**

```lm2
tensor.utensil\ut_transpose(input_t input_dim0 input_dim1)
```

**Реализация в заголовке:** [utensil.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1073) · [LMX adapter: tensor.lm2:1929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1929)

Источник: [utensil.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1073) · [LMX adapter: tensor.lm2:1929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1929)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)


<a id="method-capi_28e70ff3070ea79c"></a>
## `ut_view`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@ut_tensor` | Объект тензора, описывающий массив значений и его размеры. † |
| `ndim` | `int` | Количество элементов `dim`. † |
| `dim` | `const: @int` | Массив длин измерений тензора. † |

**Тип результата LMX:** `@ut_tensor`.

```c
ut_tensor * ut_view ( ut_tensor * t , int ndim , const int * dim )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `ut_tensor *`.

**Форма вызова [`ut_view`](../tensor.lm2#L1892):**

```lm2
tensor.utensil\ut_view(input_t input_ndim input_dim)
```

**Реализация в заголовке:** [utensil.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1054) · [LMX adapter: tensor.lm2:1879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1879)

Источник: [utensil.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futensil%2Futensil.h&lang=ru#line-1054) · [LMX adapter: tensor.lm2:1879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-1879)

[По теме: Как tensors, layers и learning формируют neural-network predictions](../../../../html/read.html?doc=html/reading/neural-networks.ru.md&lang=ru)
