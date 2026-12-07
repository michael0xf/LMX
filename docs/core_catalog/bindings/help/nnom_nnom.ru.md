# nnom:nnom — справка по методам

Закреплённая версия исходников: `0.4.3 API, pinned post-release snapshot 2024-04-08`. Лицензия: Apache-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_57e713cb0d2363b0"></a>
## `Activation`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `act` | `nnom_activation_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Activation ( nnom_activation_t * act )
```

Активация

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Activation(act := input_act)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:90](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L90) · [nnom_activation.h:73](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L73)


<a id="method-capi_bd3ce125abd069a8"></a>
## `Add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oshift` | `int16_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Add ( int16_t oshift )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Add(oshift := input_oshift)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_matrix.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96aa3375eee406f5"></a>
## `AdvReLU`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alpha` | `float` | Параметр исходного C-объявления. |
| `max` | `float` | Параметр исходного C-объявления. |
| `threshold` | `float` | Параметр исходного C-объявления. |

```c
nnom_layer_t * AdvReLU ( float alpha , float max , float threshold )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\AdvReLU(alpha := input_alpha; max := input_max; threshold := input_threshold)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:76](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4a4d356e5c989d2"></a>
## `AvgPool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `s` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `pad_type` | `nnom_padding_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * AvgPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\AvgPool(k := input_k; s := input_s; pad_type := input_pad_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_avgpool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_879a6f3c3a9ac4b5"></a>
## `BaseLayer`

### Аргументы

Без аргументов.

```c
nnom_layer_t * BaseLayer ( void )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\BaseLayer()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nnom_baselayer.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd38bc96115c1273"></a>
## `Concat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `axis` | `int8_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Concat ( int8_t axis )
```

Для method concate требуется более одного входного модуля. дополнительный вход будет выделен в model.merge()

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Concat(axis := input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_concat.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_concat.c#L30) · [nnom_concat.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L48)


<a id="method-capi_d1bac98886729aeb"></a>
## `Conv2D`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filters` | `uint32_t` | Параметр исходного C-объявления. |
| `k` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `s` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `d` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `pad_type` | `nnom_padding_t` | Параметр исходного C-объявления. |
| `w` | `const nnom_weight_t *` | Параметр исходного C-объявления. |
| `b` | `const nnom_bias_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Conv2D ( uint32_t filters , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

-- NN Конструкторы -- conv2d

Множитель Conv2D (выходной/входной канал), форма ядра, форма stride, структура веса, структура смещения

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Conv2D(filters := input_filters; k := input_k; s := input_s; d := input_d; pad_type := input_pad_type; w := input_w; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_conv2d.c:105](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L105) · [nnom_layers.h:105](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L105) · [nnom_conv2d.h:76](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L76)


<a id="method-capi_d017fa14440f2d0e"></a>
## `Conv2DTrans`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filters` | `uint32_t` | Параметр исходного C-объявления. |
| `k` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `s` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `d` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `pad_type` | `nnom_padding_t` | Параметр исходного C-объявления. |
| `w` | `const nnom_weight_t *` | Параметр исходного C-объявления. |
| `b` | `const nnom_bias_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Conv2DTrans ( uint32_t filters , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

deconv2d

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Conv2DTrans(filters := input_filters; k := input_k; s := input_s; d := input_d; pad_type := input_pad_type; w := input_w; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:110](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L110) · [nnom_conv2d_trans.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L45)


<a id="method-capi_774afaf17e7441c2"></a>
## `Cropping`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pad` | `nnom_border_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Cropping ( nnom_border_t pad )
```

Слой обрезки

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Cropping(pad := input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_cropping.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_cropping.c#L30) · [nnom_cropping.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L42)


<a id="method-capi_84f445aaa4dd0370"></a>
## `DW_Conv2D`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `multiplier` | `uint32_t` | Параметр исходного C-объявления. |
| `k` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `s` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `d` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `pad_type` | `nnom_padding_t` | Параметр исходного C-объявления. |
| `w` | `const nnom_weight_t *` | Параметр исходного C-объявления. |
| `b` | `const nnom_bias_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * DW_Conv2D ( uint32_t multiplier , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

depthwise_convolution

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\DW_Conv2D(multiplier := input_multiplier; k := input_k; s := input_s; d := input_d; pad_type := input_pad_type; w := input_w; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:114](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L114) · [nnom_dw_conv2d.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L37)


<a id="method-capi_b5a683238367e985"></a>
## `Dense`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `output_unit` | `size_t` | Параметр исходного C-объявления. |
| `w` | `const nnom_weight_t *` | Параметр исходного C-объявления. |
| `b` | `const nnom_bias_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Dense ( size_t output_unit , const nnom_weight_t * w , const nnom_bias_t * b )
```

полностью связный, плотный

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Dense(output_unit := input_output_unit; w := input_w; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:118](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L118) · [nnom_dense.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L57)


<a id="method-capi_51337c7719d132d8"></a>
## `Flatten`

### Аргументы

Без аргументов.

```c
nnom_layer_t * Flatten ( void )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Flatten()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nnom_flatten.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52283d103261f5b5"></a>
## `GlobalAvgPool`

### Аргументы

Без аргументов.

```c
nnom_layer_t * GlobalAvgPool ( void )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\GlobalAvgPool()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nnom_global_pool.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7bdd389c54ea719"></a>
## `GlobalMaxPool`

### Аргументы

Без аргументов.

```c
nnom_layer_t * GlobalMaxPool ( void )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\GlobalMaxPool()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nnom_global_pool.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f5a472fcb20d0c81"></a>
## `GlobalSumPool`

### Аргументы

Без аргументов.

```c
nnom_layer_t * GlobalSumPool ( void )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\GlobalSumPool()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nnom_global_pool.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3305d4318f040dc"></a>
## `Input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input_shape` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `p_buf` | `void *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Input ( nnom_3d_shape_t input_shape , void * p_buf )
```

API слоев ****** (сводка по файлам каждого отдельного слоя)

ввод/вывод

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Input(input_shape := input_input_shape; p_buf := input_p_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:70](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L70) · [nnom_input.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L50)


<a id="method-capi_777da4b86c1089c7"></a>
## `Lambda`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `run` | `nnom_status_t ( * ) ( nnom_layer_t * )` | Параметр исходного C-объявления. |
| `build` | `nnom_status_t ( * ) ( nnom_layer_t * )` | Параметр исходного C-объявления. |
| `free` | `nnom_status_t ( * ) ( nnom_layer_t * )` | Параметр исходного C-объявления. |
| `parameters` | `void *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Lambda ( nnom_status_t ( * run ) ( nnom_layer_t * ) , nnom_status_t ( * build ) ( nnom_layer_t * ) , nnom_status_t ( * free ) ( nnom_layer_t * ) , void * parameters )
```

Лямбда-слои

TODO: расширено до нескольких слоев IO.

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Lambda(run := input_run; build := input_build; free := input_free; parameters := input_parameters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_lambda.c:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lambda.c#L34) · [nnom_layers.h:122](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L122) · [nnom_layers.h:123](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L123)


<a id="method-capi_f0c6fb462b668c3f"></a>
## `LeakyReLU`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alpha` | `float` | Параметр исходного C-объявления. |

```c
nnom_layer_t * LeakyReLU ( float alpha )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\LeakyReLU(alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e883d751f3e36176"></a>
## `MaxPool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `s` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `pad_type` | `nnom_padding_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * MaxPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )
```

Объединение

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\MaxPool(k := input_k; s := input_s; pad_type := input_pad_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L77) · [nnom_maxpool.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L57)


<a id="method-capi_74ff5ca3067b0c2e"></a>
## `Mult`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oshift` | `int16_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Mult ( int16_t oshift )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Mult(oshift := input_oshift)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_matrix.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b968485d5f1165c"></a>
## `Output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `output_shape` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `p_buf` | `void *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Output ( nnom_3d_shape_t output_shape , void * p_buf )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Output(output_shape := input_output_shape; p_buf := input_p_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_output.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81822521dc0bb300"></a>
## `ReLU`

### Аргументы

Без аргументов.

```c
nnom_layer_t * ReLU ( void )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\ReLU()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nnom_activation.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_631bb4434c300d55"></a>
## `Sigmoid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Sigmoid ( int32_t dec_bit )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Sigmoid(dec_bit := input_dec_bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46c5bc5403c19c25"></a>
## `Softmax`

### Аргументы

Без аргументов.

```c
nnom_layer_t * Softmax ( void )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Softmax()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nnom_softmax.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_462830a70a9a29d8"></a>
## `Sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oshift` | `int16_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * Sub ( int16_t oshift )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\Sub(oshift := input_oshift)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_matrix.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_65ea572fc88567fb"></a>
## `SumPool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `s` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `pad_type` | `nnom_padding_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * SumPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\SumPool(k := input_k; s := input_s; pad_type := input_pad_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_sumpool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af9166d408ecf37e"></a>
## `TanH`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * TanH ( int32_t dec_bit )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\TanH(dec_bit := input_dec_bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26eaaf041b5be505"></a>
## `UpSample`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `kernel` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * UpSample ( nnom_3d_shape_t kernel )
```

отступы, обрезка, повышение разрешения

верхний слой выборки

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\UpSample(kernel := input_kernel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_upsample.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_upsample.c#L30) · [nnom_layers.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L85) · [nnom_upsample.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L44)


<a id="method-capi_40274caf359f8e2e"></a>
## `ZeroPadding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pad` | `nnom_border_t` | Параметр исходного C-объявления. |

```c
nnom_layer_t * ZeroPadding ( nnom_border_t pad )
```

Нулевой слой заполнения

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\ZeroPadding(pad := input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_zero_padding.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_zero_padding.c#L30) · [nnom_zero_padding.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L44)


<a id="method-capi_ffc3592989af783c"></a>
## `act_adv_relu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `negative_slope` | `float` | Параметр исходного C-объявления. |
| `max` | `float` | Параметр исходного C-объявления. |
| `threshold` | `float` | Параметр исходного C-объявления. |

```c
nnom_activation_t * act_adv_relu ( float negative_slope , float max , float threshold )
```

**Native result:** `nnom_activation_t *`.

**Форма вызова:**

```lm2
ml\nnom\act_adv_relu(negative_slope := input_negative_slope; max := input_max; threshold := input_threshold)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3df1ce437298ca0d"></a>
## `act_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `act` | `nnom_activation_t *` | Параметр исходного C-объявления. |

```c
void act_delete ( nnom_activation_t * act )
```

активация удаление

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\act_delete(act := input_act)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:65](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L65) · [nnom_activation.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L66)


<a id="method-capi_3a6ee1d1e020d8f3"></a>
## `act_get_dec_bit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `nnom_activation_type_t` | Параметр исходного C-объявления. |
| `dec_bit` | `int32_t` | Параметр исходного C-объявления. |

```c
int32_t act_get_dec_bit ( nnom_activation_type_t type , int32_t dec_bit )
```

утилиты

вернуть десятичный bit, если активация изменит format q слоя.

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
ml\nnom\act_get_dec_bit(type := input_type; dec_bit := input_dec_bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.c:363](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L363) · [nnom_activation.h:89](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L89) · [nnom_activation.h:90](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L90)


<a id="method-capi_5779c65283fd1d8d"></a>
## `act_hard_sigmoid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Параметр исходного C-объявления. |

```c
nnom_activation_t * act_hard_sigmoid ( int32_t dec_bit )
```

**Native result:** `nnom_activation_t *`.

**Форма вызова:**

```lm2
ml\nnom\act_hard_sigmoid(dec_bit := input_dec_bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:87](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e78f1ca0ec9f4899"></a>
## `act_hard_tanh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Параметр исходного C-объявления. |

```c
nnom_activation_t * act_hard_tanh ( int32_t dec_bit )
```

**Native result:** `nnom_activation_t *`.

**Форма вызова:**

```lm2
ml\nnom\act_hard_tanh(dec_bit := input_dec_bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:86](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_070df2774fa92636"></a>
## `act_leaky_relu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alpha` | `float` | Параметр исходного C-объявления. |

```c
nnom_activation_t * act_leaky_relu ( float alpha )
```

**Native result:** `nnom_activation_t *`.

**Форма вызова:**

```lm2
ml\nnom\act_leaky_relu(alpha := input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:82](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50ec4b260ac8d5fc"></a>
## `act_relu`

### Аргументы

Без аргументов.

```c
nnom_activation_t * act_relu ( void )
```

API активации Softmax не считается активацией в NNoM, Softmax находится на уровне API.

**Native result:** `nnom_activation_t *`.

**Форма вызова:**

```lm2
ml\nnom\act_relu()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nnom_layers.h:180](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L180) · [nnom_activation.h:81](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L81)


<a id="method-capi_a2a55bc5bae98281"></a>
## `act_sigmoid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Параметр исходного C-объявления. |

```c
nnom_activation_t * act_sigmoid ( int32_t dec_bit )
```

**Native result:** `nnom_activation_t *`.

**Форма вызова:**

```lm2
ml\nnom\act_sigmoid(dec_bit := input_dec_bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43e77e2491ef2a2c"></a>
## `act_tanh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Параметр исходного C-объявления. |

```c
nnom_activation_t * act_tanh ( int32_t dec_bit )
```

**Native result:** `nnom_activation_t *`.

**Форма вызова:**

```lm2
ml\nnom\act_tanh(dec_bit := input_dec_bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:84](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13f3e328c1d7bf1b"></a>
## `act_tensor_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `act` | `nnom_activation_t *` | Параметр исходного C-объявления. |
| `tensor` | `nnom_tensor_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t act_tensor_run ( nnom_activation_t * act , nnom_tensor_t * tensor )
```

прямой API на тензоре

прямой API для запуска активации тензора

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\act_tensor_run(act := input_act; tensor := input_tensor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.c:382](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L382) · [nnom_activation.h:68](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L68) · [nnom_activation.h:69](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L69)


<a id="method-capi_b56458dbcd3aa42c"></a>
## `activation_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t activation_free ( nnom_layer_t * layer )
```

активация принимает instance действия, который создается. поэтому он должен быть бесплатным при удалении активации. это callback в Layer->free

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\activation_free(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.c:123](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L123) · [nnom_activation.h:63](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L63)


<a id="method-capi_914f42324f2871c1"></a>
## `activation_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t activation_run ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\activation_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_activation.h:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L61) · [nnom_activation.h:62](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L62)


<a id="method-capi_cd9e5d4fa18598d3"></a>
## `add_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t add_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\add_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_matrix.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_198fe1634901afc1"></a>
## `add_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_matrix_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * add_s ( const nnom_matrix_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\add_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_matrix.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L51) · [nnom_matrix.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L52)


<a id="method-capi_b315f5ec8287d934"></a>
## `avgpool_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t avgpool_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\avgpool_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:143](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4b6b3f2cea7c431"></a>
## `avgpool_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t avgpool_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\avgpool_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_avgpool.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7f1d37a6e29cf51"></a>
## `avgpool_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_pool_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * avgpool_s ( const nnom_pool_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\avgpool_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_avgpool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L38) · [nnom_avgpool.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L39)


<a id="method-capi_700b76a322c16251"></a>
## `avgpooling_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t avgpooling_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [nnom_avgpool.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L34) · [nnom_avgpool.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L35)


<a id="method-capi_85e99524301a214e"></a>
## `baselayer_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_layer_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * baselayer_s ( const nnom_layer_config_t * config )
```

API

этот слой копирует входные данные на выходные

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\baselayer_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_baselayer.c:22](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L22) · [nnom_baselayer.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L35) · [nnom_baselayer.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L36)


<a id="method-capi_0a0a3d75f0798008"></a>
## `border`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `top` | `size_t` | Параметр исходного C-объявления. |
| `bottom` | `size_t` | Параметр исходного C-объявления. |
| `left` | `size_t` | Параметр исходного C-объявления. |
| `right` | `size_t` | Параметр исходного C-объявления. |

```c
nnom_border_t border ( size_t top , size_t bottom , size_t left , size_t right )
```

**Native result:** `nnom_border_t`.

**Форма вызова:**

```lm2
ml\nnom\border(top := input_top; bottom := input_bottom; left := input_left; right := input_right)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b59815fbe3f89038"></a>
## `check_model_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `model_version` | `unsigned long` | Параметр исходного C-объявления. |

```c
nnom_status_t check_model_version ( unsigned long model_version )
```

проверить версию

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\check_model_version(model_version := input_model_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.h:401](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L401) · [nnom.h:402](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L402)


<a id="method-capi_53abb74e81bf1a55"></a>
## `chw2hwc_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shape` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `p_in` | `q7_t *` | Параметр исходного C-объявления. |
| `p_out` | `q7_t *` | Параметр исходного C-объявления. |

```c
void chw2hwc_q7 ( nnom_3d_shape_t shape , q7_t * p_in , q7_t * p_out )
```

(устарело) изменить format с CHW на HWC форму данных, входные данные, выходные данные

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\chw2hwc_q7(shape := input_shape; p_in := input_p_in; p_out := input_p_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.c:225](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L225) · [nnom_tensor.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L48)


<a id="method-capi_4e8eafbeb45ef2ef"></a>
## `concat_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t concat_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\concat_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_concat.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L42) · [nnom_concat.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L43)


<a id="method-capi_3577cf86ce9b28dc"></a>
## `concat_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t concat_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\concat_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_concat.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ad8643fc0145c62b"></a>
## `concat_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_concat_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * concat_s ( const nnom_concat_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\concat_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_concat.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L46) · [nnom_concat.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L47)


<a id="method-capi_bc35a819feb51921"></a>
## `conv2d_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t conv2d_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\conv2d_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_conv2d.h:68](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca165b49f3865489"></a>
## `conv2d_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t conv2d_free ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\conv2d_free(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_conv2d.h:69](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a93424a245a88ca6"></a>
## `conv2d_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t conv2d_run ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\conv2d_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_conv2d.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L66) · [nnom_conv2d.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L67)


<a id="method-capi_0d261bbe71c3ffac"></a>
## `conv2d_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_conv2d_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * conv2d_s ( const nnom_conv2d_config_t * config )
```

API

машинно-дружественный API с суффиксом _s для структурированной конфигурации.

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\conv2d_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_conv2d.c:28](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L28) · [nnom_conv2d.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L74) · [nnom_conv2d.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L75)


<a id="method-capi_8bd5c8a849d86c56"></a>
## `conv2d_trans_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t conv2d_trans_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\conv2d_trans_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_conv2d_trans.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c9a262844cf3f2e"></a>
## `conv2d_trans_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t conv2d_trans_run ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\conv2d_trans_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_conv2d_trans.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L36) · [nnom_conv2d_trans.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L37)


<a id="method-capi_9bd9e56452ec791a"></a>
## `conv2d_trans_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_conv2d_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * conv2d_trans_s ( const nnom_conv2d_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\conv2d_trans_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_conv2d_trans.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L43) · [nnom_conv2d_trans.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L44)


<a id="method-capi_032f6e5c78f77aff"></a>
## `conv_output_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input_length` | `uint32_t` | Параметр исходного C-объявления. |
| `filter_size` | `uint32_t` | Параметр исходного C-объявления. |
| `padding` | `nnom_padding_t` | Параметр исходного C-объявления. |
| `stride` | `uint32_t` | Параметр исходного C-объявления. |
| `dilation` | `uint32_t` | Параметр исходного C-объявления. |

```c
uint32_t conv_output_length ( uint32_t input_length , uint32_t filter_size , nnom_padding_t padding , uint32_t stride , uint32_t dilation )
```

утилиты

реализация кераса.
источник: https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L85

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
ml\nnom\conv_output_length(input_length := input_input_length; filter_size := input_filter_size; padding := input_padding; stride := input_stride; dilation := input_dilation)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_conv2d.c:181](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L181) · [nnom_conv2d.h:71](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L71) · [nnom_conv2d.h:72](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L72)


<a id="method-capi_5effbaa04c5f3e97"></a>
## `conv_trans_output_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input_length` | `uint32_t` | Параметр исходного C-объявления. |
| `filter_size` | `uint32_t` | Параметр исходного C-объявления. |
| `padding` | `nnom_padding_t` | Параметр исходного C-объявления. |
| `stride` | `uint32_t` | Параметр исходного C-объявления. |
| `dilation` | `uint32_t` | Параметр исходного C-объявления. |

```c
uint32_t conv_trans_output_length ( uint32_t input_length , uint32_t filter_size , nnom_padding_t padding , uint32_t stride , uint32_t dilation )
```

утилиты

утилиты, method кераса https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L114
https://github.com/tensorflow/tensorflow/blob/2b96f3662bd776e277f86997659e61046b56c315/tensorflow/python/layers/utils.py#L156

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
ml\nnom\conv_trans_output_length(input_length := input_input_length; filter_size := input_filter_size; padding := input_padding; stride := input_stride; dilation := input_dilation)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_conv2d_trans.c:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d_trans.c#L49) · [nnom_conv2d_trans.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L40) · [nnom_conv2d_trans.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L41)


<a id="method-capi_15131f2ec5ae3064"></a>
## `cropping_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t cropping_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\cropping_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_cropping.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L36) · [nnom_cropping.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L37)


<a id="method-capi_b65e910468dec551"></a>
## `cropping_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t cropping_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\cropping_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_cropping.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ab820ce61400cb08"></a>
## `cropping_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_cropping_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * cropping_s ( const nnom_cropping_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\cropping_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_cropping.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L40) · [nnom_cropping.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L41)


<a id="method-capi_ec892534d84d7f2d"></a>
## `default_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t default_build ( nnom_layer_t * layer )
```

method

это вызов, пока форма вывода не определена.
это установит выходную форму так же, как и входную форму, и установит только основной IO, его, конечно, нельзя использовать в качестве первого слоя...

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\default_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_baselayer.c:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L61) · [nnom_baselayer.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L31) · [nnom_baselayer.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L32)


<a id="method-capi_ed2c8d1a532ba749"></a>
## `default_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t default_run ( nnom_layer_t * layer )
```

просто скопируйте ввод в вывод

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\default_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_baselayer.c:82](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L82) · [nnom_baselayer.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L33)


<a id="method-capi_f90f53dae7d87561"></a>
## `delete_tensor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `nnom_tensor_t *` | Параметр исходного C-объявления. |

```c
void delete_tensor ( nnom_tensor_t * t )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\delete_tensor(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.h:24](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_261d3653ea76cab2"></a>
## `dense_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t dense_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\dense_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_dense.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20b4e6c59593f34b"></a>
## `dense_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t dense_free ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\dense_free(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_dense.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L50) · [nnom_dense.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L51)


<a id="method-capi_d88ace2fc91d6e4e"></a>
## `dense_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t dense_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\dense_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_dense.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17718a848611767f"></a>
## `dense_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_dense_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * dense_s ( const nnom_dense_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\dense_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_dense.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L55) · [nnom_dense.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L56)


<a id="method-capi_2a1530d01bb3eea1"></a>
## `dilation`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `size_t` | Параметр исходного C-объявления. |
| `w` | `size_t` | Параметр исходного C-объявления. |

```c
nnom_3d_shape_t dilation ( size_t h , size_t w )
```

**Native result:** `nnom_3d_shape_t`.

**Форма вызова:**

```lm2
ml\nnom\dilation(h := input_h; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b140c4bff2eac4a"></a>
## `dw_conv2d_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t dw_conv2d_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\dw_conv2d_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_dw_conv2d.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L31) · [nnom_dw_conv2d.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L32)


<a id="method-capi_627b5df4b8d7471a"></a>
## `dw_conv2d_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t dw_conv2d_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\dw_conv2d_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_dw_conv2d.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_107c8e98a8918a2e"></a>
## `dw_conv2d_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_conv2d_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * dw_conv2d_s ( const nnom_conv2d_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\dw_conv2d_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_dw_conv2d.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L35) · [nnom_dw_conv2d.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L36)


<a id="method-capi_ec8152a0fb950fe3"></a>
## `flatten_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t flatten_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\flatten_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_flatten.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L34) · [nnom_flatten.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L35)


<a id="method-capi_18270a31582363bd"></a>
## `flatten_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t flatten_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\flatten_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_flatten.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8fd626948dd258df"></a>
## `flatten_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_flatten_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * flatten_s ( const nnom_flatten_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\flatten_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_flatten.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L38) · [nnom_flatten.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L39)


<a id="method-capi_5913414ae700843a"></a>
## `global_avgpool_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_global_pool_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * global_avgpool_s ( const nnom_global_pool_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\global_avgpool_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_global_pool.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d037d947e3ca8563"></a>
## `global_maxpool_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_global_pool_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * global_maxpool_s ( const nnom_global_pool_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\global_maxpool_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_global_pool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L40) · [nnom_global_pool.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L41)


<a id="method-capi_905a1895b075a791"></a>
## `global_pool_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t global_pool_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\global_pool_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_global_pool.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L37) · [nnom_global_pool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L38)


<a id="method-capi_916786ad1381f1d6"></a>
## `global_sumpool_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_global_pool_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * global_sumpool_s ( const nnom_global_pool_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\global_sumpool_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_global_pool.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cead04f548dd7a16"></a>
## `gru_cell_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cell` | `nnom_rnn_cell_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t gru_cell_build ( nnom_rnn_cell_t * cell )
```

buffer состояния и форма вычислительного buffer ячейки

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\gru_cell_build(cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_gru_cell.c:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_gru_cell.c#L58) · [nnom_gru_cell.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L53)


<a id="method-capi_4d6be1710260f93d"></a>
## `gru_cell_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cell` | `nnom_rnn_cell_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t gru_cell_free ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\gru_cell_free(cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_gru_cell.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6c4ee06d263f9bf"></a>
## `gru_cell_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cell` | `nnom_rnn_cell_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t gru_cell_run ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\gru_cell_run(cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_gru_cell.h:54](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b8e9b65e34516af"></a>
## `gru_cell_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_gru_cell_config_t *` | Параметр исходного C-объявления. |

```c
nnom_rnn_cell_t * gru_cell_s ( const nnom_gru_cell_config_t * config )
```

грю

**Native result:** `nnom_rnn_cell_t *`.

**Форма вызова:**

```lm2
ml\nnom\gru_cell_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_gru_cell.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L49) · [nnom_gru_cell.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L50)


<a id="method-capi_2509e8fcef52db6d"></a>
## `hwc2chw_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shape` | `nnom_3d_shape_t` | Параметр исходного C-объявления. |
| `p_in` | `q7_t *` | Параметр исходного C-объявления. |
| `p_out` | `q7_t *` | Параметр исходного C-объявления. |

```c
void hwc2chw_q7 ( nnom_3d_shape_t shape , q7_t * p_in , q7_t * p_out )
```

устарел.

(устарело в версии tensor_hwc2chw) изменить format с CHW на HWC форму данных, входные данные, выходные данные

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\hwc2chw_q7(shape := input_shape; p_in := input_p_in; p_out := input_p_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.c:207](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L207) · [nnom_tensor.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L46) · [nnom_tensor.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L47)


<a id="method-capi_eada87de9c55a63c"></a>
## `input_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t input_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\input_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_input.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L44) · [nnom_input.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L45)


<a id="method-capi_365637df43c4e0d0"></a>
## `input_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t input_run ( nnom_layer_t * layer )
```

бежать

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\input_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:151](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L151) · [nnom_input.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L46)


<a id="method-capi_797ff6c24f1b6fac"></a>
## `input_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_io_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * input_s ( const nnom_io_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\input_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_input.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L48) · [nnom_input.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L49)


<a id="method-capi_bb2833491776c71f"></a>
## `io_add_aux`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `targeted_io` | `nnom_layer_io_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_io_t * io_add_aux ( nnom_layer_io_t * targeted_io )
```

эта function предназначена для добавления нового IO к текущему инициированному входу IO, целевому IO, к выходу которого будет добавлен новый IO, новому IO.

**Native result:** `nnom_layer_io_t *`.

**Форма вызова:**

```lm2
ml\nnom\io_add_aux(targeted_io := input_targeted_io)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.c:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_layers.c#L67) · [nnom_layers.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L36) · [nnom_layers.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L39)


<a id="method-capi_5b1bb39781799f1d"></a>
## `io_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `owner_layer` | `void *` | Параметр исходного C-объявления. |
| `io` | `nnom_layer_io_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_io_t * io_init ( void * owner_layer , nnom_layer_io_t * io )
```

эту function необходимо использовать при назначении ввода-вывода для слоя. потому что io должен знать, кто его владелец.

**Native result:** `nnom_layer_io_t *`.

**Форма вызова:**

```lm2
ml\nnom\io_init(owner_layer := input_owner_layer; io := input_io)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.c:59](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_layers.c#L59) · [nnom_layers.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L40)


<a id="method-capi_1556cf05071b30c1"></a>
## `kernel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `size_t` | Параметр исходного C-объявления. |
| `w` | `size_t` | Параметр исходного C-объявления. |

```c
nnom_3d_shape_t kernel ( size_t h , size_t w )
```

**Native result:** `nnom_3d_shape_t`.

**Форма вызова:**

```lm2
ml\nnom\kernel(h := input_h; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:29](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6e93ebbba0b6e9a"></a>
## `local_1_minor_z_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `q15_t *` | Параметр исходного C-объявления. |
| `des` | `q15_t *` | Параметр исходного C-объявления. |
| `dec_bit` | `uint16_t` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_1_minor_z_q15 ( q15_t * src , q15_t * des , uint16_t dec_bit , uint32_t size )
```

у = 1 - х

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_1_minor_z_q15(src := input_src; des := input_des; dec_bit := input_dec_bit; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local_q15.c:1581](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1581) · [nnom_local.h:886](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L886) · [nnom_local.h:887](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L887)


<a id="method-capi_35ce1457cd6db1f8"></a>
## `local_add_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSrcA` | `q15_t *` | Параметр исходного C-объявления. |
| `pSrcB` | `q15_t *` | Параметр исходного C-объявления. |
| `pDst` | `q15_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `blockSize` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_add_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

добавить

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_add_q15(pSrcA := input_pSrcA; pSrcB := input_pSrcB; pDst := input_pDst; out_shift := input_out_shift; blockSize := input_blockSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:873](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L873) · [nnom_local.h:874](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L874)


<a id="method-capi_25f0f68781d0f970"></a>
## `local_add_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSrcA` | `q7_t *` | Параметр исходного C-объявления. |
| `pSrcB` | `q7_t *` | Параметр исходного C-объявления. |
| `pDst` | `q7_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `blockSize` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_add_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

добавить

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_add_q7(pSrcA := input_pSrcA; pSrcB := input_pSrcB; pDst := input_pDst; out_shift := input_out_shift; blockSize := input_blockSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:424](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L424) · [nnom_local.h:425](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L425)


<a id="method-capi_5662552879bc013e"></a>
## `local_adv_relu_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q15_t *` | Параметр исходного C-объявления. |
| `negative_slope` | `q7_t` | Параметр исходного C-объявления. |
| `max` | `q15_t` | Параметр исходного C-объявления. |
| `threshold` | `q15_t` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_adv_relu_q15 ( q15_t * data , q7_t negative_slope , q15_t max , q15_t threshold , uint32_t size )
```

альфа в format q7 с dec_bit=7 max и порогом имеет тот же format Q с активацией

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_adv_relu_q15(data := input_data; negative_slope := input_negative_slope; max := input_max; threshold := input_threshold; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local_q15.c:1422](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1422) · [nnom_local.h:894](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L894)


<a id="method-capi_d6b156f6fa4bf2d5"></a>
## `local_adv_relu_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q7_t *` | Параметр исходного C-объявления. |
| `alpha` | `q7_t` | Параметр исходного C-объявления. |
| `max` | `q7_t` | Параметр исходного C-объявления. |
| `threshold` | `q7_t` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_adv_relu_q7 ( q7_t * data , q7_t alpha , q7_t max , q7_t threshold , uint32_t size )
```

альфа в format q7 с dec_bit=7 max и порогом имеет тот же format Q с активацией

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_adv_relu_q7(data := input_data; alpha := input_alpha; max := input_max; threshold := input_threshold; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.c:1518](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1518) · [nnom_local.h:405](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L405) · [nnom_local.h:407](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L407)


<a id="method-capi_1bed58d69db1baf4"></a>
## `local_avepool_q15_CHW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `output_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_avepool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_avepool_q15_CHW(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; output_shift := input_output_shift; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:543](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L543)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5752fc759755568a"></a>
## `local_avepool_q15_HWC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `output_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_avepool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_avepool_q15_HWC(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; output_shift := input_output_shift; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:527](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L527)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1fee081f3f8de6d"></a>
## `local_avepool_q7_CHW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `output_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_avepool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_avepool_q7_CHW(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; output_shift := input_output_shift; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa7b98d5cce8863b"></a>
## `local_avepool_q7_HWC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `output_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_avepool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q7_t * Im_out )
```

Приведенные ниже function/таблицы частично изменены из CMSIS-NN lib https://github.com/ARM-software/CMSIS_5.

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_avepool_q7_HWC(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; output_shift := input_output_shift; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:64](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L64) · [nnom_local.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L67)


<a id="method-capi_d856c336749a3fe6"></a>
## `local_conv_trans_HWC_q15_nonsquare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const int8_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `wt` | `const q7_t *` | Параметр исходного C-объявления. |
| `ch_im_out` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `bias_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q15_t *` | Параметр исходного C-объявления. |
| `bufferB` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_conv_trans_HWC_q15_nonsquare ( const int8_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const uint16_t bias_shift , const uint16_t out_shift , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_conv_trans_HWC_q15_nonsquare(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; wt := input_wt; ch_im_out := input_ch_im_out; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dilation_x := input_dilation_x; dilation_y := input_dilation_y; bias := input_bias; bias_shift := input_bias_shift; out_shift := input_out_shift; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; bufferB := input_bufferB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:692](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L692)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a270b6ea6a5b79aa"></a>
## `local_conv_trans_HWC_q7_nonsquare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const int8_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `wt` | `const q7_t *` | Параметр исходного C-объявления. |
| `ch_im_out` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `bias_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q15_t *` | Параметр исходного C-объявления. |
| `bufferB` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_conv_trans_HWC_q7_nonsquare ( const int8_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const uint16_t bias_shift , const uint16_t out_shift , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_conv_trans_HWC_q7_nonsquare(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; wt := input_wt; ch_im_out := input_ch_im_out; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dilation_x := input_dilation_x; dilation_y := input_dilation_y; bias := input_bias; bias_shift := input_bias_shift; out_shift := input_out_shift; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; bufferB := input_bufferB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:233](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L233)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfda8a7e6afdaeb4"></a>
## `local_convolve_CHW_q15_nonsquare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `wt` | `const q7_t *` | Параметр исходного C-объявления. |
| `ch_im_out` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `bias_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `q_type` | `const nnom_qtype_t` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q15_t *` | Параметр исходного C-объявления. |
| `bufferB` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_convolve_CHW_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_convolve_CHW_q15_nonsquare(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; wt := input_wt; ch_im_out := input_ch_im_out; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dilation_x := input_dilation_x; dilation_y := input_dilation_y; bias := input_bias; bias_shift := input_bias_shift; out_shift := input_out_shift; q_type := input_q_type; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; bufferB := input_bufferB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:667](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L667)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efe2b540a0a51020"></a>
## `local_convolve_CHW_q7_nonsquare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `wt` | `const q7_t *` | Параметр исходного C-объявления. |
| `ch_im_out` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `bias_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `q_type` | `const nnom_qtype_t` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q15_t *` | Параметр исходного C-объявления. |
| `bufferB` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_convolve_CHW_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_convolve_CHW_q7_nonsquare(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; wt := input_wt; ch_im_out := input_ch_im_out; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dilation_x := input_dilation_x; dilation_y := input_dilation_y; bias := input_bias; bias_shift := input_bias_shift; out_shift := input_out_shift; q_type := input_q_type; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; bufferB := input_bufferB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:208](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L208)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aae3cce675cf2043"></a>
## `local_convolve_HWC_q15_nonsquare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `wt` | `const q7_t *` | Параметр исходного C-объявления. |
| `ch_im_out` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `bias_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `q_type` | `const nnom_qtype_t` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q15_t *` | Параметр исходного C-объявления. |
| `bufferB` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_convolve_HWC_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_convolve_HWC_q15_nonsquare(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; wt := input_wt; ch_im_out := input_ch_im_out; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dilation_x := input_dilation_x; dilation_y := input_dilation_y; bias := input_bias; bias_shift := input_bias_shift; out_shift := input_out_shift; q_type := input_q_type; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; bufferB := input_bufferB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:643](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L643)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a70ab1e9c57dd75"></a>
## `local_convolve_HWC_q7_nonsquare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `wt` | `const q7_t *` | Параметр исходного C-объявления. |
| `ch_im_out` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `bias_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `q_type` | `const nnom_qtype_t` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q15_t *` | Параметр исходного C-объявления. |
| `bufferB` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_convolve_HWC_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_convolve_HWC_q7_nonsquare(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; wt := input_wt; ch_im_out := input_ch_im_out; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dilation_x := input_dilation_x; dilation_y := input_dilation_y; bias := input_bias; bias_shift := input_bias_shift; out_shift := input_out_shift; q_type := input_q_type; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; bufferB := input_bufferB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:183](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L183)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5567691e640b7c7b"></a>
## `local_cropping_CHW_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_top` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_bottom` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_left` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_right` | `const uint16_t` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |

```c
void local_cropping_CHW_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_cropping_CHW_q15(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; padding_top := input_padding_top; padding_bottom := input_padding_bottom; padding_left := input_padding_left; padding_right := input_padding_right; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:800](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L800)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_662a5b23e56c19ef"></a>
## `local_cropping_CHW_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_top` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_bottom` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_left` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_right` | `const uint16_t` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |

```c
void local_cropping_CHW_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_cropping_CHW_q7(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; padding_top := input_padding_top; padding_bottom := input_padding_bottom; padding_left := input_padding_left; padding_right := input_padding_right; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:341](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L341)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_766c3d1b6c398061"></a>
## `local_cropping_HWC_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_top` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_bottom` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_left` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_right` | `const uint16_t` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |

```c
void local_cropping_HWC_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_cropping_HWC_q15(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; padding_top := input_padding_top; padding_bottom := input_padding_bottom; padding_left := input_padding_left; padding_right := input_padding_right; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:788](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L788)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a69114c43f0fb0a3"></a>
## `local_cropping_HWC_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_top` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_bottom` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_left` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_right` | `const uint16_t` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |

```c
void local_cropping_HWC_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_cropping_HWC_q7(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; padding_top := input_padding_top; padding_bottom := input_padding_bottom; padding_left := input_padding_left; padding_right := input_padding_right; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:329](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L329)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2897f108f255f7e"></a>
## `local_depthwise_separable_conv_CHW_q15_nonsquare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `wt` | `const q7_t *` | Параметр исходного C-объявления. |
| `ch_im_out` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `bias_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `q_type` | `const nnom_qtype_t` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q15_t *` | Параметр исходного C-объявления. |
| `bufferB` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_depthwise_separable_conv_CHW_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_depthwise_separable_conv_CHW_q15_nonsquare(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; wt := input_wt; ch_im_out := input_ch_im_out; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dilation_x := input_dilation_x; dilation_y := input_dilation_y; bias := input_bias; bias_shift := input_bias_shift; out_shift := input_out_shift; q_type := input_q_type; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; bufferB := input_bufferB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:739](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L739)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7fc4c3d2e3704bf6"></a>
## `local_depthwise_separable_conv_CHW_q7_nonsquare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `wt` | `const q7_t *` | Параметр исходного C-объявления. |
| `ch_im_out` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `bias_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `q_type` | `const nnom_qtype_t` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q15_t *` | Параметр исходного C-объявления. |
| `bufferB` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_depthwise_separable_conv_CHW_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_depthwise_separable_conv_CHW_q7_nonsquare(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; wt := input_wt; ch_im_out := input_ch_im_out; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dilation_x := input_dilation_x; dilation_y := input_dilation_y; bias := input_bias; bias_shift := input_bias_shift; out_shift := input_out_shift; q_type := input_q_type; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; bufferB := input_bufferB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:280](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L280)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21748bc3c4387762"></a>
## `local_depthwise_separable_conv_HWC_q15_nonsquare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `wt` | `const q7_t *` | Параметр исходного C-объявления. |
| `ch_im_out` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `bias_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `q_type` | `const nnom_qtype_t` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q15_t *` | Параметр исходного C-объявления. |
| `bufferB` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_depthwise_separable_conv_HWC_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_depthwise_separable_conv_HWC_q15_nonsquare(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; wt := input_wt; ch_im_out := input_ch_im_out; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dilation_x := input_dilation_x; dilation_y := input_dilation_y; bias := input_bias; bias_shift := input_bias_shift; out_shift := input_out_shift; q_type := input_q_type; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; bufferB := input_bufferB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:714](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L714)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7c0467fd2f7dc53"></a>
## `local_depthwise_separable_conv_HWC_q7_nonsquare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `wt` | `const q7_t *` | Параметр исходного C-объявления. |
| `ch_im_out` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dilation_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `bias_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `q_type` | `const nnom_qtype_t` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q15_t *` | Параметр исходного C-объявления. |
| `bufferB` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_depthwise_separable_conv_HWC_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_depthwise_separable_conv_HWC_q7_nonsquare(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; wt := input_wt; ch_im_out := input_ch_im_out; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dilation_x := input_dilation_x; dilation_y := input_dilation_y; bias := input_bias; bias_shift := input_bias_shift; out_shift := input_out_shift; q_type := input_q_type; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; bufferB := input_bufferB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:255](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L255)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_133c764da66c1ea2"></a>
## `local_dot_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pV` | `const q15_t *` | Параметр исходного C-объявления. |
| `pM` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_vec` | `const uint16_t` | Параметр исходного C-объявления. |
| `num_of_rows` | `const uint16_t` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `pOut` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_dot_q15 ( const q15_t * pV , const q15_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q15_t * pOut )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_dot_q15(pV := input_pV; pM := input_pM; dim_vec := input_dim_vec; num_of_rows := input_num_of_rows; out_shift := input_out_shift; pOut := input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:813](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L813)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d189fe571d39b18f"></a>
## `local_dot_q15_opt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pV` | `const q15_t *` | Параметр исходного C-объявления. |
| `pM` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_vec` | `const uint16_t` | Параметр исходного C-объявления. |
| `num_of_rows` | `const uint16_t` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `pOut` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_dot_q15_opt ( const q15_t * pV , const q15_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q15_t * pOut )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_dot_q15_opt(pV := input_pV; pM := input_pM; dim_vec := input_dim_vec; num_of_rows := input_num_of_rows; out_shift := input_out_shift; pOut := input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:820](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L820)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e465bd1f2dd310f1"></a>
## `local_dot_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pV` | `const q7_t *` | Параметр исходного C-объявления. |
| `pM` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_vec` | `const uint16_t` | Параметр исходного C-объявления. |
| `num_of_rows` | `const uint16_t` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `pOut` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_dot_q7 ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q7_t * pOut )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_dot_q7(pV := input_pV; pM := input_pM; dim_vec := input_dim_vec; num_of_rows := input_num_of_rows; out_shift := input_out_shift; pOut := input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:381](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L381)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0066e4d819140266"></a>
## `local_dot_q7_opt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pV` | `const q7_t *` | Параметр исходного C-объявления. |
| `pM` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_vec` | `const uint16_t` | Параметр исходного C-объявления. |
| `num_of_rows` | `const uint16_t` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `pOut` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_dot_q7_opt ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q7_t * pOut )
```

матрица точка, в качестве входных данных принимает переупорядоченный вес (подробнее см. Плотный слой. По сути, это плотный выбор без смещения)

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_dot_q7_opt(pV := input_pV; pM := input_pM; dim_vec := input_dim_vec; num_of_rows := input_num_of_rows; out_shift := input_out_shift; pOut := input_pOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:372](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L372) · [nnom_local.h:374](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L374)


<a id="method-capi_8afbdfa0d3fbb5bd"></a>
## `local_fully_connected_mat_q7_vec_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pV` | `const q15_t *` | Параметр исходного C-объявления. |
| `pM` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_vec` | `const uint16_t` | Параметр исходного C-объявления. |
| `num_of_rows` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `pOut` | `q15_t *` | Параметр исходного C-объявления. |
| `vec_buffer` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_fully_connected_mat_q7_vec_q15 ( const q15_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q15_t * pOut , q15_t * vec_buffer )
```

оригинальная реализация не поддерживает никаких предвзятостей, она будет работать как точка. настроить `bias=NULL` на работу

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_fully_connected_mat_q7_vec_q15(pV := input_pV; pM := input_pM; dim_vec := input_dim_vec; num_of_rows := input_num_of_rows; bias_shift := input_bias_shift; out_shift := input_out_shift; bias := input_bias; pOut := input_pOut; vec_buffer := input_vec_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:827](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L827) · [nnom_local.h:830](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L830)


<a id="method-capi_68d40c0480e847a0"></a>
## `local_fully_connected_mat_q7_vec_q15_opt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pV` | `const q15_t *` | Параметр исходного C-объявления. |
| `pM` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_vec` | `const uint16_t` | Параметр исходного C-объявления. |
| `num_of_rows` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `pOut` | `q15_t *` | Параметр исходного C-объявления. |
| `vec_buffer` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_fully_connected_mat_q7_vec_q15_opt ( const q15_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q15_t * pOut , q15_t * vec_buffer )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_fully_connected_mat_q7_vec_q15_opt(pV := input_pV; pM := input_pM; dim_vec := input_dim_vec; num_of_rows := input_num_of_rows; bias_shift := input_bias_shift; out_shift := input_out_shift; bias := input_bias; pOut := input_pOut; vec_buffer := input_vec_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:842](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L842)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a6f974d7f1c7032"></a>
## `local_fully_connected_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pV` | `const q7_t *` | Параметр исходного C-объявления. |
| `pM` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_vec` | `const uint16_t` | Параметр исходного C-объявления. |
| `num_of_rows` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `pOut` | `q7_t *` | Параметр исходного C-объявления. |
| `vec_buffer` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_fully_connected_q7 ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q7_t * pOut , q15_t * vec_buffer )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_fully_connected_q7(pV := input_pV; pM := input_pM; dim_vec := input_dim_vec; num_of_rows := input_num_of_rows; bias_shift := input_bias_shift; out_shift := input_out_shift; bias := input_bias; pOut := input_pOut; vec_buffer := input_vec_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:363](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L363)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_befe592940661307"></a>
## `local_fully_connected_q7_opt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pV` | `const q7_t *` | Параметр исходного C-объявления. |
| `pM` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_vec` | `const uint16_t` | Параметр исходного C-объявления. |
| `num_of_rows` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `bias` | `const q7_t *` | Параметр исходного C-объявления. |
| `pOut` | `q7_t *` | Параметр исходного C-объявления. |
| `vec_buffer` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_fully_connected_q7_opt ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q7_t * pOut , q15_t * vec_buffer )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_fully_connected_q7_opt(pV := input_pV; pM := input_pM; dim_vec := input_dim_vec; num_of_rows := input_num_of_rows; bias_shift := input_bias_shift; out_shift := input_out_shift; bias := input_bias; pOut := input_pOut; vec_buffer := input_vec_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:353](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L353)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4e2f9cb4d15b702"></a>
## `local_hard_sigmoid_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q15_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |
| `dec_bit` | `int16_t` | Параметр исходного C-объявления. |

```c
void local_hard_sigmoid_q15 ( q15_t * data , uint32_t size , int16_t dec_bit )
```

жесткая сигмовидная, y=-1, если x < -2.5 y=1, если x > 2.5 в противном случае y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_hard_sigmoid_q15(data := input_data; size := input_size; dec_bit := input_dec_bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local_q15.c:1333](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1333) · [nnom_local.h:890](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L890)


<a id="method-capi_dcf8fd45aefc8217"></a>
## `local_hard_sigmoid_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q7_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |
| `dec_bit` | `int16_t` | Параметр исходного C-объявления. |

```c
void local_hard_sigmoid_q7 ( q7_t * data , uint32_t size , int16_t dec_bit )
```

жесткая сигмовидная, y=-1, если x < -2.5 y=1, если x > 2.5 в противном случае y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_hard_sigmoid_q7(data := input_data; size := input_size; dec_bit := input_dec_bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.c:1359](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1359) · [nnom_local.h:409](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L409) · [nnom_local.h:413](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L413)


<a id="method-capi_78619ad717deac22"></a>
## `local_hard_tanh_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q15_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |
| `dec_bit` | `int16_t` | Параметр исходного C-объявления. |

```c
void local_hard_tanh_q15 ( q15_t * data , uint32_t size , int16_t dec_bit )
```

жесткий tanh y=-1, если x < -1 y=1, если x > 1, в противном случае y = x

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_hard_tanh_q15(data := input_data; size := input_size; dec_bit := input_dec_bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local_q15.c:1357](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1357) · [nnom_local.h:891](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L891)


<a id="method-capi_cfb7cef443388be2"></a>
## `local_hard_tanh_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q7_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |
| `dec_bit` | `int16_t` | Параметр исходного C-объявления. |

```c
void local_hard_tanh_q7 ( q7_t * data , uint32_t size , int16_t dec_bit )
```

жесткий tanh y=-1, если x < -1 y=1, если x > 1, в противном случае y = x

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_hard_tanh_q7(data := input_data; size := input_size; dec_bit := input_dec_bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.c:1383](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1383) · [nnom_local.h:415](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L415) · [nnom_local.h:419](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L419)


<a id="method-capi_b2ed661f65366bdc"></a>
## `local_leaky_relu_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q15_t *` | Параметр исходного C-объявления. |
| `alpha` | `q7_t` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_leaky_relu_q15 ( q15_t * data , q7_t alpha , uint32_t size )
```

альфа в format q7 с dec_bit=7

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_leaky_relu_q15(data := input_data; alpha := input_alpha; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local_q15.c:1408](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1408) · [nnom_local.h:893](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L893)


<a id="method-capi_dc063375ee6308c8"></a>
## `local_leaky_relu_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q7_t *` | Параметр исходного C-объявления. |
| `alpha` | `q7_t` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_leaky_relu_q7 ( q7_t * data , q7_t alpha , uint32_t size )
```

дырявый релу

альфа в format q7 с dec_bit=7

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_leaky_relu_q7(data := input_data; alpha := input_alpha; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.c:1504](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1504) · [nnom_local.h:402](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L402) · [nnom_local.h:403](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L403)


<a id="method-capi_408d82f162886641"></a>
## `local_maxpool_q15_CHW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_maxpool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_maxpool_q15_CHW(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:574](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L574)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f443cabe83bb9114"></a>
## `local_maxpool_q15_HWC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_maxpool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_maxpool_q15_HWC(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:559](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L559)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ffc1ce146e3a577"></a>
## `local_maxpool_q7_CHW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_maxpool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_maxpool_q7_CHW(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:115](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4adb7d56989960f2"></a>
## `local_maxpool_q7_HWC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_maxpool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

изменено из CMSIS-NN test_ref

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_maxpool_q7_HWC(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:99](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L99) · [nnom_local.h:100](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L100)


<a id="method-capi_ab994b9a68ea22f5"></a>
## `local_mult_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSrcA` | `q15_t *` | Параметр исходного C-объявления. |
| `pSrcB` | `q15_t *` | Параметр исходного C-объявления. |
| `pDst` | `q15_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `blockSize` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_mult_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

матричные операции q15

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_mult_q15(pSrcA := input_pSrcA; pSrcB := input_pSrcB; pDst := input_pDst; out_shift := input_out_shift; blockSize := input_blockSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local_q15.c:1480](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1480) · [nnom_local.h:871](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L871)


<a id="method-capi_12671a65615b7f43"></a>
## `local_mult_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSrcA` | `q7_t *` | Параметр исходного C-объявления. |
| `pSrcB` | `q7_t *` | Параметр исходного C-объявления. |
| `pDst` | `q7_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `blockSize` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_mult_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

матричные операции

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_mult_q7(pSrcA := input_pSrcA; pSrcB := input_pSrcB; pDst := input_pDst; out_shift := input_out_shift; blockSize := input_blockSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.c:1536](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1536) · [nnom_local.h:421](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L421) · [nnom_local.h:422](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L422)


<a id="method-capi_c3de18ac2dffebc1"></a>
## `local_multiple_add_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p_dst` | `q15_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const int16_t` | Параметр исходного C-объявления. |
| `block_size` | `uint32_t` | Параметр исходного C-объявления. |
| `num_block` | `uint32_t` | Параметр исходного C-объявления. |
| `p_src` | `q15_t * *` | Параметр исходного C-объявления. |

```c
void local_multiple_add_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

матричная операция Q15

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_multiple_add_q15(p_dst := input_p_dst; out_shift := input_out_shift; block_size := input_block_size; num_block := input_num_block; p_src := input_p_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:852](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L852) · [nnom_local.h:853](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L853)


<a id="method-capi_e400495a2f4b932d"></a>
## `local_multiple_add_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p_dst` | `q7_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const int16_t` | Параметр исходного C-объявления. |
| `block_size` | `uint32_t` | Параметр исходного C-объявления. |
| `num_block` | `uint32_t` | Параметр исходного C-объявления. |
| `p_src` | `q7_t * *` | Параметр исходного C-объявления. |

```c
void local_multiple_add_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

принять несколько блоков (>2) в качестве входных данных

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_multiple_add_q7(p_dst := input_p_dst; out_shift := input_out_shift; block_size := input_block_size; num_block := input_num_block; p_src := input_p_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:430](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L430) · [nnom_local.h:431](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L431)


<a id="method-capi_7b41d6f7cb8a8d1a"></a>
## `local_multiple_mult_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p_dst` | `q15_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const int16_t` | Параметр исходного C-объявления. |
| `block_size` | `uint32_t` | Параметр исходного C-объявления. |
| `num_block` | `uint32_t` | Параметр исходного C-объявления. |
| `p_src` | `q15_t * *` | Параметр исходного C-объявления. |

```c
void local_multiple_mult_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_multiple_mult_q15(p_dst := input_p_dst; out_shift := input_out_shift; block_size := input_block_size; num_block := input_num_block; p_src := input_p_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:859](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L859)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26ca8bca21f5b1b0"></a>
## `local_multiple_mult_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p_dst` | `q7_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const int16_t` | Параметр исходного C-объявления. |
| `block_size` | `uint32_t` | Параметр исходного C-объявления. |
| `num_block` | `uint32_t` | Параметр исходного C-объявления. |
| `p_src` | `q7_t * *` | Параметр исходного C-объявления. |

```c
void local_multiple_mult_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_multiple_mult_q7(p_dst := input_p_dst; out_shift := input_out_shift; block_size := input_block_size; num_block := input_num_block; p_src := input_p_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:437](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L437)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a95edd4ff8d33653"></a>
## `local_multiple_sub_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p_dst` | `q15_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const int16_t` | Параметр исходного C-объявления. |
| `block_size` | `uint32_t` | Параметр исходного C-объявления. |
| `num_block` | `uint32_t` | Параметр исходного C-объявления. |
| `p_src` | `q15_t * *` | Параметр исходного C-объявления. |

```c
void local_multiple_sub_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_multiple_sub_q15(p_dst := input_p_dst; out_shift := input_out_shift; block_size := input_block_size; num_block := input_num_block; p_src := input_p_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:865](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L865)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a6a737658dea3b3"></a>
## `local_multiple_sub_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p_dst` | `q7_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const int16_t` | Параметр исходного C-объявления. |
| `block_size` | `uint32_t` | Параметр исходного C-объявления. |
| `num_block` | `uint32_t` | Параметр исходного C-объявления. |
| `p_src` | `q7_t * *` | Параметр исходного C-объявления. |

```c
void local_multiple_sub_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_multiple_sub_q7(p_dst := input_p_dst; out_shift := input_out_shift; block_size := input_block_size; num_block := input_num_block; p_src := input_p_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:443](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L443)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af565c87001dd118"></a>
## `local_q15_to_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const q15_t *` | Параметр исходного C-объявления. |
| `des` | `q7_t *` | Параметр исходного C-объявления. |
| `shift` | `uint32_t` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_q15_to_q7 ( const q15_t * src , q7_t * des , uint32_t shift , uint32_t size )
```

q15 сдвигается на q7

сдвиг вправо с q15 на q7

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_q15_to_q7(src := input_src; des := input_des; shift := input_shift; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.c:1679](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1679) · [nnom_local.h:883](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L883) · [nnom_local.h:884](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L884)


<a id="method-capi_909686fa87dd70c8"></a>
## `local_q7_to_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const q7_t *` | Параметр исходного C-объявления. |
| `des` | `q15_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_q7_to_q15 ( const q7_t * src , q15_t * des , uint32_t size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_q7_to_q15(src := input_src; des := input_des; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:881](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L881)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a90022faed36907"></a>
## `local_q7_to_q15_no_shift`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const q7_t *` | Параметр исходного C-объявления. |
| `des` | `q15_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_q7_to_q15_no_shift ( const q7_t * src , q15_t * des , uint32_t size )
```

Конвертировать Q7 в Q15

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_q7_to_q15_no_shift(src := input_src; des := input_des; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:879](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L879) · [nnom_local.h:880](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L880)


<a id="method-capi_4ead1e2c9459960c"></a>
## `local_relu_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q15_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_relu_q15 ( q15_t * data , uint32_t size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_relu_q15(data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:892](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L892)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b200530f3662577b"></a>
## `local_relu_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q7_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_relu_q7 ( q7_t * data , uint32_t size )
```

релю

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_relu_q7(data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:399](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L399) · [nnom_local.h:400](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L400)


<a id="method-capi_65b0a0ed56fddd45"></a>
## `local_sigmoid_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q15_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |
| `int_width` | `uint16_t` | Параметр исходного C-объявления. |

```c
void local_sigmoid_q15 ( q15_t * data , uint32_t size , uint16_t int_width )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_sigmoid_q15(data := input_data; size := input_size; int_width := input_int_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:895](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L895)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_adc607277fd0289a"></a>
## `local_sigmoid_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q7_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |
| `int_width` | `int16_t` | Параметр исходного C-объявления. |

```c
void local_sigmoid_q7 ( q7_t * data , uint32_t size , int16_t int_width )
```

сигмовидная

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_sigmoid_q7(data := input_data; size := input_size; int_width := input_int_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:393](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L393) · [nnom_local.h:394](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L394)


<a id="method-capi_542cee777b1c4e32"></a>
## `local_softmax_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vec_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_vec` | `const uint16_t` | Параметр исходного C-объявления. |
| `p_out` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_softmax_q15 ( const q15_t * vec_in , const uint16_t dim_vec , q15_t * p_out )
```

Этот softmax является копией реализации ARM CMSIS , поскольку он эффективен и написан на чистом C. исходная реализация: https://github.com/ARM-software/CMSIS_5/blob/develop/CMSIS/NN/Source/SoftmaxFunctions/arm_softmax_q15.c

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_softmax_q15(vec_in := input_vec_in; dim_vec := input_dim_vec; p_out := input_p_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local_q15.c:1275](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1275) · [nnom_local.h:889](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L889)


<a id="method-capi_c02dcdd3d953a14c"></a>
## `local_softmax_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vec_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_vec` | `const uint32_t` | Параметр исходного C-объявления. |
| `p_out` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_softmax_q7 ( const q7_t * vec_in , const uint32_t dim_vec , q7_t * p_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_softmax_q7(vec_in := input_vec_in; dim_vec := input_dim_vec; p_out := input_p_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:391](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L391)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_194e08b040fb2252"></a>
## `local_sub_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSrcA` | `q15_t *` | Параметр исходного C-объявления. |
| `pSrcB` | `q15_t *` | Параметр исходного C-объявления. |
| `pDst` | `q15_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `blockSize` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_sub_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

суб

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_sub_q15(pSrcA := input_pSrcA; pSrcB := input_pSrcB; pDst := input_pDst; out_shift := input_out_shift; blockSize := input_blockSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:876](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L876) · [nnom_local.h:877](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L877)


<a id="method-capi_8674fc489d694411"></a>
## `local_sub_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSrcA` | `q7_t *` | Параметр исходного C-объявления. |
| `pSrcB` | `q7_t *` | Параметр исходного C-объявления. |
| `pDst` | `q7_t *` | Параметр исходного C-объявления. |
| `out_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `blockSize` | `uint32_t` | Параметр исходного C-объявления. |

```c
void local_sub_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

суб

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_sub_q7(pSrcA := input_pSrcA; pSrcB := input_pSrcB; pDst := input_pDst; out_shift := input_out_shift; blockSize := input_blockSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:427](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L427) · [nnom_local.h:428](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L428)


<a id="method-capi_40b437190c6ce622"></a>
## `local_sumpool_q15_CHW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `output_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_sumpool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_sumpool_q15_CHW(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; output_shift := input_output_shift; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:605](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L605)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a90846fde5fd2d4"></a>
## `local_sumpool_q15_HWC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `output_shift` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_sumpool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_sumpool_q15_HWC(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; output_shift := input_output_shift; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:589](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L589)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc4cd25a95722229"></a>
## `local_sumpool_q7_CHW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_sumpool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_sumpool_q7_CHW(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:145](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b060a1ac8c5c4e8b"></a>
## `local_sumpool_q7_HWC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `stride_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_sumpool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_sumpool_q7_HWC(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; padding_x := input_padding_x; padding_y := input_padding_y; stride_x := input_stride_x; stride_y := input_stride_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:130](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_847018e101398e20"></a>
## `local_tanh_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q15_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |
| `int_width` | `uint16_t` | Параметр исходного C-объявления. |

```c
void local_tanh_q15 ( q15_t * data , uint32_t size , uint16_t int_width )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_tanh_q15(data := input_data; size := input_size; int_width := input_int_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:896](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L896)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06fc2f1eed57e910"></a>
## `local_tanh_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `q7_t *` | Параметр исходного C-объявления. |
| `size` | `uint32_t` | Параметр исходного C-объявления. |
| `int_width` | `int16_t` | Параметр исходного C-объявления. |

```c
void local_tanh_q7 ( q7_t * data , uint32_t size , int16_t int_width )
```

Тань

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_tanh_q7(data := input_data; size := input_size; int_width := input_int_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:396](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L396) · [nnom_local.h:397](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L397)


<a id="method-capi_5175b80c9264e0ba"></a>
## `local_up_sampling_q15_CHW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_up_sampling_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_up_sampling_q15_CHW(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:632](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L632)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf06dbd33f931166"></a>
## `local_up_sampling_q15_HWC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |

```c
void local_up_sampling_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_up_sampling_q15_HWC(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:621](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L621)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8aac59256ded00d"></a>
## `local_up_sampling_q7_CHW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_up_sampling_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_up_sampling_q7_CHW(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:172](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L172)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_681bd15372495969"></a>
## `local_up_sampling_q7_HWC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_kernel_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `bufferA` | `q7_t *` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |

```c
void local_up_sampling_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

настроенное объединение образцов

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_up_sampling_q7_HWC(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; dim_kernel_x := input_dim_kernel_x; dim_kernel_y := input_dim_kernel_y; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y; bufferA := input_bufferA; Im_out := input_Im_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:160](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L160) · [nnom_local.h:161](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L161)


<a id="method-capi_e5f9854b4ca84c6a"></a>
## `local_zero_padding_CHW_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_top` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_bottom` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_left` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_right` | `const uint16_t` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |

```c
void local_zero_padding_CHW_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_zero_padding_CHW_q15(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; padding_top := input_padding_top; padding_bottom := input_padding_bottom; padding_left := input_padding_left; padding_right := input_padding_right; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:776](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L776)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c50973bce36f336"></a>
## `local_zero_padding_CHW_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_top` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_bottom` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_left` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_right` | `const uint16_t` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |

```c
void local_zero_padding_CHW_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_zero_padding_CHW_q7(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; padding_top := input_padding_top; padding_bottom := input_padding_bottom; padding_left := input_padding_left; padding_right := input_padding_right; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:317](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L317)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_443afb356b10bdfc"></a>
## `local_zero_padding_HWC_q15`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q15_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_top` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_bottom` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_left` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_right` | `const uint16_t` | Параметр исходного C-объявления. |
| `Im_out` | `q15_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |

```c
void local_zero_padding_HWC_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_zero_padding_HWC_q15(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; padding_top := input_padding_top; padding_bottom := input_padding_bottom; padding_left := input_padding_left; padding_right := input_padding_right; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:764](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L764)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_630f6b16dab37e85"></a>
## `local_zero_padding_HWC_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Im_in` | `const q7_t *` | Параметр исходного C-объявления. |
| `dim_im_in_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_in_y` | `const uint16_t` | Параметр исходного C-объявления. |
| `ch_im_in` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_top` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_bottom` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_left` | `const uint16_t` | Параметр исходного C-объявления. |
| `padding_right` | `const uint16_t` | Параметр исходного C-объявления. |
| `Im_out` | `q7_t *` | Параметр исходного C-объявления. |
| `dim_im_out_x` | `const uint16_t` | Параметр исходного C-объявления. |
| `dim_im_out_y` | `const uint16_t` | Параметр исходного C-объявления. |

```c
void local_zero_padding_HWC_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\local_zero_padding_HWC_q7(Im_in := input_Im_in; dim_im_in_x := input_dim_im_in_x; dim_im_in_y := input_dim_im_in_y; ch_im_in := input_ch_im_in; padding_top := input_padding_top; padding_bottom := input_padding_bottom; padding_left := input_padding_left; padding_right := input_padding_right; Im_out := input_Im_out; dim_im_out_x := input_dim_im_out_x; dim_im_out_y := input_dim_im_out_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_local.h:305](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L305)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f44b3b92028ee8aa"></a>
## `lstm_cell_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cell` | `nnom_rnn_cell_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t lstm_cell_free ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\lstm_cell_free(cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_lstm_cell.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bce640b5ca2ea43a"></a>
## `lstm_cell_q7_q15_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cell` | `nnom_rnn_cell_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t lstm_cell_q7_q15_build ( nnom_rnn_cell_t * cell )
```

buffer состояния и форма вычислительного buffer ячейки

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\lstm_cell_q7_q15_build(cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_lstm_cell.c:86](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L86) · [nnom_lstm_cell.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L57)


<a id="method-capi_44b0f0afab157e7f"></a>
## `lstm_cell_q7_q15_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cell` | `nnom_rnn_cell_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t lstm_cell_q7_q15_run ( nnom_rnn_cell_t * cell )
```

Q7 ввод-вывод Q7 веса Q15 состояния и промежуточный buffer

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\lstm_cell_q7_q15_run(cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_lstm_cell.c:118](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L118) · [nnom_lstm_cell.h:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L58)


<a id="method-capi_235e70255d7117bf"></a>
## `lstm_cell_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_lstm_cell_config_t *` | Параметр исходного C-объявления. |

```c
nnom_rnn_cell_t * lstm_cell_s ( const nnom_lstm_cell_config_t * config )
```

LSTM

LSTM RNN
unit = форма вывода, type активации

**Native result:** `nnom_rnn_cell_t *`.

**Форма вызова:**

```lm2
ml\nnom\lstm_cell_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_lstm_cell.c:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L27) · [nnom_lstm_cell.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L53) · [nnom_lstm_cell.h:54](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L54)


<a id="method-capi_a220b2beb5d5ba6c"></a>
## `maxpool_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t maxpool_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\maxpool_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_maxpool.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L51) · [nnom_maxpool.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L52)


<a id="method-capi_a5a2f23e1621dee7"></a>
## `maxpool_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t maxpool_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\maxpool_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_maxpool.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b65c94c7823725a"></a>
## `maxpool_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_pool_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * maxpool_s ( const nnom_pool_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\maxpool_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_maxpool.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L55) · [nnom_maxpool.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L56)


<a id="method-capi_6f9957fd5ab7ac5b"></a>
## `model_compile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `nnom_model_t *` | Параметр исходного C-объявления. |
| `input` | `nnom_layer_t *` | Параметр исходного C-объявления. |
| `output` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t model_compile ( nnom_model_t * m , nnom_layer_t * input , nnom_layer_t * output )
```

скомпилировать как функциональную модель

compiler можно использовать как для последовательной, так и для функциональной модели.
выходной слой является необязательным только тогда, когда модель представляет собой одну выходную модель. В этом случае, если выход = NULL, компиляция сможет найти его самостоятельно.

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\model_compile(m := input_m; input := input_input; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.c:920](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L920) · [nnom.h:395](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L395) · [nnom.h:396](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L396)


<a id="method-capi_4189e7286b35f95d"></a>
## `model_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `nnom_model_t *` | Параметр исходного C-объявления. |

```c
void model_delete ( nnom_model_t * m )
```

удалить модель.

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\model_delete(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.h:399](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L399) · [nnom.h:400](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L400)


<a id="method-capi_1c37a8f442aa98db"></a>
## `model_delete_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `nnom_model_t *` | Параметр исходного C-объявления. |

```c
void model_delete_callback ( nnom_model_t * m )
```

удалить обратный звонок.

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\model_delete_callback(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.c:1085](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1085) · [nnom.h:408](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L408) · [nnom.h:409](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L409)


<a id="method-capi_4af639a35d49546d"></a>
## `model_io_format`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `nnom_model_t *` | Параметр исходного C-объявления. |

```c
void model_io_format ( nnom_model_t * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\model_io_format(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_utils.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfc2dba0cdc0c6c2"></a>
## `model_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `nnom_model_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t model_run ( nnom_model_t * m )
```

сделать прогноз

запустить все слои.

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\model_run(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.c:1069](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1069) · [nnom.h:397](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L397) · [nnom.h:398](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L398)


<a id="method-capi_cfe9fa3a0141f2d4"></a>
## `model_set_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `nnom_model_t *` | Параметр исходного C-объявления. |
| `layer_callback` | `nnom_status_t ( * ) ( nnom_model_t * m , nnom_layer_t * layer )` | Параметр исходного C-объявления. |

```c
nnom_status_t model_set_callback ( nnom_model_t * m , nnom_status_t ( * layer_callback ) ( nnom_model_t * m , nnom_layer_t * layer ) )
```

callback, вызываемый после завершения вычислений каждого слоя. этот callback должен возвращать NN_SUCCESS для непрерывного запуска модели. в противном случае модель будет возвращена с кодом ERROR. эта function возвращает NN_LENGTH_ERROR, если callback уже установлен на другое.

callback, вызываемый после завершения вычислений каждого слоя.

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\model_set_callback(m := input_m; layer_callback := input_layer_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.c:1075](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1075) · [nnom.h:404](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L404) · [nnom.h:407](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L407)


<a id="method-capi_32bbf2f276fc0b62"></a>
## `model_stat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `nnom_model_t *` | Параметр исходного C-объявления. |

```c
void model_stat ( nnom_model_t * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\model_stat(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_utils.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a827a95ea21df106"></a>
## `mult_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t mult_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\mult_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_matrix.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed91d9abe44bc978"></a>
## `mult_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_matrix_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * mult_s ( const nnom_matrix_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\mult_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_matrix.h:54](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_498bf0d217341b38"></a>
## `new_model`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `nnom_model_t *` | Параметр исходного C-объявления. |

```c
nnom_model_t * new_model ( nnom_model_t * m )
```

API модели создают или инициализируют модель

когда model=NULL, создается новая последовательная модель.

**Native result:** `nnom_model_t *`.

**Форма вызова:**

```lm2
ml\nnom\new_model(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.c:270](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L270) · [nnom.h:390](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L390) · [nnom.h:392](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L392)


<a id="method-capi_a64702b7b31e4b9e"></a>
## `new_tensor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `nnom_qtype_t` | Параметр исходного C-объявления. |
| `num_dim` | `uint32_t` | Параметр исходного C-объявления. |
| `num_channel` | `uint32_t` | Параметр исходного C-объявления. |

```c
nnom_tensor_t * new_tensor ( nnom_qtype_t type , uint32_t num_dim , uint32_t num_channel )
```

инициализировать/создать новый тензор

**Native result:** `nnom_tensor_t *`.

**Форма вызова:**

```lm2
ml\nnom\new_tensor(type := input_type; num_dim := input_num_dim; num_channel := input_num_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.c:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L52) · [nnom_tensor.h:25](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L25)


<a id="method-capi_b0bda159d97e663a"></a>
## `nnom_alignto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `size_t` | Параметр исходного C-объявления. |
| `alignment` | `uint32_t` | Параметр исходного C-объявления. |

```c
size_t nnom_alignto ( size_t value , uint32_t alignment )
```

утилиты

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ml\nnom\nnom_alignto(value := input_value; alignment := input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.h:379](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L379) · [nnom.h:380](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L380)


<a id="method-capi_0f1704c0b0e1a48c"></a>
## `nnom_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `void *` | Параметр исходного C-объявления. |

```c
void nnom_free ( void * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\nnom_free(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.h:337](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L337)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eccb218bda9e84a6"></a>
## `nnom_hook_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hook` | `nnom_layer_hook_t *` | Параметр исходного C-объявления. |

```c
size_t nnom_hook_length ( nnom_layer_hook_t * hook )
```

вернуть длину списков крючков

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ml\nnom\nnom_hook_length(hook := input_hook)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.c:470](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L470) · [nnom.h:382](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L382)


<a id="method-capi_7a49946b58b65c95"></a>
## `nnom_io_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `io` | `nnom_layer_io_t *` | Параметр исходного C-объявления. |

```c
size_t nnom_io_length ( nnom_layer_io_t * io )
```

вернуть длину списков ввода-вывода

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ml\nnom\nnom_io_length(io := input_io)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.c:456](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L456) · [nnom.h:381](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L381)


<a id="method-capi_cf61a397c316f11c"></a>
## `nnom_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * nnom_malloc ( size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
ml\nnom\nnom_malloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.h:336](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L336)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3074294852097c20"></a>
## `nnom_mem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * nnom_mem ( size_t size )
```

memory (malloc + memeset 0)

**Native result:** `void *`.

**Форма вызова:**

```lm2
ml\nnom\nnom_mem(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.h:384](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L384) · [nnom.h:385](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L385)


<a id="method-capi_efba9a4bb5a511cf"></a>
## `nnom_mem_stat`

### Аргументы

Без аргументов.

```c
size_t nnom_mem_stat ( void )
```

узнать, сколько memory занято

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ml\nnom\nnom_mem_stat()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nnom.h:387](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L387) · [nnom.h:388](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L388)


<a id="method-capi_9bb8b97fe73956c4"></a>
## `nnom_predict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `nnom_model_t *` | Параметр исходного C-объявления. |
| `label` | `uint32_t *` | Параметр исходного C-объявления. |
| `prob` | `float *` | Параметр исходного C-объявления. |

```c
nnom_status_t nnom_predict ( nnom_model_t * m , uint32_t * label , float * prob )
```

-------------------------------

автономное прогнозирование API, этот API проверяет один набор данных, возвращает прогноз, возвращает прогнозируемую метку, возвращает NN_ARGUMENT_ERROR, если ошибка parameter

автономный прогноз API этот API проверяет один набор данных, возвращает прогноз

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\nnom_predict(m := input_m; label := input_label; prob := input_prob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_utils.c:256](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L256) · [nnom_utils.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L75) · [nnom_utils.h:81](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L81)


<a id="method-capi_6f2c772ed5a15183"></a>
## `nnom_set_static_buf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void nnom_set_static_buf ( void * buf , size_t size )
```

локальные статические function, когда libc недоступна

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\nnom_set_static_buf(buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.h:333](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L333) · [nnom.h:335](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L335)


<a id="method-capi_f75e4129521a3dce"></a>
## `output_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t output_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [nnom_output.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L31) · [nnom_output.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L32)


<a id="method-capi_a9a3ade886a2bd94"></a>
## `output_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t output_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\output_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_output.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ecbc3275ff6b24d8"></a>
## `output_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_io_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * output_s ( const nnom_io_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\output_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_output.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L35) · [nnom_output.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L36)


<a id="method-capi_b25a2c00478f9bf8"></a>
## `prediction_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `nnom_model_t *` | Параметр исходного C-объявления. |
| `buf_prediction` | `int8_t *` | Параметр исходного C-объявления. |
| `label_num` | `size_t` | Параметр исходного C-объявления. |
| `top_k_size` | `size_t` | Параметр исходного C-объявления. |

```c
nnom_predict_t * prediction_create ( nnom_model_t * m , int8_t * buf_prediction , size_t label_num , size_t top_k_size )
```

создать модель входных данных прогнозирования, pointer buf на выходные данные softwmax (временно, это можно извлечь из модели), размер выходных данных softmax (количество меток), верхний k, который необходимо записать.

**Native result:** `nnom_predict_t *`.

**Форма вызова:**

```lm2
ml\nnom\prediction_create(m := input_m; buf_prediction := input_buf_prediction; label_num := input_label_num; top_k_size := input_top_k_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_utils.c:60](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L60) · [nnom_utils.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L47) · [nnom_utils.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L51)


<a id="method-capi_212adfbffe9e46c0"></a>
## `prediction_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pre` | `nnom_predict_t *` | Параметр исходного C-объявления. |

```c
void prediction_delete ( nnom_predict_t * pre )
```

освободить все ресурсы

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\prediction_delete(pre := input_pre)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_utils.h:63](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L63) · [nnom_utils.h:64](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L64)


<a id="method-capi_3089477e869b9d37"></a>
## `prediction_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pre` | `nnom_predict_t *` | Параметр исходного C-объявления. |

```c
void prediction_end ( nnom_predict_t * pre )
```

отметить завершение прогноза

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\prediction_end(pre := input_pre)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_utils.h:60](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L60) · [nnom_utils.h:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L61)


<a id="method-capi_184b12dbf19edc84"></a>
## `prediction_matrix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pre` | `nnom_predict_t *` | Параметр исходного C-объявления. |

```c
void prediction_matrix ( nnom_predict_t * pre )
```

распечатать матрицу

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\prediction_matrix(pre := input_pre)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_utils.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L66) · [nnom_utils.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L67)


<a id="method-capi_9d79686e9c412ecd"></a>
## `prediction_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pre` | `nnom_predict_t *` | Параметр исходного C-объявления. |
| `true_label` | `uint32_t` | Параметр исходного C-объявления. |
| `predict_label` | `uint32_t *` | Параметр исходного C-объявления. |
| `prob` | `float *` | Параметр исходного C-объявления. |

```c
nnom_status_t prediction_run ( nnom_predict_t * pre , uint32_t true_label , uint32_t * predict_label , float * prob )
```

после того, как новые данные установлены во входных данных канала для прогнозирования, введите текущую метку (диапазон от 0 до общего количества меток -1) (текущие входные данные должны быть установлены пользователем вручную во input buffer модели.)

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\prediction_run(pre := input_pre; true_label := input_true_label; predict_label := input_predict_label; prob := input_prob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_utils.c:84](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L84) · [nnom_utils.h:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L58)


<a id="method-capi_046bd9d5bc5d9112"></a>
## `prediction_summary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pre` | `nnom_predict_t *` | Параметр исходного C-объявления. |

```c
void prediction_summary ( nnom_predict_t * pre )
```

эта function предназначена для печати сводки

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\prediction_summary(pre := input_pre)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_utils.c:226](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L226) · [nnom_utils.h:72](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L72) · [nnom_utils.h:73](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L73)


<a id="method-capi_ab902d08ea3043b2"></a>
## `prediction_top_k`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pre` | `nnom_predict_t *` | Параметр исходного C-объявления. |

```c
void prediction_top_k ( nnom_predict_t * pre )
```

распечатать топ-к

топ-к

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\prediction_top_k(pre := input_pre)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_utils.c:208](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L208) · [nnom_utils.h:69](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L69) · [nnom_utils.h:70](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L70)


<a id="method-capi_520f62a5e1aca955"></a>
## `reshape_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t reshape_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\reshape_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_reshape.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c71e432e90c94d8a"></a>
## `reshape_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t reshape_free ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [nnom_reshape.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee4259afcffc6d5c"></a>
## `reshape_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t reshape_run ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\reshape_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_reshape.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L44) · [nnom_reshape.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L45)


<a id="method-capi_be97084b8b6e6f7e"></a>
## `reshape_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_reshape_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * reshape_s ( const nnom_reshape_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\reshape_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_reshape.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L49) · [nnom_reshape.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L50)


<a id="method-capi_5fe943347f07293d"></a>
## `rnn_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t rnn_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\rnn_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_rnn.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5db5e62420f1d8c5"></a>
## `rnn_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t rnn_free ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\rnn_free(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_rnn.h:79](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a63beb3031bf751"></a>
## `rnn_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t rnn_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\rnn_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_rnn.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3f3e7ecf1eef7dd3"></a>
## `rnn_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cell` | `nnom_rnn_cell_t *` | Параметр исходного C-объявления. |
| `config` | `const nnom_rnn_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * rnn_s ( nnom_rnn_cell_t * cell , const nnom_rnn_config_t * config )
```

слой рнн

RNN

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\rnn_s(cell := input_cell; config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_rnn.c:26](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_rnn.c#L26) · [nnom_rnn.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L74) · [nnom_rnn.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L75)


<a id="method-capi_faa7662c5e79e3f4"></a>
## `sequencial_compile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `nnom_model_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t sequencial_compile ( nnom_model_t * m )
```

скомпилировать как последовательную модель

Это упрощенный API для компиляции моделей с последовательной моделью, только для этого не требуются определенные слои ввода/вывода.

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\sequencial_compile(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom.c:997](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L997) · [nnom.h:393](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L393) · [nnom.h:394](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L394)


<a id="method-capi_273b1942fcbf1f15"></a>
## `shape`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `size_t` | Параметр исходного C-объявления. |
| `w` | `size_t` | Параметр исходного C-объявления. |
| `c` | `size_t` | Параметр исходного C-объявления. |

```c
nnom_3d_shape_t shape ( size_t h , size_t w , size_t c )
```

недвижимость

**Native result:** `nnom_3d_shape_t`.

**Форма вызова:**

```lm2
ml\nnom\shape(h := input_h; w := input_w; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L27) · [nnom_layers.h:28](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L28)


<a id="method-capi_dc6db9b05e593795"></a>
## `shape_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `nnom_3d_shape_t *` | Параметр исходного C-объявления. |

```c
size_t shape_size ( nnom_3d_shape_t * s )
```

nnom_qformat_t qformat(int8_t m, int8_t n);

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ml\nnom\shape_size(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L33) · [nnom_layers.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L34)


<a id="method-capi_7fcc9a41c9868f98"></a>
## `simple_cell_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cell` | `nnom_rnn_cell_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t simple_cell_build ( nnom_rnn_cell_t * cell )
```

buffer состояния и форма вычислительного buffer ячейки

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\simple_cell_build(cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_simple_cell.c:62](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L62) · [nnom_simple_cell.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L78)


<a id="method-capi_b71ac992b3b2e8f9"></a>
## `simple_cell_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cell` | `nnom_rnn_cell_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t simple_cell_free ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\simple_cell_free(cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_simple_cell.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc6075cbe9470eea"></a>
## `simple_cell_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cell` | `nnom_rnn_cell_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t simple_cell_run ( nnom_rnn_cell_t * cell )
```

def call(self, inputs,states,training=None): prev_output =states[0], если гнездо.is_sequence(states) else

h = K.dot(входные данные, self.kernel) h = K.bias_add(h, self.bias)

h2 = K.dot(prev_output, self.recurrent_kernel) вывод = h + H2 вывод = self.activation(выход)

new_state = [вывод], если гнездо.is_sequence(составляет) иначе вывод, возврат вывода, new_state

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\simple_cell_run(cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_simple_cell.c:100](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L100) · [nnom_simple_cell.h:79](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L79)


<a id="method-capi_a159e879889e6ce9"></a>
## `simple_cell_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_simple_cell_config_t *` | Параметр исходного C-объявления. |

```c
nnom_rnn_cell_t * simple_cell_s ( const nnom_simple_cell_config_t * config )
```

Ячейки RNN Форма ввода RNN: (пакет, метка времени, объект), где пакет всегда имеет вид 1.

SimpleCell

Простой блок RNN = форма вывода, type активации

**Native result:** `nnom_rnn_cell_t *`.

**Форма вызова:**

```lm2
ml\nnom\simple_cell_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_simple_cell.c:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L27) · [nnom_simple_cell.h:71](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L71) · [nnom_simple_cell.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L75)


<a id="method-capi_8769ba6aa8761aae"></a>
## `softmax_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t softmax_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\softmax_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_softmax.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a726d091757f257c"></a>
## `softmax_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t softmax_run ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\softmax_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_softmax.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L35) · [nnom_softmax.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L36)


<a id="method-capi_894971cd637f7729"></a>
## `softmax_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_softmax_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * softmax_s ( const nnom_softmax_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\softmax_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_softmax.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L39) · [nnom_softmax.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L40)


<a id="method-capi_6eac59a1f4032499"></a>
## `stride`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `size_t` | Параметр исходного C-объявления. |
| `w` | `size_t` | Параметр исходного C-объявления. |

```c
nnom_3d_shape_t stride ( size_t h , size_t w )
```

**Native result:** `nnom_3d_shape_t`.

**Форма вызова:**

```lm2
ml\nnom\stride(h := input_h; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_layers.h:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_554a1cd4c69ddf83"></a>
## `sub_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t sub_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\sub_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_matrix.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a134d4333d7a7cac"></a>
## `sub_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_matrix_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * sub_s ( const nnom_matrix_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\sub_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_matrix.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d48fceb1a8b718ef"></a>
## `sumpool_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t sumpool_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\sumpool_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_sumpool.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L34) · [nnom_sumpool.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L35)


<a id="method-capi_fdc32026d48dbc88"></a>
## `sumpool_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t sumpool_run ( nnom_layer_t * layer )
```

объединение сумм, format Q с динамическим изменением, должен использоваться на последнем уровне перед softmax в текущей версии

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\sumpool_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_sumpool.c:72](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_sumpool.c#L72) · [nnom_sumpool.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L36)


<a id="method-capi_9ef586fe6bf43d25"></a>
## `sumpool_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_pool_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * sumpool_s ( const nnom_pool_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\sumpool_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_sumpool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L38) · [nnom_sumpool.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L39)


<a id="method-capi_ab0516d24f265c71"></a>
## `tensor_chw2hwc_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `des` | `nnom_tensor_t *` | Параметр исходного C-объявления. |
| `src` | `nnom_tensor_t *` | Параметр исходного C-объявления. |

```c
void tensor_chw2hwc_q7 ( nnom_tensor_t * des , nnom_tensor_t * src )
```

изменить format с CHW на HWC форму данных, входные данные, выходные данные

поддерживает только format изменения 3D-тензора с CHW на HWC

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\tensor_chw2hwc_q7(des := input_des; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.c:181](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L181) · [nnom_tensor.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L42) · [nnom_tensor.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L44)


<a id="method-capi_b0639746a6f726cf"></a>
## `tensor_cpy_attr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `des` | `nnom_tensor_t *` | Параметр исходного C-объявления. |
| `src` | `nnom_tensor_t *` | Параметр исходного C-объявления. |

```c
nnom_tensor_t * tensor_cpy_attr ( nnom_tensor_t * des , nnom_tensor_t * src )
```

перед этим этот method копирует атрибуты тензора в новый тензор, для src и des tensor уже должны быть установлены QTYPE и NUM_OF_DIM. Обратите внимание: тензоры должны иметь одинаковую длину. этот method не копирует данные pointer memory (мы назначим memory позже после сборки)

**Native result:** `nnom_tensor_t *`.

**Форма вызова:**

```lm2
ml\nnom\tensor_cpy_attr(des := input_des; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.c:134](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L134) · [nnom_tensor.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L32)


<a id="method-capi_fb33e38e53a95107"></a>
## `tensor_get_num_channel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `nnom_tensor_t *` | Параметр исходного C-объявления. |

```c
size_t tensor_get_num_channel ( nnom_tensor_t * t )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ml\nnom\tensor_get_num_channel(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c3cc09a99052b75"></a>
## `tensor_hwc2chw_q7`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `des` | `nnom_tensor_t *` | Параметр исходного C-объявления. |
| `src` | `nnom_tensor_t *` | Параметр исходного C-объявления. |

```c
void tensor_hwc2chw_q7 ( nnom_tensor_t * des , nnom_tensor_t * src )
```

поддерживает только format изменения 3D-тензора с CHW на HWC форму данных, входные данные, выходные данные

изменить format с CHW на HWC форму данных, входные данные, выходные данные

**Native result:** `void`.

**Форма вызова:**

```lm2
ml\nnom\tensor_hwc2chw_q7(des := input_des; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.c:160](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L160) · [nnom_tensor.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L37) · [nnom_tensor.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L40)


<a id="method-capi_4038f098f9a3f9d1"></a>
## `tensor_set_attr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `nnom_tensor_t *` | Параметр исходного C-объявления. |
| `dec_bit` | `nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `offset` | `nnom_qformat_param_t *` | Параметр исходного C-объявления. |
| `dim` | `nnom_shape_data_t *` | Параметр исходного C-объявления. |
| `num_dim` | `uint32_t` | Параметр исходного C-объявления. |
| `bitwidth` | `uint8_t` | Параметр исходного C-объявления. |

```c
nnom_tensor_t * tensor_set_attr ( nnom_tensor_t * t , nnom_qformat_param_t * dec_bit , nnom_qformat_param_t * offset , nnom_shape_data_t * dim , uint32_t num_dim , uint8_t bitwidth )
```

установить тензор по pointer для тензора с квантованным type NNOM_QTYPE_PER_AXIS

**Native result:** `nnom_tensor_t *`.

**Форма вызова:**

```lm2
ml\nnom\tensor_set_attr(t := input_t; dec_bit := input_dec_bit; offset := input_offset; dim := input_dim; num_dim := input_num_dim; bitwidth := input_bitwidth)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.c:109](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L109) · [nnom_tensor.h:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L30)


<a id="method-capi_de13283095be87dd"></a>
## `tensor_set_attr_v`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `nnom_tensor_t *` | Параметр исходного C-объявления. |
| `dec_bit` | `nnom_qformat_param_t` | Параметр исходного C-объявления. |
| `offset` | `nnom_qformat_param_t` | Параметр исходного C-объявления. |
| `dim` | `nnom_shape_data_t *` | Параметр исходного C-объявления. |
| `num_dim` | `uint32_t` | Параметр исходного C-объявления. |
| `bitwidth` | `uint8_t` | Параметр исходного C-объявления. |

```c
nnom_tensor_t * tensor_set_attr_v ( nnom_tensor_t * t , nnom_qformat_param_t dec_bit , nnom_qformat_param_t offset , nnom_shape_data_t * dim , uint32_t num_dim , uint8_t bitwidth )
```

установить тензор по значению для тензора с квантованным type NNOM_QTYPE_PER_TENSOR

**Native result:** `nnom_tensor_t *`.

**Форма вызова:**

```lm2
ml\nnom\tensor_set_attr_v(t := input_t; dec_bit := input_dec_bit; offset := input_offset; dim := input_dim; num_dim := input_num_dim; bitwidth := input_bitwidth)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.c:91](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L91) · [nnom_tensor.h:26](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L26) · [nnom_tensor.h:28](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L28)


<a id="method-capi_5cf3220627d37216"></a>
## `tensor_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `nnom_tensor_t *` | Параметр исходного C-объявления. |

```c
size_t tensor_size ( nnom_tensor_t * t )
```

размер тензора

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ml\nnom\tensor_size(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.c:21](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L21) · [nnom_tensor.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L34)


<a id="method-capi_79ed823b5f4e47dd"></a>
## `tensor_size_byte`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `nnom_tensor_t *` | Параметр исходного C-объявления. |

```c
size_t tensor_size_byte ( nnom_tensor_t * t )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
ml\nnom\tensor_size_byte(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_tensor.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1046bf3cd132517e"></a>
## `upsample_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t upsample_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\upsample_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_upsample.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L46) · [nnom_upsample.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L47)


<a id="method-capi_43c8894fda28ba9b"></a>
## `upsample_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t upsample_run ( nnom_layer_t * layer )
```

выборка, или так называемая развязка

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\upsample_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_upsample.c:87](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_upsample.c#L87) · [nnom_upsample.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L48)


<a id="method-capi_c07555b84e2f3e15"></a>
## `upsample_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_upsample_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * upsample_s ( const nnom_upsample_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\upsample_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_upsample.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L42) · [nnom_upsample.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L43)


<a id="method-capi_d461d5fe332ab85e"></a>
## `zero_padding_build`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t zero_padding_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\zero_padding_build(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_zero_padding.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L46) · [nnom_zero_padding.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L47)


<a id="method-capi_aef3c1c3d0d1164b"></a>
## `zero_padding_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer` | `nnom_layer_t *` | Параметр исходного C-объявления. |

```c
nnom_status_t zero_padding_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Форма вызова:**

```lm2
ml\nnom\zero_padding_run(layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_zero_padding.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f33310a0587c26f"></a>
## `zeropadding_s`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const nnom_zero_padding_config_t *` | Параметр исходного C-объявления. |

```c
nnom_layer_t * zeropadding_s ( const nnom_zero_padding_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Форма вызова:**

```lm2
ml\nnom\zeropadding_s(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nnom_zero_padding.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L42) · [nnom_zero_padding.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L43)
