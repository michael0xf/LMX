# tensors:mint — справка по методам

Закреплённая версия исходников: `pinned upstream snapshot 2025-07-19`. Лицензия: NOASSERTION.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_e7e7b4bb34eabf47"></a>
## `mt_adaptive_avg_pool_2d`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Адаптивная версия среднего пула. Обычно это позволяет использовать любой произвольный входной размер для получения согласованного размера представления промежуточного уровня.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_adaptive_avg_pool_2d`](../tensor.lm2#L316):**

```lm2
tensor\mint\mt_adaptive_avg_pool_2d(input_x input_out_h input_out_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-765)

Источник: [mint.h:216](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L216) · [mint.h:219](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L219) · [mint.h:765](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L765)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_adaptive_avg_pool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L219)


<a id="method-capi_fc09cdc183d52517"></a>
## `mt_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_add ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Поэлементное сложение

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_add`](../tensor.lm2#L727):**

```lm2
tensor\mint\mt_add(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1233)

Источник: [mint.h:220](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L220) · [mint.h:221](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L221) · [mint.h:1233](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1233)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_add](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L221)


<a id="method-capi_f23a2c432d8b3834"></a>
## `mt_affine`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Аффинное преобразование, т. е. matmul(x, w) + b. Тензор b должен иметь одно измерение с длиной конечного измерения результата matmul. Операция сложения будет транслировать b по первому измерению matmul(x, w).

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_affine`](../tensor.lm2#L909):**

```lm2
tensor\mint\mt_affine(input_x input_w input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1249)

Источник: [mint.h:222](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L222) · [mint.h:225](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L225) · [mint.h:1249](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1249)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_affine](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L225)


<a id="method-capi_8766bad795ecbff4"></a>
## `mt_avg_pool_2d`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Средний пул

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_avg_pool_2d`](../tensor.lm2#L338):**

```lm2
tensor\mint\mt_avg_pool_2d(input_x input_kernel_size input_stride input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1269)

Источник: [mint.h:226](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L226) · [mint.h:227](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L227) · [mint.h:1269](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1269)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_avg_pool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L227)


<a id="method-capi_cb788388ea32c9f6"></a>
## `mt_concat`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Объединение нескольких тензоров на определенной оси

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_concat`](../tensor.lm2#L579):**

```lm2
tensor\mint\mt_concat(input_inputs input_num_inputs input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1322)

Источник: [mint.h:229](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L229) · [mint.h:230](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L230) · [mint.h:1322](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1322)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_concat](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L230)


<a id="method-capi_6a205b43351af0cb"></a>
## `mt_convolve_2d`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Свертка 2d

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_convolve_2d`](../tensor.lm2#L559):**

```lm2
tensor\mint\mt_convolve_2d(input_x input_w input_b input_stride input_pads input_dilations input_group)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1520)

Источник: [mint.h:231](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L231) · [mint.h:232](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L232) · [mint.h:1520](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1520)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_convolve_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L232)


<a id="method-capi_68f8dd7124abbc89"></a>
## `mt_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_div ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Поэлементное деление

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_div`](../tensor.lm2#L739):**

```lm2
tensor\mint\mt_div(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1689)

Источник: [mint.h:235](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L235) · [mint.h:236](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L236) · [mint.h:1689](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1689)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_div](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L236)


<a id="method-capi_4587ad6c4485d03e"></a>
## `mt_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_exp ( mt_tensor * a )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Поэлементное возведение в степень

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_exp`](../tensor.lm2#L710):**

```lm2
tensor\mint\mt_exp(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1694)

Источник: [mint.h:237](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L237) · [mint.h:238](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L238) · [mint.h:1694](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1694)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_exp](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L238)


<a id="method-capi_c17d632f5a0cfc8f"></a>
## `mt_global_avg_pool_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_global_avg_pool_2d ( mt_tensor * x )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Объединение путем взятия среднего значения каждого канала и сведения матрицы каждого канала к одному значению, то есть к среднему значению.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_global_avg_pool_2d`](../tensor.lm2#L889):**

```lm2
tensor\mint\mt_global_avg_pool_2d(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1696)

Источник: [mint.h:239](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L239) · [mint.h:241](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L241) · [mint.h:1696](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1696)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_global_avg_pool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L241)


<a id="method-capi_790bfbde82b171bc"></a>
## `mt_image_resize`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Изменение размера изображения до определенной цели с использованием билинейной интерполяции

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_image_resize`](../tensor.lm2#L296):**

```lm2
tensor\mint\mt_image_resize(input_t input_target_height input_target_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1723)

Источник: [mint.h:242](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L242) · [mint.h:243](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L243) · [mint.h:1723](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1723)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_image_resize](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L243)


<a id="method-capi_1a1fc643fdb3f324"></a>
## `mt_image_standardize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `mu` | `@float` | Три средних значения каналов RGB, вычитаемые из значений изображения. † |
| `std` | `@float` | Три стандартных отклонения каналов RGB, используемые как делители. † |

```c
static inline void mt_image_standardize ( mt_tensor * t , float * mu , float * std )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Стандартизируйте изображение тензора RGB. И mu, и std должны иметь элементы 3.

**Нативный результат:** `void`.

**Форма вызова [`mt_image_standardize`](../tensor.lm2#L426):**

```lm2
tensor\mint\mt_image_standardize(input_t input_mu input_std)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1798)

Источник: [mint.h:245](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L245) · [mint.h:246](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L246) · [mint.h:1798](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1798)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_image_standardize](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L246)


<a id="method-capi_5ddf7975f330e3f5"></a>
## `mt_instance_normalize`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Выполнить нормализацию instance

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_instance_normalize`](../tensor.lm2#L531):**

```lm2
tensor\mint\mt_instance_normalize(input_t input_scale input_b input_epsilon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1812)

Источник: [mint.h:247](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L247) · [mint.h:248](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L248) · [mint.h:1812](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1812)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_instance_normalize](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L248)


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

**Форма вызова [`mt_layer_debug_info`](../tensor.lm2#L685):**

```lm2
tensor\mint\mt_layer_debug_info(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:4187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4187)

Источник: [mint.h:392](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L392)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_layer_debug_info](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L392)


<a id="method-capi_6d1b16293d2ef2f6"></a>
## `mt_layer_kind_to_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kind` | `mt_layer_kind` | Перечисление вида операции слоя для получения текстового имени. † |

**Тип результата LMX:** `const_char_ptr`.

```c
static inline const char * mt_layer_kind_to_string ( mt_layer_kind kind )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mt_layer_kind_to_string`](../tensor.lm2#L609):**

```lm2
tensor\mint\mt_layer_kind_to_string(input_kind)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3621)

Источник: [mint.h:391](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L391)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_layer_kind_to_string](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L391)


<a id="method-capi_9c8d1033dfe4b583"></a>
## `mt_leaky_relu_inplace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `alpha` | `float` | Наклон для умножения отрицательных входных значений. † |

```c
static inline void mt_leaky_relu_inplace ( mt_tensor * t , float alpha )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Дырявое релю

**Нативный результат:** `void`.

**Форма вызова [`mt_leaky_relu_inplace`](../tensor.lm2#L138):**

```lm2
tensor\mint\mt_leaky_relu_inplace(input_t input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1869)

Источник: [mint.h:250](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L250) · [mint.h:251](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L251) · [mint.h:1869](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1869)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_leaky_relu_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L251)


<a id="method-capi_b29a051fc5257f8b"></a>
## `mt_local_response_norm`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Местная норма реагирования, представленная в статье AlexNet.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_local_response_norm`](../tensor.lm2#L218):**

```lm2
tensor\mint\mt_local_response_norm(input_t input_size input_alpha input_beta input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:1875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-1875)

Источник: [mint.h:252](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L252) · [mint.h:253](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L253) · [mint.h:1875](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1875)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_local_response_norm](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L253)


<a id="method-capi_0a4443a4477ca02f"></a>
## `mt_matmul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_matmul ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Умножение матриц. И a, и b должны иметь размеры 2.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_matmul`](../tensor.lm2#L751):**

```lm2
tensor\mint\mt_matmul(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2171)

Источник: [mint.h:255](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L255) · [mint.h:256](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L256) · [mint.h:2171](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2171)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_matmul](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L256)


<a id="method-capi_e14346718031e20b"></a>
## `mt_max`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Найдите максимальные значения по размерам

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_max`](../tensor.lm2#L238):**

```lm2
tensor\mint\mt_max(input_input input_axis input_keep_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2429)

Источник: [mint.h:260](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L260) · [mint.h:261](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L261) · [mint.h:2429](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2429)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_max](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L261)


<a id="method-capi_d437989e58b19361"></a>
## `mt_maxpool_2d`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Эта function выполняет максимальное объединение 2D на входном тензоре 4D (format NCHW). Он перемещает ядро ​​по входным данным, выбирая максимальное значение в каждом окне.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_maxpool_2d`](../tensor.lm2#L360):**

```lm2
tensor\mint\mt_maxpool_2d(input_x input_kernel_size input_stride input_pads)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2204)

Источник: [mint.h:2195](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2195) · [mint.h:258](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L258) · [mint.h:2204](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2204)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_maxpool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L258)


<a id="method-capi_51a4568d2922a976"></a>
## `mt_mean`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Найдите средние значения по измерениям

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_mean`](../tensor.lm2#L251):**

```lm2
tensor\mint\mt_mean(input_input input_axis input_keep_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2433)

Источник: [mint.h:262](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L262) · [mint.h:263](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L263) · [mint.h:2433](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2433)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_mean](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L263)


<a id="method-capi_955e8c53bd63686b"></a>
## `mt_min`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Найдите минимальные значения по размерам

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_min`](../tensor.lm2#L264):**

```lm2
tensor\mint\mt_min(input_input input_axis input_keep_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2448)

Источник: [mint.h:264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L264) · [mint.h:265](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L265) · [mint.h:2448](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2448)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_min](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L265)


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

**Форма вызова [`mt_model_free`](../tensor.lm2#L694):**

```lm2
tensor\mint\mt_model_free(input_model)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3590)

Источник: [mint.h:382](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L382)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_model_free](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L382)


<a id="method-capi_8f68a748d7ba8213"></a>
## `mt_model_get_output`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `model` | `@mt_model` | Загруженная модель с графом слоёв, хранилищем тензоров и именованными входами/выходами. † |
| `name` | `const_char_ptr` | Имя выхода модели, выбирающее возвращаемый тензор результата. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_model_get_output ( mt_model * model , const char * name )
```

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_model_get_output`](../tensor.lm2#L95):**

```lm2
tensor\mint\mt_model_get_output(input_model input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4105)

Источник: [mint.h:383](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L383)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_model_get_output](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L383)


<a id="method-capi_a93e2069b73af6a2"></a>
## `mt_model_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@mt_model`.

```c
static inline mt_model * mt_model_load ( const char * filename )
```

**Нативный результат:** `mt_model *`.

**Форма вызова [`mt_model_load`](../tensor.lm2#L13):**

```lm2
tensor\mint\mt_model_load(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3570)

Источник: [mint.h:381](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L381)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_model_load](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L381)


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

**Форма вызова [`mt_model_run`](../tensor.lm2#L121):**

```lm2
tensor\mint\mt_model_run(input_model input_callbak input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:4120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4120)

Источник: [mint.h:384](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L384)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_model_run](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L384)


<a id="method-capi_12add7468f0c2c38"></a>
## `mt_model_set_input`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `model` | `@mt_model` | Загруженная модель с графом слоёв, хранилищем тензоров и именованными входами/выходами. † |
| `name` | `const_char_ptr` | Имя входа модели, выбирающее назначаемый входной тензор. † |
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_model_set_input ( mt_model * model , const char * name , mt_tensor * t )
```

**Нативный результат:** `void`.

**Форма вызова [`mt_model_set_input`](../tensor.lm2#L108):**

```lm2
tensor\mint\mt_model_set_input(input_model input_name input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:4172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-4172)

Источник: [mint.h:388](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L388)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_model_set_input](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L388)


<a id="method-capi_450a7a5d21c3a3c2"></a>
## `mt_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_mul ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Поэлементное умножение

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_mul`](../tensor.lm2#L763):**

```lm2
tensor\mint\mt_mul(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2453)

Источник: [mint.h:266](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L266) · [mint.h:267](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L267) · [mint.h:2453](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2453)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_mul](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L267)


<a id="method-capi_f06cb40a7ade7d6a"></a>
## `mt_reduce`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Общая function сокращения

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_reduce`](../tensor.lm2#L384):**

```lm2
tensor\mint\mt_reduce(input_t input_axis input_reduce_op input_init_val input_keep_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2675)

Источник: [mint.h:268](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L268) · [mint.h:269](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L269) · [mint.h:2675](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2675)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_reduce](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L269)


<a id="method-capi_2fee9d9ad6b51807"></a>
## `mt_relu_inplace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_relu_inplace ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

function активации Relu, версия на месте.

**Нативный результат:** `void`.

**Форма вызова [`mt_relu_inplace`](../tensor.lm2#L819):**

```lm2
tensor\mint\mt_relu_inplace(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2719)

Источник: [mint.h:271](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L271) · [mint.h:272](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L272) · [mint.h:2719](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2719)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_relu_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L272)


<a id="method-capi_0adfb184da699e0c"></a>
## `mt_sigmoid_inplace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_sigmoid_inplace ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

function активации сигмовидной кишки, версия на месте.

**Нативный результат:** `void`.

**Форма вызова [`mt_sigmoid_inplace`](../tensor.lm2#L830):**

```lm2
tensor\mint\mt_sigmoid_inplace(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2771)

Источник: [mint.h:273](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L273) · [mint.h:274](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L274) · [mint.h:2771](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2771)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_sigmoid_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L274)


<a id="method-capi_629e7060c7e095e7"></a>
## `mt_softmax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `axis` | `int` | Измерение тензора, вдоль которого выполняется объединение, свёртка значений, нормализация или разделение. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_softmax ( mt_tensor * input , int axis )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

софтмакс

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_softmax`](../tensor.lm2#L178):**

```lm2
tensor\mint\mt_softmax(input_input input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2780)

Источник: [mint.h:275](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L275) · [mint.h:276](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L276) · [mint.h:2780](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2780)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_softmax](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L276)


<a id="method-capi_1fa233b5800a3352"></a>
## `mt_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `b` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_sub ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Поэлементное вычитание

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_sub`](../tensor.lm2#L775):**

```lm2
tensor\mint\mt_sub(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2804)

Источник: [mint.h:277](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L277) · [mint.h:278](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L278) · [mint.h:2804](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2804)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_sub](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L278)


<a id="method-capi_abcf1e70168650a7"></a>
## `mt_sum`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Найдите значения суммы по измерениям

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_sum`](../tensor.lm2#L277):**

```lm2
tensor\mint\mt_sum(input_input input_axis input_keep_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2809)

Источник: [mint.h:279](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L279) · [mint.h:280](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L280) · [mint.h:2809](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2809)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_sum](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L280)


<a id="method-capi_7b860fe894029519"></a>
## `mt_tensor_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shape` | `@int` | Массив длин измерений тензора в порядке хранения. † |
| `ndim` | `int` | Число измерений тензора, перечисленных в shape. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc ( int * shape , int ndim )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Выделить тензор без инициализации значения

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_alloc`](../tensor.lm2#L31):**

```lm2
tensor\mint\mt_tensor_alloc(input_shape input_ndim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3185)

Источник: [mint.h:289](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L289) · [mint.h:290](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L290) · [mint.h:3185](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3185)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_alloc](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L290)


<a id="method-capi_3187fe68c01b575c"></a>
## `mt_tensor_alloc_fill`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Выделите тензор и заполните данные постоянным значением

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_alloc_fill`](../tensor.lm2#L63):**

```lm2
tensor\mint\mt_tensor_alloc_fill(input_shape input_ndim input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3199)

Источник: [mint.h:291](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L291) · [mint.h:292](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L292) · [mint.h:3199](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3199)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_alloc_fill](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L292)


<a id="method-capi_5b685e55776bfcfb"></a>
## `mt_tensor_alloc_random`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shape` | `@int` | Массив длин измерений тензора в порядке хранения. † |
| `ndim` | `int` | Число измерений тензора, перечисленных в shape. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc_random ( int * shape , int ndim )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Выделите тензор и заполните данные случайными значениями в диапазоне от 0 до 1.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_alloc_random`](../tensor.lm2#L43):**

```lm2
tensor\mint\mt_tensor_alloc_random(input_shape input_ndim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3217)

Источник: [mint.h:295](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L295) · [mint.h:296](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L296) · [mint.h:3217](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3217)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_alloc_random](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L296)


<a id="method-capi_3f49313fce314214"></a>
## `mt_tensor_alloc_values`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Выделите тензор и заполните данные указанным array значений.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_alloc_values`](../tensor.lm2#L83):**

```lm2
tensor\mint\mt_tensor_alloc_values(input_shape input_ndim input_values)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3208)

Источник: [mint.h:293](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L293) · [mint.h:294](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L294) · [mint.h:3208](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3208)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_alloc_values](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L294)


<a id="method-capi_62bcc0a0d156c544"></a>
## `mt_tensor_clone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_clone ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Клонировать тензор. Новый тензор будет управлять собственной областью memory для своих данных.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_clone`](../tensor.lm2#L790):**

```lm2
tensor\mint\mt_tensor_clone(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-744)

Источник: [mint.h:297](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L297) · [mint.h:299](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L299) · [mint.h:744](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L744)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_clone](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L299)


<a id="method-capi_8ec8ab463f0558b0"></a>
## `mt_tensor_count_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

**Тип результата LMX:** `int`.

```c
static inline int mt_tensor_count_element ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Получить количество элементов тензора

**Нативный результат:** `int`.

**Форма вызова [`mt_tensor_count_element`](../tensor.lm2#L805):**

```lm2
tensor\mint\mt_tensor_count_element(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-748)

Источник: [mint.h:300](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L300) · [mint.h:301](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L301) · [mint.h:748](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L748)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_count_element](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L301)


<a id="method-capi_d3f80f258667dbd9"></a>
## `mt_tensor_debug_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_tensor_debug_info ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Вспомогательная function для печати сводки тензора

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_debug_info`](../tensor.lm2#L841):**

```lm2
tensor\mint\mt_tensor_debug_info(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3226)

Источник: [mint.h:302](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L302) · [mint.h:303](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L303) · [mint.h:3226](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3226)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_debug_info](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L303)


<a id="method-capi_71ba831c07f927f5"></a>
## `mt_tensor_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_tensor_free ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Свободный тензор

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_free`](../tensor.lm2#L852):**

```lm2
tensor\mint\mt_tensor_free(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3272)

Источник: [mint.h:304](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L304) · [mint.h:305](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L305) · [mint.h:3272](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3272)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_free](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L305)


<a id="method-capi_2e17e0f214a978b2"></a>
## `mt_tensor_load_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `@char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@mt_tensor`.

```c
mt_tensor * mt_tensor_load_image ( char * filename )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Загрузите изображение в виде тензора формы CxHxW. C — количество каналов, H — высота изображения, W — ширина изображения.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_load_image`](../tensor.lm2#L676):**

```lm2
tensor\mint\mt_tensor_load_image(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3281)

Источник: [mint.h:306](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L306) · [mint.h:308](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L308) · [mint.h:3281](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3281)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_load_image](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L308)


<a id="method-capi_545a72391594ef55"></a>
## `mt_tensor_pad`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Эта function дополняет тензор размерами до 4.

constant_val: значение постоянного заполнения (не используется в режиме отражения).

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_pad`](../tensor.lm2#L483):**

```lm2
tensor\mint\mt_tensor_pad(input_t input_pads input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2271)

Источник: [mint.h:2264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2264) · [mint.h:310](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L310) · [mint.h:2271](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2271)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_pad](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L310)


<a id="method-capi_eb0c11df479e7466"></a>
## `mt_tensor_permute_dims`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `dims` | `@int` | Массив, задающий исходный индекс каждого нового измерения. † |

**Тип результата LMX:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_permute_dims ( mt_tensor * t , int * dims )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Основная function перестановки, которая выбирает подходящую реализацию

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_permute_dims`](../tensor.lm2#L444):**

```lm2
tensor\mint\mt_tensor_permute_dims(input_t input_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2660)

Источник: [mint.h:2659](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2659) · [mint.h:312](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L312) · [mint.h:2660](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2660)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_permute_dims](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L312)


<a id="method-capi_927be6f2cd9bff60"></a>
## `mt_tensor_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_tensor_print ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Распечатать представление тензорного содержимого

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_print`](../tensor.lm2#L863):**

```lm2
tensor\mint\mt_tensor_print(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3035)

Источник: [mint.h:313](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L313) · [mint.h:314](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L314) · [mint.h:3035](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3035)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_print](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L314)


<a id="method-capi_73d23ad378630020"></a>
## `mt_tensor_reshape_inplace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `new_shape` | `@int` | Новые длины измерений, описывающие те же элементы тензора. † |
| `new_ndim` | `int` | Число измерений в new_shape. † |

```c
static inline void mt_tensor_reshape_inplace ( mt_tensor * t , int * new_shape , int new_ndim )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Измените форму тензора на месте. Старая и новая форма должны быть совместимыми.

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_reshape_inplace`](../tensor.lm2#L463):**

```lm2
tensor\mint\mt_tensor_reshape_inplace(input_t input_new_shape input_new_ndim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3070)

Источник: [mint.h:315](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L315) · [mint.h:316](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L316) · [mint.h:3070](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3070)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_reshape_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L316)


<a id="method-capi_ad9ec8914531a3dc"></a>
## `mt_tensor_slice`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Тензорный срез

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_tensor_slice`](../tensor.lm2#L509):**

```lm2
tensor\mint\mt_tensor_slice(input_t input_starts input_ends input_axes input_steps input_num_axes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2883)

Источник: [mint.h:318](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L318) · [mint.h:319](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L319) · [mint.h:2883](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2883)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_slice](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L319)


<a id="method-capi_33e9a4129d882ff6"></a>
## `mt_tensor_split`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Разбить тензор на части `n_split`

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_split`](../tensor.lm2#L407):**

```lm2
tensor\mint\mt_tensor_split(input_t input_axis input_splits input_n_split input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3095)

Источник: [mint.h:321](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L321) · [mint.h:322](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L322) · [mint.h:3095](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3095)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_split](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L322)


<a id="method-capi_62863910810296d9"></a>
## `mt_tensor_squeeze_inplace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |

```c
static inline void mt_tensor_squeeze_inplace ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Сжать тензор по заданной оси

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_squeeze_inplace`](../tensor.lm2#L874):**

```lm2
tensor\mint\mt_tensor_squeeze_inplace(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3160)

Источник: [mint.h:326](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L326) · [mint.h:327](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L327) · [mint.h:3160](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3160)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_squeeze_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L327)


<a id="method-capi_2c4717a9147186af"></a>
## `mt_tensor_unsqueeze_inplace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@mt_tensor` | Объект тензора с хранимыми значениями и их размерами. † |
| `axis` | `int` | Позиция вставки нового измерения длины один. † |

```c
static inline void mt_tensor_unsqueeze_inplace ( mt_tensor * t , int axis )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Разжать по заданной оси

**Нативный результат:** `void`.

**Форма вызова [`mt_tensor_unsqueeze_inplace`](../tensor.lm2#L194):**

```lm2
tensor\mint\mt_tensor_unsqueeze_inplace(input_t input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:3152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-3152)

Источник: [mint.h:324](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L324) · [mint.h:325](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L325) · [mint.h:3152](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3152)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_tensor_unsqueeze_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L325)


<a id="method-capi_3836ad0fea24b776"></a>
## `mt_upsample`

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

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

4D-тензор с повышенной дискретизацией (NCHW, пакет изображений). Режим масштабирования 0: ближайший, 1: билинейный.

**Нативный результат:** `mt_tensor *`.

**Форма вызова [`mt_upsample`](../tensor.lm2#L160):**

```lm2
tensor\mint\mt_upsample(input_input input_x_scale input_y_scale input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mint.h:2813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=ru#line-2813)

Источник: [mint.h:281](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L281) · [mint.h:283](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L283) · [mint.h:2813](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2813)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: mint: mt_upsample](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L283)
