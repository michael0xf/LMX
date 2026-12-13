# tensors:mint — справка по методам

Закреплённая версия исходников: `pinned upstream snapshot 2025-07-19`. Лицензия: NOASSERTION.

<a id="example"></a>
## Пример на LMX · `mt_tensor_count_element`

На CPU хранится тензор с размерами 2 × 3 × 4. Узнаем число элементов, чтобы обойти их по одному.

```lm2
TensorElements:
    @tensor\mint\mt_tensor: samples
    return: int
    run:
        return: tensor\mint\mt_tensor_count_element(samples)
```

Получим 24. При последовательном чтении нумерация идёт от 0 до 23.

[`mt_tensor_count_element`](#method-capi_8ec8ab463f0558b0)

## Практические примеры

- [Произведение матриц Mint](#scenario-more_science_mint_matrix_product)

## Примеры вызовов

[`mt_exp`](#worked-capi_4587ad6c4485d03e) · [`mt_image_resize`](#worked-capi_790bfbde82b171bc) · [`mt_layer_kind_to_string`](#worked-capi_6d1b16293d2ef2f6) · [`mt_matmul`](#worked-capi_0a4443a4477ca02f)

[`mt_max`](#worked-capi_e14346718031e20b) · [`mt_relu_inplace`](#worked-capi_2fee9d9ad6b51807) · [`mt_tensor_free`](#worked-capi_71ba831c07f927f5) · [`mt_tensor_load_image`](#worked-capi_2e17e0f214a978b2)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_e7e7b4bb34eabf47"></a>
## `mt_adaptive_avg_pool_2d`

Адаптивная версия среднего пула. Обычно это позволяет использовать любой произвольный входной размер для получения согласованного размера представления промежуточного уровня.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `out_h` | `int` | Требуемая высота выхода в пространственных элементах. † |
| `out_w` | `int` | Требуемая ширина выхода в пространственных элементах. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_adaptive_avg_pool_2d ( mt_tensor * x , int out_h , int out_w )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_adaptive_avg_pool_2d`](../tensor.lm2#L318):**

```lm2
tensor\mint\mt_adaptive_avg_pool_2d(input_x input_out_h input_out_w)
```

**Реализация в заголовке:** [mint.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-765) · [Адаптер LMX: tensor.lm2:302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-302)

Источник: [mint.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-216) · [Адаптер LMX: tensor.lm2:302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-302) · [mint.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-219) · [Адаптер LMX: tensor.lm2:302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-302) · [mint.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-765) · [Адаптер LMX: tensor.lm2:302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-302)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:219 (mint: mt_adaptive_avg_pool_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-219) · [Адаптер LMX: tensor.lm2:302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-302)


<a id="method-capi_fc09cdc183d52517"></a>
## `mt_add`

Поэлементное сложение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_add ( mt_tensor * a , mt_tensor * b )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_add`](../tensor.lm2#L731):**

```lm2
tensor\mint\mt_add(input_a input_b)
```

**Реализация в заголовке:** [mint.h:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1233) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

Источник: [mint.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-220) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-221) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1233) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:221 (mint: mt_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-221) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)


<a id="method-capi_f23a2c432d8b3834"></a>
## `mt_affine`

Аффинное преобразование, т. е. matmul(x, w) + b. Тензор b должен иметь одно измерение с длиной конечного измерения результата matmul. Операция сложения будет транслировать b по первому измерению matmul(x, w).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `w` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_affine ( mt_tensor * x , mt_tensor * w , mt_tensor * b )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_affine`](../tensor.lm2#L913):**

```lm2
tensor\mint\mt_affine(input_x input_w input_b)
```

**Реализация в заголовке:** [mint.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1249) · [Адаптер LMX: tensor.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-897)

Источник: [mint.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-222) · [Адаптер LMX: tensor.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-897) · [mint.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-225) · [Адаптер LMX: tensor.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-897) · [mint.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1249) · [Адаптер LMX: tensor.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-897)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:225 (mint: mt_affine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-225) · [Адаптер LMX: tensor.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-897)


<a id="method-capi_8766bad795ecbff4"></a>
## `mt_avg_pool_2d`

Средний пул

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `kernel_size` | `int` | Длина стороны квадратного окна усреднения. † |
| `stride` | `int` | Пространственный шаг между соседними окнами усреднения или свёртки. † |
| `pad` | `@int` | Размеры пространственных дополнений вокруг входа перед усреднением или свёрткой. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_avg_pool_2d ( mt_tensor * x , int kernel_size , int stride , int * pad )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_avg_pool_2d`](../tensor.lm2#L340):**

```lm2
tensor\mint\mt_avg_pool_2d(input_x input_kernel_size input_stride input_pad)
```

**Реализация в заголовке:** [mint.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1269) · [Адаптер LMX: tensor.lm2:323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-323)

Источник: [mint.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-226) · [Адаптер LMX: tensor.lm2:323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-323) · [mint.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-227) · [Адаптер LMX: tensor.lm2:323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-323) · [mint.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1269) · [Адаптер LMX: tensor.lm2:323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-323)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:227 (mint: mt_avg_pool_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-227) · [Адаптер LMX: tensor.lm2:323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-323)


<a id="method-capi_cb788388ea32c9f6"></a>
## `mt_concat`

Объединение нескольких тензоров на определенной оси

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inputs` | `@@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `num_inputs` | `int` | Количество элементов `inputs`. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется объединение, свёртка значений, нормализация или разделение. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_concat ( mt_tensor * * inputs , int num_inputs , int axis )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_concat`](../tensor.lm2#L582):**

```lm2
tensor\mint\mt_concat(input_inputs input_num_inputs input_axis)
```

**Реализация в заголовке:** [mint.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1322) · [Адаптер LMX: tensor.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-567)

Источник: [mint.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-229) · [Адаптер LMX: tensor.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-567) · [mint.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-230) · [Адаптер LMX: tensor.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-567) · [mint.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1322) · [Адаптер LMX: tensor.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-567)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:230 (mint: mt_concat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-230) · [Адаптер LMX: tensor.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-567)


<a id="method-capi_6a205b43351af0cb"></a>
## `mt_convolve_2d`

Свертка 2d

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `w` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `stride` | `int` | Пространственный шаг между соседними окнами усреднения или свёртки. † |
| `pads` | `@int` | Размеры пространственных дополнений вокруг входа перед усреднением или свёрткой. † |
| `dilations` | `@int` | Коэффициенты разрежения отсчётов ядра по двум пространственным измерениям. † |
| `group` | `int` | Число независимых групп входных и выходных каналов групповой свёртки. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_convolve_2d ( mt_tensor * x , mt_tensor * w , mt_tensor * b , int stride , int * pads , int * dilations , int group )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_convolve_2d`](../tensor.lm2#L562):**

```lm2
tensor\mint\mt_convolve_2d(input_x input_w input_b input_stride input_pads input_dilations input_group)
```

**Реализация в заголовке:** [mint.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1520) · [Адаптер LMX: tensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-539)

Источник: [mint.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-231) · [Адаптер LMX: tensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-539) · [mint.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-232) · [Адаптер LMX: tensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-539) · [mint.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1520) · [Адаптер LMX: tensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-539)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:232 (mint: mt_convolve_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-232) · [Адаптер LMX: tensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-539)


<a id="method-capi_68f8dd7124abbc89"></a>
## `mt_div`

Поэлементное деление

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_div ( mt_tensor * a , mt_tensor * b )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_div`](../tensor.lm2#L743):**

```lm2
tensor\mint\mt_div(input_a input_b)
```

**Реализация в заголовке:** [mint.h:1689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1689) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

Источник: [mint.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-235) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-236) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:1689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1689) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:236 (mint: mt_div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-236) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)


<a id="method-capi_4587ad6c4485d03e"></a>
## `mt_exp`

Поэлементное возведение в степень

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_exp ( mt_tensor * a )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_exp`](../tensor.lm2#L714):**

```lm2
tensor\mint\mt_exp(input_a)
```

<a id="worked-capi_4587ad6c4485d03e"></a>
**Пример на LMX · `mt_exp`**

Сохраним адрес, возвращённый `mt_exp`, и проверим его перед обращением к данным.

```lm2
@tensor\mint\mt_tensor: address := tensor\mint\mt_exp(a)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [mint.h:1694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1694) · [Адаптер LMX: tensor.lm2:703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-703)

Источник: [mint.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-237) · [Адаптер LMX: tensor.lm2:703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-703) · [mint.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-238) · [Адаптер LMX: tensor.lm2:703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-703) · [mint.h:1694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1694) · [Адаптер LMX: tensor.lm2:703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-703)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:238 (mint: mt_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-238) · [Адаптер LMX: tensor.lm2:703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-703)


<a id="method-capi_c17d632f5a0cfc8f"></a>
## `mt_global_avg_pool_2d`

Объединение путем взятия среднего значения каждого канала и сведения матрицы каждого канала к одному значению, то есть к среднему значению.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_global_avg_pool_2d ( mt_tensor * x )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_global_avg_pool_2d`](../tensor.lm2#L893):**

```lm2
tensor\mint\mt_global_avg_pool_2d(input_x)
```

**Реализация в заголовке:** [mint.h:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1696) · [Адаптер LMX: tensor.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-882)

Источник: [mint.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-239) · [Адаптер LMX: tensor.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-882) · [mint.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-241) · [Адаптер LMX: tensor.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-882) · [mint.h:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1696) · [Адаптер LMX: tensor.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-882)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:241 (mint: mt_global_avg_pool_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-241) · [Адаптер LMX: tensor.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-882)


<a id="method-capi_790bfbde82b171bc"></a>
## `mt_image_resize`

Изменение размера изображения до определенной цели с использованием билинейной интерполяции

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `target_height` | `int` | Требуемая высота изображения в пикселях. † |
| `target_width` | `int` | Требуемая ширина изображения в пикселях. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_image_resize ( mt_tensor * t , int target_height , int target_width )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_image_resize`](../tensor.lm2#L298):**

```lm2
tensor\mint\mt_image_resize(input_t input_target_height input_target_width)
```

<a id="worked-capi_790bfbde82b171bc"></a>
**Пример на LMX · `mt_image_resize`**

Сохраним адрес, возвращённый `mt_image_resize`, и проверим его перед обращением к данным.

```lm2
@tensor\mint\mt_tensor: address := tensor\mint\mt_image_resize(t target_height target_width)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [mint.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1723) · [Адаптер LMX: tensor.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-283)

Источник: [mint.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-242) · [Адаптер LMX: tensor.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-283) · [mint.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-243) · [Адаптер LMX: tensor.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-283) · [mint.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1723) · [Адаптер LMX: tensor.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-283)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:243 (mint: mt_image_resize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-243) · [Адаптер LMX: tensor.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-283)


<a id="method-capi_1a1fc643fdb3f324"></a>
## `mt_image_standardize`

Стандартизируйте изображение тензора RGB. И mu, и std должны иметь элементы 3.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `mu` | `@float` | Три средних значения каналов RGB, вычитаемые из значений изображения. † |
| `std` | `@float` | Три стандартных отклонения каналов RGB, используемые как делители. † |

```c
static inline void mt_image_standardize ( mt_tensor * t , float * mu , float * std )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`mt_image_standardize`](../tensor.lm2#L429):**

```lm2
tensor\mint\mt_image_standardize(input_t input_mu input_std)
```

**Реализация в заголовке:** [mint.h:1798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1798) · [Адаптер LMX: tensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-415)

Источник: [mint.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-245) · [Адаптер LMX: tensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-415) · [mint.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-246) · [Адаптер LMX: tensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-415) · [mint.h:1798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1798) · [Адаптер LMX: tensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-415)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:246 (mint: mt_image_standardize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-246) · [Адаптер LMX: tensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-415)


<a id="method-capi_5ddf7975f330e3f5"></a>
## `mt_instance_normalize`

Выполнить нормализацию instance

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `scale` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `epsilon` | `float` | Малая величина, добавляемая к дисперсии перед извлечением корня при нормализации. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_instance_normalize ( mt_tensor * t , mt_tensor * scale , mt_tensor * b , float epsilon )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_instance_normalize`](../tensor.lm2#L534):**

```lm2
tensor\mint\mt_instance_normalize(input_t input_scale input_b input_epsilon)
```

**Реализация в заголовке:** [mint.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1812) · [Адаптер LMX: tensor.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-517)

Источник: [mint.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-247) · [Адаптер LMX: tensor.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-517) · [mint.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-248) · [Адаптер LMX: tensor.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-517) · [mint.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1812) · [Адаптер LMX: tensor.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-517)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:248 (mint: mt_instance_normalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-248) · [Адаптер LMX: tensor.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-517)


<a id="method-capi_ec3cfd4dd518c4ef"></a>
## `mt_layer_debug_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@mt_layer` | Запись слоя, для которой рассматриваются вид операции, связи, индексы тензоров и параметры. † |

```c
static inline void mt_layer_debug_info ( mt_layer * l )
```

**Нативный результат:** `void`.

**Форма вызова [`mt_layer_debug_info`](../tensor.lm2#L689):**

```lm2
tensor\mint\mt_layer_debug_info(input_l)
```

**Реализация в заголовке:** [mint.h:4187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4187) · [Адаптер LMX: tensor.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-684)

Источник: [mint.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-392) · [Адаптер LMX: tensor.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-684)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:392 (mint: mt_layer_debug_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-392) · [Адаптер LMX: tensor.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-684)


<a id="method-capi_6d1b16293d2ef2f6"></a>
## `mt_layer_kind_to_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kind` | `mt_layer_kind` | Перечисление вида операции слоя для получения текстового имени. † |

**Тип результата LMX:** `const: @char`.

```c
static inline const char * mt_layer_kind_to_string ( mt_layer_kind kind )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mt_layer_kind_to_string`](../tensor.lm2#L612):**

```lm2
tensor\mint\mt_layer_kind_to_string(input_kind)
```

<a id="worked-capi_6d1b16293d2ef2f6"></a>
**Пример на LMX · `mt_layer_kind_to_string`**

Сохраним адрес, возвращённый `mt_layer_kind_to_string`, и проверим его перед обращением к данным.

```lm2
const: @char: address := tensor\mint\mt_layer_kind_to_string(kind)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [mint.h:3621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3621) · [Адаптер LMX: tensor.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-607)

Источник: [mint.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-391) · [Адаптер LMX: tensor.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-607)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:391 (mint: mt_layer_kind_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-391) · [Адаптер LMX: tensor.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-607)


<a id="method-capi_9c8d1033dfe4b583"></a>
## `mt_leaky_relu_inplace`

Дырявое релю

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `alpha` | `float` | Наклон для умножения отрицательных входных значений. † |

```c
static inline void mt_leaky_relu_inplace ( mt_tensor * t , float alpha )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`mt_leaky_relu_inplace`](../tensor.lm2#L139):**

```lm2
tensor\mint\mt_leaky_relu_inplace(input_t input_alpha)
```

**Реализация в заголовке:** [mint.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1869) · [Адаптер LMX: tensor.lm2:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127)

Источник: [mint.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-250) · [Адаптер LMX: tensor.lm2:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127) · [mint.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-251) · [Адаптер LMX: tensor.lm2:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127) · [mint.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1869) · [Адаптер LMX: tensor.lm2:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:251 (mint: mt_leaky_relu_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-251) · [Адаптер LMX: tensor.lm2:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-127)


<a id="method-capi_b29a051fc5257f8b"></a>
## `mt_local_response_norm`

Местная норма реагирования, представленная в статье AlexNet.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `size` | `int` | Число соседних каналов, учитываемых при локальной нормализации отклика. † |
| `alpha` | `float` | Множитель суммы квадратов соседних значений в знаменателе нормализации. † |
| `beta` | `float` | Степень, в которую возводится знаменатель нормализации. † |
| `k` | `float` | Постоянное слагаемое знаменателя нормализации до возведения в степень. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_local_response_norm ( mt_tensor * t , int size , float alpha , float beta , float k )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_local_response_norm`](../tensor.lm2#L220):**

```lm2
tensor\mint\mt_local_response_norm(input_t input_size input_alpha input_beta input_k)
```

**Реализация в заголовке:** [mint.h:1875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1875) · [Адаптер LMX: tensor.lm2:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-201)

Источник: [mint.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-252) · [Адаптер LMX: tensor.lm2:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-201) · [mint.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-253) · [Адаптер LMX: tensor.lm2:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-201) · [mint.h:1875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1875) · [Адаптер LMX: tensor.lm2:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-201)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:253 (mint: mt_local_response_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-253) · [Адаптер LMX: tensor.lm2:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-201)


<a id="method-capi_0a4443a4477ca02f"></a>
## `mt_matmul`

Умножение матриц. И a, и b должны иметь размеры 2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_matmul ( mt_tensor * a , mt_tensor * b )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_matmul`](../tensor.lm2#L755):**

```lm2
tensor\mint\mt_matmul(input_a input_b)
```

<a id="worked-capi_0a4443a4477ca02f"></a>
**Пример на LMX · `mt_matmul`**

Сохраним адрес, возвращённый `mt_matmul`, и проверим его перед обращением к данным.

```lm2
@tensor\mint\mt_tensor: address := tensor\mint\mt_matmul(a b)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [mint.h:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2171) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

Источник: [mint.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-255) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-256) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2171) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:256 (mint: mt_matmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-256) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

<a id="scenario-more_science_mint_matrix_product"></a>
**Произведение матриц Mint**

Перемножим матрицы [[1,2],[3,4]] и [[2,0],[1,2]], обе размером 2×2. Их элементы записаны по строкам.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/tensor.lm2"

MintMatrixProduct:
    return: int
    run:
        [2]int: shape := [2, 2]
        [4]float: av := [1, 2, 3, 4]
        [4]float: bv := [2, 0, 1, 2]
        [4]float: expected := [4, 4, 10, 8]
        @tensor\mint\mt_tensor: a := tensor\mt_tensor_alloc_values(@shape[0] 2 @av[0])
        @tensor\mint\mt_tensor: b := tensor\mt_tensor_alloc_values(@shape[0] 2 @bv[0])
        Standard\assert(a != 0 && b != 0)
        @tensor\mint\mt_tensor: out := tensor\mt_matmul(a b)
        Standard\assert(out != 0)
        Standard\assert(out\ndim = 2 && out\shape[0] = 2 && out\shape[1] = 2)
        int: i := 0
        while: i < 4
            Standard\assert(out\data[i] = expected[i])
            i := i + 1
        tensor\mt_tensor_free(out)
        tensor\mt_tensor_free(b)
        tensor\mt_tensor_free(a)
        Standard\puts("matrix product = [[4, 4], [10, 8]]")
        return: 0
```

Получаем [[4,4],[10,8]]. Проверим каждую координату и освободим оба входных тензора и отдельный результат.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mint_matrix_product.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mint_matrix_product.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_e14346718031e20b"></a>
## `mt_max`

Найдите максимальные значения по размерам

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется объединение, свёртка значений, нормализация или разделение. † |
| `keep_dims` | `int` | Сохранить сокращённое измерение длины один вместо удаления. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_max ( mt_tensor * input , int axis , int keep_dims )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_max`](../tensor.lm2#L240):**

```lm2
tensor\mint\mt_max(input_input input_axis input_keep_dims)
```

<a id="worked-capi_e14346718031e20b"></a>
**Пример на LMX · `mt_max`**

Сохраним адрес, возвращённый `mt_max`, и проверим его перед обращением к данным.

```lm2
@tensor\mint\mt_tensor: address := tensor\mint\mt_max(input axis keep_dims)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [mint.h:2429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2429) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

Источник: [mint.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-260) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-261) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:2429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2429) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:261 (mint: mt_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-261) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)


<a id="method-capi_d437989e58b19361"></a>
## `mt_maxpool_2d`

Эта function выполняет максимальное объединение 2D на входном тензоре 4D (format NCHW). Он перемещает ядро ​​по входным данным, выбирая максимальное значение в каждом окне.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@mt_tensor` | Входной тензор в format NCHW (Пакет, Каналы, Высота, Ширина) |
| `kernel_size` | `int` | Размер окна объединения (предполагается квадратным) |
| `stride` | `int` | Размер шага ядра |
| `pads` | `@int` | array значений заполнения [pad_top, pad_left, pad_bottom, pad_right] |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_maxpool_2d ( mt_tensor * x , int kernel_size , int stride , int * pads )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_maxpool_2d`](../tensor.lm2#L362):**

```lm2
tensor\mint\mt_maxpool_2d(input_x input_kernel_size input_stride input_pads)
```

**Реализация в заголовке:** [mint.h:2204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2204) · [Адаптер LMX: tensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-344)

Источник: [mint.h:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2195) · [Адаптер LMX: tensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-344) · [mint.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-258) · [Адаптер LMX: tensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-344) · [mint.h:2204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2204) · [Адаптер LMX: tensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-344)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:258 (mint: mt_maxpool_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-258) · [Адаптер LMX: tensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-344)


<a id="method-capi_51a4568d2922a976"></a>
## `mt_mean`

Найдите средние значения по измерениям

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется объединение, свёртка значений, нормализация или разделение. † |
| `keep_dims` | `int` | Сохранить сокращённое измерение длины один вместо удаления. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_mean ( mt_tensor * input , int axis , int keep_dims )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_mean`](../tensor.lm2#L253):**

```lm2
tensor\mint\mt_mean(input_input input_axis input_keep_dims)
```

**Реализация в заголовке:** [mint.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2433) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

Источник: [mint.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-262) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-263) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2433) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:263 (mint: mt_mean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-263) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)


<a id="method-capi_955e8c53bd63686b"></a>
## `mt_min`

Найдите минимальные значения по размерам

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется объединение, свёртка значений, нормализация или разделение. † |
| `keep_dims` | `int` | Сохранить сокращённое измерение длины один вместо удаления. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_min ( mt_tensor * input , int axis , int keep_dims )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_min`](../tensor.lm2#L266):**

```lm2
tensor\mint\mt_min(input_input input_axis input_keep_dims)
```

**Реализация в заголовке:** [mint.h:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2448) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

Источник: [mint.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-264) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-265) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2448) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:265 (mint: mt_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-265) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)


<a id="method-capi_84fa6a45c30c06f6"></a>
## `mt_model_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `model` | `@mt_model` | Загруженная модель с графом слоёв, хранилищем тензоров и именованными входами/выходами. † |

```c
static inline void mt_model_free ( mt_model * model )
```

**Нативный результат:** `void`.

**Форма вызова [`mt_model_free`](../tensor.lm2#L698):**

```lm2
tensor\mint\mt_model_free(input_model)
```

**Реализация в заголовке:** [mint.h:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3590) · [Адаптер LMX: tensor.lm2:694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-694)

Источник: [mint.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-382) · [Адаптер LMX: tensor.lm2:694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-694)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:382 (mint: mt_model_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-382) · [Адаптер LMX: tensor.lm2:694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-694)


<a id="method-capi_8f68a748d7ba8213"></a>
## `mt_model_get_output`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `model` | `@mt_model` | Загруженная модель с графом слоёв, хранилищем тензоров и именованными входами/выходами. † |
| `name` | `const: @char` | Имя выхода модели, выбирающее возвращаемый тензор результата. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_model_get_output ( mt_model * model , const char * name )
```

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_model_get_output`](../tensor.lm2#L95):**

```lm2
tensor\mint\mt_model_get_output(input_model input_name)
```

**Реализация в заголовке:** [mint.h:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4105) · [Адаптер LMX: tensor.lm2:88](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-88)

Источник: [mint.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-383) · [Адаптер LMX: tensor.lm2:88](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-88)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:383 (mint: mt_model_get_output)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-383) · [Адаптер LMX: tensor.lm2:88](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-88)


<a id="method-capi_a93e2069b73af6a2"></a>
## `mt_model_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@mt_model`.

```c
static inline mt_model * mt_model_load ( const char * filename )
```

**Нативный результат:** `mt_model *`.

**Форма вызова [`mt_model_load`](../tensor.lm2#L13):**

```lm2
tensor\mint\mt_model_load(input_filename)
```

**Реализация в заголовке:** [mint.h:3570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3570) · [Адаптер LMX: tensor.lm2:8](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-8)

Источник: [mint.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-381) · [Адаптер LMX: tensor.lm2:8](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-8)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:381 (mint: mt_model_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-381) · [Адаптер LMX: tensor.lm2:8](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-8)


<a id="method-capi_40288704a13c54d4"></a>
## `mt_model_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `model` | `@mt_model` | Загруженная модель с графом слоёв, хранилищем тензоров и именованными входами/выходами. † |
| `callbak` | `mt_model_run_callbak_callback` | Обработчик выполнения, получающий индекс текущего слоя, число слоёв и данные приложения. † |
| `data` | `@` | Данные приложения для обработчика выполнения слоёв. † |

```c
static inline void mt_model_run ( mt_model * model , void ( * callbak ) ( int layer_index , int layer_count , void * data ) , void * data )
```

**Нативный результат:** `void`.

**Форма вызова [`mt_model_run`](../tensor.lm2#L122):**

```lm2
tensor\mint\mt_model_run(input_model input_callbak input_data)
```

**Реализация в заголовке:** [mint.h:4120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4120) · [Адаптер LMX: tensor.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-113)

Источник: [mint.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-384) · [Адаптер LMX: tensor.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-113)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:384 (mint: mt_model_run)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-384) · [Адаптер LMX: tensor.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-113)


<a id="method-capi_12add7468f0c2c38"></a>
## `mt_model_set_input`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `model` | `@mt_model` | Загруженная модель с графом слоёв, хранилищем тензоров и именованными входами/выходами. † |
| `name` | `const: @char` | Имя входа модели, выбирающее назначаемый входной тензор. † |
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_model_set_input ( mt_model * model , const char * name , mt_tensor * t )
```

**Нативный результат:** `void`.

**Форма вызова [`mt_model_set_input`](../tensor.lm2#L108):**

```lm2
tensor\mint\mt_model_set_input(input_model input_name input_t)
```

**Реализация в заголовке:** [mint.h:4172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4172) · [Адаптер LMX: tensor.lm2:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-100)

Источник: [mint.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-388) · [Адаптер LMX: tensor.lm2:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-100)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:388 (mint: mt_model_set_input)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-388) · [Адаптер LMX: tensor.lm2:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-100)


<a id="method-capi_450a7a5d21c3a3c2"></a>
## `mt_mul`

Поэлементное умножение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_mul ( mt_tensor * a , mt_tensor * b )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_mul`](../tensor.lm2#L767):**

```lm2
tensor\mint\mt_mul(input_a input_b)
```

**Реализация в заголовке:** [mint.h:2453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2453) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

Источник: [mint.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-266) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-267) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:2453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2453) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:267 (mint: mt_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-267) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)


<a id="method-capi_f06cb40a7ade7d6a"></a>
## `mt_reduce`

Общая function сокращения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется объединение, свёртка значений, нормализация или разделение. † |
| `reduce_op` | `mt_reduce_func` | Бинарная скалярная функция объединения накопленного результата со следующим значением тензора. † |
| `init_val` | `float` | Начальное скалярное значение накопителя для каждого сокращения. † |
| `keep_dims` | `int` | Сохранить сокращённое измерение длины один вместо удаления. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_reduce ( mt_tensor * t , int axis , mt_reduce_func reduce_op , float init_val , int keep_dims )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_reduce`](../tensor.lm2#L387):**

```lm2
tensor\mint\mt_reduce(input_t input_axis input_reduce_op input_init_val input_keep_dims)
```

**Реализация в заголовке:** [mint.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2675) · [Адаптер LMX: tensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-367)

Источник: [mint.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-268) · [Адаптер LMX: tensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-367) · [mint.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-269) · [Адаптер LMX: tensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-367) · [mint.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2675) · [Адаптер LMX: tensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-367)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:269 (mint: mt_reduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-269) · [Адаптер LMX: tensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-367)


<a id="method-capi_2fee9d9ad6b51807"></a>
## `mt_relu_inplace`

function активации Relu, версия на месте.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_relu_inplace ( mt_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`mt_relu_inplace`](../tensor.lm2#L823):**

```lm2
tensor\mint\mt_relu_inplace(input_t)
```

<a id="worked-capi_2fee9d9ad6b51807"></a>
**Пример на LMX · `mt_relu_inplace`**

Посчитаем вызовы `mt_relu_inplace` при обработке очередного элемента.

```lm2
if: hasItem
    tensor\mint\mt_relu_inplace(t)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [mint.h:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2719) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

Источник: [mint.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-271) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-272) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2719) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:272 (mint: mt_relu_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-272) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)


<a id="method-capi_0adfb184da699e0c"></a>
## `mt_sigmoid_inplace`

function активации сигмовидной кишки, версия на месте.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_sigmoid_inplace ( mt_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`mt_sigmoid_inplace`](../tensor.lm2#L834):**

```lm2
tensor\mint\mt_sigmoid_inplace(input_t)
```

**Реализация в заголовке:** [mint.h:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2771) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

Источник: [mint.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-273) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-274) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2771) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:274 (mint: mt_sigmoid_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-274) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)


<a id="method-capi_629e7060c7e095e7"></a>
## `mt_softmax`

софтмакс

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется объединение, свёртка значений, нормализация или разделение. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_softmax ( mt_tensor * input , int axis )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_softmax`](../tensor.lm2#L180):**

```lm2
tensor\mint\mt_softmax(input_input input_axis)
```

**Реализация в заголовке:** [mint.h:2780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2780) · [Адаптер LMX: tensor.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-167)

Источник: [mint.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-275) · [Адаптер LMX: tensor.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-167) · [mint.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-276) · [Адаптер LMX: tensor.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-167) · [mint.h:2780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2780) · [Адаптер LMX: tensor.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-167)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:276 (mint: mt_softmax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-276) · [Адаптер LMX: tensor.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-167)


<a id="method-capi_1fa233b5800a3352"></a>
## `mt_sub`

Поэлементное вычитание

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_sub ( mt_tensor * a , mt_tensor * b )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_sub`](../tensor.lm2#L779):**

```lm2
tensor\mint\mt_sub(input_a input_b)
```

**Реализация в заголовке:** [mint.h:2804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2804) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

Источник: [mint.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-277) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-278) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718) · [mint.h:2804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2804) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:278 (mint: mt_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-278) · [Адаптер LMX: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-718)


<a id="method-capi_abcf1e70168650a7"></a>
## `mt_sum`

Найдите значения суммы по измерениям

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется объединение, свёртка значений, нормализация или разделение. † |
| `keep_dims` | `int` | Сохранить сокращённое измерение длины один вместо удаления. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_sum ( mt_tensor * input , int axis , int keep_dims )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_sum`](../tensor.lm2#L279):**

```lm2
tensor\mint\mt_sum(input_input input_axis input_keep_dims)
```

**Реализация в заголовке:** [mint.h:2809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2809) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

Источник: [mint.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-279) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-280) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225) · [mint.h:2809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2809) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:280 (mint: mt_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-280) · [Адаптер LMX: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-225)


<a id="method-capi_7b860fe894029519"></a>
## `mt_tensor_alloc`

Выделить тензор без инициализации значения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shape` | `@int` | Массив длин измерений тензора в порядке хранения. † |
| `ndim` | `int` | Число измерений тензора, перечисленных в shape. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc ( int * shape , int ndim )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_alloc`](../tensor.lm2#L31):**

```lm2
tensor\mint\mt_tensor_alloc(input_shape input_ndim)
```

**Реализация в заголовке:** [mint.h:3185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3185) · [Адаптер LMX: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

Источник: [mint.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-289) · [Адаптер LMX: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18) · [mint.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-290) · [Адаптер LMX: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18) · [mint.h:3185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3185) · [Адаптер LMX: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:290 (mint: mt_tensor_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-290) · [Адаптер LMX: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)


<a id="method-capi_3187fe68c01b575c"></a>
## `mt_tensor_alloc_fill`

Выделите тензор и заполните данные постоянным значением

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shape` | `@int` | Массив длин измерений тензора в порядке хранения. † |
| `ndim` | `int` | Число измерений тензора, перечисленных в shape. † |
| `value` | `float` | Скаляр для начального заполнения каждого элемента тензора. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc_fill ( int * shape , int ndim , float value )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_alloc_fill`](../tensor.lm2#L63):**

```lm2
tensor\mint\mt_tensor_alloc_fill(input_shape input_ndim input_value)
```

**Реализация в заголовке:** [mint.h:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3199) · [Адаптер LMX: tensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48)

Источник: [mint.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-291) · [Адаптер LMX: tensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48) · [mint.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-292) · [Адаптер LMX: tensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48) · [mint.h:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3199) · [Адаптер LMX: tensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:292 (mint: mt_tensor_alloc_fill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-292) · [Адаптер LMX: tensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-48)


<a id="method-capi_5b685e55776bfcfb"></a>
## `mt_tensor_alloc_random`

Выделите тензор и заполните данные случайными значениями в диапазоне от 0 до 1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shape` | `@int` | Массив длин измерений тензора в порядке хранения. † |
| `ndim` | `int` | Число измерений тензора, перечисленных в shape. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc_random ( int * shape , int ndim )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_alloc_random`](../tensor.lm2#L43):**

```lm2
tensor\mint\mt_tensor_alloc_random(input_shape input_ndim)
```

**Реализация в заголовке:** [mint.h:3217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3217) · [Адаптер LMX: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

Источник: [mint.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-295) · [Адаптер LMX: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18) · [mint.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-296) · [Адаптер LMX: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18) · [mint.h:3217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3217) · [Адаптер LMX: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:296 (mint: mt_tensor_alloc_random)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-296) · [Адаптер LMX: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-18)


<a id="method-capi_3f49313fce314214"></a>
## `mt_tensor_alloc_values`

Выделите тензор и заполните данные указанным array значений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shape` | `@int` | Массив длин измерений тензора в порядке хранения. † |
| `ndim` | `int` | Число измерений тензора, перечисленных в shape. † |
| `values` | `@float` | Входной массив значений для инициализации данных тензора. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc_values ( int * shape , int ndim , float * values )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_alloc_values`](../tensor.lm2#L83):**

```lm2
tensor\mint\mt_tensor_alloc_values(input_shape input_ndim input_values)
```

**Реализация в заголовке:** [mint.h:3208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3208) · [Адаптер LMX: tensor.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68)

Источник: [mint.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-293) · [Адаптер LMX: tensor.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68) · [mint.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-294) · [Адаптер LMX: tensor.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68) · [mint.h:3208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3208) · [Адаптер LMX: tensor.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:294 (mint: mt_tensor_alloc_values)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-294) · [Адаптер LMX: tensor.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-68)


<a id="method-capi_62bcc0a0d156c544"></a>
## `mt_tensor_clone`

Клонировать тензор. Новый тензор будет управлять собственной областью memory для своих данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_clone ( mt_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_clone`](../tensor.lm2#L794):**

```lm2
tensor\mint\mt_tensor_clone(input_t)
```

**Реализация в заголовке:** [mint.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-744) · [Адаптер LMX: tensor.lm2:783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-783)

Источник: [mint.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-297) · [Адаптер LMX: tensor.lm2:783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-783) · [mint.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-299) · [Адаптер LMX: tensor.lm2:783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-783) · [mint.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-744) · [Адаптер LMX: tensor.lm2:783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-783)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:299 (mint: mt_tensor_clone)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-299) · [Адаптер LMX: tensor.lm2:783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-783)


<a id="method-capi_8ec8ab463f0558b0"></a>
## `mt_tensor_count_element`

Получить количество элементов тензора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `int`.

```c
static inline int mt_tensor_count_element ( mt_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `int`.

**Форма вызова [`mt_tensor_count_element`](../tensor.lm2#L809):**

```lm2
tensor\mint\mt_tensor_count_element(input_t)
```

**Реализация в заголовке:** [mint.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-748) · [Адаптер LMX: tensor.lm2:798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-798)

Источник: [mint.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-300) · [Адаптер LMX: tensor.lm2:798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-798) · [mint.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-301) · [Адаптер LMX: tensor.lm2:798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-798) · [mint.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-748) · [Адаптер LMX: tensor.lm2:798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-798)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:301 (mint: mt_tensor_count_element)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-301) · [Адаптер LMX: tensor.lm2:798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-798)


<a id="method-capi_d3f80f258667dbd9"></a>
## `mt_tensor_debug_info`

Вспомогательная function для печати сводки тензора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_tensor_debug_info ( mt_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_debug_info`](../tensor.lm2#L845):**

```lm2
tensor\mint\mt_tensor_debug_info(input_t)
```

**Реализация в заголовке:** [mint.h:3226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3226) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

Источник: [mint.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-302) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-303) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:3226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3226) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:303 (mint: mt_tensor_debug_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-303) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)


<a id="method-capi_71ba831c07f927f5"></a>
## `mt_tensor_free`

Свободный тензор

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_tensor_free ( mt_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_free`](../tensor.lm2#L856):**

```lm2
tensor\mint\mt_tensor_free(input_t)
```

<a id="worked-capi_71ba831c07f927f5"></a>
**Пример на LMX · `mt_tensor_free`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    tensor\mint\mt_tensor_free(t)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mt_tensor_free`.

**Реализация в заголовке:** [mint.h:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3272) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

Источник: [mint.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-304) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-305) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3272) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:305 (mint: mt_tensor_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-305) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)


<a id="method-capi_2e17e0f214a978b2"></a>
## `mt_tensor_load_image`

Загрузите изображение в виде тензора формы CxHxW. C — количество каналов, H — высота изображения, W — ширина изображения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `@char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@mt_tensor`.

```c
mt_tensor * mt_tensor_load_image ( char * filename )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_load_image`](../tensor.lm2#L679):**

```lm2
tensor\mint\mt_tensor_load_image(input_filename)
```

<a id="worked-capi_2e17e0f214a978b2"></a>
**Пример на LMX · `mt_tensor_load_image`**

Сохраним адрес, возвращённый `mt_tensor_load_image`, и проверим его перед обращением к данным.

```lm2
@tensor\mint\mt_tensor: address := tensor\mint\mt_tensor_load_image(filename)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [mint.h:3281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3281) · [Адаптер LMX: tensor.lm2:667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-667)

Источник: [mint.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-306) · [Адаптер LMX: tensor.lm2:667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-667) · [mint.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-308) · [Адаптер LMX: tensor.lm2:667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-667) · [mint.h:3281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3281) · [Адаптер LMX: tensor.lm2:667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-667)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:308 (mint: mt_tensor_load_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-308) · [Адаптер LMX: tensor.lm2:667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-667)


<a id="method-capi_545a72391594ef55"></a>
## `mt_tensor_pad`

Эта function дополняет тензор размерами до 4.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Входной тензор для заполнения |
| `pads` | `@int` | array, определяющий заполнение для каждого измерения (до и после) |
| `mode` | `mt_pad_mode` | Режим заполнения (на данный момент реализован только MT_PAD_REFLECT) |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_pad ( mt_tensor * t , int * pads , mt_pad_mode mode )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_pad`](../tensor.lm2#L486):**

```lm2
tensor\mint\mt_tensor_pad(input_t input_pads input_mode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

constant_val: значение постоянного заполнения (не используется в режиме отражения).

</details>

**Реализация в заголовке:** [mint.h:2271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2271) · [Адаптер LMX: tensor.lm2:471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-471)

Источник: [mint.h:2264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2264) · [Адаптер LMX: tensor.lm2:471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-471) · [mint.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-310) · [Адаптер LMX: tensor.lm2:471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-471) · [mint.h:2271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2271) · [Адаптер LMX: tensor.lm2:471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-471)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:310 (mint: mt_tensor_pad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-310) · [Адаптер LMX: tensor.lm2:471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-471)


<a id="method-capi_eb0c11df479e7466"></a>
## `mt_tensor_permute_dims`

Основная function перестановки, которая выбирает подходящую реализацию

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `dims` | `@int` | Массив, задающий исходный индекс каждого нового измерения. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_permute_dims ( mt_tensor * t , int * dims )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_permute_dims`](../tensor.lm2#L447):**

```lm2
tensor\mint\mt_tensor_permute_dims(input_t input_dims)
```

**Реализация в заголовке:** [mint.h:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2660) · [Адаптер LMX: tensor.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-434)

Источник: [mint.h:2659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2659) · [Адаптер LMX: tensor.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-434) · [mint.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-312) · [Адаптер LMX: tensor.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-434) · [mint.h:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2660) · [Адаптер LMX: tensor.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-434)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:312 (mint: mt_tensor_permute_dims)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-312) · [Адаптер LMX: tensor.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-434)


<a id="method-capi_927be6f2cd9bff60"></a>
## `mt_tensor_print`

Распечатать представление тензорного содержимого

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_tensor_print ( mt_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_print`](../tensor.lm2#L867):**

```lm2
tensor\mint\mt_tensor_print(input_t)
```

**Реализация в заголовке:** [mint.h:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3035) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

Источник: [mint.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-313) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-314) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3035) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:314 (mint: mt_tensor_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-314) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)


<a id="method-capi_73d23ad378630020"></a>
## `mt_tensor_reshape_inplace`

Измените форму тензора на месте. Старая и новая форма должны быть совместимыми.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `new_shape` | `@int` | Новые длины измерений, описывающие те же элементы тензора. † |
| `new_ndim` | `int` | Число измерений в new_shape. † |

```c
static inline void mt_tensor_reshape_inplace ( mt_tensor * t , int * new_shape , int new_ndim )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_reshape_inplace`](../tensor.lm2#L466):**

```lm2
tensor\mint\mt_tensor_reshape_inplace(input_t input_new_shape input_new_ndim)
```

**Реализация в заголовке:** [mint.h:3070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3070) · [Адаптер LMX: tensor.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-452)

Источник: [mint.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-315) · [Адаптер LMX: tensor.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-452) · [mint.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-316) · [Адаптер LMX: tensor.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-452) · [mint.h:3070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3070) · [Адаптер LMX: tensor.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-452)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:316 (mint: mt_tensor_reshape_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-316) · [Адаптер LMX: tensor.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-452)


<a id="method-capi_ad9ec8914531a3dc"></a>
## `mt_tensor_slice`

Тензорный срез

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `starts` | `@int` | Начальные индексы срезов вдоль выбранных осей. † |
| `ends` | `@int` | Исключающие конечные индексы срезов вдоль выбранных осей. † |
| `axes` | `@int` | Измерения тензора для получения срезов. † |
| `steps` | `@int` | Приращения индексов соответствующих срезов. † |
| `num_axes` | `int` | Количество элементов `axes`. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_slice ( mt_tensor * t , int * starts , int * ends , int * axes , int * steps , int num_axes )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_slice`](../tensor.lm2#L512):**

```lm2
tensor\mint\mt_tensor_slice(input_t input_starts input_ends input_axes input_steps input_num_axes)
```

**Реализация в заголовке:** [mint.h:2883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2883) · [Адаптер LMX: tensor.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-491)

Источник: [mint.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-318) · [Адаптер LMX: tensor.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-491) · [mint.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-319) · [Адаптер LMX: tensor.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-491) · [mint.h:2883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2883) · [Адаптер LMX: tensor.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-491)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:319 (mint: mt_tensor_slice)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-319) · [Адаптер LMX: tensor.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-491)


<a id="method-capi_33e9a4129d882ff6"></a>
## `mt_tensor_split`

Разбить тензор на части `n_split`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется объединение, свёртка значений, нормализация или разделение. † |
| `splits` | `@int` | Длина каждой выходной части вдоль оси разделения. † |
| `n_split` | `int` | Количество элементов `splits`. † |
| `out` | `@@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_tensor_split ( mt_tensor * t , int axis , int * splits , int n_split , mt_tensor * * out )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_split`](../tensor.lm2#L410):**

```lm2
tensor\mint\mt_tensor_split(input_t input_axis input_splits input_n_split input_out)
```

**Реализация в заголовке:** [mint.h:3095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3095) · [Адаптер LMX: tensor.lm2:392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-392)

Источник: [mint.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-321) · [Адаптер LMX: tensor.lm2:392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-392) · [mint.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-322) · [Адаптер LMX: tensor.lm2:392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-392) · [mint.h:3095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3095) · [Адаптер LMX: tensor.lm2:392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-392)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:322 (mint: mt_tensor_split)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-322) · [Адаптер LMX: tensor.lm2:392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-392)


<a id="method-capi_62863910810296d9"></a>
## `mt_tensor_squeeze_inplace`

Сжать тензор по заданной оси

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_tensor_squeeze_inplace ( mt_tensor * t )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_squeeze_inplace`](../tensor.lm2#L878):**

```lm2
tensor\mint\mt_tensor_squeeze_inplace(input_t)
```

**Реализация в заголовке:** [mint.h:3160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3160) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

Источник: [mint.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-326) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-327) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813) · [mint.h:3160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3160) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:327 (mint: mt_tensor_squeeze_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-327) · [Адаптер LMX: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-813)


<a id="method-capi_2c4717a9147186af"></a>
## `mt_tensor_unsqueeze_inplace`

Разжать по заданной оси

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `axis` | `int` | Позиция вставки нового измерения длины один. † |

```c
static inline void mt_tensor_unsqueeze_inplace ( mt_tensor * t , int axis )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_unsqueeze_inplace`](../tensor.lm2#L196):**

```lm2
tensor\mint\mt_tensor_unsqueeze_inplace(input_t input_axis)
```

**Реализация в заголовке:** [mint.h:3152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3152) · [Адаптер LMX: tensor.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-184)

Источник: [mint.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-324) · [Адаптер LMX: tensor.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-184) · [mint.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-325) · [Адаптер LMX: tensor.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-184) · [mint.h:3152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3152) · [Адаптер LMX: tensor.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-184)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:325 (mint: mt_tensor_unsqueeze_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-325) · [Адаптер LMX: tensor.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-184)


<a id="method-capi_3836ad0fea24b776"></a>
## `mt_upsample`

4D-тензор с повышенной дискретизацией (NCHW, пакет изображений). Режим масштабирования 0: ближайший, 1: билинейный.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `x_scale` | `float` | Коэффициент масштабирования ширины изображения. † |
| `y_scale` | `float` | Коэффициент масштабирования высоты изображения. † |
| `mode` | `int` | Выбор интерполяции: 1 — билинейная; 0 предусмотрен для пока не реализованного режима ближайшего соседа. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_upsample ( mt_tensor * input , float x_scale , float y_scale , int mode )
```

**Условия сборки**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_upsample`](../tensor.lm2#L162):**

```lm2
tensor\mint\mt_upsample(input_input input_x_scale input_y_scale input_mode)
```

**Реализация в заголовке:** [mint.h:2813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2813) · [Адаптер LMX: tensor.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144)

Источник: [mint.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-281) · [Адаптер LMX: tensor.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144) · [mint.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-283) · [Адаптер LMX: tensor.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144) · [mint.h:2813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2813) · [Адаптер LMX: tensor.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: mint.h:283 (mint: mt_upsample)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-283) · [Адаптер LMX: tensor.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=ru#line-144)
