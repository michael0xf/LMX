# tensors:mint — справка по методам

Закреплённая версия исходников: `pinned upstream snapshot 2025-07-19`. Лицензия: NOASSERTION.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_e7e7b4bb34eabf47"></a>
## `mt_adaptive_avg_pool_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `mt_tensor *` | Параметр исходного C-объявления. |
| `out_h` | `int` | Параметр исходного C-объявления. |
| `out_w` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_adaptive_avg_pool_2d ( mt_tensor * x , int out_h , int out_w )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Адаптивная версия среднего пула. Обычно это позволяет использовать любой произвольный входной размер для получения согласованного размера представления промежуточного уровня.

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_adaptive_avg_pool_2d(x := input_x; out_h := input_out_h; out_w := input_out_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:216](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L216) · [mint.h:219](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L219) · [mint.h:765](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L765)


<a id="method-capi_fc09cdc183d52517"></a>
## `mt_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mt_tensor *` | Параметр исходного C-объявления. |
| `b` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_add ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Поэлементное сложение

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_add(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:220](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L220) · [mint.h:221](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L221) · [mint.h:1233](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1233)


<a id="method-capi_f23a2c432d8b3834"></a>
## `mt_affine`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `mt_tensor *` | Параметр исходного C-объявления. |
| `w` | `mt_tensor *` | Параметр исходного C-объявления. |
| `b` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_affine ( mt_tensor * x , mt_tensor * w , mt_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Аффинное преобразование, т. е. matmul(x, w) + b. Тензор b должен иметь одно измерение с длиной конечного измерения результата matmul. Операция сложения будет транслировать b по первому измерению matmul(x, w).

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_affine(x := input_x; w := input_w; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:222](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L222) · [mint.h:225](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L225) · [mint.h:1249](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1249)


<a id="method-capi_8766bad795ecbff4"></a>
## `mt_avg_pool_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `mt_tensor *` | Параметр исходного C-объявления. |
| `kernel_size` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `pad` | `int *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_avg_pool_2d ( mt_tensor * x , int kernel_size , int stride , int * pad )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Средний пул

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_avg_pool_2d(x := input_x; kernel_size := input_kernel_size; stride := input_stride; pad := input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:226](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L226) · [mint.h:227](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L227) · [mint.h:1269](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1269)


<a id="method-capi_cb788388ea32c9f6"></a>
## `mt_concat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `inputs` | `mt_tensor * *` | Параметр исходного C-объявления. |
| `num_inputs` | `int` | Параметр исходного C-объявления. |
| `axis` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_concat ( mt_tensor * * inputs , int num_inputs , int axis )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Объединение нескольких тензоров на определенной оси

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_concat(inputs := input_inputs; num_inputs := input_num_inputs; axis := input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:229](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L229) · [mint.h:230](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L230) · [mint.h:1322](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1322)


<a id="method-capi_6a205b43351af0cb"></a>
## `mt_convolve_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `mt_tensor *` | Параметр исходного C-объявления. |
| `w` | `mt_tensor *` | Параметр исходного C-объявления. |
| `b` | `mt_tensor *` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `pads` | `int *` | Параметр исходного C-объявления. |
| `dilations` | `int *` | Параметр исходного C-объявления. |
| `group` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_convolve_2d ( mt_tensor * x , mt_tensor * w , mt_tensor * b , int stride , int * pads , int * dilations , int group )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Свертка 2d

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_convolve_2d(x := input_x; w := input_w; b := input_b; stride := input_stride; pads := input_pads; dilations := input_dilations; group := input_group)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:231](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L231) · [mint.h:232](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L232) · [mint.h:1520](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1520)


<a id="method-capi_68f8dd7124abbc89"></a>
## `mt_div`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mt_tensor *` | Параметр исходного C-объявления. |
| `b` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_div ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Поэлементное деление

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_div(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:235](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L235) · [mint.h:236](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L236) · [mint.h:1689](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1689)


<a id="method-capi_4587ad6c4485d03e"></a>
## `mt_exp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_exp ( mt_tensor * a )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Поэлементное возведение в степень

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_exp(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:237](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L237) · [mint.h:238](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L238) · [mint.h:1694](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1694)


<a id="method-capi_c17d632f5a0cfc8f"></a>
## `mt_global_avg_pool_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_global_avg_pool_2d ( mt_tensor * x )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Объединение путем взятия среднего значения каждого канала и сведения матрицы каждого канала к одному значению, то есть к среднему значению.

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_global_avg_pool_2d(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:239](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L239) · [mint.h:241](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L241) · [mint.h:1696](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1696)


<a id="method-capi_790bfbde82b171bc"></a>
## `mt_image_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |
| `target_height` | `int` | Параметр исходного C-объявления. |
| `target_width` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_image_resize ( mt_tensor * t , int target_height , int target_width )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Изменение размера изображения до определенной цели с использованием билинейной интерполяции

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_image_resize(t := input_t; target_height := input_target_height; target_width := input_target_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:242](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L242) · [mint.h:243](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L243) · [mint.h:1723](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1723)


<a id="method-capi_1a1fc643fdb3f324"></a>
## `mt_image_standardize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |
| `mu` | `float *` | Параметр исходного C-объявления. |
| `std` | `float *` | Параметр исходного C-объявления. |

```c
static inline void mt_image_standardize ( mt_tensor * t , float * mu , float * std )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Стандартизируйте изображение тензора RGB. И mu, и std должны иметь элементы 3.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_image_standardize(t := input_t; mu := input_mu; std := input_std)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:245](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L245) · [mint.h:246](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L246) · [mint.h:1798](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1798)


<a id="method-capi_5ddf7975f330e3f5"></a>
## `mt_instance_normalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |
| `scale` | `mt_tensor *` | Параметр исходного C-объявления. |
| `b` | `mt_tensor *` | Параметр исходного C-объявления. |
| `epsilon` | `float` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_instance_normalize ( mt_tensor * t , mt_tensor * scale , mt_tensor * b , float epsilon )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Выполнить нормализацию instance

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_instance_normalize(t := input_t; scale := input_scale; b := input_b; epsilon := input_epsilon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:247](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L247) · [mint.h:248](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L248) · [mint.h:1812](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1812)


<a id="method-capi_ec3cfd4dd518c4ef"></a>
## `mt_layer_debug_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `mt_layer *` | Параметр исходного C-объявления. |

```c
static inline void mt_layer_debug_info ( mt_layer * l )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_layer_debug_info(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:392](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L392)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d1b16293d2ef2f6"></a>
## `mt_layer_kind_to_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `kind` | `mt_layer_kind` | Параметр исходного C-объявления. |

```c
static inline const char * mt_layer_kind_to_string ( mt_layer_kind kind )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
tensor\mint\mt_layer_kind_to_string(kind := input_kind)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:391](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L391)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c8d1033dfe4b583"></a>
## `mt_leaky_relu_inplace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |
| `alpha` | `float` | Параметр исходного C-объявления. |

```c
static inline void mt_leaky_relu_inplace ( mt_tensor * t , float alpha )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Дырявое релю

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_leaky_relu_inplace(t := input_t; alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:250](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L250) · [mint.h:251](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L251) · [mint.h:1869](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1869)


<a id="method-capi_b29a051fc5257f8b"></a>
## `mt_local_response_norm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |
| `size` | `int` | Параметр исходного C-объявления. |
| `alpha` | `float` | Параметр исходного C-объявления. |
| `beta` | `float` | Параметр исходного C-объявления. |
| `k` | `float` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_local_response_norm ( mt_tensor * t , int size , float alpha , float beta , float k )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Местная норма реагирования, представленная в статье AlexNet.

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_local_response_norm(t := input_t; size := input_size; alpha := input_alpha; beta := input_beta; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:252](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L252) · [mint.h:253](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L253) · [mint.h:1875](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1875)


<a id="method-capi_0a4443a4477ca02f"></a>
## `mt_matmul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mt_tensor *` | Параметр исходного C-объявления. |
| `b` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_matmul ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Умножение матриц. И a, и b должны иметь размеры 2.

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_matmul(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:255](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L255) · [mint.h:256](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L256) · [mint.h:2171](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2171)


<a id="method-capi_e14346718031e20b"></a>
## `mt_max`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `mt_tensor *` | Параметр исходного C-объявления. |
| `axis` | `int` | Параметр исходного C-объявления. |
| `keep_dims` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_max ( mt_tensor * input , int axis , int keep_dims )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Найдите максимальные значения по размерам

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_max(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:260](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L260) · [mint.h:261](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L261) · [mint.h:2429](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2429)


<a id="method-capi_d437989e58b19361"></a>
## `mt_maxpool_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `mt_tensor *` | Входной тензор в format NCHW (Пакет, Каналы, Высота, Ширина) |
| `kernel_size` | `int` | Размер окна объединения (предполагается квадратным) |
| `stride` | `int` | Размер шага ядра |
| `pads` | `int *` | array значений заполнения [pad_top, pad_left, pad_bottom, pad_right] |

```c
static inline mt_tensor * mt_maxpool_2d ( mt_tensor * x , int kernel_size , int stride , int * pads )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Эта function выполняет максимальное объединение 2D на входном тензоре 4D (format NCHW). Он перемещает ядро ​​по входным данным, выбирая максимальное значение в каждом окне.

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_maxpool_2d(x := input_x; kernel_size := input_kernel_size; stride := input_stride; pads := input_pads)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:2195](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2195) · [mint.h:258](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L258) · [mint.h:2204](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2204)


<a id="method-capi_51a4568d2922a976"></a>
## `mt_mean`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `mt_tensor *` | Параметр исходного C-объявления. |
| `axis` | `int` | Параметр исходного C-объявления. |
| `keep_dims` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_mean ( mt_tensor * input , int axis , int keep_dims )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Найдите средние значения по измерениям

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_mean(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:262](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L262) · [mint.h:263](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L263) · [mint.h:2433](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2433)


<a id="method-capi_955e8c53bd63686b"></a>
## `mt_min`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `mt_tensor *` | Параметр исходного C-объявления. |
| `axis` | `int` | Параметр исходного C-объявления. |
| `keep_dims` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_min ( mt_tensor * input , int axis , int keep_dims )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Найдите минимальные значения по размерам

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_min(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L264) · [mint.h:265](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L265) · [mint.h:2448](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2448)


<a id="method-capi_84fa6a45c30c06f6"></a>
## `mt_model_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `model` | `mt_model *` | Параметр исходного C-объявления. |

```c
static inline void mt_model_free ( mt_model * model )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_model_free(model := input_model)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:382](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L382)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f68a748d7ba8213"></a>
## `mt_model_get_output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `model` | `mt_model *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_model_get_output ( mt_model * model , const char * name )
```

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_model_get_output(model := input_model; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:383](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L383)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a93e2069b73af6a2"></a>
## `mt_model_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `const char *` | Параметр исходного C-объявления. |

```c
static inline mt_model * mt_model_load ( const char * filename )
```

**Native result:** `mt_model *`.

**Форма вызова:**

```lm2
tensor\mint\mt_model_load(filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:381](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L381)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40288704a13c54d4"></a>
## `mt_model_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `model` | `mt_model *` | Параметр исходного C-объявления. |
| `callbak` | `void ( * ) ( int layer_index , int layer_count , void * data )` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |

```c
static inline void mt_model_run ( mt_model * model , void ( * callbak ) ( int layer_index , int layer_count , void * data ) , void * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_model_run(model := input_model; callbak := input_callbak; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:384](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L384)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12add7468f0c2c38"></a>
## `mt_model_set_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `model` | `mt_model *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline void mt_model_set_input ( mt_model * model , const char * name , mt_tensor * t )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_model_set_input(model := input_model; name := input_name; t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:388](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L388)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_450a7a5d21c3a3c2"></a>
## `mt_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mt_tensor *` | Параметр исходного C-объявления. |
| `b` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_mul ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Поэлементное умножение

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_mul(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:266](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L266) · [mint.h:267](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L267) · [mint.h:2453](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2453)


<a id="method-capi_f06cb40a7ade7d6a"></a>
## `mt_reduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |
| `axis` | `int` | Параметр исходного C-объявления. |
| `reduce_op` | `mt_reduce_func` | Параметр исходного C-объявления. |
| `init_val` | `float` | Параметр исходного C-объявления. |
| `keep_dims` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_reduce ( mt_tensor * t , int axis , mt_reduce_func reduce_op , float init_val , int keep_dims )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Общая function сокращения

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_reduce(t := input_t; axis := input_axis; reduce_op := input_reduce_op; init_val := input_init_val; keep_dims := input_keep_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:268](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L268) · [mint.h:269](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L269) · [mint.h:2675](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2675)


<a id="method-capi_2fee9d9ad6b51807"></a>
## `mt_relu_inplace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline void mt_relu_inplace ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

function активации Relu, версия на месте.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_relu_inplace(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:271](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L271) · [mint.h:272](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L272) · [mint.h:2719](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2719)


<a id="method-capi_0adfb184da699e0c"></a>
## `mt_sigmoid_inplace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline void mt_sigmoid_inplace ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

function активации сигмовидной кишки, версия на месте.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_sigmoid_inplace(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:273](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L273) · [mint.h:274](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L274) · [mint.h:2771](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2771)


<a id="method-capi_629e7060c7e095e7"></a>
## `mt_softmax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `mt_tensor *` | Параметр исходного C-объявления. |
| `axis` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_softmax ( mt_tensor * input , int axis )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

софтмакс

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_softmax(input := input_input; axis := input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:275](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L275) · [mint.h:276](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L276) · [mint.h:2780](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2780)


<a id="method-capi_1fa233b5800a3352"></a>
## `mt_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mt_tensor *` | Параметр исходного C-объявления. |
| `b` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_sub ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Поэлементное вычитание

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_sub(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:277](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L277) · [mint.h:278](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L278) · [mint.h:2804](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2804)


<a id="method-capi_abcf1e70168650a7"></a>
## `mt_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `mt_tensor *` | Параметр исходного C-объявления. |
| `axis` | `int` | Параметр исходного C-объявления. |
| `keep_dims` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_sum ( mt_tensor * input , int axis , int keep_dims )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Найдите значения суммы по измерениям

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_sum(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:279](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L279) · [mint.h:280](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L280) · [mint.h:2809](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2809)


<a id="method-capi_7b860fe894029519"></a>
## `mt_tensor_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shape` | `int *` | Параметр исходного C-объявления. |
| `ndim` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_tensor_alloc ( int * shape , int ndim )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Выделить тензор без инициализации значения

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_alloc(shape := input_shape; ndim := input_ndim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:289](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L289) · [mint.h:290](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L290) · [mint.h:3185](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3185)


<a id="method-capi_3187fe68c01b575c"></a>
## `mt_tensor_alloc_fill`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shape` | `int *` | Параметр исходного C-объявления. |
| `ndim` | `int` | Параметр исходного C-объявления. |
| `value` | `float` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_tensor_alloc_fill ( int * shape , int ndim , float value )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Выделите тензор и заполните данные постоянным значением

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_alloc_fill(shape := input_shape; ndim := input_ndim; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:291](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L291) · [mint.h:292](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L292) · [mint.h:3199](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3199)


<a id="method-capi_5b685e55776bfcfb"></a>
## `mt_tensor_alloc_random`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shape` | `int *` | Параметр исходного C-объявления. |
| `ndim` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_tensor_alloc_random ( int * shape , int ndim )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Выделите тензор и заполните данные случайными значениями в диапазоне от 0 до 1.

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_alloc_random(shape := input_shape; ndim := input_ndim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:295](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L295) · [mint.h:296](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L296) · [mint.h:3217](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3217)


<a id="method-capi_3f49313fce314214"></a>
## `mt_tensor_alloc_values`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shape` | `int *` | Параметр исходного C-объявления. |
| `ndim` | `int` | Параметр исходного C-объявления. |
| `values` | `float *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_tensor_alloc_values ( int * shape , int ndim , float * values )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Выделите тензор и заполните данные указанным array значений.

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_alloc_values(shape := input_shape; ndim := input_ndim; values := input_values)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:293](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L293) · [mint.h:294](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L294) · [mint.h:3208](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3208)


<a id="method-capi_62bcc0a0d156c544"></a>
## `mt_tensor_clone`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_tensor_clone ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Клонировать тензор. Новый тензор будет управлять собственной областью memory для своих данных.

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_clone(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:297](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L297) · [mint.h:299](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L299) · [mint.h:744](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L744)


<a id="method-capi_8ec8ab463f0558b0"></a>
## `mt_tensor_count_element`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline int mt_tensor_count_element ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Получить количество элементов тензора

**Native result:** `int`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_count_element(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:300](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L300) · [mint.h:301](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L301) · [mint.h:748](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L748)


<a id="method-capi_d3f80f258667dbd9"></a>
## `mt_tensor_debug_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline void mt_tensor_debug_info ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Вспомогательная function для печати сводки тензора

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_debug_info(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:302](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L302) · [mint.h:303](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L303) · [mint.h:3226](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3226)


<a id="method-capi_71ba831c07f927f5"></a>
## `mt_tensor_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline void mt_tensor_free ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Свободный тензор

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_free(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:304](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L304) · [mint.h:305](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L305) · [mint.h:3272](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3272)


<a id="method-capi_2e17e0f214a978b2"></a>
## `mt_tensor_load_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char *` | Параметр исходного C-объявления. |

```c
mt_tensor * mt_tensor_load_image ( char * filename )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Загрузите изображение в виде тензора формы CxHxW. C — количество каналов, H — высота изображения, W — ширина изображения.

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_load_image(filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:306](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L306) · [mint.h:308](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L308) · [mint.h:3281](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3281)


<a id="method-capi_545a72391594ef55"></a>
## `mt_tensor_pad`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Входной тензор для заполнения |
| `pads` | `int *` | array, определяющий заполнение для каждого измерения (до и после) |
| `mode` | `mt_pad_mode` | Режим заполнения (на данный момент реализован только MT_PAD_REFLECT) |

```c
static inline mt_tensor * mt_tensor_pad ( mt_tensor * t , int * pads , mt_pad_mode mode )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Эта function дополняет тензор размерами до 4.

constant_val: значение постоянного заполнения (не используется в режиме отражения).

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_pad(t := input_t; pads := input_pads; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:2264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2264) · [mint.h:310](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L310) · [mint.h:2271](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2271)


<a id="method-capi_eb0c11df479e7466"></a>
## `mt_tensor_permute_dims`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |
| `dims` | `int *` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_tensor_permute_dims ( mt_tensor * t , int * dims )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Основная function перестановки, которая выбирает подходящую реализацию

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_permute_dims(t := input_t; dims := input_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:2659](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2659) · [mint.h:312](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L312) · [mint.h:2660](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2660)


<a id="method-capi_927be6f2cd9bff60"></a>
## `mt_tensor_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline void mt_tensor_print ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Распечатать представление тензорного содержимого

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_print(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:313](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L313) · [mint.h:314](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L314) · [mint.h:3035](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3035)


<a id="method-capi_73d23ad378630020"></a>
## `mt_tensor_reshape_inplace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |
| `new_shape` | `int *` | Параметр исходного C-объявления. |
| `new_ndim` | `int` | Параметр исходного C-объявления. |

```c
static inline void mt_tensor_reshape_inplace ( mt_tensor * t , int * new_shape , int new_ndim )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Измените форму тензора на месте. Старая и новая форма должны быть совместимыми.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_reshape_inplace(t := input_t; new_shape := input_new_shape; new_ndim := input_new_ndim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:315](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L315) · [mint.h:316](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L316) · [mint.h:3070](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3070)


<a id="method-capi_ad9ec8914531a3dc"></a>
## `mt_tensor_slice`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |
| `starts` | `int *` | Параметр исходного C-объявления. |
| `ends` | `int *` | Параметр исходного C-объявления. |
| `axes` | `int *` | Параметр исходного C-объявления. |
| `steps` | `int *` | Параметр исходного C-объявления. |
| `num_axes` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_tensor_slice ( mt_tensor * t , int * starts , int * ends , int * axes , int * steps , int num_axes )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Тензорный срез

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_slice(t := input_t; starts := input_starts; ends := input_ends; axes := input_axes; steps := input_steps; num_axes := input_num_axes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:318](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L318) · [mint.h:319](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L319) · [mint.h:2883](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2883)


<a id="method-capi_33e9a4129d882ff6"></a>
## `mt_tensor_split`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |
| `axis` | `int` | Параметр исходного C-объявления. |
| `splits` | `int *` | Параметр исходного C-объявления. |
| `n_split` | `int` | Параметр исходного C-объявления. |
| `out` | `mt_tensor * *` | Параметр исходного C-объявления. |

```c
static inline void mt_tensor_split ( mt_tensor * t , int axis , int * splits , int n_split , mt_tensor * * out )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Разбить тензор на части `n_split`

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_split(t := input_t; axis := input_axis; splits := input_splits; n_split := input_n_split; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:321](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L321) · [mint.h:322](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L322) · [mint.h:3095](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3095)


<a id="method-capi_62863910810296d9"></a>
## `mt_tensor_squeeze_inplace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |

```c
static inline void mt_tensor_squeeze_inplace ( mt_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Сжать тензор по заданной оси

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_squeeze_inplace(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:326](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L326) · [mint.h:327](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L327) · [mint.h:3160](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3160)


<a id="method-capi_2c4717a9147186af"></a>
## `mt_tensor_unsqueeze_inplace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `mt_tensor *` | Параметр исходного C-объявления. |
| `axis` | `int` | Параметр исходного C-объявления. |

```c
static inline void mt_tensor_unsqueeze_inplace ( mt_tensor * t , int axis )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

Разжать по заданной оси

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\mint\mt_tensor_unsqueeze_inplace(t := input_t; axis := input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:324](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L324) · [mint.h:325](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L325) · [mint.h:3152](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3152)


<a id="method-capi_3836ad0fea24b776"></a>
## `mt_upsample`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `mt_tensor *` | Параметр исходного C-объявления. |
| `x_scale` | `float` | Параметр исходного C-объявления. |
| `y_scale` | `float` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |

```c
static inline mt_tensor * mt_upsample ( mt_tensor * input , float x_scale , float y_scale , int mode )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию mint.h из LMX::mint с LMX_MINT_TENSORS_ONLY=1 и сохранённым профилем по умолчанию mt_float=float.
- Определите MT_IMPLEMENTATION в одной совместимой native единице трансляции; выбранные method должны использовать эту реализацию и её правила связывания (по умолчанию MTDEF означает static inline). LMX::mint — цель INTERFACE, а не скомпилированная библиотека.

4D-тензор с повышенной дискретизацией (NCHW, пакет изображений). Режим масштабирования 0: ближайший, 1: билинейный.

**Native result:** `mt_tensor *`.

**Форма вызова:**

```lm2
tensor\mint\mt_upsample(input := input_input; x_scale := input_x_scale; y_scale := input_y_scale; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mint.h:281](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L281) · [mint.h:283](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L283) · [mint.h:2813](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2813)
