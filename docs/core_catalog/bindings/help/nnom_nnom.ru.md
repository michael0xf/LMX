# nnom:nnom — справка по методам

Закреплённая версия исходников: `0.4.3 API, pinned post-release snapshot 2024-04-08`. Лицензия: Apache-2.0.

<a id="example"></a>
## Пример на LMX · `shape_size`

Форма тензора задаёт высоту 2, ширину 3 и четыре канала. Сколько чисел нужно для всех пикселей?

```lm2
ImageElements:
    @ml\nnom\nnom_3d_shape_t: shape
    return: size_t
    run:
        return: ml\nnom\shape_size(shape)
```

Произведение 2 × 3 × 4 даёт 24 элемента. Для размера в байтах нужно учесть ещё и размер одного числа.

[`shape_size`](#method-capi_dc6db9b05e593795)

## Практические примеры

- [Квантованный слой и ReLU](#scenario-more_science_quantized_dense_relu)

## Примеры вызовов

[`Concat`](#worked-capi_cd38bc96115c1273) · [`act_get_dec_bit`](#worked-capi_3a6ee1d1e020d8f3) · [`activation_free`](#worked-capi_b56458dbcd3aa42c) · [`add_s`](#worked-capi_198fe1634901afc1)

[`check_model_version`](#worked-capi_b59815fbe3f89038) · [`conv2d_free`](#worked-capi_ca165b49f3865489) · [`conv2d_s`](#worked-capi_0d261bbe71c3ffac) · [`conv_output_length`](#worked-capi_032f6e5c78f77aff)

[`dense_free`](#worked-capi_20b4e6c59593f34b) · [`gru_cell_s`](#worked-capi_2b8e9b65e34516af) · [`local_up_sampling_q7_HWC`](#worked-capi_681bd15372495969) · [`nnom_io_length`](#worked-capi_7a49946b58b65c95)

[`shape`](#worked-capi_273b1942fcbf1f15) · [`softmax_s`](#worked-capi_894971cd637f7729) · [`stride`](#worked-capi_6eac59a1f4032499) · [`tensor_size`](#worked-capi_5cf3220627d37216)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_57e713cb0d2363b0"></a>
## `Activation`

Активация

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `act` | `@nnom_activation_t` | Объект активации с функцией выполнения, ссылкой на тензор и видом активации. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Activation ( nnom_activation_t * act )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Activation`](../ml.lm2#L6749):**

```lm2
ml\nnom\Activation(input_act)
```

**Реализация C:** [nnom_activation.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-30)

Источник: [nnom_layers.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-90) · [Адаптер LMX: ml.lm2:6742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6742) · [nnom_activation.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-73) · [Адаптер LMX: ml.lm2:6742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6742)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:73 (nnom: Activation)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-73) · [Адаптер LMX: ml.lm2:6742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6742)


<a id="method-capi_bd3ce125abd069a8"></a>
## `Add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oshift` | `int16_t` | Битовый сдвиг для переквантования выхода арифметического слоя. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Add ( int16_t oshift )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Add`](../ml.lm2#L4056):**

```lm2
ml\nnom\Add(input_oshift)
```

**Реализация C:** [nnom_matrix.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-54)

Источник: [nnom_matrix.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-55) · [Адаптер LMX: ml.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4051)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_96aa3375eee406f5"></a>
## `AdvReLU`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alpha` | `float` | Наклон ветви выпрямителя для отрицательных входов. † |
| `max` | `float` | Верхний предел отсечения выхода выпрямителя. † |
| `threshold` | `float` | Входной порог, разделяющий ветви выпрямителя. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * AdvReLU ( float alpha , float max , float threshold )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`AdvReLU`](../ml.lm2#L4015):**

```lm2
ml\nnom\AdvReLU(input_alpha input_max input_threshold)
```

**Реализация C:** [nnom_activation.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-87)

Источник: [nnom_activation.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-76) · [Адаптер LMX: ml.lm2:4006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4006)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:76 (nnom: AdvReLU)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-76) · [Адаптер LMX: ml.lm2:4006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4006)


<a id="method-capi_f4a4d356e5c989d2"></a>
## `AvgPool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `s` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `pad_type` | `nnom_padding_t` | Политика дополнения, например SAME или VALID, для пространственных размеров выхода. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * AvgPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`AvgPool`](../ml.lm2#L4250):**

```lm2
ml\nnom\AvgPool(input_k input_s input_pad_type)
```

**Реализация C:** [nnom_avgpool.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-52)

Источник: [nnom_avgpool.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:4241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4241)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_879a6f3c3a9ac4b5"></a>
## `BaseLayer`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * BaseLayer ( void )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`BaseLayer`](../ml.lm2#L6406):**

```lm2
ml\nnom\BaseLayer()
```

**Реализация C:** [nnom_baselayer.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-32)

Источник: [nnom_baselayer.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_cd38bc96115c1273"></a>
## `Concat`

Для method concate требуется более одного входного модуля. дополнительный вход будет выделен в model.merge()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `axis` | `int8_t` | Измерение тензора, вдоль которого объединяются входные тензоры. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Concat ( int8_t axis )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Concat`](../ml.lm2#L4116):**

```lm2
ml\nnom\Concat(input_axis)
```

<a id="worked-capi_cd38bc96115c1273"></a>
**Пример на LMX · `Concat`**

Сохраним адрес, возвращённый `Concat`, и проверим его перед обращением к данным.

```lm2
@ml\nnom\nnom_layer_t: address := ml\nnom\Concat(axis)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [nnom_concat.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-32)

Источник: [nnom_concat.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-30) · [nnom_concat.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:4110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4110)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d1bac98886729aeb"></a>
## `Conv2D`

-- NN Конструкторы -- conv2d

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filters` | `uint32_t` | Число выходных фильтров и каналов свёртки. † |
| `k` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `s` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `d` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `pad_type` | `nnom_padding_t` | Политика дополнения, например SAME или VALID, для пространственных размеров выхода. † |
| `w` | `const: @nnom_weight_t` | Дескриптор квантованных весов с указателем данных и масштабным сдвигом. † |
| `b` | `const: @nnom_bias_t` | Дескриптор квантованного смещения с указателем данных и масштабным сдвигом. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Conv2D ( uint32_t filters , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Conv2D`](../ml.lm2#L5927):**

```lm2
ml\nnom\Conv2D(input_filters input_k input_s input_d input_pad_type input_w input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Множитель Conv2D (выходной/входной канал), форма ядра, форма stride, структура веса, структура смещения

</details>

**Реализация C:** [nnom_conv2d.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-108)

Источник: [nnom_conv2d.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-105) · [nnom_layers.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-105) · [Адаптер LMX: ml.lm2:5909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5909) · [nnom_conv2d.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-76) · [Адаптер LMX: ml.lm2:5909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5909)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d017fa14440f2d0e"></a>
## `Conv2DTrans`

deconv2d

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filters` | `uint32_t` | Число выходных фильтров и каналов свёртки. † |
| `k` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `s` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `d` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `pad_type` | `nnom_padding_t` | Политика дополнения, например SAME или VALID, для пространственных размеров выхода. † |
| `w` | `const: @nnom_weight_t` | Дескриптор квантованных весов с указателем данных и масштабным сдвигом. † |
| `b` | `const: @nnom_bias_t` | Дескриптор квантованного смещения с указателем данных и масштабным сдвигом. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Conv2DTrans ( uint32_t filters , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Conv2DTrans`](../ml.lm2#L5939):**

```lm2
ml\nnom\Conv2DTrans(input_filters input_k input_s input_d input_pad_type input_w input_b)
```

**Реализация C:** [nnom_conv2d_trans.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-36)

Источник: [nnom_layers.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-110) · [Адаптер LMX: ml.lm2:5909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5909) · [nnom_conv2d_trans.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-45) · [Адаптер LMX: ml.lm2:5909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5909)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_774afaf17e7441c2"></a>
## `Cropping`

Слой обрезки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pad` | `nnom_border_t` | Размеры удаляемых верхней, нижней, левой и правой границ входа. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Cropping ( nnom_border_t pad )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Cropping`](../ml.lm2#L6072):**

```lm2
ml\nnom\Cropping(input_pad)
```

**Реализация C:** [nnom_cropping.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-31)

Источник: [nnom_cropping.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-30) · [nnom_cropping.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:6066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6066)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_84f445aaa4dd0370"></a>
## `DW_Conv2D`

depthwise_convolution

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `multiplier` | `uint32_t` | Число выходных фильтров глубинной свёртки на один входной канал. † |
| `k` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `s` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `d` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `pad_type` | `nnom_padding_t` | Политика дополнения, например SAME или VALID, для пространственных размеров выхода. † |
| `w` | `const: @nnom_weight_t` | Дескриптор квантованных весов с указателем данных и масштабным сдвигом. † |
| `b` | `const: @nnom_bias_t` | Дескриптор квантованного смещения с указателем данных и масштабным сдвигом. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * DW_Conv2D ( uint32_t multiplier , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`DW_Conv2D`](../ml.lm2#L5961):**

```lm2
ml\nnom\DW_Conv2D(input_multiplier input_k input_s input_d input_pad_type input_w input_b)
```

**Реализация C:** [nnom_dw_conv2d.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-40)

Источник: [nnom_layers.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-114) · [Адаптер LMX: ml.lm2:5943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5943) · [nnom_dw_conv2d.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:5943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5943)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b5a683238367e985"></a>
## `Dense`

полностью связный, плотный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output_unit` | `size_t` | Число выходных элементов полносвязного слоя. † |
| `w` | `const: @nnom_weight_t` | Дескриптор квантованных весов с указателем данных и масштабным сдвигом. † |
| `b` | `const: @nnom_bias_t` | Дескриптор квантованного смещения с указателем данных и масштабным сдвигом. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Dense ( size_t output_unit , const nnom_weight_t * w , const nnom_bias_t * b )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Dense`](../ml.lm2#L5891):**

```lm2
ml\nnom\Dense(input_output_unit input_w input_b)
```

**Реализация C:** [nnom_dense.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-72)

Источник: [nnom_layers.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-118) · [Адаптер LMX: ml.lm2:5881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5881) · [nnom_dense.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-57) · [Адаптер LMX: ml.lm2:5881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5881)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_51337c7719d132d8"></a>
## `Flatten`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Flatten ( void )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Flatten`](../ml.lm2#L6411):**

```lm2
ml\nnom\Flatten()
```

**Реализация C:** [nnom_flatten.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-30)

Источник: [nnom_flatten.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_52283d103261f5b5"></a>
## `GlobalAvgPool`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * GlobalAvgPool ( void )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`GlobalAvgPool`](../ml.lm2#L6416):**

```lm2
ml\nnom\GlobalAvgPool()
```

**Реализация C:** [nnom_global_pool.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-72)

Источник: [nnom_global_pool.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_e7bdd389c54ea719"></a>
## `GlobalMaxPool`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * GlobalMaxPool ( void )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`GlobalMaxPool`](../ml.lm2#L6421):**

```lm2
ml\nnom\GlobalMaxPool()
```

**Реализация C:** [nnom_global_pool.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-56)

Источник: [nnom_global_pool.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-45) · [Адаптер LMX: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_f5a472fcb20d0c81"></a>
## `GlobalSumPool`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * GlobalSumPool ( void )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`GlobalSumPool`](../ml.lm2#L6426):**

```lm2
ml\nnom\GlobalSumPool()
```

**Реализация C:** [nnom_global_pool.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-89)

Источник: [nnom_global_pool.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b3305d4318f040dc"></a>
## `Input`

API слоев ****** (сводка по файлам каждого отдельного слоя)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_shape` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `p_buf` | `@` | Буфер приложения с входными значениями тензора модели. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Input ( nnom_3d_shape_t input_shape , void * p_buf )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Input`](../ml.lm2#L4278):**

```lm2
ml\nnom\Input(input_input_shape input_p_buf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

ввод/вывод

</details>

**Реализация C:** [nnom_input.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-73)

Источник: [nnom_layers.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-70) · [Адаптер LMX: ml.lm2:4270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4270) · [nnom_input.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-50) · [Адаптер LMX: ml.lm2:4270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4270)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_777da4b86c1089c7"></a>
## `Lambda`

Лямбда-слои

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `run` | `Lambda_run_callback` | Обязательный run method. |
| `build` | `Lambda_build_callback` | Необязательный callback; при NULL вызывается default_build(). |
| `free` | `Lambda_free_callback` | Callback необязателен, если resources освобождать не требуется; допускается NULL. |
| `parameters` | `@` | Заданный приложением блок параметров, сохраняемый в пользовательском слое для его обработчиков. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Lambda ( nnom_status_t ( * run ) ( nnom_layer_t * ) , nnom_status_t ( * build ) ( nnom_layer_t * ) , nnom_status_t ( * free ) ( nnom_layer_t * ) , void * parameters )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Lambda`](../ml.lm2#L4134):**

```lm2
ml\nnom\Lambda(input_run input_build input_free input_parameters)
```

<details>
<summary>Подробности из документации библиотеки</summary>

TODO: расширено до нескольких слоев IO.

</details>

**Реализация C:** [nnom_lambda.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=ru#line-35)

Источник: [nnom_lambda.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=ru#line-34) · [nnom_layers.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-122) · [Адаптер LMX: ml.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4121) · [nnom_layers.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-123) · [Адаптер LMX: ml.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4121) · [nnom_layers.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-124) · [Адаптер LMX: ml.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4121) · [nnom_layers.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-125) · [Адаптер LMX: ml.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4121) · [nnom_layers.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-123) · [Адаптер LMX: ml.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4121)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_f0c6fb462b668c3f"></a>
## `LeakyReLU`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alpha` | `float` | Наклон ветви выпрямителя для отрицательных входов. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * LeakyReLU ( float alpha )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`LeakyReLU`](../ml.lm2#L4033):**

```lm2
ml\nnom\LeakyReLU(input_alpha)
```

**Реализация C:** [nnom_activation.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-76)

Источник: [nnom_activation.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-75) · [Адаптер LMX: ml.lm2:4028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4028)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:75 (nnom: LeakyReLU)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-75) · [Адаптер LMX: ml.lm2:4028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4028)


<a id="method-capi_e883d751f3e36176"></a>
## `MaxPool`

Объединение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `s` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `pad_type` | `nnom_padding_t` | Политика дополнения, например SAME или VALID, для пространственных размеров выхода. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * MaxPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`MaxPool`](../ml.lm2#L4258):**

```lm2
ml\nnom\MaxPool(input_k input_s input_pad_type)
```

**Реализация C:** [nnom_maxpool.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-50)

Источник: [nnom_layers.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:4241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4241) · [nnom_maxpool.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-57) · [Адаптер LMX: ml.lm2:4241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4241)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_74ff5ca3067b0c2e"></a>
## `Mult`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oshift` | `int16_t` | Битовый сдвиг для переквантования выхода арифметического слоя. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Mult ( int16_t oshift )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Mult`](../ml.lm2#L4061):**

```lm2
ml\nnom\Mult(input_oshift)
```

**Реализация C:** [nnom_matrix.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-78)

Источник: [nnom_matrix.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-57) · [Адаптер LMX: ml.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4051)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_7b968485d5f1165c"></a>
## `Output`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output_shape` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `p_buf` | `@` | Буфер приложения для выходных значений тензора модели. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Output ( nnom_3d_shape_t output_shape , void * p_buf )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Output`](../ml.lm2#L4289):**

```lm2
ml\nnom\Output(input_output_shape input_p_buf)
```

**Реализация C:** [nnom_output.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-37)

Источник: [nnom_output.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:4282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4282)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_81822521dc0bb300"></a>
## `ReLU`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * ReLU ( void )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`ReLU`](../ml.lm2#L6431):**

```lm2
ml\nnom\ReLU()
```

**Реализация C:** [nnom_activation.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-65)

Источник: [nnom_activation.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-74) · [Адаптер LMX: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:74 (nnom: ReLU)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-74) · [Адаптер LMX: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)


<a id="method-capi_631bb4434c300d55"></a>
## `Sigmoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Число дробных битов квантованного входного формата активации. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Sigmoid ( int32_t dec_bit )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Sigmoid`](../ml.lm2#L4100):**

```lm2
ml\nnom\Sigmoid(input_dec_bit)
```

**Реализация C:** [nnom_activation.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-98)

Источник: [nnom_activation.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4095)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:77 (nnom: Sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4095)


<a id="method-capi_46c5bc5403c19c25"></a>
## `Softmax`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Softmax ( void )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Softmax`](../ml.lm2#L6436):**

```lm2
ml\nnom\Softmax()
```

**Реализация C:** [nnom_softmax.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-35)

Источник: [nnom_softmax.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-41) · [Адаптер LMX: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_462830a70a9a29d8"></a>
## `Sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oshift` | `int16_t` | Битовый сдвиг для переквантования выхода арифметического слоя. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * Sub ( int16_t oshift )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`Sub`](../ml.lm2#L4066):**

```lm2
ml\nnom\Sub(input_oshift)
```

**Реализация C:** [nnom_matrix.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-66)

Источник: [nnom_matrix.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-56) · [Адаптер LMX: ml.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4051)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_65ea572fc88567fb"></a>
## `SumPool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `s` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `pad_type` | `nnom_padding_t` | Политика дополнения, например SAME или VALID, для пространственных размеров выхода. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * SumPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`SumPool`](../ml.lm2#L4265):**

```lm2
ml\nnom\SumPool(input_k input_s input_pad_type)
```

**Реализация C:** [nnom_sumpool.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-46)

Источник: [nnom_sumpool.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:4241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4241)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_af9166d408ecf37e"></a>
## `TanH`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Число дробных битов квантованного входного формата активации. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * TanH ( int32_t dec_bit )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`TanH`](../ml.lm2#L4105):**

```lm2
ml\nnom\TanH(input_dec_bit)
```

**Реализация C:** [nnom_activation.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-109)

Источник: [nnom_activation.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-78) · [Адаптер LMX: ml.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4095)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:78 (nnom: TanH)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-78) · [Адаптер LMX: ml.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4095)


<a id="method-capi_26eaaf041b5be505"></a>
## `UpSample`

отступы, обрезка, повышение разрешения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kernel` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * UpSample ( nnom_3d_shape_t kernel )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`UpSample`](../ml.lm2#L6021):**

```lm2
ml\nnom\UpSample(input_kernel)
```

<details>
<summary>Подробности из документации библиотеки</summary>

верхний слой выборки

</details>

**Реализация C:** [nnom_upsample.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-31)

Источник: [nnom_upsample.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-30) · [nnom_layers.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-85) · [Адаптер LMX: ml.lm2:6015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6015) · [nnom_upsample.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:6015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6015)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_40274caf359f8e2e"></a>
## `ZeroPadding`

Нулевой слой заполнения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pad` | `nnom_border_t` | Размеры верхней, нижней, левой и правой границ, заполняемых нулями. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * ZeroPadding ( nnom_border_t pad )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`ZeroPadding`](../ml.lm2#L6078):**

```lm2
ml\nnom\ZeroPadding(input_pad)
```

**Реализация C:** [nnom_zero_padding.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-31)

Источник: [nnom_zero_padding.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-30) · [nnom_zero_padding.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:6066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6066)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ffc3592989af783c"></a>
## `act_adv_relu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `negative_slope` | `float` | Наклон ветви выпрямителя для отрицательных входов. † |
| `max` | `float` | Верхний предел отсечения выхода выпрямителя. † |
| `threshold` | `float` | Входной порог, разделяющий ветви выпрямителя. † |

**Тип результата LMX:** `@nnom_activation_t`.

```c
nnom_activation_t * act_adv_relu ( float negative_slope , float max , float threshold )
```

**Нативный результат:** `nnom_activation_t *`.

**Форма вызова [`act_adv_relu`](../ml.lm2#L4046):**

```lm2
ml\nnom\act_adv_relu(input_negative_slope input_max input_threshold)
```

**Реализация C:** [nnom_activation.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-301)

Источник: [nnom_activation.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4037)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:83 (nnom: act_adv_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4037)


<a id="method-capi_3df1ce437298ca0d"></a>
## `act_delete`

активация удаление

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `act` | `@nnom_activation_t` | Объект активации с функцией выполнения, ссылкой на тензор и видом активации. † |

```c
void act_delete ( nnom_activation_t * act )
```

**Нативный результат:** `void`.

**Форма вызова [`act_delete`](../ml.lm2#L6759):**

```lm2
ml\nnom\act_delete(input_act)
```

**Реализация C:** [nnom_activation.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-119)

Источник: [nnom_activation.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-65) · [Адаптер LMX: ml.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6753) · [nnom_activation.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-66) · [Адаптер LMX: ml.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6753)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:66 (nnom: act_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-66) · [Адаптер LMX: ml.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6753)


<a id="method-capi_3a6ee1d1e020d8f3"></a>
## `act_get_dec_bit`

утилиты

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `nnom_activation_type_t` | Вид активации для определения выходного формата квантования. † |
| `dec_bit` | `int32_t` | Число дробных битов квантованного входного формата активации. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t act_get_dec_bit ( nnom_activation_type_t type , int32_t dec_bit )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`act_get_dec_bit`](../ml.lm2#L4324):**

```lm2
ml\nnom\act_get_dec_bit(input_type input_dec_bit)
```

<a id="worked-capi_3a6ee1d1e020d8f3"></a>
**Пример на LMX · `act_get_dec_bit`**

Сверим ответ `act_get_dec_bit` с контрольным значением `expected` того же типа.

```lm2
int32_t: observed := ml\nnom\act_get_dec_bit(givenType dec_bit)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

вернуть десятичный bit, если активация изменит format q слоя.

</details>

**Реализация C:** [nnom_activation.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-364)

Источник: [nnom_activation.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-363) · [nnom_activation.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-89) · [Адаптер LMX: ml.lm2:4316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4316) · [nnom_activation.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-90) · [Адаптер LMX: ml.lm2:4316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4316)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:90 (nnom: act_get_dec_bit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-90) · [Адаптер LMX: ml.lm2:4316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4316)


<a id="method-capi_5779c65283fd1d8d"></a>
## `act_hard_sigmoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Число дробных битов квантованного входного формата активации. † |

**Тип результата LMX:** `@nnom_activation_t`.

```c
nnom_activation_t * act_hard_sigmoid ( int32_t dec_bit )
```

**Нативный результат:** `nnom_activation_t *`.

**Форма вызова [`act_hard_sigmoid`](../ml.lm2#L4076):**

```lm2
ml\nnom\act_hard_sigmoid(input_dec_bit)
```

**Реализация C:** [nnom_activation.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-351)

Источник: [nnom_activation.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-87) · [Адаптер LMX: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:87 (nnom: act_hard_sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-87) · [Адаптер LMX: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)


<a id="method-capi_e78f1ca0ec9f4899"></a>
## `act_hard_tanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Число дробных битов квантованного входного формата активации. † |

**Тип результата LMX:** `@nnom_activation_t`.

```c
nnom_activation_t * act_hard_tanh ( int32_t dec_bit )
```

**Нативный результат:** `nnom_activation_t *`.

**Форма вызова [`act_hard_tanh`](../ml.lm2#L4081):**

```lm2
ml\nnom\act_hard_tanh(input_dec_bit)
```

**Реализация C:** [nnom_activation.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-339)

Источник: [nnom_activation.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-86) · [Адаптер LMX: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:86 (nnom: act_hard_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-86) · [Адаптер LMX: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)


<a id="method-capi_070df2774fa92636"></a>
## `act_leaky_relu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alpha` | `float` | Наклон ветви выпрямителя для отрицательных входов. † |

**Тип результата LMX:** `@nnom_activation_t`.

```c
nnom_activation_t * act_leaky_relu ( float alpha )
```

**Нативный результат:** `nnom_activation_t *`.

**Форма вызова [`act_leaky_relu`](../ml.lm2#L4024):**

```lm2
ml\nnom\act_leaky_relu(input_alpha)
```

**Реализация C:** [nnom_activation.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-289)

Источник: [nnom_activation.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-82) · [Адаптер LMX: ml.lm2:4019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4019)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:82 (nnom: act_leaky_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-82) · [Адаптер LMX: ml.lm2:4019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4019)


<a id="method-capi_50ec4b260ac8d5fc"></a>
## `act_relu`

API активации Softmax не считается активацией в NNoM, Softmax находится на уровне API.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@nnom_activation_t`.

```c
nnom_activation_t * act_relu ( void )
```

**Нативный результат:** `nnom_activation_t *`.

**Форма вызова [`act_relu`](../ml.lm2#L6398):**

```lm2
ml\nnom\act_relu()
```

**Реализация C:** [nnom_activation.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-278)

Источник: [nnom_layers.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-180) · [Адаптер LMX: ml.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6392) · [nnom_activation.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-81) · [Адаптер LMX: ml.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6392)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:81 (nnom: act_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-81) · [Адаптер LMX: ml.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6392)


<a id="method-capi_a2a55bc5bae98281"></a>
## `act_sigmoid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Число дробных битов квантованного входного формата активации. † |

**Тип результата LMX:** `@nnom_activation_t`.

```c
nnom_activation_t * act_sigmoid ( int32_t dec_bit )
```

**Нативный результат:** `nnom_activation_t *`.

**Форма вызова [`act_sigmoid`](../ml.lm2#L4086):**

```lm2
ml\nnom\act_sigmoid(input_dec_bit)
```

**Реализация C:** [nnom_activation.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-327)

Источник: [nnom_activation.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-85) · [Адаптер LMX: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:85 (nnom: act_sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-85) · [Адаптер LMX: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)


<a id="method-capi_43e77e2491ef2a2c"></a>
## `act_tanh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec_bit` | `int32_t` | Число дробных битов квантованного входного формата активации. † |

**Тип результата LMX:** `@nnom_activation_t`.

```c
nnom_activation_t * act_tanh ( int32_t dec_bit )
```

**Нативный результат:** `nnom_activation_t *`.

**Форма вызова [`act_tanh`](../ml.lm2#L4091):**

```lm2
ml\nnom\act_tanh(input_dec_bit)
```

**Реализация C:** [nnom_activation.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-315)

Источник: [nnom_activation.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-84) · [Адаптер LMX: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:84 (nnom: act_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-84) · [Адаптер LMX: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)


<a id="method-capi_13f3e328c1d7bf1b"></a>
## `act_tensor_run`

прямой API на тензоре

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `act` | `@nnom_activation_t` | Объект активации с функцией выполнения, ссылкой на тензор и видом активации. † |
| `tensor` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t act_tensor_run ( nnom_activation_t * act , nnom_tensor_t * tensor )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`act_tensor_run`](../ml.lm2#L5395):**

```lm2
ml\nnom\act_tensor_run(input_act input_tensor)
```

<details>
<summary>Подробности из документации библиотеки</summary>

прямой API для запуска активации тензора

</details>

**Реализация C:** [nnom_activation.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-383)

Источник: [nnom_activation.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-382) · [nnom_activation.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-68) · [Адаптер LMX: ml.lm2:5386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5386) · [nnom_activation.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-69) · [Адаптер LMX: ml.lm2:5386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5386)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:69 (nnom: act_tensor_run)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-69) · [Адаптер LMX: ml.lm2:5386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5386)


<a id="method-capi_b56458dbcd3aa42c"></a>
## `activation_free`

активация принимает instance действия, который создается. поэтому он должен быть бесплатным при удалении активации. это callback в Layer->free

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t activation_free ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`activation_free`](../ml.lm2#L6804):**

```lm2
ml\nnom\activation_free(input_layer)
```

<a id="worked-capi_b56458dbcd3aa42c"></a>
**Пример на LMX · `activation_free`**

Вызовем `activation_free` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnom\nnom_status_t: observed := ml\nnom\activation_free(layer)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [nnom_activation.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-125)

Источник: [nnom_activation.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-123) · [nnom_activation.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-63) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:63 (nnom: activation_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-63) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)


<a id="method-capi_914f42324f2871c1"></a>
## `activation_run`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t activation_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`activation_run`](../ml.lm2#L6810):**

```lm2
ml\nnom\activation_run(input_layer)
```

**Реализация C:** [nnom_activation.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-132)

Источник: [nnom_activation.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-61) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_activation.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-62) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:62 (nnom: activation_run)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-62) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)


<a id="method-capi_cd9e5d4fa18598d3"></a>
## `add_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t add_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`add_run`](../ml.lm2#L6815):**

```lm2
ml\nnom\add_run(input_layer)
```

**Реализация C:** [nnom_matrix.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-145)

Источник: [nnom_matrix.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_198fe1634901afc1"></a>
## `add_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_matrix_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * add_s ( const nnom_matrix_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`add_s`](../ml.lm2#L6633):**

```lm2
ml\nnom\add_s(input_config)
```

<a id="worked-capi_198fe1634901afc1"></a>
**Пример на LMX · `add_s`**

Сохраним адрес, возвращённый `add_s`, и проверим его перед обращением к данным.

```lm2
@ml\nnom\nnom_layer_t: address := ml\nnom\add_s(config)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [nnom_matrix.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-30)

Источник: [nnom_matrix.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-51) · [Адаптер LMX: ml.lm2:6627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6627) · [nnom_matrix.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-52) · [Адаптер LMX: ml.lm2:6627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6627)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b315f5ec8287d934"></a>
## `avgpool_build`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t avgpool_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`avgpool_build`](../ml.lm2#L6820):**

```lm2
ml\nnom\avgpool_build(input_layer)
```

**Реализация C:** [nnom_avgpool.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-65)

Источник: [nnom_layers.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-143) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b4b6b3f2cea7c431"></a>
## `avgpool_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t avgpool_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`avgpool_run`](../ml.lm2#L6825):**

```lm2
ml\nnom\avgpool_run(input_layer)
```

**Реализация C:** [nnom_avgpool.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-82)

Источник: [nnom_avgpool.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a7f1d37a6e29cf51"></a>
## `avgpool_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_pool_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * avgpool_s ( const nnom_pool_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`avgpool_s`](../ml.lm2#L6654):**

```lm2
ml\nnom\avgpool_s(input_config)
```

**Реализация C:** [nnom_avgpool.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-27)

Источник: [nnom_avgpool.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648) · [nnom_avgpool.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-39) · [Адаптер LMX: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_700b76a322c16251"></a>
## `avgpooling_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t avgpooling_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова `avgpooling_build`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [nnom_avgpool.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-34) · [Описание LMX: nnom_nnom.lmx:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-118) · [nnom_avgpool.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-35) · [Описание LMX: nnom_nnom.lmx:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-118)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_85e99524301a214e"></a>
## `baselayer_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_layer_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * baselayer_s ( const nnom_layer_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`baselayer_s`](../ml.lm2#L6610):**

```lm2
ml\nnom\baselayer_s(input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

этот слой копирует входные данные на выходные

</details>

**Реализация C:** [nnom_baselayer.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-24)

Источник: [nnom_baselayer.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-22) · [nnom_baselayer.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6604) · [nnom_baselayer.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6604)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_0a0a3d75f0798008"></a>
## `border`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `top` | `size_t` | Размер верхней границы в пространственных элементах. † |
| `bottom` | `size_t` | Размер нижней границы в пространственных элементах. † |
| `left` | `size_t` | Размер левой границы в пространственных элементах. † |
| `right` | `size_t` | Размер правой границы в пространственных элементах. † |

**Тип результата LMX:** `nnom_border_t`.

```c
nnom_border_t border ( size_t top , size_t bottom , size_t left , size_t right )
```

**Нативный результат:** `nnom_border_t`.

**Форма вызова [`border`](../ml.lm2#L7315):**

```lm2
ml\nnom\border(input_top input_bottom input_left input_right)
```

**Реализация C:** [nnom_layers.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-49)

Источник: [nnom_layers.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-32) · [Адаптер LMX: ml.lm2:7304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7304)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b59815fbe3f89038"></a>
## `check_model_version`

проверить версию

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `model_version` | `ulong` | Версия сгенерированной модели для проверки соответствия среде исполнения. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t check_model_version ( unsigned long model_version )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`check_model_version`](../ml.lm2#L7326):**

```lm2
ml\nnom\check_model_version(input_model_version)
```

<a id="worked-capi_b59815fbe3f89038"></a>
**Пример на LMX · `check_model_version`**

Вызовем `check_model_version` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnom\nnom_status_t: observed := ml\nnom\check_model_version(model_version)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [nnom.c:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1091)

Источник: [nnom.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-401) · [Адаптер LMX: ml.lm2:7320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7320) · [nnom.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-402) · [Адаптер LMX: ml.lm2:7320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7320)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:402 (nnom: check_model_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-402) · [Адаптер LMX: ml.lm2:7320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7320)


<a id="method-capi_53abb74e81bf1a55"></a>
## `chw2hwc_q7`

(устарело) изменить format с CHW на HWC форму данных, входные данные, выходные данные

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shape` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `p_in` | `@q7_t` | Квантованный входной тензор в порядке канал–высота–ширина. † |
| `p_out` | `@q7_t` | Выходной тензор в порядке высота–ширина–канал. † |

```c
void chw2hwc_q7 ( nnom_3d_shape_t shape , q7_t * p_in , q7_t * p_out )
```

**Нативный результат:** `void`.

**Форма вызова [`chw2hwc_q7`](../ml.lm2#L4303):**

```lm2
ml\nnom\chw2hwc_q7(input_shape input_p_in input_p_out)
```

**Реализация C:** [nnom_tensor.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-228)

Источник: [nnom_tensor.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-225) · [nnom_tensor.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:4294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4294)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_4e8eafbeb45ef2ef"></a>
## `concat_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t concat_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`concat_build`](../ml.lm2#L6831):**

```lm2
ml\nnom\concat_build(input_layer)
```

**Реализация C:** [nnom_concat.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-66)

Источник: [nnom_concat.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_concat.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-43) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_3577cf86ce9b28dc"></a>
## `concat_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t concat_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`concat_run`](../ml.lm2#L6836):**

```lm2
ml\nnom\concat_run(input_layer)
```

**Реализация C:** [nnom_concat.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-149)

Источник: [nnom_concat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ad8643fc0145c62b"></a>
## `concat_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_concat_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * concat_s ( const nnom_concat_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`concat_s`](../ml.lm2#L6485):**

```lm2
ml\nnom\concat_s(input_config)
```

**Реализация C:** [nnom_concat.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-22)

Источник: [nnom_concat.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6479) · [nnom_concat.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:6479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6479)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_bc35a819feb51921"></a>
## `conv2d_build`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t conv2d_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`conv2d_build`](../ml.lm2#L6841):**

```lm2
ml\nnom\conv2d_build(input_layer)
```

**Реализация C:** [nnom_conv2d.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-196)

Источник: [nnom_conv2d.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-68) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ca165b49f3865489"></a>
## `conv2d_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t conv2d_free ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`conv2d_free`](../ml.lm2#L6846):**

```lm2
ml\nnom\conv2d_free(input_layer)
```

<a id="worked-capi_ca165b49f3865489"></a>
**Пример на LMX · `conv2d_free`**

Вызовем `conv2d_free` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnom\nnom_status_t: observed := ml\nnom\conv2d_free(layer)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [nnom_conv2d.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-237)

Источник: [nnom_conv2d.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-69) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a93424a245a88ca6"></a>
## `conv2d_run`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t conv2d_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`conv2d_run`](../ml.lm2#L6852):**

```lm2
ml\nnom\conv2d_run(input_layer)
```

**Реализация C:** [nnom_conv2d.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-250)

Источник: [nnom_conv2d.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-66) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_conv2d.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-67) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_0d261bbe71c3ffac"></a>
## `conv2d_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_conv2d_config_t` | Конфигурация свёртки: квантование, тензоры весов/смещений, сдвиги, каналы, ядро, шаг, дополнение и разрежение. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * conv2d_s ( const nnom_conv2d_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`conv2d_s`](../ml.lm2#L6497):**

```lm2
ml\nnom\conv2d_s(input_config)
```

<a id="worked-capi_0d261bbe71c3ffac"></a>
**Пример на LMX · `conv2d_s`**

Сохраним адрес, возвращённый `conv2d_s`, и проверим его перед обращением к данным.

```lm2
@ml\nnom\nnom_layer_t: address := ml\nnom\conv2d_s(config)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

машинно-дружественный API с суффиксом _s для структурированной конфигурации.

</details>

**Реализация C:** [nnom_conv2d.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-29)

Источник: [nnom_conv2d.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-28) · [nnom_conv2d.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-74) · [Адаптер LMX: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490) · [nnom_conv2d.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-75) · [Адаптер LMX: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_8bd5c8a849d86c56"></a>
## `conv2d_trans_build`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t conv2d_trans_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`conv2d_trans_build`](../ml.lm2#L6857):**

```lm2
ml\nnom\conv2d_trans_build(input_layer)
```

**Реализация C:** [nnom_conv2d_trans.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-60)

Источник: [nnom_conv2d_trans.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5c9a262844cf3f2e"></a>
## `conv2d_trans_run`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t conv2d_trans_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`conv2d_trans_run`](../ml.lm2#L6863):**

```lm2
ml\nnom\conv2d_trans_run(input_layer)
```

**Реализация C:** [nnom_conv2d_trans.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-108)

Источник: [nnom_conv2d_trans.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_conv2d_trans.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_9bd9e56452ec791a"></a>
## `conv2d_trans_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_conv2d_config_t` | Конфигурация свёртки: квантование, тензоры весов/смещений, сдвиги, каналы, ядро, шаг, дополнение и разрежение. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * conv2d_trans_s ( const nnom_conv2d_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`conv2d_trans_s`](../ml.lm2#L6504):**

```lm2
ml\nnom\conv2d_trans_s(input_config)
```

**Реализация C:** [nnom_conv2d_trans.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-23)

Источник: [nnom_conv2d_trans.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-43) · [Адаптер LMX: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490) · [nnom_conv2d_trans.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_032f6e5c78f77aff"></a>
## `conv_output_length`

утилиты

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_length` | `uint32_t` | Входной размер по пространственному измерению. † |
| `filter_size` | `uint32_t` | Размер ядра до разрежения по пространственному измерению. † |
| `padding` | `nnom_padding_t` | Политика дополнения SAME/VALID для вычисления выходного размера. † |
| `stride` | `uint32_t` | Расстояние между соседними позициями ядра. † |
| `dilation` | `uint32_t` | Расстояние между соседними отсчётами ядра. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t conv_output_length ( uint32_t input_length , uint32_t filter_size , nnom_padding_t padding , uint32_t stride , uint32_t dilation )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`conv_output_length`](../ml.lm2#L5980):**

```lm2
ml\nnom\conv_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
```

<a id="worked-capi_032f6e5c78f77aff"></a>
**Пример на LMX · `conv_output_length`**

Сравним результат `conv_output_length` с порогом 16, включая саму границу.

```lm2
uint32_t: measured := ml\nnom\conv_output_length(input_length filter_size padding stride dilation)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

реализация кераса.
источник: https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L85

</details>

**Реализация C:** [nnom_conv2d.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-183)

Источник: [nnom_conv2d.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-181) · [nnom_conv2d.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-71) · [Адаптер LMX: ml.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5966) · [nnom_conv2d.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-72) · [Адаптер LMX: ml.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5966)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5effbaa04c5f3e97"></a>
## `conv_trans_output_length`

утилиты

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input_length` | `uint32_t` | Входной размер по пространственному измерению. † |
| `filter_size` | `uint32_t` | Размер ядра до разрежения по пространственному измерению. † |
| `padding` | `nnom_padding_t` | Политика дополнения SAME/VALID для вычисления выходного размера. † |
| `stride` | `uint32_t` | Расстояние между соседними позициями ядра. † |
| `dilation` | `uint32_t` | Расстояние между соседними отсчётами ядра. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t conv_trans_output_length ( uint32_t input_length , uint32_t filter_size , nnom_padding_t padding , uint32_t stride , uint32_t dilation )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`conv_trans_output_length`](../ml.lm2#L5990):**

```lm2
ml\nnom\conv_trans_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
```

<details>
<summary>Подробности из документации библиотеки</summary>

утилиты, method кераса https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L114
https://github.com/tensorflow/tensorflow/blob/2b96f3662bd776e277f86997659e61046b56c315/tensorflow/python/layers/utils.py#L156

</details>

**Реализация C:** [nnom_conv2d_trans.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-52)

Источник: [nnom_conv2d_trans.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-49) · [nnom_conv2d_trans.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5966) · [nnom_conv2d_trans.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-41) · [Адаптер LMX: ml.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5966)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_15131f2ec5ae3064"></a>
## `cropping_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t cropping_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`cropping_build`](../ml.lm2#L6869):**

```lm2
ml\nnom\cropping_build(input_layer)
```

**Реализация C:** [nnom_cropping.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-45)

Источник: [nnom_cropping.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_cropping.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b65e910468dec551"></a>
## `cropping_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t cropping_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`cropping_run`](../ml.lm2#L6874):**

```lm2
ml\nnom\cropping_run(input_layer)
```

**Реализация C:** [nnom_cropping.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-69)

Источник: [nnom_cropping.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ab820ce61400cb08"></a>
## `cropping_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_cropping_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * cropping_s ( const nnom_cropping_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`cropping_s`](../ml.lm2#L6523):**

```lm2
ml\nnom\cropping_s(input_config)
```

**Реализация C:** [nnom_cropping.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-22)

Источник: [nnom_cropping.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:6516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6516) · [nnom_cropping.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-41) · [Адаптер LMX: ml.lm2:6516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6516)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ec892534d84d7f2d"></a>
## `default_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t default_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`default_build`](../ml.lm2#L6880):**

```lm2
ml\nnom\default_build(input_layer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

это вызов, пока форма вывода не определена.
это установит выходную форму так же, как и входную форму, и установит только основной IO, его, конечно, нельзя использовать в качестве первого слоя...

</details>

**Реализация C:** [nnom_baselayer.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-64)

Источник: [nnom_baselayer.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-61) · [nnom_baselayer.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-31) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_baselayer.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-32) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ed2c8d1a532ba749"></a>
## `default_run`

просто скопируйте ввод в вывод

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t default_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`default_run`](../ml.lm2#L6886):**

```lm2
ml\nnom\default_run(input_layer)
```

**Реализация C:** [nnom_baselayer.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-83)

Источник: [nnom_baselayer.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-82) · [nnom_baselayer.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-33) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_f90f53dae7d87561"></a>
## `delete_tensor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |

```c
void delete_tensor ( nnom_tensor_t * t )
```

**Нативный результат:** `void`.

**Форма вызова [`delete_tensor`](../ml.lm2#L7247):**

```lm2
ml\nnom\delete_tensor(input_t)
```

**Реализация C:** [nnom_tensor.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-85)

Источник: [nnom_tensor.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-24) · [Адаптер LMX: ml.lm2:7243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7243)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_261d3653ea76cab2"></a>
## `dense_build`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t dense_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`dense_build`](../ml.lm2#L6891):**

```lm2
ml\nnom\dense_build(input_layer)
```

**Реализация C:** [nnom_dense.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-138)

Источник: [nnom_dense.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-52) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_20b4e6c59593f34b"></a>
## `dense_free`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t dense_free ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`dense_free`](../ml.lm2#L6897):**

```lm2
ml\nnom\dense_free(input_layer)
```

<a id="worked-capi_20b4e6c59593f34b"></a>
**Пример на LMX · `dense_free`**

Вызовем `dense_free` один раз и сравним код с ожидаемым для этого случая.

```lm2
ml\nnom\nnom_status_t: observed := ml\nnom\dense_free(layer)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [nnom_dense.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-177)

Источник: [nnom_dense.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-50) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_dense.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-51) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d88ace2fc91d6e4e"></a>
## `dense_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t dense_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`dense_run`](../ml.lm2#L6902):**

```lm2
ml\nnom\dense_run(input_layer)
```

**Реализация C:** [nnom_dense.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-190)

Источник: [nnom_dense.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_17718a848611767f"></a>
## `dense_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_dense_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * dense_s ( const nnom_dense_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`dense_s`](../ml.lm2#L6534):**

```lm2
ml\nnom\dense_s(input_config)
```

**Реализация C:** [nnom_dense.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-27)

Источник: [nnom_dense.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-55) · [Адаптер LMX: ml.lm2:6528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6528) · [nnom_dense.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-56) · [Адаптер LMX: ml.lm2:6528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6528)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_2a1530d01bb3eea1"></a>
## `dilation`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `size_t` | Вертикальная компонента разрежения ядра. † |
| `w` | `size_t` | Горизонтальная компонента разрежения ядра. † |

**Тип результата LMX:** `nnom_3d_shape_t`.

```c
nnom_3d_shape_t dilation ( size_t h , size_t w )
```

**Нативный результат:** `nnom_3d_shape_t`.

**Форма вызова [`dilation`](../ml.lm2#L7259):**

```lm2
ml\nnom\dilation(input_h input_w)
```

**Реализация C:** [nnom_layers.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-44)

Источник: [nnom_layers.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-31) · [Адаптер LMX: ml.lm2:7252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7252)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_6b140c4bff2eac4a"></a>
## `dw_conv2d_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t dw_conv2d_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`dw_conv2d_build`](../ml.lm2#L6908):**

```lm2
ml\nnom\dw_conv2d_build(input_layer)
```

**Реализация C:** [nnom_dw_conv2d.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-53)

Источник: [nnom_dw_conv2d.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-31) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_dw_conv2d.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-32) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_627b5df4b8d7471a"></a>
## `dw_conv2d_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t dw_conv2d_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`dw_conv2d_run`](../ml.lm2#L6913):**

```lm2
ml\nnom\dw_conv2d_run(input_layer)
```

**Реализация C:** [nnom_dw_conv2d.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-95)

Источник: [nnom_dw_conv2d.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-33) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_107c8e98a8918a2e"></a>
## `dw_conv2d_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_conv2d_config_t` | Конфигурация свёртки: квантование, тензоры весов/смещений, сдвиги, каналы, ядро, шаг, дополнение и разрежение. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * dw_conv2d_s ( const nnom_conv2d_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`dw_conv2d_s`](../ml.lm2#L6511):**

```lm2
ml\nnom\dw_conv2d_s(input_config)
```

**Реализация C:** [nnom_dw_conv2d.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-27)

Источник: [nnom_dw_conv2d.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490) · [nnom_dw_conv2d.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ec8152a0fb950fe3"></a>
## `flatten_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t flatten_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`flatten_build`](../ml.lm2#L6919):**

```lm2
ml\nnom\flatten_build(input_layer)
```

**Реализация C:** [nnom_flatten.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-63)

Источник: [nnom_flatten.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_flatten.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_18270a31582363bd"></a>
## `flatten_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t flatten_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`flatten_run`](../ml.lm2#L6924):**

```lm2
ml\nnom\flatten_run(input_layer)
```

**Реализация C:** [nnom_flatten.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-77)

Источник: [nnom_flatten.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_8fd626948dd258df"></a>
## `flatten_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_flatten_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * flatten_s ( const nnom_flatten_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`flatten_s`](../ml.lm2#L6546):**

```lm2
ml\nnom\flatten_s(input_config)
```

**Реализация C:** [nnom_flatten.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-22)

Источник: [nnom_flatten.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6539) · [nnom_flatten.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-39) · [Адаптер LMX: ml.lm2:6539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6539)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5913414ae700843a"></a>
## `global_avgpool_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_global_pool_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * global_avgpool_s ( const nnom_global_pool_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`global_avgpool_s`](../ml.lm2#L6557):**

```lm2
ml\nnom\global_avgpool_s(input_config)
```

**Реализация C:** [nnom_global_pool.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-33)

Источник: [nnom_global_pool.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:6551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6551)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d037d947e3ca8563"></a>
## `global_maxpool_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_global_pool_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * global_maxpool_s ( const nnom_global_pool_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`global_maxpool_s`](../ml.lm2#L6564):**

```lm2
ml\nnom\global_maxpool_s(input_config)
```

**Реализация C:** [nnom_global_pool.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-23)

Источник: [nnom_global_pool.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:6551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6551) · [nnom_global_pool.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-41) · [Адаптер LMX: ml.lm2:6551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6551)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_905a1895b075a791"></a>
## `global_pool_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t global_pool_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`global_pool_build`](../ml.lm2#L6930):**

```lm2
ml\nnom\global_pool_build(input_layer)
```

**Реализация C:** [nnom_global_pool.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-106)

Источник: [nnom_global_pool.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_global_pool.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_916786ad1381f1d6"></a>
## `global_sumpool_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_global_pool_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * global_sumpool_s ( const nnom_global_pool_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`global_sumpool_s`](../ml.lm2#L6570):**

```lm2
ml\nnom\global_sumpool_s(input_config)
```

**Реализация C:** [nnom_global_pool.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-44)

Источник: [nnom_global_pool.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-43) · [Адаптер LMX: ml.lm2:6551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6551)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_cead04f548dd7a16"></a>
## `gru_cell_build`

buffer состояния и форма вычислительного buffer ячейки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Ячейка рекуррентной нейросети и её состояние. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t gru_cell_build ( nnom_rnn_cell_t * cell )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`gru_cell_build`](../ml.lm2#L7142):**

```lm2
ml\nnom\gru_cell_build(input_cell)
```

**Реализация C:** [nnom_gru_cell.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-59)

Источник: [nnom_gru_cell.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-58) · [nnom_gru_cell.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_4d6be1710260f93d"></a>
## `gru_cell_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Ячейка рекуррентной нейросети и её состояние. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t gru_cell_free ( nnom_rnn_cell_t * cell )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`gru_cell_free`](../ml.lm2#L7147):**

```lm2
ml\nnom\gru_cell_free(input_cell)
```

**Реализация C:** [nnom_gru_cell.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-53)

Источник: [nnom_gru_cell.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-52) · [Адаптер LMX: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_f6c4ee06d263f9bf"></a>
## `gru_cell_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Ячейка рекуррентной нейросети и её состояние. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t gru_cell_run ( nnom_rnn_cell_t * cell )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`gru_cell_run`](../ml.lm2#L7152):**

```lm2
ml\nnom\gru_cell_run(input_cell)
```

**Реализация C — варианты исходников:** [nnom_gru_cell.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-119) · [nnom_gru_cell.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-231)

Источник: [nnom_gru_cell.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-54) · [Адаптер LMX: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_2b8e9b65e34516af"></a>
## `gru_cell_s`

грю

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_gru_cell_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_rnn_cell_t`.

```c
nnom_rnn_cell_t * gru_cell_s ( const nnom_gru_cell_config_t * config )
```

**Нативный результат:** `nnom_rnn_cell_t *`.

**Форма вызова [`gru_cell_s`](../ml.lm2#L6582):**

```lm2
ml\nnom\gru_cell_s(input_config)
```

<a id="worked-capi_2b8e9b65e34516af"></a>
**Пример на LMX · `gru_cell_s`**

Сохраним адрес, возвращённый `gru_cell_s`, и проверим его перед обращением к данным.

```lm2
@ml\nnom\nnom_rnn_cell_t: address := ml\nnom\gru_cell_s(config)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [nnom_gru_cell.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-27)

Источник: [nnom_gru_cell.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-49) · [Адаптер LMX: ml.lm2:6575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6575) · [nnom_gru_cell.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-50) · [Адаптер LMX: ml.lm2:6575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6575)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_2509e8fcef52db6d"></a>
## `hwc2chw_q7`

устарел.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shape` | `nnom_3d_shape_t` | Трёхмерная форма тензора. † |
| `p_in` | `@q7_t` | Квантованный входной тензор в порядке высота–ширина–канал. † |
| `p_out` | `@q7_t` | Выходной тензор в порядке канал–высота–ширина. † |

```c
void hwc2chw_q7 ( nnom_3d_shape_t shape , q7_t * p_in , q7_t * p_out )
```

**Нативный результат:** `void`.

**Форма вызова [`hwc2chw_q7`](../ml.lm2#L4311):**

```lm2
ml\nnom\hwc2chw_q7(input_shape input_p_in input_p_out)
```

<details>
<summary>Подробности из документации библиотеки</summary>

(устарело в версии tensor_hwc2chw) изменить format с CHW на HWC форму данных, входные данные, выходные данные

</details>

**Реализация C:** [nnom_tensor.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-210)

Источник: [nnom_tensor.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-207) · [nnom_tensor.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:4294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4294) · [nnom_tensor.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:4294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4294)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_eada87de9c55a63c"></a>
## `input_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t input_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`input_build`](../ml.lm2#L6936):**

```lm2
ml\nnom\input_build(input_layer)
```

**Реализация C:** [nnom_input.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-111)

Источник: [nnom_input.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_input.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-45) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_365637df43c4e0d0"></a>
## `input_run`

бежать

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t input_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`input_run`](../ml.lm2#L6942):**

```lm2
ml\nnom\input_run(input_layer)
```

**Реализация C:** [nnom_input.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-126)

Источник: [nnom_layers.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-151) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_input.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_797ff6c24f1b6fac"></a>
## `input_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_io_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * input_s ( const nnom_io_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`input_s`](../ml.lm2#L6593):**

```lm2
ml\nnom\input_s(input_config)
```

**Реализация C:** [nnom_input.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-22)

Источник: [nnom_input.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:6587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6587) · [nnom_input.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-49) · [Адаптер LMX: ml.lm2:6587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6587)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_bb2833491776c71f"></a>
## `io_add_aux`

эта function предназначена для добавления нового IO к текущему инициированному входу IO, целевому IO, к выходу которого будет добавлен новый IO, новому IO.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `targeted_io` | `@nnom_layer_io_t` | Цепочка входных/выходных соединений для добавления или подсчёта дополнительных соединений. † |

**Тип результата LMX:** `@nnom_layer_io_t`.

```c
nnom_layer_io_t * io_add_aux ( nnom_layer_io_t * targeted_io )
```

**Нативный результат:** `nnom_layer_io_t *`.

**Форма вызова [`io_add_aux`](../ml.lm2#L6792):**

```lm2
ml\nnom\io_add_aux(input_targeted_io)
```

**Реализация C:** [nnom_layers.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-70)

Источник: [nnom_layers.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-67) · [nnom_layers.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6785) · [nnom_layers.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-39) · [Адаптер LMX: ml.lm2:6785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6785)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5b1bb39781799f1d"></a>
## `io_init`

эту function необходимо использовать при назначении ввода-вывода для слоя. потому что io должен знать, кто его владелец.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `owner_layer` | `@` | Слой, назначаемый владельцем инициализируемого входного/выходного соединения. † |
| `io` | `@nnom_layer_io_t` | Запись входного/выходного соединения для инициализации: тензор, владелец, связи и дополнительные соединения. † |

**Тип результата LMX:** `@nnom_layer_io_t`.

```c
nnom_layer_io_t * io_init ( void * owner_layer , nnom_layer_io_t * io )
```

**Нативный результат:** `nnom_layer_io_t *`.

**Форма вызова [`io_init`](../ml.lm2#L4353):**

```lm2
ml\nnom\io_init(input_owner_layer input_io)
```

**Реализация C:** [nnom_layers.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-61)

Источник: [nnom_layers.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-59) · [nnom_layers.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:4344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4344)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_1556cf05071b30c1"></a>
## `kernel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `size_t` | Вертикальная компонента ядра. † |
| `w` | `size_t` | Горизонтальная компонента ядра. † |

**Тип результата LMX:** `nnom_3d_shape_t`.

```c
nnom_3d_shape_t kernel ( size_t h , size_t w )
```

**Нативный результат:** `nnom_3d_shape_t`.

**Форма вызова [`kernel`](../ml.lm2#L7265):**

```lm2
ml\nnom\kernel(input_h input_w)
```

**Реализация C:** [nnom_layers.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-36)

Источник: [nnom_layers.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-29) · [Адаптер LMX: ml.lm2:7252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7252)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_e6e93ebbba0b6e9a"></a>
## `local_1_minor_z_q15`

у = 1 - х

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@q15_t` | Входные значения с фиксированной точкой x для поэлементного результата 1 − x. † |
| `des` | `@q15_t` | Выход для значений 1 − x с фиксированной точкой. † |
| `dec_bit` | `uint16_t` | Число дробных битов для интерпретации значений и констант с фиксированной точкой. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_1_minor_z_q15 ( q15_t * src , q15_t * des , uint16_t dec_bit , uint32_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`local_1_minor_z_q15`](../ml.lm2#L5659):**

```lm2
ml\nnom\local_1_minor_z_q15(input_src input_des input_dec_bit input_size)
```

**Реализация C:** [nnom_local_q15.c:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1582)

Источник: [nnom_local_q15.c:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1581) · [nnom_local.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-886) · [Адаптер LMX: ml.lm2:5648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5648) · [nnom_local.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-887) · [Адаптер LMX: ml.lm2:5648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5648)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:887 (nnom: local_1_minor_z_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-887) · [Адаптер LMX: ml.lm2:5648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5648)


<a id="method-capi_35ce1457cd6db1f8"></a>
## `local_add_q15`

добавить

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSrcA` | `@q15_t` | Первый входной вектор с фиксированной точкой; вычитание вычисляет pSrcA минус pSrcB. † |
| `pSrcB` | `@q15_t` | Второй входной вектор с фиксированной точкой, используемый поэлементно с pSrcA. † |
| `pDst` | `@q15_t` | Выход для сдвинутого и насыщенного результата поэлементной арифметики. † |
| `out_shift` | `const: uint16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `blockSize` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_add_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Нативный результат:** `void`.

**Форма вызова [`local_add_q15`](../ml.lm2#L5623):**

```lm2
ml\nnom\local_add_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**Реализация C:** [nnom_local_q15.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1496)

Источник: [nnom_local.h:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-873) · [Адаптер LMX: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610) · [nnom_local.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-874) · [Адаптер LMX: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:874 (nnom: local_add_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-874) · [Адаптер LMX: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)


<a id="method-capi_25f0f68781d0f970"></a>
## `local_add_q7`

добавить

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSrcA` | `@q7_t` | Первый входной вектор с фиксированной точкой; вычитание вычисляет pSrcA минус pSrcB. † |
| `pSrcB` | `@q7_t` | Второй входной вектор с фиксированной точкой, используемый поэлементно с pSrcA. † |
| `pDst` | `@q7_t` | Выход для сдвинутого и насыщенного результата поэлементной арифметики. † |
| `out_shift` | `const: uint16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `blockSize` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_add_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Нативный результат:** `void`.

**Форма вызова [`local_add_q7`](../ml.lm2#L5801):**

```lm2
ml\nnom\local_add_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**Реализация C:** [nnom_local.c:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1552)

Источник: [nnom_local.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-424) · [Адаптер LMX: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788) · [nnom_local.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-425) · [Адаптер LMX: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:425 (nnom: local_add_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-425) · [Адаптер LMX: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)


<a id="method-capi_5662552879bc013e"></a>
## `local_adv_relu_q15`

альфа в format q7 с dec_bit=7 max и порогом имеет тот же format Q с активацией

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q15_t` | Вектор активаций, преобразуемый на месте. † |
| `negative_slope` | `q7_t` | Наклон отрицательной ветви в формате с семью дробными битами. † |
| `max` | `q15_t` | Верхний предел отсечения в том же формате фиксированной точки, что и data. † |
| `threshold` | `q15_t` | Порог ветвления в том же формате фиксированной точки, что и data. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_adv_relu_q15 ( q15_t * data , q7_t negative_slope , q15_t max , q15_t threshold , uint32_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`local_adv_relu_q15`](../ml.lm2#L5591):**

```lm2
ml\nnom\local_adv_relu_q15(input_data input_negative_slope input_max input_threshold input_size)
```

**Реализация C:** [nnom_local_q15.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1424)

Источник: [nnom_local_q15.c:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1422) · [nnom_local.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-894) · [Адаптер LMX: ml.lm2:5578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5578)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:894 (nnom: local_adv_relu_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-894) · [Адаптер LMX: ml.lm2:5578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5578)


<a id="method-capi_d6b156f6fa4bf2d5"></a>
## `local_adv_relu_q7`

альфа в format q7 с dec_bit=7 max и порогом имеет тот же format Q с активацией

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q7_t` | Вектор активаций, преобразуемый на месте. † |
| `alpha` | `q7_t` | Наклон отрицательной ветви в формате с семью дробными битами. † |
| `max` | `q7_t` | Верхний предел отсечения в том же формате фиксированной точки, что и data. † |
| `threshold` | `q7_t` | Порог ветвления в том же формате фиксированной точки, что и data. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_adv_relu_q7 ( q7_t * data , q7_t alpha , q7_t max , q7_t threshold , uint32_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`local_adv_relu_q7`](../ml.lm2#L5769):**

```lm2
ml\nnom\local_adv_relu_q7(input_data input_alpha input_max input_threshold input_size)
```

**Реализация C:** [nnom_local.c:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1520)

Источник: [nnom_local.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1518) · [nnom_local.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-405) · [Адаптер LMX: ml.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5756) · [nnom_local.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-407) · [Адаптер LMX: ml.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5756)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:407 (nnom: local_adv_relu_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-407) · [Адаптер LMX: ml.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5756)


<a id="method-capi_1bed58d69db1baf4"></a>
## `local_avepool_q15_CHW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `output_shift` | `const: uint16_t` | Right shift для output. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q15_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_avepool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_avepool_q15_CHW`](../ml.lm2#L4403):**

```lm2
ml\nnom\local_avepool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local_q15.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-65)

Источник: [nnom_local.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-543) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-543) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-556) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-546) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-544) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-545) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-553) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-554) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-547) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-548) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-555) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-549) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-550) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-551) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-552) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:543 (nnom: local_avepool_q15_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-543) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)


<a id="method-capi_5752fc759755568a"></a>
## `local_avepool_q15_HWC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `output_shift` | `const: uint16_t` | Right shift для output. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q15_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_avepool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_avepool_q15_HWC`](../ml.lm2#L4423):**

```lm2
ml\nnom\local_avepool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local_q15.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-21)

Источник: [nnom_local.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-527) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-527) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-540) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-530) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-528) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-529) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-537) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-538) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-531) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-532) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-539) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-533) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-534) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-535) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-536) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:527 (nnom: local_avepool_q15_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-527) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)


<a id="method-capi_f1fee081f3f8de6d"></a>
## `local_avepool_q7_CHW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `output_shift` | `const: uint16_t` | Right shift для output. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q7_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_avepool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q7_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_avepool_q7_CHW`](../ml.lm2#L4909):**

```lm2
ml\nnom\local_avepool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-67)

Источник: [nnom_local.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-96) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-86) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-84) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-85) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-93) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-94) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-87) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-88) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-95) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-89) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-90) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-91) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-92) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:83 (nnom: local_avepool_q7_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876)


<a id="method-capi_fa7b98d5cce8863b"></a>
## `local_avepool_q7_HWC`

Приведенные ниже function/таблицы частично изменены из CMSIS-NN lib https://github.com/ARM-software/CMSIS_5.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `output_shift` | `const: uint16_t` | Right shift для output. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q7_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_avepool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q7_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_avepool_q7_HWC`](../ml.lm2#L4930):**

```lm2
ml\nnom\local_avepool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-23)

Источник: [nnom_local.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-64) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-67) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-67) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-80) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-70) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-68) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-69) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-78) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-71) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-72) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-79) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-73) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-74) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-75) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-76) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:67 (nnom: local_avepool_q7_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-67) · [Адаптер LMX: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876)


<a id="method-capi_d856c336749a3fe6"></a>
## `local_conv_trans_HWC_q15_nonsquare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @int8_t` | Квантованные данные входной карты признаков для транспонированной свёртки. † |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `wt` | `const: @q7_t` | Kernel weights. |
| `ch_im_out` | `const: uint16_t` | Число filters, то есть output image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер filter kernel по x. |
| `dim_kernel_y` | `const: uint16_t` | Размер filter kernel по y. |
| `padding_x` | `const: uint16_t` | Padding size по x. |
| `padding_y` | `const: uint16_t` | Padding size по y. |
| `stride_x` | `const: uint16_t` | Stride по x. |
| `stride_y` | `const: uint16_t` | Stride по y. |
| `dilation_x` | `const: uint16_t` | Dilation по x. |
| `dilation_y` | `const: uint16_t` | Dilation по y. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `bias_shift` | `const: uint16_t` | Число битов левого сдвига смещения перед накоплением. † |
| `out_shift` | `const: uint16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `Im_out` | `@q15_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y output image. |
| `bufferA` | `@q15_t` | Buffer space для input. |
| `bufferB` | `@q7_t` | Buffer space для output. |

```c
void local_conv_trans_HWC_q15_nonsquare ( const int8_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const uint16_t bias_shift , const uint16_t out_shift , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Нативный результат:** `void`.

**Форма вызова [`local_conv_trans_HWC_q15_nonsquare`](../ml.lm2#L4236):**

```lm2
ml\nnom\local_conv_trans_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**Реализация C:** [nnom_local_q15.c:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-604)

Источник: [nnom_local.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-692) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-707) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-710) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-711) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-695) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-697) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-704) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-705) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-693) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-694) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-708) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-709) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-698) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-699) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-700) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-701) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-702) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-703) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-696) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:692 (nnom: local_conv_trans_HWC_q15_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-692) · [Адаптер LMX: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190)


<a id="method-capi_a270b6ea6a5b79aa"></a>
## `local_conv_trans_HWC_q7_nonsquare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @int8_t` | Квантованные данные входной карты признаков для транспонированной свёртки. † |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `wt` | `const: @q7_t` | Kernel weights. |
| `ch_im_out` | `const: uint16_t` | Число filters, то есть output image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер filter kernel по x. |
| `dim_kernel_y` | `const: uint16_t` | Размер filter kernel по y. |
| `padding_x` | `const: uint16_t` | Padding size по x. |
| `padding_y` | `const: uint16_t` | Padding size по y. |
| `stride_x` | `const: uint16_t` | Stride по x. |
| `stride_y` | `const: uint16_t` | Stride по y. |
| `dilation_x` | `const: uint16_t` | Dilation по x. |
| `dilation_y` | `const: uint16_t` | Dilation по y. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `bias_shift` | `const: uint16_t` | Число битов левого сдвига смещения перед накоплением. † |
| `out_shift` | `const: uint16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `Im_out` | `@q7_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y output image. |
| `bufferA` | `@q15_t` | Buffer space для input. |
| `bufferB` | `@q7_t` | Buffer space для output. |

```c
void local_conv_trans_HWC_q7_nonsquare ( const int8_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const uint16_t bias_shift , const uint16_t out_shift , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Нативный результат:** `void`.

**Форма вызова [`local_conv_trans_HWC_q7_nonsquare`](../ml.lm2#L4185):**

```lm2
ml\nnom\local_conv_trans_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**Реализация C:** [nnom_local.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-605)

Источник: [nnom_local.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-233) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-248) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-251) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-252) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-236) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-238) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-245) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-246) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-234) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-235) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-249) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-250) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-239) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-240) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-241) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-242) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-243) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-244) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-237) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:233 (nnom: local_conv_trans_HWC_q7_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-233) · [Адаптер LMX: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139)


<a id="method-capi_cfda8a7e6afdaeb4"></a>
## `local_convolve_CHW_q15_nonsquare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `wt` | `const: @q7_t` | Kernel weights. |
| `ch_im_out` | `const: uint16_t` | Число filters, то есть output image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер filter kernel по x. |
| `dim_kernel_y` | `const: uint16_t` | Размер filter kernel по y. |
| `padding_x` | `const: uint16_t` | Padding size по x. |
| `padding_y` | `const: uint16_t` | Padding size по y. |
| `stride_x` | `const: uint16_t` | Stride по x. |
| `stride_y` | `const: uint16_t` | Stride по y. |
| `dilation_x` | `const: uint16_t` | Dilation по x. |
| `dilation_y` | `const: uint16_t` | Dilation по y. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | Bias shifts. |
| `out_shift` | `const: @nnom_qformat_param_t` | Shift для output. |
| `q_type` | `const: nnom_qtype_t` | Режим применения: per channel либо per tensor. |
| `Im_out` | `@q15_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y output image. |
| `bufferA` | `@q15_t` | Buffer space для input. |
| `bufferB` | `@q7_t` | Buffer space для output. |

```c
void local_convolve_CHW_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Нативный результат:** `void`.

**Форма вызова [`local_convolve_CHW_q15_nonsquare`](../ml.lm2#L4688):**

```lm2
ml\nnom\local_convolve_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**Реализация C:** [nnom_local_q15.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-497)

Источник: [nnom_local.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-667) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-667) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-685) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-682) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-688) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-689) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-670) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-672) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-679) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-680) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-668) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-669) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-686) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-687) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-673) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-674) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-683) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-675) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-676) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-684) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-677) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-678) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-671) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:667 (nnom: local_convolve_CHW_q15_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-667) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)


<a id="method-capi_efe2b540a0a51020"></a>
## `local_convolve_CHW_q7_nonsquare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `wt` | `const: @q7_t` | Kernel weights. |
| `ch_im_out` | `const: uint16_t` | Число filters, то есть output image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер filter kernel по x. |
| `dim_kernel_y` | `const: uint16_t` | Размер filter kernel по y. |
| `padding_x` | `const: uint16_t` | Padding size по x. |
| `padding_y` | `const: uint16_t` | Padding size по y. |
| `stride_x` | `const: uint16_t` | Stride по x. |
| `stride_y` | `const: uint16_t` | Stride по y. |
| `dilation_x` | `const: uint16_t` | Dilation по x. |
| `dilation_y` | `const: uint16_t` | Dilation по y. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | Bias shifts. |
| `out_shift` | `const: @nnom_qformat_param_t` | Shift для output. |
| `q_type` | `const: nnom_qtype_t` | Режим применения: per channel либо per tensor. |
| `Im_out` | `@q7_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y output image. |
| `bufferA` | `@q15_t` | Buffer space для input. |
| `bufferB` | `@q7_t` | Buffer space для output. |

```c
void local_convolve_CHW_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Нативный результат:** `void`.

**Форма вызова [`local_convolve_CHW_q7_nonsquare`](../ml.lm2#L5195):**

```lm2
ml\nnom\local_convolve_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**Реализация C:** [nnom_local.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-497)

Источник: [nnom_local.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-226) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-223) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-229) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-230) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-211) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-213) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-220) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-221) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-209) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-210) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-227) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-228) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-214) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-215) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-224) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-216) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-217) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-225) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-218) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-219) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-212) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:208 (nnom: local_convolve_CHW_q7_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)


<a id="method-capi_aae3cce675cf2043"></a>
## `local_convolve_HWC_q15_nonsquare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `wt` | `const: @q7_t` | Kernel weights. |
| `ch_im_out` | `const: uint16_t` | Число filters, то есть output image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер filter kernel по x. |
| `dim_kernel_y` | `const: uint16_t` | Размер filter kernel по y. |
| `padding_x` | `const: uint16_t` | Padding size по x. |
| `padding_y` | `const: uint16_t` | Padding size по y. |
| `stride_x` | `const: uint16_t` | Stride по x. |
| `stride_y` | `const: uint16_t` | Stride по y. |
| `dilation_x` | `const: uint16_t` | Dilation по x. |
| `dilation_y` | `const: uint16_t` | Dilation по y. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | Bias shifts. |
| `out_shift` | `const: @nnom_qformat_param_t` | Shift для output. |
| `q_type` | `const: nnom_qtype_t` | Режим применения: per channel либо per tensor. |
| `Im_out` | `@q15_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y output image. |
| `bufferA` | `@q15_t` | Buffer space для input. |
| `bufferB` | `@q7_t` | Buffer space для output. |

```c
void local_convolve_HWC_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Нативный результат:** `void`.

**Форма вызова [`local_convolve_HWC_q15_nonsquare`](../ml.lm2#L4715):**

```lm2
ml\nnom\local_convolve_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**Реализация C:** [nnom_local_q15.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-420)

Источник: [nnom_local.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-643) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-643) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-661) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-658) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-664) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-665) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-646) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-648) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-655) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-656) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-644) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-645) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-662) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-663) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-649) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-650) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-659) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-651) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-652) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-660) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-653) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-654) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-647) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:643 (nnom: local_convolve_HWC_q15_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-643) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)


<a id="method-capi_7a70ab1e9c57dd75"></a>
## `local_convolve_HWC_q7_nonsquare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `wt` | `const: @q7_t` | Kernel weights. |
| `ch_im_out` | `const: uint16_t` | Число filters, то есть output image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер filter kernel по x. |
| `dim_kernel_y` | `const: uint16_t` | Размер filter kernel по y. |
| `padding_x` | `const: uint16_t` | Padding size по x. |
| `padding_y` | `const: uint16_t` | Padding size по y. |
| `stride_x` | `const: uint16_t` | Stride по x. |
| `stride_y` | `const: uint16_t` | Stride по y. |
| `dilation_x` | `const: uint16_t` | Dilation по x. |
| `dilation_y` | `const: uint16_t` | Dilation по y. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | Bias shifts. |
| `out_shift` | `const: @nnom_qformat_param_t` | Shift для output. |
| `q_type` | `const: nnom_qtype_t` | Режим применения: per channel либо per tensor. |
| `Im_out` | `@q7_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y output image. |
| `bufferA` | `@q15_t` | Buffer space для input. |
| `bufferB` | `@q7_t` | Buffer space для output. |

```c
void local_convolve_HWC_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Нативный результат:** `void`.

**Форма вызова [`local_convolve_HWC_q7_nonsquare`](../ml.lm2#L5222):**

```lm2
ml\nnom\local_convolve_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**Реализация C:** [nnom_local.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-421)

Источник: [nnom_local.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-183) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-183) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-201) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-198) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-204) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-205) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-186) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-188) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-195) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-196) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-184) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-185) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-202) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-203) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-189) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-190) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-199) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-191) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-192) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-200) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-193) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-194) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-187) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:183 (nnom: local_convolve_HWC_q7_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-183) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)


<a id="method-capi_5567691e640b7c7b"></a>
## `local_cropping_CHW_q15`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `padding_top` | `const: uint16_t` | Padding size по y. |
| `padding_bottom` | `const: uint16_t` | Padding size по y. |
| `padding_left` | `const: uint16_t` | Padding size по x. |
| `padding_right` | `const: uint16_t` | Padding size по x. |
| `Im_out` | `@q15_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Высота выходной карты признаков после обрезки или нулевого дополнения. † |

```c
void local_cropping_CHW_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Нативный результат:** `void`.

**Форма вызова [`local_cropping_CHW_q15`](../ml.lm2#L4590):**

```lm2
ml\nnom\local_cropping_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**Реализация C:** [nnom_local_q15.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-985)

Источник: [nnom_local.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-800) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-800) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-808) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-803) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-801) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-802) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-809) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-805) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-806) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-807) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-804) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:800 (nnom: local_cropping_CHW_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-800) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)


<a id="method-capi_662a5b23e56c19ef"></a>
## `local_cropping_CHW_q7`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `padding_top` | `const: uint16_t` | Padding size по y. |
| `padding_bottom` | `const: uint16_t` | Padding size по y. |
| `padding_left` | `const: uint16_t` | Padding size по x. |
| `padding_right` | `const: uint16_t` | Padding size по x. |
| `Im_out` | `@q7_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Высота выходной карты признаков после обрезки или нулевого дополнения. † |

```c
void local_cropping_CHW_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Нативный результат:** `void`.

**Форма вызова [`local_cropping_CHW_q7`](../ml.lm2#L5097):**

```lm2
ml\nnom\local_cropping_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**Реализация C:** [nnom_local.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-985)

Источник: [nnom_local.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-341) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-341) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-349) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-344) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-342) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-343) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-350) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-346) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-347) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-348) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-345) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:341 (nnom: local_cropping_CHW_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-341) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)


<a id="method-capi_766c3d1b6c398061"></a>
## `local_cropping_HWC_q15`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `padding_top` | `const: uint16_t` | Padding size по y. |
| `padding_bottom` | `const: uint16_t` | Padding size по y. |
| `padding_left` | `const: uint16_t` | Padding size по x. |
| `padding_right` | `const: uint16_t` | Padding size по x. |
| `Im_out` | `@q15_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Высота выходной карты признаков после обрезки или нулевого дополнения. † |

```c
void local_cropping_HWC_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Нативный результат:** `void`.

**Форма вызова [`local_cropping_HWC_q15`](../ml.lm2#L4605):**

```lm2
ml\nnom\local_cropping_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**Реализация C:** [nnom_local_q15.c:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-952)

Источник: [nnom_local.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-788) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-788) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-796) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-791) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-789) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-790) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-797) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-793) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-794) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-795) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-792) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:788 (nnom: local_cropping_HWC_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-788) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)


<a id="method-capi_a69114c43f0fb0a3"></a>
## `local_cropping_HWC_q7`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `padding_top` | `const: uint16_t` | Padding size по y. |
| `padding_bottom` | `const: uint16_t` | Padding size по y. |
| `padding_left` | `const: uint16_t` | Padding size по x. |
| `padding_right` | `const: uint16_t` | Padding size по x. |
| `Im_out` | `@q7_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Высота выходной карты признаков после обрезки или нулевого дополнения. † |

```c
void local_cropping_HWC_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Нативный результат:** `void`.

**Форма вызова [`local_cropping_HWC_q7`](../ml.lm2#L5112):**

```lm2
ml\nnom\local_cropping_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**Реализация C:** [nnom_local.c:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-952)

Источник: [nnom_local.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-329) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-329) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-337) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-332) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-330) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-331) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-338) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-334) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-335) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-336) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-333) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:329 (nnom: local_cropping_HWC_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-329) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)


<a id="method-capi_d2897f108f255f7e"></a>
## `local_depthwise_separable_conv_CHW_q15_nonsquare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `wt` | `const: @q7_t` | Kernel weights. |
| `ch_im_out` | `const: uint16_t` | Число filters, то есть output image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер filter kernel по x. |
| `dim_kernel_y` | `const: uint16_t` | Размер filter kernel по y. |
| `padding_x` | `const: uint16_t` | Padding size по x. |
| `padding_y` | `const: uint16_t` | Padding size по y. |
| `stride_x` | `const: uint16_t` | Stride по x. |
| `stride_y` | `const: uint16_t` | Stride по y. |
| `dilation_x` | `const: uint16_t` | Dilation по x. |
| `dilation_y` | `const: uint16_t` | Dilation по y. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | Bias shifts. |
| `out_shift` | `const: @nnom_qformat_param_t` | Shift для output. |
| `q_type` | `const: nnom_qtype_t` | Режим применения: per channel либо per tensor. |
| `Im_out` | `@q15_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y output image. |
| `bufferA` | `@q15_t` | Buffer space для input. |
| `bufferB` | `@q7_t` | Buffer space для output. |

```c
void local_depthwise_separable_conv_CHW_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Нативный результат:** `void`.

**Форма вызова [`local_depthwise_separable_conv_CHW_q15_nonsquare`](../ml.lm2#L4742):**

```lm2
ml\nnom\local_depthwise_separable_conv_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**Реализация C:** [nnom_local_q15.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-796)

Источник: [nnom_local.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-739) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-739) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-757) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-754) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-760) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-761) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-742) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-744) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-751) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-752) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-740) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-741) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-758) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-759) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-745) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-746) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-755) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-747) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-748) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-756) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-749) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-750) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-743) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:739 (nnom: local_depthwise_separable_conv_CHW_q15_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-739) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)


<a id="method-capi_7fc4c3d2e3704bf6"></a>
## `local_depthwise_separable_conv_CHW_q7_nonsquare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `wt` | `const: @q7_t` | Kernel weights. |
| `ch_im_out` | `const: uint16_t` | Число filters, то есть output image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер filter kernel по x. |
| `dim_kernel_y` | `const: uint16_t` | Размер filter kernel по y. |
| `padding_x` | `const: uint16_t` | Padding size по x. |
| `padding_y` | `const: uint16_t` | Padding size по y. |
| `stride_x` | `const: uint16_t` | Stride по x. |
| `stride_y` | `const: uint16_t` | Stride по y. |
| `dilation_x` | `const: uint16_t` | Dilation по x. |
| `dilation_y` | `const: uint16_t` | Dilation по y. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | Bias shifts. |
| `out_shift` | `const: @nnom_qformat_param_t` | Shift для output. |
| `q_type` | `const: nnom_qtype_t` | Режим применения: per channel либо per tensor. |
| `Im_out` | `@q7_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y output image. |
| `bufferA` | `@q15_t` | Buffer space для input. |
| `bufferB` | `@q7_t` | Buffer space для output. |

```c
void local_depthwise_separable_conv_CHW_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Нативный результат:** `void`.

**Форма вызова [`local_depthwise_separable_conv_CHW_q7_nonsquare`](../ml.lm2#L5249):**

```lm2
ml\nnom\local_depthwise_separable_conv_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**Реализация C:** [nnom_local.c:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-794)

Источник: [nnom_local.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-280) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-280) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-298) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-295) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-301) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-302) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-283) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-285) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-292) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-293) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-281) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-282) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-299) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-300) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-286) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-287) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-296) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-288) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-289) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-297) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-290) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-291) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-284) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:280 (nnom: local_depthwise_separable_conv_CHW_q7_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-280) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)


<a id="method-capi_21748bc3c4387762"></a>
## `local_depthwise_separable_conv_HWC_q15_nonsquare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `wt` | `const: @q7_t` | Kernel weights. |
| `ch_im_out` | `const: uint16_t` | Число filters, то есть output image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер filter kernel по x. |
| `dim_kernel_y` | `const: uint16_t` | Размер filter kernel по y. |
| `padding_x` | `const: uint16_t` | Padding size по x. |
| `padding_y` | `const: uint16_t` | Padding size по y. |
| `stride_x` | `const: uint16_t` | Stride по x. |
| `stride_y` | `const: uint16_t` | Stride по y. |
| `dilation_x` | `const: uint16_t` | Dilation по x. |
| `dilation_y` | `const: uint16_t` | Dilation по y. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | Bias shifts. |
| `out_shift` | `const: @nnom_qformat_param_t` | Shift для output. |
| `q_type` | `const: nnom_qtype_t` | Режим применения: per channel либо per tensor. |
| `Im_out` | `@q15_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y output image. |
| `bufferA` | `@q15_t` | Buffer space для input. |
| `bufferB` | `@q7_t` | Buffer space для output. |

```c
void local_depthwise_separable_conv_HWC_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Нативный результат:** `void`.

**Форма вызова [`local_depthwise_separable_conv_HWC_q15_nonsquare`](../ml.lm2#L4769):**

```lm2
ml\nnom\local_depthwise_separable_conv_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**Реализация C:** [nnom_local_q15.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-724)

Источник: [nnom_local.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-714) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-714) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-732) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-729) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-735) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-736) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-717) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-719) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-726) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-727) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-715) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-716) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-733) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-734) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-720) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-721) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-730) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-722) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-723) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-731) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-724) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-725) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-718) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:714 (nnom: local_depthwise_separable_conv_HWC_q15_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-714) · [Адаптер LMX: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)


<a id="method-capi_f7c0467fd2f7dc53"></a>
## `local_depthwise_separable_conv_HWC_q7_nonsquare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `wt` | `const: @q7_t` | Kernel weights. |
| `ch_im_out` | `const: uint16_t` | Число filters, то есть output image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер filter kernel по x. |
| `dim_kernel_y` | `const: uint16_t` | Размер filter kernel по y. |
| `padding_x` | `const: uint16_t` | Padding size по x. |
| `padding_y` | `const: uint16_t` | Padding size по y. |
| `stride_x` | `const: uint16_t` | Stride по x. |
| `stride_y` | `const: uint16_t` | Stride по y. |
| `dilation_x` | `const: uint16_t` | Dilation по x. |
| `dilation_y` | `const: uint16_t` | Dilation по y. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | Bias shifts. |
| `out_shift` | `const: @nnom_qformat_param_t` | Shift для output. |
| `q_type` | `const: nnom_qtype_t` | Режим применения: per channel либо per tensor. |
| `Im_out` | `@q7_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y output image. |
| `bufferA` | `@q15_t` | Buffer space для input. |
| `bufferB` | `@q7_t` | Buffer space для output. |

```c
void local_depthwise_separable_conv_HWC_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Нативный результат:** `void`.

**Форма вызова [`local_depthwise_separable_conv_HWC_q7_nonsquare`](../ml.lm2#L5276):**

```lm2
ml\nnom\local_depthwise_separable_conv_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**Реализация C:** [nnom_local.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-722)

Источник: [nnom_local.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-255) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-255) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-273) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-270) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-276) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-277) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-258) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-260) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-267) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-268) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-256) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-257) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-274) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-275) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-261) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-262) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-271) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-263) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-264) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-272) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-265) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-266) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-259) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:255 (nnom: local_depthwise_separable_conv_HWC_q7_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-255) · [Адаптер LMX: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)


<a id="method-capi_133c764da66c1ea2"></a>
## `local_dot_q15`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pV` | `const: @q15_t` | Pointer на vector. |
| `pM` | `const: @q15_t` | Pointer на matrix. |
| `dim_vec` | `const: uint16_t` | Длина vector. |
| `num_of_rows` | `const: uint16_t` | Число columns matrix A. |
| `out_shift` | `const: uint16_t` | Величина right shift для output. |
| `pOut` | `@q15_t` | Выходной вектор для квантованных произведений матрицы на вектор. † |

```c
void local_dot_q15 ( const q15_t * pV , const q15_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q15_t * pOut )
```

**Нативный результат:** `void`.

**Форма вызова [`local_dot_q15`](../ml.lm2#L4804):**

```lm2
ml\nnom\local_dot_q15(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

**Реализация C:** [nnom_local_q15.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1016)

Источник: [nnom_local.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-813) · [Адаптер LMX: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790) · [nnom_local.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-815) · [Адаптер LMX: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790) · [nnom_local.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-816) · [Адаптер LMX: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790) · [nnom_local.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-817) · [Адаптер LMX: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790) · [nnom_local.h:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-814) · [Адаптер LMX: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790) · [nnom_local.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-813) · [Адаптер LMX: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:813 (nnom: local_dot_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-813) · [Адаптер LMX: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790)


<a id="method-capi_d189fe571d39b18f"></a>
## `local_dot_q15_opt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pV` | `const: @q15_t` | Входной вектор признаков, умножаемый на матрицу весов. † |
| `pM` | `const: @q15_t` | Коэффициенты матрицы весов, формирующие один результат на выходную строку. † |
| `dim_vec` | `const: uint16_t` | Длина входного вектора и каждой строки матрицы. † |
| `num_of_rows` | `const: uint16_t` | Число строк матрицы весов и элементов выходного вектора. † |
| `out_shift` | `const: uint16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `pOut` | `@q15_t` | Выходной вектор для квантованных произведений матрицы на вектор. † |

```c
void local_dot_q15_opt ( const q15_t * pV , const q15_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q15_t * pOut )
```

**Нативный результат:** `void`.

**Форма вызова [`local_dot_q15_opt`](../ml.lm2#L4814):**

```lm2
ml\nnom\local_dot_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

**Реализация C:** [nnom_local_q15.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1034)

Источник: [nnom_local.h:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-820) · [Адаптер LMX: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:820 (nnom: local_dot_q15_opt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-820) · [Адаптер LMX: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790)


<a id="method-capi_e465bd1f2dd310f1"></a>
## `local_dot_q7`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pV` | `const: @q7_t` | Pointer на vector. |
| `pM` | `const: @q7_t` | Pointer на matrix. |
| `dim_vec` | `const: uint16_t` | Длина vector. |
| `num_of_rows` | `const: uint16_t` | Число columns matrix A. |
| `out_shift` | `const: uint16_t` | Величина right shift для output. |
| `pOut` | `@q7_t` | Выходной вектор для квантованных произведений матрицы на вектор. † |

```c
void local_dot_q7 ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q7_t * pOut )
```

**Нативный результат:** `void`.

**Форма вызова [`local_dot_q7`](../ml.lm2#L5308):**

```lm2
ml\nnom\local_dot_q7(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

**Реализация C:** [nnom_local.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1120)

Источник: [nnom_local.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-381) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-383) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-384) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-385) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-382) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-381) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:381 (nnom: local_dot_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-381) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294)


<a id="method-capi_0066e4d819140266"></a>
## `local_dot_q7_opt`

матрица точка, в качестве входных данных принимает переупорядоченный вес (подробнее см. Плотный слой. По сути, это плотный выбор без смещения)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pV` | `const: @q7_t` | Pointer на vector. |
| `pM` | `const: @q7_t` | Pointer на matrix. |
| `dim_vec` | `const: uint16_t` | Длина vector. |
| `num_of_rows` | `const: uint16_t` | Число columns matrix A. |
| `out_shift` | `const: uint16_t` | Величина right shift для output. |
| `pOut` | `@q7_t` | Выходной вектор для квантованных произведений матрицы на вектор. † |

```c
void local_dot_q7_opt ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q7_t * pOut )
```

**Нативный результат:** `void`.

**Форма вызова [`local_dot_q7_opt`](../ml.lm2#L5320):**

```lm2
ml\nnom\local_dot_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

**Реализация C:** [nnom_local.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1016)

Источник: [nnom_local.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-372) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-374) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-376) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-377) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-378) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-375) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-374) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:374 (nnom: local_dot_q7_opt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-374) · [Адаптер LMX: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294)


<a id="method-capi_8afbdfa0d3fbb5bd"></a>
## `local_fully_connected_mat_q7_vec_q15`

оригинальная реализация не поддерживает никаких предвзятостей, она будет работать как точка. настроить `bias=NULL` на работу

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pV` | `const: @q15_t` | Pointer на vector. |
| `pM` | `const: @q7_t` | Pointer на matrix. |
| `dim_vec` | `const: uint16_t` | Длина vector. |
| `num_of_rows` | `const: uint16_t` | Число columns matrix A. |
| `bias_shift` | `const: uint16_t` | Величина left shift для bias. |
| `out_shift` | `const: uint16_t` | Величина right shift для output. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `pOut` | `@q15_t` | Output. |
| `vec_buffer` | `@q15_t` | Параметр рабочей памяти для совместимости; сохранённые локальные C-реализации этот буфер не используют. † |

```c
void local_fully_connected_mat_q7_vec_q15 ( const q15_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q15_t * pOut , q15_t * vec_buffer )
```

**Нативный результат:** `void`.

**Форма вызова [`local_fully_connected_mat_q7_vec_q15`](../ml.lm2#L4841):**

```lm2
ml\nnom\local_fully_connected_mat_q7_vec_q15(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

**Реализация C:** [nnom_local_q15.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1236)

Источник: [nnom_local.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-827) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-830) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.h:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-834) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.h:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-832) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.h:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-833) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.h:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-835) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.h:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-831) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-837) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-830) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1264) · [nnom_local.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1138) · [nnom_local_q15.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1236) · [nnom_local_q15.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1118)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:830 (nnom: local_fully_connected_mat_q7_vec_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-830) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819)


<a id="method-capi_68d40c0480e847a0"></a>
## `local_fully_connected_mat_q7_vec_q15_opt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pV` | `const: @q15_t` | Входной вектор признаков, умножаемый на матрицу весов. † |
| `pM` | `const: @q7_t` | Коэффициенты матрицы весов, формирующие один результат на выходную строку. † |
| `dim_vec` | `const: uint16_t` | Длина входного вектора и каждой строки матрицы. † |
| `num_of_rows` | `const: uint16_t` | Число строк матрицы весов и элементов выходного вектора. † |
| `bias_shift` | `const: uint16_t` | Число битов левого сдвига смещения перед накоплением. † |
| `out_shift` | `const: uint16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `pOut` | `@q15_t` | Выходной вектор для квантованных произведений матрицы на вектор. † |
| `vec_buffer` | `@q15_t` | Параметр рабочей памяти для совместимости; сохранённые локальные C-реализации этот буфер не используют. † |

```c
void local_fully_connected_mat_q7_vec_q15_opt ( const q15_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q15_t * pOut , q15_t * vec_buffer )
```

**Нативный результат:** `void`.

**Форма вызова [`local_fully_connected_mat_q7_vec_q15_opt`](../ml.lm2#L4855):**

```lm2
ml\nnom\local_fully_connected_mat_q7_vec_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

**Реализация C:** [nnom_local_q15.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1118)

Источник: [nnom_local.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-842) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1264) · [nnom_local.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1138) · [nnom_local_q15.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1236) · [nnom_local_q15.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1118)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:842 (nnom: local_fully_connected_mat_q7_vec_q15_opt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-842) · [Адаптер LMX: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819)


<a id="method-capi_2a6f974d7f1c7032"></a>
## `local_fully_connected_q7`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pV` | `const: @q7_t` | Pointer на vector. |
| `pM` | `const: @q7_t` | Pointer на matrix. |
| `dim_vec` | `const: uint16_t` | Длина vector. |
| `num_of_rows` | `const: uint16_t` | Число columns matrix A. |
| `bias_shift` | `const: uint16_t` | Величина left shift для bias. |
| `out_shift` | `const: uint16_t` | Величина right shift для output. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `pOut` | `@q7_t` | Output operand. |
| `vec_buffer` | `@q15_t` | Параметр рабочей памяти для совместимости; сохранённые локальные C-реализации этот буфер не используют. † |

```c
void local_fully_connected_q7 ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q7_t * pOut , q15_t * vec_buffer )
```

**Нативный результат:** `void`.

**Форма вызова [`local_fully_connected_q7`](../ml.lm2#L5346):**

```lm2
ml\nnom\local_fully_connected_q7(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

**Реализация C:** [nnom_local.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1264)

Источник: [nnom_local.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-363) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-367) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-365) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-366) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-368) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-364) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-369) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-363) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1264) · [nnom_local.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1138) · [nnom_local_q15.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1236) · [nnom_local_q15.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1118)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:363 (nnom: local_fully_connected_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-363) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325)

<a id="scenario-more_science_quantized_dense_relu"></a>
**Квантованный слой и ReLU**

Для входа [2,4] используем две строки целочисленных весов [3,1] и [−3,−1]. Выходной сдвиг на один бит делит накопленные суммы на 2; затем ReLU заменяет отрицательные значения нулём.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/ml.lm2"

QuantizedDenseRelu:
    return: int
    run:
        [2]int8_t: input := [2, 4]
        [4]int8_t: weights := [3, 1, -3, -1]
        [2]int8_t: bias := [0, 0]
        [2]int8_t: output
        ml\local_fully_connected_q7(@input[0] @weights[0] 2 2 0 1 @bias[0] @output[0] 0)
        Standard\assert(output[0] = 5 && output[1] = -5)
        ml\local_relu_q7(@output[0] 2)
        Standard\assert(output[0] = 5 && output[1] = 0)
        Standard\puts("quantized dense = [5, -5]; ReLU = [5, 0]")
        return: 0
```

Полносвязный слой даёт [5,−5], после ReLU остаётся [5,0]. Пример показывает обработку целочисленных кодов без загрузки модели.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quantized_dense_relu.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quantized_dense_relu.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_befe592940661307"></a>
## `local_fully_connected_q7_opt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pV` | `const: @q7_t` | Pointer на vector. |
| `pM` | `const: @q7_t` | Pointer на matrix. |
| `dim_vec` | `const: uint16_t` | Длина vector. |
| `num_of_rows` | `const: uint16_t` | Число columns matrix A. |
| `bias_shift` | `const: uint16_t` | Величина left shift для bias. |
| `out_shift` | `const: uint16_t` | Величина right shift для output. |
| `bias` | `const: @q7_t` | Смещение каждого выходного канала или строки, приводимое к аккумулятору через bias_shift. † |
| `pOut` | `@q7_t` | Output operand. |
| `vec_buffer` | `@q15_t` | Параметр рабочей памяти для совместимости; сохранённые локальные C-реализации этот буфер не используют. † |

```c
void local_fully_connected_q7_opt ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q7_t * pOut , q15_t * vec_buffer )
```

**Нативный результат:** `void`.

**Форма вызова [`local_fully_connected_q7_opt`](../ml.lm2#L5360):**

```lm2
ml\nnom\local_fully_connected_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

**Реализация C:** [nnom_local.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1138)

Источник: [nnom_local.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-353) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-357) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-355) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-356) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-358) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-354) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-359) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-353) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1264) · [nnom_local.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1138) · [nnom_local_q15.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1236) · [nnom_local_q15.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1118)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:353 (nnom: local_fully_connected_q7_opt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-353) · [Адаптер LMX: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325)


<a id="method-capi_f4e2f9cb4d15b702"></a>
## `local_hard_sigmoid_q15`

жесткая сигмовидная, y=-1, если x < -2.5 y=1, если x > 2.5 в противном случае y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q15_t` | Вектор активаций, преобразуемый на месте. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |
| `dec_bit` | `int16_t` | Число дробных битов для интерпретации значений и констант с фиксированной точкой. † |

```c
void local_hard_sigmoid_q15 ( q15_t * data , uint32_t size , int16_t dec_bit )
```

**Нативный результат:** `void`.

**Форма вызова [`local_hard_sigmoid_q15`](../ml.lm2#L5684):**

```lm2
ml\nnom\local_hard_sigmoid_q15(input_data input_size input_dec_bit)
```

**Реализация C:** [nnom_local_q15.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1337)

Источник: [nnom_local_q15.c:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1333) · [nnom_local.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-890) · [Адаптер LMX: ml.lm2:5675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5675)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:890 (nnom: local_hard_sigmoid_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-890) · [Адаптер LMX: ml.lm2:5675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5675)


<a id="method-capi_dcf8fd45aefc8217"></a>
## `local_hard_sigmoid_q7`

жесткая сигмовидная, y=-1, если x < -2.5 y=1, если x > 2.5 в противном случае y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q7_t` | Вектор активаций, преобразуемый на месте. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |
| `dec_bit` | `int16_t` | Число дробных битов для интерпретации значений и констант с фиксированной точкой. † |

```c
void local_hard_sigmoid_q7 ( q7_t * data , uint32_t size , int16_t dec_bit )
```

**Нативный результат:** `void`.

**Форма вызова [`local_hard_sigmoid_q7`](../ml.lm2#L5847):**

```lm2
ml\nnom\local_hard_sigmoid_q7(input_data input_size input_dec_bit)
```

**Реализация C:** [nnom_local.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1363)

Источник: [nnom_local.c:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1359) · [nnom_local.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-409) · [Адаптер LMX: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5838) · [nnom_local.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-413) · [Адаптер LMX: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5838)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:413 (nnom: local_hard_sigmoid_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-413) · [Адаптер LMX: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5838)


<a id="method-capi_78619ad717deac22"></a>
## `local_hard_tanh_q15`

жесткий tanh y=-1, если x < -1 y=1, если x > 1, в противном случае y = x

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q15_t` | Вектор активаций, преобразуемый на месте. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |
| `dec_bit` | `int16_t` | Число дробных битов для интерпретации значений и констант с фиксированной точкой. † |

```c
void local_hard_tanh_q15 ( q15_t * data , uint32_t size , int16_t dec_bit )
```

**Нативный результат:** `void`.

**Форма вызова [`local_hard_tanh_q15`](../ml.lm2#L5692):**

```lm2
ml\nnom\local_hard_tanh_q15(input_data input_size input_dec_bit)
```

**Реализация C:** [nnom_local_q15.c:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1361)

Источник: [nnom_local_q15.c:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1357) · [nnom_local.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-891) · [Адаптер LMX: ml.lm2:5675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5675)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:891 (nnom: local_hard_tanh_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-891) · [Адаптер LMX: ml.lm2:5675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5675)


<a id="method-capi_cfb7cef443388be2"></a>
## `local_hard_tanh_q7`

жесткий tanh y=-1, если x < -1 y=1, если x > 1, в противном случае y = x

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q7_t` | Вектор активаций, преобразуемый на месте. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |
| `dec_bit` | `int16_t` | Число дробных битов для интерпретации значений и констант с фиксированной точкой. † |

```c
void local_hard_tanh_q7 ( q7_t * data , uint32_t size , int16_t dec_bit )
```

**Нативный результат:** `void`.

**Форма вызова [`local_hard_tanh_q7`](../ml.lm2#L5855):**

```lm2
ml\nnom\local_hard_tanh_q7(input_data input_size input_dec_bit)
```

**Реализация C:** [nnom_local.c:1387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1387)

Источник: [nnom_local.c:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1383) · [nnom_local.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-415) · [Адаптер LMX: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5838) · [nnom_local.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-419) · [Адаптер LMX: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5838)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:419 (nnom: local_hard_tanh_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-419) · [Адаптер LMX: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5838)


<a id="method-capi_b2ed661f65366bdc"></a>
## `local_leaky_relu_q15`

альфа в format q7 с dec_bit=7

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q15_t` | Вектор активаций, преобразуемый на месте. † |
| `alpha` | `q7_t` | Наклон отрицательной ветви в формате с семью дробными битами. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_leaky_relu_q15 ( q15_t * data , q7_t alpha , uint32_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`local_leaky_relu_q15`](../ml.lm2#L5605):**

```lm2
ml\nnom\local_leaky_relu_q15(input_data input_alpha input_size)
```

**Реализация C:** [nnom_local_q15.c:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1409)

Источник: [nnom_local_q15.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1408) · [nnom_local.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-893) · [Адаптер LMX: ml.lm2:5596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5596)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:893 (nnom: local_leaky_relu_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-893) · [Адаптер LMX: ml.lm2:5596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5596)


<a id="method-capi_dc063375ee6308c8"></a>
## `local_leaky_relu_q7`

дырявый релу

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q7_t` | Вектор активаций, преобразуемый на месте. † |
| `alpha` | `q7_t` | Наклон отрицательной ветви в формате с семью дробными битами. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_leaky_relu_q7 ( q7_t * data , q7_t alpha , uint32_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`local_leaky_relu_q7`](../ml.lm2#L5783):**

```lm2
ml\nnom\local_leaky_relu_q7(input_data input_alpha input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

альфа в format q7 с dec_bit=7

</details>

**Реализация C:** [nnom_local.c:1505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1505)

Источник: [nnom_local.c:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1504) · [nnom_local.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-402) · [Адаптер LMX: ml.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5774) · [nnom_local.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-403) · [Адаптер LMX: ml.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5774)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:403 (nnom: local_leaky_relu_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-403) · [Адаптер LMX: ml.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5774)


<a id="method-capi_408d82f162886641"></a>
## `local_maxpool_q15_CHW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q15_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_maxpool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_maxpool_q15_CHW`](../ml.lm2#L4542):**

```lm2
ml\nnom\local_maxpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local_q15.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-156)

Источник: [nnom_local.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-574) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-574) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-586) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-577) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-575) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-576) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-584) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-585) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-578) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-579) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-580) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-581) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-582) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-583) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:574 (nnom: local_maxpool_q15_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-574) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511)


<a id="method-capi_f443cabe83bb9114"></a>
## `local_maxpool_q15_HWC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q15_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_maxpool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_maxpool_q15_HWC`](../ml.lm2#L4561):**

```lm2
ml\nnom\local_maxpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local_q15.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-112)

Источник: [nnom_local.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-559) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-559) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-571) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-562) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-560) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-561) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-569) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-570) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-563) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-564) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-565) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-566) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-567) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-568) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:559 (nnom: local_maxpool_q15_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-559) · [Адаптер LMX: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511)


<a id="method-capi_4ffc1ce146e3a577"></a>
## `local_maxpool_q7_CHW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q7_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_maxpool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_maxpool_q7_CHW`](../ml.lm2#L4966):**

```lm2
ml\nnom\local_maxpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-158)

Источник: [nnom_local.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-115) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-115) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-127) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-118) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-116) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-117) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-125) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-126) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-119) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-120) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-121) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-122) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-123) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-124) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:115 (nnom: local_maxpool_q7_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-115) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)


<a id="method-capi_4adb7d56989960f2"></a>
## `local_maxpool_q7_HWC`

изменено из CMSIS-NN test_ref

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q7_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_maxpool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_maxpool_q7_HWC`](../ml.lm2#L4986):**

```lm2
ml\nnom\local_maxpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-114)

Источник: [nnom_local.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-99) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-100) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-100) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-112) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-103) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-101) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-102) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-110) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-111) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-104) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-105) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-106) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-107) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-108) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-109) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:100 (nnom: local_maxpool_q7_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-100) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)


<a id="method-capi_ab994b9a68ea22f5"></a>
## `local_mult_q15`

матричные операции q15

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSrcA` | `@q15_t` | Первый входной вектор с фиксированной точкой; вычитание вычисляет pSrcA минус pSrcB. † |
| `pSrcB` | `@q15_t` | Второй входной вектор с фиксированной точкой, используемый поэлементно с pSrcA. † |
| `pDst` | `@q15_t` | Выход для сдвинутого и насыщенного результата поэлементной арифметики. † |
| `out_shift` | `const: uint16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `blockSize` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_mult_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Нативный результат:** `void`.

**Форма вызова [`local_mult_q15`](../ml.lm2#L5633):**

```lm2
ml\nnom\local_mult_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**Реализация C:** [nnom_local_q15.c:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1481)

Источник: [nnom_local_q15.c:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1480) · [nnom_local.h:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-871) · [Адаптер LMX: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:871 (nnom: local_mult_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-871) · [Адаптер LMX: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)


<a id="method-capi_12671a65615b7f43"></a>
## `local_mult_q7`

матричные операции

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSrcA` | `@q7_t` | Первый входной вектор с фиксированной точкой; вычитание вычисляет pSrcA минус pSrcB. † |
| `pSrcB` | `@q7_t` | Второй входной вектор с фиксированной точкой, используемый поэлементно с pSrcA. † |
| `pDst` | `@q7_t` | Выход для сдвинутого и насыщенного результата поэлементной арифметики. † |
| `out_shift` | `const: uint16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `blockSize` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_mult_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Нативный результат:** `void`.

**Форма вызова [`local_mult_q7`](../ml.lm2#L5811):**

```lm2
ml\nnom\local_mult_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**Реализация C:** [nnom_local.c:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1537)

Источник: [nnom_local.c:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1536) · [nnom_local.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-421) · [Адаптер LMX: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788) · [nnom_local.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-422) · [Адаптер LMX: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:422 (nnom: local_mult_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-422) · [Адаптер LMX: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)


<a id="method-capi_c3de18ac2dffebc1"></a>
## `local_multiple_add_q15`

матричная операция Q15

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p_dst` | `@q15_t` | Выходной вектор для поэлементного объединения всех входных блоков. † |
| `out_shift` | `const: int16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `block_size` | `uint32_t` | Число элементов с фиксированной точкой в каждом входном/выходном блоке. † |
| `num_block` | `uint32_t` | Число входных блоков, объединяемых поэлементно. † |
| `p_src` | `@@q15_t` | Массив указателей входных блоков; вычитание начинает с первого блока и вычитает последующие. † |

```c
void local_multiple_add_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

**Нативный результат:** `void`.

**Форма вызова [`local_multiple_add_q15`](../ml.lm2#L5553):**

```lm2
ml\nnom\local_multiple_add_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**Реализация C:** [nnom_local_q15.c:1527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1527)

Источник: [nnom_local.h:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-852) · [Адаптер LMX: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539) · [nnom_local.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-853) · [Адаптер LMX: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:853 (nnom: local_multiple_add_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-853) · [Адаптер LMX: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)


<a id="method-capi_e400495a2f4b932d"></a>
## `local_multiple_add_q7`

принять несколько блоков (>2) в качестве входных данных

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p_dst` | `@q7_t` | Выходной вектор для поэлементного объединения всех входных блоков. † |
| `out_shift` | `const: int16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `block_size` | `uint32_t` | Число элементов с фиксированной точкой в каждом входном/выходном блоке. † |
| `num_block` | `uint32_t` | Число входных блоков, объединяемых поэлементно. † |
| `p_src` | `@@q7_t` | Массив указателей входных блоков; вычитание начинает с первого блока и вычитает последующие. † |

```c
void local_multiple_add_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

**Нативный результат:** `void`.

**Форма вызова [`local_multiple_add_q7`](../ml.lm2#L5731):**

```lm2
ml\nnom\local_multiple_add_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**Реализация C:** [nnom_local.c:1584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1584)

Источник: [nnom_local.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-430) · [Адаптер LMX: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717) · [nnom_local.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-431) · [Адаптер LMX: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:431 (nnom: local_multiple_add_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-431) · [Адаптер LMX: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)


<a id="method-capi_7b41d6f7cb8a8d1a"></a>
## `local_multiple_mult_q15`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p_dst` | `@q15_t` | Выходной вектор для поэлементного объединения всех входных блоков. † |
| `out_shift` | `const: int16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `block_size` | `uint32_t` | Число элементов с фиксированной точкой в каждом входном/выходном блоке. † |
| `num_block` | `uint32_t` | Число входных блоков, объединяемых поэлементно. † |
| `p_src` | `@@q15_t` | Массив указателей входных блоков; вычитание начинает с первого блока и вычитает последующие. † |

```c
void local_multiple_mult_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

**Нативный результат:** `void`.

**Форма вызова [`local_multiple_mult_q15`](../ml.lm2#L5563):**

```lm2
ml\nnom\local_multiple_mult_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**Реализация C:** [nnom_local_q15.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1545)

Источник: [nnom_local.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-859) · [Адаптер LMX: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:859 (nnom: local_multiple_mult_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-859) · [Адаптер LMX: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)


<a id="method-capi_26ca8bca21f5b1b0"></a>
## `local_multiple_mult_q7`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p_dst` | `@q7_t` | Выходной вектор для поэлементного объединения всех входных блоков. † |
| `out_shift` | `const: int16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `block_size` | `uint32_t` | Число элементов с фиксированной точкой в каждом входном/выходном блоке. † |
| `num_block` | `uint32_t` | Число входных блоков, объединяемых поэлементно. † |
| `p_src` | `@@q7_t` | Массив указателей входных блоков; вычитание начинает с первого блока и вычитает последующие. † |

```c
void local_multiple_mult_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

**Нативный результат:** `void`.

**Форма вызова [`local_multiple_mult_q7`](../ml.lm2#L5741):**

```lm2
ml\nnom\local_multiple_mult_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**Реализация C:** [nnom_local.c:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1602)

Источник: [nnom_local.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-437) · [Адаптер LMX: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:437 (nnom: local_multiple_mult_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-437) · [Адаптер LMX: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)


<a id="method-capi_a95edd4ff8d33653"></a>
## `local_multiple_sub_q15`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p_dst` | `@q15_t` | Выходной вектор для поэлементного объединения всех входных блоков. † |
| `out_shift` | `const: int16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `block_size` | `uint32_t` | Число элементов с фиксированной точкой в каждом входном/выходном блоке. † |
| `num_block` | `uint32_t` | Число входных блоков, объединяемых поэлементно. † |
| `p_src` | `@@q15_t` | Массив указателей входных блоков; вычитание начинает с первого блока и вычитает последующие. † |

```c
void local_multiple_sub_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

**Нативный результат:** `void`.

**Форма вызова [`local_multiple_sub_q15`](../ml.lm2#L5573):**

```lm2
ml\nnom\local_multiple_sub_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**Реализация C:** [nnom_local_q15.c:1563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1563)

Источник: [nnom_local.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-865) · [Адаптер LMX: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:865 (nnom: local_multiple_sub_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-865) · [Адаптер LMX: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)


<a id="method-capi_5a6a737658dea3b3"></a>
## `local_multiple_sub_q7`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p_dst` | `@q7_t` | Выходной вектор для поэлементного объединения всех входных блоков. † |
| `out_shift` | `const: int16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `block_size` | `uint32_t` | Число элементов с фиксированной точкой в каждом входном/выходном блоке. † |
| `num_block` | `uint32_t` | Число входных блоков, объединяемых поэлементно. † |
| `p_src` | `@@q7_t` | Массив указателей входных блоков; вычитание начинает с первого блока и вычитает последующие. † |

```c
void local_multiple_sub_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

**Нативный результат:** `void`.

**Форма вызова [`local_multiple_sub_q7`](../ml.lm2#L5751):**

```lm2
ml\nnom\local_multiple_sub_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**Реализация C:** [nnom_local.c:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1620)

Источник: [nnom_local.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-443) · [Адаптер LMX: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:443 (nnom: local_multiple_sub_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-443) · [Адаптер LMX: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)


<a id="method-capi_af565c87001dd118"></a>
## `local_q15_to_q7`

q15 сдвигается на q7

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @q15_t` | Исходный вектор с фиксированной точкой для преобразования в другую разрядность хранения. † |
| `des` | `@q7_t` | Выходной вектор преобразованных значений с фиксированной точкой. † |
| `shift` | `uint32_t` | Число битов правого сдвига перед сужением каждого значения до q7. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_q15_to_q7 ( const q15_t * src , q7_t * des , uint32_t shift , uint32_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`local_q15_to_q7`](../ml.lm2#L4871):**

```lm2
ml\nnom\local_q15_to_q7(input_src input_des input_shift input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сдвиг вправо с q15 на q7

</details>

**Реализация C:** [nnom_local.c:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1680)

Источник: [nnom_local.c:1679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1679) · [nnom_local.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-883) · [Адаптер LMX: ml.lm2:4860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4860) · [nnom_local.h:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-884) · [Адаптер LMX: ml.lm2:4860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4860)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:884 (nnom: local_q15_to_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-884) · [Адаптер LMX: ml.lm2:4860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4860)


<a id="method-capi_909686fa87dd70c8"></a>
## `local_q7_to_q15`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @q7_t` | Исходный вектор с фиксированной точкой для преобразования в другую разрядность хранения. † |
| `des` | `@q15_t` | Выходной вектор преобразованных значений с фиксированной точкой. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_q7_to_q15 ( const q7_t * src , q15_t * des , uint32_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`local_q7_to_q15`](../ml.lm2#L5373):**

```lm2
ml\nnom\local_q7_to_q15(input_src input_des input_size)
```

**Реализация C:** [nnom_local.c:1659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1659)

Источник: [nnom_local.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-881) · [Адаптер LMX: ml.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5365)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:881 (nnom: local_q7_to_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-881) · [Адаптер LMX: ml.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5365)


<a id="method-capi_6a90022faed36907"></a>
## `local_q7_to_q15_no_shift`

Конвертировать Q7 в Q15

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @q7_t` | Исходный вектор с фиксированной точкой для преобразования в другую разрядность хранения. † |
| `des` | `@q15_t` | Выходной вектор преобразованных значений с фиксированной точкой. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_q7_to_q15_no_shift ( const q7_t * src , q15_t * des , uint32_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`local_q7_to_q15_no_shift`](../ml.lm2#L5381):**

```lm2
ml\nnom\local_q7_to_q15_no_shift(input_src input_des input_size)
```

**Реализация C:** [nnom_local.c:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1639)

Источник: [nnom_local.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-879) · [Адаптер LMX: ml.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5365) · [nnom_local.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-880) · [Адаптер LMX: ml.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5365)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:880 (nnom: local_q7_to_q15_no_shift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-880) · [Адаптер LMX: ml.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5365)


<a id="method-capi_4ead1e2c9459960c"></a>
## `local_relu_q15`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q15_t` | Вектор активаций, преобразуемый на месте. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_relu_q15 ( q15_t * data , uint32_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`local_relu_q15`](../ml.lm2#L5670):**

```lm2
ml\nnom\local_relu_q15(input_data input_size)
```

**Реализация C:** [nnom_local_q15.c:1397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1397)

Источник: [nnom_local.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-892) · [Адаптер LMX: ml.lm2:5664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5664)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:892 (nnom: local_relu_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-892) · [Адаптер LMX: ml.lm2:5664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5664)


<a id="method-capi_b200530f3662577b"></a>
## `local_relu_q7`

релю

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q7_t` | Вектор активаций, преобразуемый на месте. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_relu_q7 ( q7_t * data , uint32_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`local_relu_q7`](../ml.lm2#L5833):**

```lm2
ml\nnom\local_relu_q7(input_data input_size)
```

**Реализация C:** [nnom_local.c:1493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1493)

Источник: [nnom_local.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-399) · [Адаптер LMX: ml.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5826) · [nnom_local.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-400) · [Адаптер LMX: ml.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5826)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:400 (nnom: local_relu_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-400) · [Адаптер LMX: ml.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5826)


<a id="method-capi_65b0a0ed56fddd45"></a>
## `local_sigmoid_q15`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q15_t` | Вектор активаций, преобразуемый на месте. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |
| `int_width` | `uint16_t` | Число целых битов входа активации для масштабирования индекса таблицы. † |

```c
void local_sigmoid_q15 ( q15_t * data , uint32_t size , uint16_t int_width )
```

**Нативный результат:** `void`.

**Форма вызова [`local_sigmoid_q15`](../ml.lm2#L5705):**

```lm2
ml\nnom\local_sigmoid_q15(input_data input_size input_int_width)
```

**Реализация C:** [nnom_local_q15.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1470)

Источник: [nnom_local.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-895) · [Адаптер LMX: ml.lm2:5697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5697)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:895 (nnom: local_sigmoid_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-895) · [Адаптер LMX: ml.lm2:5697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5697)


<a id="method-capi_adc607277fd0289a"></a>
## `local_sigmoid_q7`

сигмовидная

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q7_t` | Вектор активаций, преобразуемый на месте. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |
| `int_width` | `int16_t` | Число целых битов входа активации для масштабирования индекса таблицы. † |

```c
void local_sigmoid_q7 ( q7_t * data , uint32_t size , int16_t int_width )
```

**Нативный результат:** `void`.

**Форма вызова [`local_sigmoid_q7`](../ml.lm2#L5868):**

```lm2
ml\nnom\local_sigmoid_q7(input_data input_size input_int_width)
```

**Реализация C:** [nnom_local.c:1423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1423)

Источник: [nnom_local.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-393) · [Адаптер LMX: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859) · [nnom_local.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-394) · [Адаптер LMX: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:394 (nnom: local_sigmoid_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-394) · [Адаптер LMX: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859)


<a id="method-capi_542cee777b1c4e32"></a>
## `local_softmax_q15`

Этот softmax является копией реализации ARM CMSIS , поскольку он эффективен и написан на чистом C. исходная реализация: https://github.com/ARM-software/CMSIS_5/blob/develop/CMSIS/NN/Source/SoftmaxFunctions/arm_softmax_q15.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vec_in` | `const: @q15_t` | Входной вектор оценок для softmax с фиксированной точкой. † |
| `dim_vec` | `const: uint16_t` | Число оценок и выходных классов в векторе. † |
| `p_out` | `@q15_t` | Буфер квантованных выходных значений softmax. † |

```c
void local_softmax_q15 ( const q15_t * vec_in , const uint16_t dim_vec , q15_t * p_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_softmax_q15`](../ml.lm2#L4785):**

```lm2
ml\nnom\local_softmax_q15(input_vec_in input_dim_vec input_p_out)
```

**Реализация C:** [nnom_local_q15.c:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1277)

Источник: [nnom_local_q15.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1275) · [nnom_local.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-889) · [Адаптер LMX: ml.lm2:4774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4774)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:889 (nnom: local_softmax_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-889) · [Адаптер LMX: ml.lm2:4774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4774)


<a id="method-capi_c02dcdd3d953a14c"></a>
## `local_softmax_q7`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vec_in` | `const: @q7_t` | Входной вектор оценок для softmax с фиксированной точкой. † |
| `dim_vec` | `const: uint32_t` | Число оценок и выходных классов в векторе. † |
| `p_out` | `@q7_t` | Буфер квантованных выходных значений softmax. † |

```c
void local_softmax_q7 ( const q7_t * vec_in , const uint32_t dim_vec , q7_t * p_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_softmax_q7`](../ml.lm2#L5289):**

```lm2
ml\nnom\local_softmax_q7(input_vec_in input_dim_vec input_p_out)
```

**Реализация C:** [nnom_local.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1300)

Источник: [nnom_local.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-391) · [Адаптер LMX: ml.lm2:5281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5281)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:391 (nnom: local_softmax_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-391) · [Адаптер LMX: ml.lm2:5281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5281)


<a id="method-capi_194e08b040fb2252"></a>
## `local_sub_q15`

суб

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSrcA` | `@q15_t` | Первый входной вектор с фиксированной точкой; вычитание вычисляет pSrcA минус pSrcB. † |
| `pSrcB` | `@q15_t` | Второй входной вектор с фиксированной точкой, используемый поэлементно с pSrcA. † |
| `pDst` | `@q15_t` | Выход для сдвинутого и насыщенного результата поэлементной арифметики. † |
| `out_shift` | `const: uint16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `blockSize` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_sub_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Нативный результат:** `void`.

**Форма вызова [`local_sub_q15`](../ml.lm2#L5643):**

```lm2
ml\nnom\local_sub_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**Реализация C:** [nnom_local_q15.c:1511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1511)

Источник: [nnom_local.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-876) · [Адаптер LMX: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610) · [nnom_local.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-877) · [Адаптер LMX: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:877 (nnom: local_sub_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-877) · [Адаптер LMX: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)


<a id="method-capi_8674fc489d694411"></a>
## `local_sub_q7`

суб

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSrcA` | `@q7_t` | Первый входной вектор с фиксированной точкой; вычитание вычисляет pSrcA минус pSrcB. † |
| `pSrcB` | `@q7_t` | Второй входной вектор с фиксированной точкой, используемый поэлементно с pSrcA. † |
| `pDst` | `@q7_t` | Выход для сдвинутого и насыщенного результата поэлементной арифметики. † |
| `out_shift` | `const: uint16_t` | Число битов правого сдвига для переквантования накопленного результата. † |
| `blockSize` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |

```c
void local_sub_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Нативный результат:** `void`.

**Форма вызова [`local_sub_q7`](../ml.lm2#L5821):**

```lm2
ml\nnom\local_sub_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**Реализация C:** [nnom_local.c:1567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1567)

Источник: [nnom_local.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-427) · [Адаптер LMX: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788) · [nnom_local.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-428) · [Адаптер LMX: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:428 (nnom: local_sub_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-428) · [Адаптер LMX: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)


<a id="method-capi_40b437190c6ce622"></a>
## `local_sumpool_q15_CHW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `output_shift` | `const: uint16_t` | Right shift для output. |
| `bufferA` | `@q7_t` | Buffer для local storage размером 4*output_size. |
| `Im_out` | `@q15_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_sumpool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_sumpool_q15_CHW`](../ml.lm2#L4443):**

```lm2
ml\nnom\local_sumpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local_q15.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-277)

Источник: [nnom_local.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-605) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-605) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-618) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-608) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-606) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-607) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-615) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-616) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-609) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-610) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-617) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-611) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-612) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-613) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-614) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:605 (nnom: local_sumpool_q15_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-605) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)


<a id="method-capi_7a90846fde5fd2d4"></a>
## `local_sumpool_q15_HWC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `output_shift` | `const: uint16_t` | Right shift для output. |
| `bufferA` | `@q7_t` | Buffer для local storage размером 4*output_size. |
| `Im_out` | `@q15_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_sumpool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_sumpool_q15_HWC`](../ml.lm2#L4463):**

```lm2
ml\nnom\local_sumpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local_q15.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-203)

Источник: [nnom_local.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-589) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-589) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-602) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-592) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-590) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-591) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-599) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-600) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-593) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-594) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-601) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-595) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-596) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-597) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-598) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:589 (nnom: local_sumpool_q15_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-589) · [Адаптер LMX: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)


<a id="method-capi_fc4cd25a95722229"></a>
## `local_sumpool_q7_CHW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `bufferA` | `@q7_t` | Buffer для local storage размером 4*output_size. |
| `Im_out` | `@q7_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_sumpool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_sumpool_q7_CHW`](../ml.lm2#L5005):**

```lm2
ml\nnom\local_sumpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-279)

Источник: [nnom_local.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-145) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-145) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-157) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-148) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-146) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-147) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-155) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-156) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-149) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-150) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-151) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-152) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-153) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-154) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:145 (nnom: local_sumpool_q7_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-145) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)


<a id="method-capi_b060a1ac8c5c4e8b"></a>
## `local_sumpool_q7_HWC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `padding_x` | `const: uint16_t` | Padding sizes. |
| `padding_y` | `const: uint16_t` | Padding sizes. |
| `stride_x` | `const: uint16_t` | шагать |
| `stride_y` | `const: uint16_t` | шагать |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `bufferA` | `@q7_t` | Buffer для local storage размером 4*output_size. |
| `Im_out` | `@q7_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_sumpool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_sumpool_q7_HWC`](../ml.lm2#L5024):**

```lm2
ml\nnom\local_sumpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-206)

Источник: [nnom_local.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-130) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-130) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-142) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-133) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-131) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-132) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-140) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-141) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-134) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-135) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-136) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-137) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-138) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-139) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:130 (nnom: local_sumpool_q7_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-130) · [Адаптер LMX: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)


<a id="method-capi_847018e101398e20"></a>
## `local_tanh_q15`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q15_t` | Вектор активаций, преобразуемый на месте. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |
| `int_width` | `uint16_t` | Число целых битов входа активации для масштабирования индекса таблицы. † |

```c
void local_tanh_q15 ( q15_t * data , uint32_t size , uint16_t int_width )
```

**Нативный результат:** `void`.

**Форма вызова [`local_tanh_q15`](../ml.lm2#L5712):**

```lm2
ml\nnom\local_tanh_q15(input_data input_size input_int_width)
```

**Реализация C:** [nnom_local_q15.c:1475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1475)

Источник: [nnom_local.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-896) · [Адаптер LMX: ml.lm2:5697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5697)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:896 (nnom: local_tanh_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-896) · [Адаптер LMX: ml.lm2:5697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5697)


<a id="method-capi_06fc2f1eed57e910"></a>
## `local_tanh_q7`

Тань

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@q7_t` | Вектор активаций, преобразуемый на месте. † |
| `size` | `uint32_t` | Число обрабатываемых элементов с фиксированной точкой. † |
| `int_width` | `int16_t` | Число целых битов входа активации для масштабирования индекса таблицы. † |

```c
void local_tanh_q7 ( q7_t * data , uint32_t size , int16_t int_width )
```

**Нативный результат:** `void`.

**Форма вызова [`local_tanh_q7`](../ml.lm2#L5876):**

```lm2
ml\nnom\local_tanh_q7(input_data input_size input_int_width)
```

**Реализация C:** [nnom_local.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1456)

Источник: [nnom_local.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-396) · [Адаптер LMX: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859) · [nnom_local.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-397) · [Адаптер LMX: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:397 (nnom: local_tanh_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-397) · [Адаптер LMX: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859)


<a id="method-capi_5175b80c9264e0ba"></a>
## `local_up_sampling_q15_CHW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q15_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_up_sampling_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_up_sampling_q15_CHW`](../ml.lm2#L4491):**

```lm2
ml\nnom\local_up_sampling_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local_q15.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-386)

Источник: [nnom_local.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-632) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-632) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-640) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-635) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-633) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-634) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-638) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-639) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-636) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-637) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:632 (nnom: local_up_sampling_q15_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-632) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468)


<a id="method-capi_cf06dbd33f931166"></a>
## `local_up_sampling_q15_HWC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q15_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_up_sampling_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_up_sampling_q15_HWC`](../ml.lm2#L4506):**

```lm2
ml\nnom\local_up_sampling_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local_q15.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-354)

Источник: [nnom_local.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-621) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-621) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-629) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-624) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-622) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-623) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-627) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-628) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-625) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-626) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:621 (nnom: local_up_sampling_q15_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-621) · [Адаптер LMX: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468)


<a id="method-capi_b8aac59256ded00d"></a>
## `local_up_sampling_q7_CHW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q7_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_up_sampling_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_up_sampling_q7_CHW`](../ml.lm2#L5052):**

```lm2
ml\nnom\local_up_sampling_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**Реализация C:** [nnom_local.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-387)

Источник: [nnom_local.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-172) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-172) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-395) · [nnom_local.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-175) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-173) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-174) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-178) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-179) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-176) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-177) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:172 (nnom: local_up_sampling_q7_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-172) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029)


<a id="method-capi_681bd15372495969"></a>
## `local_up_sampling_q7_HWC`

настроенное объединение образцов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x, или ширина W, input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y, или высота H, input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `dim_kernel_x` | `const: uint16_t` | Размер window kernel. |
| `dim_kernel_y` | `const: uint16_t` | Размер window kernel. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x, или ширина W, output image. |
| `dim_im_out_y` | `const: uint16_t` | Dimension y, или высота H, output image. |
| `bufferA` | `@q7_t` | Buffer для local storage; в текущей версии NULL. |
| `Im_out` | `@q7_t` | Буфер квантованной карты признаков после объединения или увеличения в указанном функцией порядке CHW/HWC. † |

```c
void local_up_sampling_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Нативный результат:** `void`.

**Форма вызова [`local_up_sampling_q7_HWC`](../ml.lm2#L5068):**

```lm2
ml\nnom\local_up_sampling_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

<a id="worked-capi_681bd15372495969"></a>
**Пример на LMX · `local_up_sampling_q7_HWC`**

Посчитаем вызовы `local_up_sampling_q7_HWC` при обработке очередного элемента.

```lm2
if: hasItem
    ml\nnom\local_up_sampling_q7_HWC(Im_in dim_im_in_x dim_im_in_y ch_im_in dim_kernel_x dim_kernel_y dim_im_out_x dim_im_out_y bufferA Im_out)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [nnom_local.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-355)

Источник: [nnom_local.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-160) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-161) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-161) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-363) · [nnom_local.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-164) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-162) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-163) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-167) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-168) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-165) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-166) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:161 (nnom: local_up_sampling_q7_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-161) · [Адаптер LMX: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029)


<a id="method-capi_e5f9854b4ca84c6a"></a>
## `local_zero_padding_CHW_q15`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `padding_top` | `const: uint16_t` | Padding size по y. |
| `padding_bottom` | `const: uint16_t` | Padding size по y. |
| `padding_left` | `const: uint16_t` | Padding size по x. |
| `padding_right` | `const: uint16_t` | Padding size по x. |
| `Im_out` | `@q15_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Высота выходной карты признаков после обрезки или нулевого дополнения. † |

```c
void local_zero_padding_CHW_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Нативный результат:** `void`.

**Форма вызова [`local_zero_padding_CHW_q15`](../ml.lm2#L4620):**

```lm2
ml\nnom\local_zero_padding_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**Реализация C:** [nnom_local_q15.c:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-909)

Источник: [nnom_local.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-776) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-776) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-784) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-779) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-777) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-778) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-785) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-781) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-782) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-783) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-780) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:776 (nnom: local_zero_padding_CHW_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-776) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)


<a id="method-capi_4c50973bce36f336"></a>
## `local_zero_padding_CHW_q7`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `padding_top` | `const: uint16_t` | Padding size по y. |
| `padding_bottom` | `const: uint16_t` | Padding size по y. |
| `padding_left` | `const: uint16_t` | Padding size по x. |
| `padding_right` | `const: uint16_t` | Padding size по x. |
| `Im_out` | `@q7_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Высота выходной карты признаков после обрезки или нулевого дополнения. † |

```c
void local_zero_padding_CHW_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Нативный результат:** `void`.

**Форма вызова [`local_zero_padding_CHW_q7`](../ml.lm2#L5127):**

```lm2
ml\nnom\local_zero_padding_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**Реализация C:** [nnom_local.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-908)

Источник: [nnom_local.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-317) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-317) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-325) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-320) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-318) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-319) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-326) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-322) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-323) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-324) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-321) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:317 (nnom: local_zero_padding_CHW_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-317) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)


<a id="method-capi_443afb356b10bdfc"></a>
## `local_zero_padding_HWC_q15`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q15_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `padding_top` | `const: uint16_t` | Padding size по y. |
| `padding_bottom` | `const: uint16_t` | Padding size по y. |
| `padding_left` | `const: uint16_t` | Padding size по x. |
| `padding_right` | `const: uint16_t` | Padding size по x. |
| `Im_out` | `@q15_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Высота выходной карты признаков после обрезки или нулевого дополнения. † |

```c
void local_zero_padding_HWC_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Нативный результат:** `void`.

**Форма вызова [`local_zero_padding_HWC_q15`](../ml.lm2#L4635):**

```lm2
ml\nnom\local_zero_padding_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**Реализация C:** [nnom_local_q15.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-869)

Источник: [nnom_local.h:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-764) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-764) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-772) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-767) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-765) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-766) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-773) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-769) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-770) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-771) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-768) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:764 (nnom: local_zero_padding_HWC_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-764) · [Адаптер LMX: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)


<a id="method-capi_630f6b16dab37e85"></a>
## `local_zero_padding_HWC_q7`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Im_in` | `const: @q7_t` | Input image. |
| `dim_im_in_x` | `const: uint16_t` | Dimension x input image. |
| `dim_im_in_y` | `const: uint16_t` | Dimension y input image. |
| `ch_im_in` | `const: uint16_t` | Число input image channels. |
| `padding_top` | `const: uint16_t` | Padding size по y. |
| `padding_bottom` | `const: uint16_t` | Padding size по y. |
| `padding_left` | `const: uint16_t` | Padding size по x. |
| `padding_right` | `const: uint16_t` | Padding size по x. |
| `Im_out` | `@q7_t` | Output image. |
| `dim_im_out_x` | `const: uint16_t` | Dimension x output image. |
| `dim_im_out_y` | `const: uint16_t` | Высота выходной карты признаков после обрезки или нулевого дополнения. † |

```c
void local_zero_padding_HWC_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Нативный результат:** `void`.

**Форма вызова [`local_zero_padding_HWC_q7`](../ml.lm2#L5142):**

```lm2
ml\nnom\local_zero_padding_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**Реализация C:** [nnom_local.c:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-868)

Источник: [nnom_local.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-305) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-305) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-313) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-308) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-306) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-307) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-314) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-310) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-311) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-312) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-309) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:305 (nnom: local_zero_padding_HWC_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-305) · [Адаптер LMX: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)


<a id="method-capi_f44b3b92028ee8aa"></a>
## `lstm_cell_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Ячейка рекуррентной нейросети и её состояние. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t lstm_cell_free ( nnom_rnn_cell_t * cell )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`lstm_cell_free`](../ml.lm2#L7157):**

```lm2
ml\nnom\lstm_cell_free(input_cell)
```

**Реализация C:** [nnom_lstm_cell.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-57)

Источник: [nnom_lstm_cell.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-56) · [Адаптер LMX: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_bce640b5ca2ea43a"></a>
## `lstm_cell_q7_q15_build`

buffer состояния и форма вычислительного buffer ячейки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Ячейка рекуррентной нейросети и её состояние. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t lstm_cell_q7_q15_build ( nnom_rnn_cell_t * cell )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`lstm_cell_q7_q15_build`](../ml.lm2#L7163):**

```lm2
ml\nnom\lstm_cell_q7_q15_build(input_cell)
```

**Реализация C:** [nnom_lstm_cell.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-87)

Источник: [nnom_lstm_cell.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-86) · [nnom_lstm_cell.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-57) · [Адаптер LMX: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_44b0f0afab157e7f"></a>
## `lstm_cell_q7_q15_run`

Q7 ввод-вывод Q7 веса Q15 состояния и промежуточный buffer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Ячейка рекуррентной нейросети и её состояние. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t lstm_cell_q7_q15_run ( nnom_rnn_cell_t * cell )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`lstm_cell_q7_q15_run`](../ml.lm2#L7169):**

```lm2
ml\nnom\lstm_cell_q7_q15_run(input_cell)
```

**Реализация C — варианты исходников:** [nnom_lstm_cell.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-121) · [nnom_lstm_cell.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-230)

Источник: [nnom_lstm_cell.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-118) · [nnom_lstm_cell.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-58) · [Адаптер LMX: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_235e70255d7117bf"></a>
## `lstm_cell_s`

LSTM

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_lstm_cell_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_rnn_cell_t`.

```c
nnom_rnn_cell_t * lstm_cell_s ( const nnom_lstm_cell_config_t * config )
```

**Нативный результат:** `nnom_rnn_cell_t *`.

**Форма вызова [`lstm_cell_s`](../ml.lm2#L6622):**

```lm2
ml\nnom\lstm_cell_s(input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LSTM RNN
unit = форма вывода, type активации

</details>

**Реализация C:** [nnom_lstm_cell.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-30)

Источник: [nnom_lstm_cell.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-27) · [nnom_lstm_cell.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:6615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6615) · [nnom_lstm_cell.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-54) · [Адаптер LMX: ml.lm2:6615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6615)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a220b2beb5d5ba6c"></a>
## `maxpool_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t maxpool_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`maxpool_build`](../ml.lm2#L6948):**

```lm2
ml\nnom\maxpool_build(input_layer)
```

**Реализация C:** [nnom_maxpool.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-101)

Источник: [nnom_maxpool.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-51) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_maxpool.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-52) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a5a2f23e1621dee7"></a>
## `maxpool_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t maxpool_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`maxpool_run`](../ml.lm2#L6953):**

```lm2
ml\nnom\maxpool_run(input_layer)
```

**Реализация C:** [nnom_maxpool.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-134)

Источник: [nnom_maxpool.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_0b65c94c7823725a"></a>
## `maxpool_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_pool_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * maxpool_s ( const nnom_pool_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`maxpool_s`](../ml.lm2#L6660):**

```lm2
ml\nnom\maxpool_s(input_config)
```

**Реализация C:** [nnom_maxpool.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-27)

Источник: [nnom_maxpool.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-55) · [Адаптер LMX: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648) · [nnom_maxpool.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-56) · [Адаптер LMX: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_6f9957fd5ab7ac5b"></a>
## `model_compile`

скомпилировать как функциональную модель

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@nnom_model_t` | Модель нейросети и состояние её выполнения. † |
| `input` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |
| `output` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t model_compile ( nnom_model_t * m , nnom_layer_t * input , nnom_layer_t * output )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`model_compile`](../ml.lm2#L5445):**

```lm2
ml\nnom\model_compile(input_m input_input input_output)
```

<details>
<summary>Подробности из документации библиотеки</summary>

compiler можно использовать как для последовательной, так и для функциональной модели.
выходной слой является необязательным только тогда, когда модель представляет собой одну выходную модель. В этом случае, если выход = NULL, компиляция сможет найти его самостоятельно.

</details>

**Реализация C:** [nnom.c:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-923)

Источник: [nnom.c:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-920) · [nnom.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-395) · [Адаптер LMX: ml.lm2:5435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5435) · [nnom.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-396) · [Адаптер LMX: ml.lm2:5435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5435)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:396 (nnom: model_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-396) · [Адаптер LMX: ml.lm2:5435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5435)


<a id="method-capi_4189e7286b35f95d"></a>
## `model_delete`

удалить модель.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@nnom_model_t` | Модель нейросети и состояние её выполнения. † |

```c
void model_delete ( nnom_model_t * m )
```

**Нативный результат:** `void`.

**Форма вызова [`model_delete`](../ml.lm2#L7076):**

```lm2
ml\nnom\model_delete(input_m)
```

**Реализация C:** [nnom.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-374)

Источник: [nnom.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-399) · [Адаптер LMX: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071) · [nnom.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-400) · [Адаптер LMX: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:400 (nnom: model_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-400) · [Адаптер LMX: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)


<a id="method-capi_1c37a8f442aa98db"></a>
## `model_delete_callback`

удалить обратный звонок.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@nnom_model_t` | Модель нейросети и состояние её выполнения. † |

```c
void model_delete_callback ( nnom_model_t * m )
```

**Нативный результат:** `void`.

**Форма вызова [`model_delete_callback`](../ml.lm2#L7082):**

```lm2
ml\nnom\model_delete_callback(input_m)
```

**Реализация C:** [nnom.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1086)

Источник: [nnom.c:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1085) · [nnom.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-408) · [Адаптер LMX: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071) · [nnom.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-409) · [Адаптер LMX: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:409 (nnom: model_delete_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-409) · [Адаптер LMX: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)


<a id="method-capi_4af639a35d49546d"></a>
## `model_io_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@nnom_model_t` | Модель нейросети и состояние её выполнения. † |

```c
void model_io_format ( nnom_model_t * m )
```

**Нативный результат:** `void`.

**Форма вызова [`model_io_format`](../ml.lm2#L7087):**

```lm2
ml\nnom\model_io_format(input_m)
```

**Реализация C:** [nnom_utils.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-376)

Источник: [nnom_utils.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-85) · [Адаптер LMX: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_bfc2dba0cdc0c6c2"></a>
## `model_run`

сделать прогноз

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@nnom_model_t` | Модель нейросети и состояние её выполнения. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t model_run ( nnom_model_t * m )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`model_run`](../ml.lm2#L7061):**

```lm2
ml\nnom\model_run(input_m)
```

<details>
<summary>Подробности из документации библиотеки</summary>

запустить все слои.

</details>

**Реализация C:** [nnom.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1070)

Источник: [nnom.c:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1069) · [nnom.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-397) · [Адаптер LMX: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7055) · [nnom.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-398) · [Адаптер LMX: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7055)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:398 (nnom: model_run)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-398) · [Адаптер LMX: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7055)


<a id="method-capi_cfe9fa3a0141f2d4"></a>
## `model_set_callback`

callback, вызываемый после завершения вычислений каждого слоя. этот callback должен возвращать NN_SUCCESS для непрерывного запуска модели. в противном случае модель будет возвращена с кодом ERROR. эта function возвращает NN_LENGTH_ERROR, если callback уже установлен на другое.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@nnom_model_t` | Модель нейросети и состояние её выполнения. † |
| `layer_callback` | `model_set_callback_layer_callback_callback` | Обработчик, вызываемый с моделью и текущим слоем при выполнении модели. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t model_set_callback ( nnom_model_t * m , nnom_status_t ( * layer_callback ) ( nnom_model_t * m , nnom_layer_t * layer ) )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`model_set_callback`](../ml.lm2#L5411):**

```lm2
ml\nnom\model_set_callback(input_m input_layer_callback)
```

<details>
<summary>Подробности из документации библиотеки</summary>

callback, вызываемый после завершения вычислений каждого слоя.

</details>

**Реализация C:** [nnom.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1076)

Источник: [nnom.c:1075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1075) · [nnom.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-404) · [Адаптер LMX: ml.lm2:5400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5400) · [nnom.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-407) · [Адаптер LMX: ml.lm2:5400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5400)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:407 (nnom: model_set_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-407) · [Адаптер LMX: ml.lm2:5400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5400)


<a id="method-capi_32bbf2f276fc0b62"></a>
## `model_stat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@nnom_model_t` | Модель нейросети и состояние её выполнения. † |

```c
void model_stat ( nnom_model_t * m )
```

**Нативный результат:** `void`.

**Форма вызова [`model_stat`](../ml.lm2#L7092):**

```lm2
ml\nnom\model_stat(input_m)
```

**Реализация C:** [nnom_utils.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-338)

Источник: [nnom_utils.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a827a95ea21df106"></a>
## `mult_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t mult_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`mult_run`](../ml.lm2#L6958):**

```lm2
ml\nnom\mult_run(input_layer)
```

**Реализация C:** [nnom_matrix.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-209)

Источник: [nnom_matrix.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-49) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ed91d9abe44bc978"></a>
## `mult_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_matrix_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * mult_s ( const nnom_matrix_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`mult_s`](../ml.lm2#L6638):**

```lm2
ml\nnom\mult_s(input_config)
```

**Реализация C:** [nnom_matrix.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-46)

Источник: [nnom_matrix.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-54) · [Адаптер LMX: ml.lm2:6627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6627)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_498bf0d217341b38"></a>
## `new_model`

API модели создают или инициализируют модель

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@nnom_model_t` | Модель нейросети и состояние её выполнения. † |

**Тип результата LMX:** `@nnom_model_t`.

```c
nnom_model_t * new_model ( nnom_model_t * m )
```

**Нативный результат:** `nnom_model_t *`.

**Форма вызова [`new_model`](../ml.lm2#L7051):**

```lm2
ml\nnom\new_model(input_m)
```

<details>
<summary>Подробности из документации библиотеки</summary>

когда model=NULL, создается новая последовательная модель.

</details>

**Реализация C:** [nnom.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-271)

Источник: [nnom.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-270) · [nnom.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-390) · [Адаптер LMX: ml.lm2:7045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7045) · [nnom.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-392) · [Адаптер LMX: ml.lm2:7045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7045)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:392 (nnom: new_model)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-392) · [Адаптер LMX: ml.lm2:7045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7045)


<a id="method-capi_a64702b7b31e4b9e"></a>
## `new_tensor`

инициализировать/создать новый тензор

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `nnom_qtype_t` | Квантование на тензор или на ось, определяющее массивы масштаба и смещения. † |
| `num_dim` | `uint32_t` | Число измерений в создаваемой форме тензора. † |
| `num_channel` | `uint32_t` | Число каналов для размера метаданных квантования по оси. † |

**Тип результата LMX:** `@nnom_tensor_t`.

```c
nnom_tensor_t * new_tensor ( nnom_qtype_t type , uint32_t num_dim , uint32_t num_channel )
```

**Нативный результат:** `nnom_tensor_t *`.

**Форма вызова [`new_tensor`](../ml.lm2#L4339):**

```lm2
ml\nnom\new_tensor(input_type input_num_dim input_num_channel)
```

**Реализация C:** [nnom_tensor.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-53)

Источник: [nnom_tensor.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-52) · [nnom_tensor.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-25) · [Адаптер LMX: ml.lm2:4329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4329)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b0bda159d97e663a"></a>
## `nnom_alignto`

утилиты

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `size_t` | Размер или смещение, округляемое вверх до требуемой границы выравнивания. † |
| `alignment` | `uint32_t` | Граница выравнивания для округления значения вверх. † |

**Тип результата LMX:** `size_t`.

```c
size_t nnom_alignto ( size_t value , uint32_t alignment )
```

**Нативный результат:** `size_t`.

**Форма вызова [`nnom_alignto`](../ml.lm2#L5904):**

```lm2
ml\nnom\nnom_alignto(input_value input_alignment)
```

**Реализация C:** [nnom.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-90)

Источник: [nnom.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-379) · [Адаптер LMX: ml.lm2:5896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5896) · [nnom.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-380) · [Адаптер LMX: ml.lm2:5896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5896)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:380 (nnom: nnom_alignto)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-380) · [Адаптер LMX: ml.lm2:5896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5896)


<a id="method-capi_0f1704c0b0e1a48c"></a>
## `nnom_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Блок, ранее полученный через управление памятью NNoM. † |

```c
void nnom_free ( void * p )
```

**Нативный результат:** `void`.

**Форма вызова [`nnom_free`](../ml.lm2#L6474):**

```lm2
ml\nnom\nnom_free(input_p)
```

**Реализация C:** [nnom.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-55)

Источник: [nnom.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-337) · [Адаптер LMX: ml.lm2:6470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6470)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:337 (nnom: nnom_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-337) · [Адаптер LMX: ml.lm2:6470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6470)


<a id="method-capi_eccb218bda9e84a6"></a>
## `nnom_hook_length`

вернуть длину списков крючков

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hook` | `@nnom_layer_hook_t` | Связный список привязок слоёв, соединения которого подсчитываются. † |

**Тип результата LMX:** `size_t`.

```c
size_t nnom_hook_length ( nnom_layer_hook_t * hook )
```

**Нативный результат:** `size_t`.

**Форма вызова [`nnom_hook_length`](../ml.lm2#L6770):**

```lm2
ml\nnom\nnom_hook_length(input_hook)
```

**Реализация C:** [nnom.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-471)

Источник: [nnom.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-470) · [nnom.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-382) · [Адаптер LMX: ml.lm2:6764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6764)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:382 (nnom: nnom_hook_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-382) · [Адаптер LMX: ml.lm2:6764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6764)


<a id="method-capi_7a49946b58b65c95"></a>
## `nnom_io_length`

вернуть длину списков ввода-вывода

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `io` | `@nnom_layer_io_t` | Цепочка входных/выходных соединений для добавления или подсчёта дополнительных соединений. † |

**Тип результата LMX:** `size_t`.

```c
size_t nnom_io_length ( nnom_layer_io_t * io )
```

**Нативный результат:** `size_t`.

**Форма вызова [`nnom_io_length`](../ml.lm2#L6781):**

```lm2
ml\nnom\nnom_io_length(input_io)
```

<a id="worked-capi_7a49946b58b65c95"></a>
**Пример на LMX · `nnom_io_length`**

Сравним результат `nnom_io_length` с порогом 16, включая саму границу.

```lm2
size_t: measured := ml\nnom\nnom_io_length(io)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [nnom.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-457)

Источник: [nnom.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-456) · [nnom.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-381) · [Адаптер LMX: ml.lm2:6775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6775)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:381 (nnom: nnom_io_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-381) · [Адаптер LMX: ml.lm2:6775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6775)


<a id="method-capi_cf61a397c316f11c"></a>
## `nnom_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Число запрашиваемых или предоставленных байтов памяти NNoM. † |

**Тип результата LMX:** `@`.

```c
void * nnom_malloc ( size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`nnom_malloc`](../ml.lm2#L7294):**

```lm2
ml\nnom\nnom_malloc(input_size)
```

**Реализация C:** [nnom.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-36)

Источник: [nnom.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-336) · [Адаптер LMX: ml.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7289)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:336 (nnom: nnom_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-336) · [Адаптер LMX: ml.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7289)


<a id="method-capi_3074294852097c20"></a>
## `nnom_mem`

memory (malloc + memeset 0)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Число запрашиваемых или предоставленных байтов памяти NNoM. † |

**Тип результата LMX:** `@`.

```c
void * nnom_mem ( size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`nnom_mem`](../ml.lm2#L7300):**

```lm2
ml\nnom\nnom_mem(input_size)
```

**Реализация C:** [nnom.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-58)

Источник: [nnom.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-384) · [Адаптер LMX: ml.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7289) · [nnom.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-385) · [Адаптер LMX: ml.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7289)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:385 (nnom: nnom_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-385) · [Адаптер LMX: ml.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7289)


<a id="method-capi_efba9a4bb5a511cf"></a>
## `nnom_mem_stat`

узнать, сколько memory занято

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
size_t nnom_mem_stat ( void )
```

**Нативный результат:** `size_t`.

**Форма вызова [`nnom_mem_stat`](../ml.lm2#L6445):**

```lm2
ml\nnom\nnom_mem_stat()
```

**Реализация C:** [nnom.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-70)

Источник: [nnom.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-387) · [Адаптер LMX: ml.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6439) · [nnom.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-388) · [Адаптер LMX: ml.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6439)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:388 (nnom: nnom_mem_stat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-388) · [Адаптер LMX: ml.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6439)


<a id="method-capi_9bb8b97fe73956c4"></a>
## `nnom_predict`

-------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@nnom_model_t` | Модель нейросети и состояние её выполнения. † |
| `label` | `@uint32_t` | Принимает индекс класса, выбранного по выходу сети. † |
| `prob` | `@float` | Принимает выбранную выходную оценку, преобразованную в вероятность с плавающей точкой. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t nnom_predict ( nnom_model_t * m , uint32_t * label , float * prob )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`nnom_predict`](../ml.lm2#L5460):**

```lm2
ml\nnom\nnom_predict(input_m input_label input_prob)
```

<details>
<summary>Подробности из документации библиотеки</summary>

автономное прогнозирование API, этот API проверяет один набор данных, возвращает прогноз, возвращает прогнозируемую метку, возвращает NN_ARGUMENT_ERROR, если ошибка parameter

автономный прогноз API этот API проверяет один набор данных, возвращает прогноз

</details>

**Реализация C:** [nnom_utils.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-258)

Источник: [nnom_utils.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-256) · [nnom_utils.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-75) · [Адаптер LMX: ml.lm2:5450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5450) · [nnom_utils.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-81) · [Адаптер LMX: ml.lm2:5450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5450)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_6f2c772ed5a15183"></a>
## `nnom_set_static_buf`

локальные статические function, когда libc недоступна

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@` | Предоставленная область памяти для статического распределителя. † |
| `size` | `size_t` | Число запрашиваемых или предоставленных байтов памяти NNoM. † |

```c
void nnom_set_static_buf ( void * buf , size_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`nnom_set_static_buf`](../ml.lm2#L4365):**

```lm2
ml\nnom\nnom_set_static_buf(input_buf input_size)
```

**Реализация C:** [nnom.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-30)

Источник: [nnom.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-333) · [Адаптер LMX: ml.lm2:4358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4358) · [nnom.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-335) · [Адаптер LMX: ml.lm2:4358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4358)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:335 (nnom: nnom_set_static_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-335) · [Адаптер LMX: ml.lm2:4358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4358)


<a id="method-capi_f75e4129521a3dce"></a>
## `output_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t output_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова `output_build`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [nnom_output.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-31) · [Описание LMX: nnom_nnom.lmx:278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-278) · [nnom_output.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-32) · [Описание LMX: nnom_nnom.lmx:278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-278)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a9a3ade886a2bd94"></a>
## `output_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t output_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`output_run`](../ml.lm2#L6963):**

```lm2
ml\nnom\output_run(input_layer)
```

**Реализация C:** [nnom_output.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-51)

Источник: [nnom_output.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-33) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ecbc3275ff6b24d8"></a>
## `output_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_io_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * output_s ( const nnom_io_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`output_s`](../ml.lm2#L6599):**

```lm2
ml\nnom\output_s(input_config)
```

**Реализация C:** [nnom_output.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-23)

Источник: [nnom_output.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6587) · [nnom_output.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6587)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b25a2c00478f9bf8"></a>
## `prediction_create`

создать модель входных данных прогнозирования, pointer buf на выходные данные softwmax (временно, это можно извлечь из модели), размер выходных данных softmax (количество меток), верхний k, который необходимо записать.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@nnom_model_t` | Модель нейросети и состояние её выполнения. † |
| `buf_prediction` | `@int8_t` | Выходной буфер модели с квантованными оценками классов, обычно результат последнего softmax. † |
| `label_num` | `size_t` | Число меток классов и выходных оценок. † |
| `top_k_size` | `size_t` | Число рангов top-k для накопления статистики оценки. † |

**Тип результата LMX:** `@nnom_predict_t`.

```c
nnom_predict_t * prediction_create ( nnom_model_t * m , int8_t * buf_prediction , size_t label_num , size_t top_k_size )
```

**Нативный результат:** `nnom_predict_t *`.

**Форма вызова [`prediction_create`](../ml.lm2#L5430):**

```lm2
ml\nnom\prediction_create(input_m input_buf_prediction input_label_num input_top_k_size)
```

**Реализация C:** [nnom_utils.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-64)

Источник: [nnom_utils.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-60) · [nnom_utils.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:5416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5416) · [nnom_utils.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-51) · [Адаптер LMX: ml.lm2:5416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5416)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_212adfbffe9e46c0"></a>
## `prediction_delete`

освободить все ресурсы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pre` | `@nnom_predict_t` | Состояние оценки предсказаний: модель и выход, матрица ошибок, счётчики top-k и суммарное время. † |

```c
void prediction_delete ( nnom_predict_t * pre )
```

**Нативный результат:** `void`.

**Форма вызова [`prediction_delete`](../ml.lm2#L7103):**

```lm2
ml\nnom\prediction_delete(input_pre)
```

**Реализация C:** [nnom_utils.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-173)

Источник: [nnom_utils.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-63) · [Адаптер LMX: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097) · [nnom_utils.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-64) · [Адаптер LMX: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_3089477e869b9d37"></a>
## `prediction_end`

отметить завершение прогноза

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pre` | `@nnom_predict_t` | Состояние оценки предсказаний: модель и выход, матрица ошибок, счётчики top-k и суммарное время. † |

```c
void prediction_end ( nnom_predict_t * pre )
```

**Нативный результат:** `void`.

**Форма вызова [`prediction_end`](../ml.lm2#L7110):**

```lm2
ml\nnom\prediction_end(input_pre)
```

**Реализация C:** [nnom_utils.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-166)

Источник: [nnom_utils.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-60) · [Адаптер LMX: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097) · [nnom_utils.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-61) · [Адаптер LMX: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_184b12dbf19edc84"></a>
## `prediction_matrix`

распечатать матрицу

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pre` | `@nnom_predict_t` | Состояние оценки предсказаний: модель и выход, матрица ошибок, счётчики top-k и суммарное время. † |

```c
void prediction_matrix ( nnom_predict_t * pre )
```

**Нативный результат:** `void`.

**Форма вызова [`prediction_matrix`](../ml.lm2#L7117):**

```lm2
ml\nnom\prediction_matrix(input_pre)
```

**Реализация C:** [nnom_utils.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-178)

Источник: [nnom_utils.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-66) · [Адаптер LMX: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097) · [nnom_utils.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-67) · [Адаптер LMX: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_9d79686e9c412ecd"></a>
## `prediction_run`

после того, как новые данные установлены во входных данных канала для прогнозирования, введите текущую метку (диапазон от 0 до общего количества меток -1) (текущие входные данные должны быть установлены пользователем вручную во input buffer модели.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pre` | `@nnom_predict_t` | Состояние оценки предсказаний: модель и выход, матрица ошибок, счётчики top-k и суммарное время. † |
| `true_label` | `uint32_t` | Известный индекс класса текущего примера для обновления статистики точности. † |
| `predict_label` | `@uint32_t` | Принимает индекс класса, выбранного по выходу сети. † |
| `prob` | `@float` | Принимает выбранную выходную оценку, преобразованную в вероятность с плавающей точкой. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t prediction_run ( nnom_predict_t * pre , uint32_t true_label , uint32_t * predict_label , float * prob )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`prediction_run`](../ml.lm2#L5479):**

```lm2
ml\nnom\prediction_run(input_pre input_true_label input_predict_label input_prob)
```

**Реализация C:** [nnom_utils.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-88)

Источник: [nnom_utils.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-84) · [nnom_utils.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-58) · [Адаптер LMX: ml.lm2:5465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5465)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_046bd9d5bc5d9112"></a>
## `prediction_summary`

эта function предназначена для печати сводки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pre` | `@nnom_predict_t` | Состояние оценки предсказаний: модель и выход, матрица ошибок, счётчики top-k и суммарное время. † |

```c
void prediction_summary ( nnom_predict_t * pre )
```

**Нативный результат:** `void`.

**Форма вызова [`prediction_summary`](../ml.lm2#L7124):**

```lm2
ml\nnom\prediction_summary(input_pre)
```

**Реализация C:** [nnom_utils.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-227)

Источник: [nnom_utils.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-226) · [nnom_utils.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-72) · [Адаптер LMX: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097) · [nnom_utils.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-73) · [Адаптер LMX: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ab902d08ea3043b2"></a>
## `prediction_top_k`

распечатать топ-к

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pre` | `@nnom_predict_t` | Состояние оценки предсказаний: модель и выход, матрица ошибок, счётчики top-k и суммарное время. † |

```c
void prediction_top_k ( nnom_predict_t * pre )
```

**Нативный результат:** `void`.

**Форма вызова [`prediction_top_k`](../ml.lm2#L7131):**

```lm2
ml\nnom\prediction_top_k(input_pre)
```

<details>
<summary>Подробности из документации библиотеки</summary>

топ-к

</details>

**Реализация C:** [nnom_utils.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-209)

Источник: [nnom_utils.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-208) · [nnom_utils.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-69) · [Адаптер LMX: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097) · [nnom_utils.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-70) · [Адаптер LMX: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_520f62a5e1aca955"></a>
## `reshape_build`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t reshape_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`reshape_build`](../ml.lm2#L6968):**

```lm2
ml\nnom\reshape_build(input_layer)
```

**Реализация C:** [nnom_reshape.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-59)

Источник: [nnom_reshape.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_c71e432e90c94d8a"></a>
## `reshape_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t reshape_free ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова `reshape_free`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [nnom_reshape.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-47) · [Описание LMX: nnom_nnom.lmx:289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-289)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ee4259afcffc6d5c"></a>
## `reshape_run`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t reshape_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`reshape_run`](../ml.lm2#L6974):**

```lm2
ml\nnom\reshape_run(input_layer)
```

**Реализация C:** [nnom_reshape.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-73)

Источник: [nnom_reshape.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_reshape.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-45) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_be97084b8b6e6f7e"></a>
## `reshape_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_reshape_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * reshape_s ( const nnom_reshape_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`reshape_s`](../ml.lm2#L6678):**

```lm2
ml\nnom\reshape_s(input_config)
```

**Реализация C:** [nnom_reshape.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-23)

Источник: [nnom_reshape.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-49) · [Адаптер LMX: ml.lm2:6671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6671) · [nnom_reshape.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-50) · [Адаптер LMX: ml.lm2:6671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6671)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5fe943347f07293d"></a>
## `rnn_build`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t rnn_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`rnn_build`](../ml.lm2#L6979):**

```lm2
ml\nnom\rnn_build(input_layer)
```

**Реализация C:** [nnom_rnn.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-85)

Источник: [nnom_rnn.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-78) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5db5e62420f1d8c5"></a>
## `rnn_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t rnn_free ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`rnn_free`](../ml.lm2#L6984):**

```lm2
ml\nnom\rnn_free(input_layer)
```

**Реализация C:** [nnom_rnn.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-72)

Источник: [nnom_rnn.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-79) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_9a63beb3031bf751"></a>
## `rnn_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t rnn_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`rnn_run`](../ml.lm2#L6989):**

```lm2
ml\nnom\rnn_run(input_layer)
```

**Реализация C:** [nnom_rnn.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-135)

Источник: [nnom_rnn.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_3f3e7ecf1eef7dd3"></a>
## `rnn_s`

слой рнн

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Ячейка рекуррентной нейросети и её состояние. † |
| `config` | `const: @nnom_rnn_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * rnn_s ( nnom_rnn_cell_t * cell , const nnom_rnn_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`rnn_s`](../ml.lm2#L5492):**

```lm2
ml\nnom\rnn_s(input_cell input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

RNN

</details>

**Реализация C:** [nnom_rnn.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-27)

Источник: [nnom_rnn.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-26) · [nnom_rnn.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-74) · [Адаптер LMX: ml.lm2:5484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5484) · [nnom_rnn.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-75) · [Адаптер LMX: ml.lm2:5484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5484)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_faa7662c5e79e3f4"></a>
## `sequencial_compile`

скомпилировать как последовательную модель

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@nnom_model_t` | Модель нейросети и состояние её выполнения. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t sequencial_compile ( nnom_model_t * m )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`sequencial_compile`](../ml.lm2#L7067):**

```lm2
ml\nnom\sequencial_compile(input_m)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это упрощенный API для компиляции моделей с последовательной моделью, только для этого не требуются определенные слои ввода/вывода.

</details>

**Реализация C:** [nnom.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-999)

Источник: [nnom.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-997) · [nnom.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-393) · [Адаптер LMX: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7055) · [nnom.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-394) · [Адаптер LMX: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7055)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:394 (nnom: sequencial_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-394) · [Адаптер LMX: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7055)


<a id="method-capi_273b1942fcbf1f15"></a>
## `shape`

недвижимость

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `size_t` | Вертикальная компонента формы тензора. † |
| `w` | `size_t` | Горизонтальная компонента формы тензора. † |
| `c` | `size_t` | Число каналов тензора. † |

**Тип результата LMX:** `nnom_3d_shape_t`.

```c
nnom_3d_shape_t shape ( size_t h , size_t w , size_t c )
```

**Нативный результат:** `nnom_3d_shape_t`.

**Форма вызова [`shape`](../ml.lm2#L7285):**

```lm2
ml\nnom\shape(input_h input_w input_c)
```

<a id="worked-capi_273b1942fcbf1f15"></a>
**Пример на LMX · `shape`**

Соберём входные данные для `shape` в одном описании метода.

```lm2
ReadShape:
    size_t: h
    size_t: w
    size_t: c
    return: ml\nnom\nnom_3d_shape_t
    run:
        return: ml\nnom\shape(h w c)
```

При вызове `run` получим значение типа `nnom_3d_shape_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [nnom_layers.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-28)

Источник: [nnom_layers.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-27) · [Адаптер LMX: ml.lm2:7275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7275) · [nnom_layers.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-28) · [Адаптер LMX: ml.lm2:7275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7275)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_dc6db9b05e593795"></a>
## `shape_size`

nnom_qformat_t qformat(int8_t m, int8_t n);

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@nnom_3d_shape_t` | Трёхмерная форма тензора. † |

**Тип результата LMX:** `size_t`.

```c
size_t shape_size ( nnom_3d_shape_t * s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`shape_size`](../ml.lm2#L6737):**

```lm2
ml\nnom\shape_size(input_s)
```

**Реализация C:** [nnom_layers.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-21)

Источник: [nnom_layers.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-33) · [Адаптер LMX: ml.lm2:6731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6731) · [nnom_layers.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:6731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6731)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_7fcc9a41c9868f98"></a>
## `simple_cell_build`

buffer состояния и форма вычислительного buffer ячейки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Ячейка рекуррентной нейросети и её состояние. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t simple_cell_build ( nnom_rnn_cell_t * cell )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`simple_cell_build`](../ml.lm2#L7175):**

```lm2
ml\nnom\simple_cell_build(input_cell)
```

**Реализация C:** [nnom_simple_cell.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-63)

Источник: [nnom_simple_cell.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-62) · [nnom_simple_cell.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-78) · [Адаптер LMX: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b71ac992b3b2e8f9"></a>
## `simple_cell_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Ячейка рекуррентной нейросети и её состояние. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t simple_cell_free ( nnom_rnn_cell_t * cell )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`simple_cell_free`](../ml.lm2#L7180):**

```lm2
ml\nnom\simple_cell_free(input_cell)
```

**Реализация C:** [nnom_simple_cell.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-57)

Источник: [nnom_simple_cell.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_dc6075cbe9470eea"></a>
## `simple_cell_run`

def call(self, inputs,states,training=None): prev_output =states[0], если гнездо.is_sequence(states) else

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Ячейка рекуррентной нейросети и её состояние. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t simple_cell_run ( nnom_rnn_cell_t * cell )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`simple_cell_run`](../ml.lm2#L7186):**

```lm2
ml\nnom\simple_cell_run(input_cell)
```

<details>
<summary>Подробности из документации библиотеки</summary>

h = K.dot(входные данные, self.kernel) h = K.bias_add(h, self.bias)

h2 = K.dot(prev_output, self.recurrent_kernel) вывод = h + H2 вывод = self.activation(выход)

new_state = [вывод], если гнездо.is_sequence(составляет) иначе вывод, возврат вывода, new_state

</details>

**Реализация C:** [nnom_simple_cell.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-115)

Источник: [nnom_simple_cell.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-100) · [nnom_simple_cell.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-79) · [Адаптер LMX: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a159e879889e6ce9"></a>
## `simple_cell_s`

Ячейки RNN Форма ввода RNN: (пакет, метка времени, объект), где пакет всегда имеет вид 1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_simple_cell_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_rnn_cell_t`.

```c
nnom_rnn_cell_t * simple_cell_s ( const nnom_simple_cell_config_t * config )
```

**Нативный результат:** `nnom_rnn_cell_t *`.

**Форма вызова [`simple_cell_s`](../ml.lm2#L6690):**

```lm2
ml\nnom\simple_cell_s(input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

SimpleCell

Простой блок RNN = форма вывода, type активации

</details>

**Реализация C:** [nnom_simple_cell.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-30)

Источник: [nnom_simple_cell.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-27) · [nnom_simple_cell.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-71) · [Адаптер LMX: ml.lm2:6683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6683) · [nnom_simple_cell.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-75) · [Адаптер LMX: ml.lm2:6683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6683)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_8769ba6aa8761aae"></a>
## `softmax_build`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t softmax_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`softmax_build`](../ml.lm2#L6994):**

```lm2
ml\nnom\softmax_build(input_layer)
```

**Реализация C:** [nnom_softmax.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-64)

Источник: [nnom_softmax.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a726d091757f257c"></a>
## `softmax_run`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t softmax_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`softmax_run`](../ml.lm2#L7000):**

```lm2
ml\nnom\softmax_run(input_layer)
```

**Реализация C:** [nnom_softmax.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-76)

Источник: [nnom_softmax.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_softmax.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_894971cd637f7729"></a>
## `softmax_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_softmax_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * softmax_s ( const nnom_softmax_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`softmax_s`](../ml.lm2#L6702):**

```lm2
ml\nnom\softmax_s(input_config)
```

<a id="worked-capi_894971cd637f7729"></a>
**Пример на LMX · `softmax_s`**

Сохраним адрес, возвращённый `softmax_s`, и проверим его перед обращением к данным.

```lm2
@ml\nnom\nnom_layer_t: address := ml\nnom\softmax_s(config)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [nnom_softmax.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-27)

Источник: [nnom_softmax.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-39) · [Адаптер LMX: ml.lm2:6695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6695) · [nnom_softmax.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:6695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6695)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_6eac59a1f4032499"></a>
## `stride`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `size_t` | Вертикальная компонента шага окна. † |
| `w` | `size_t` | Горизонтальная компонента шага окна. † |

**Тип результата LMX:** `nnom_3d_shape_t`.

```c
nnom_3d_shape_t stride ( size_t h , size_t w )
```

**Нативный результат:** `nnom_3d_shape_t`.

**Форма вызова [`stride`](../ml.lm2#L7271):**

```lm2
ml\nnom\stride(input_h input_w)
```

<a id="worked-capi_6eac59a1f4032499"></a>
**Пример на LMX · `stride`**

Соберём входные данные для `stride` в одном описании метода.

```lm2
ReadStride:
    size_t: h
    size_t: w
    return: ml\nnom\nnom_3d_shape_t
    run:
        return: ml\nnom\stride(h w)
```

При вызове `run` получим значение типа `nnom_3d_shape_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [nnom_layers.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-40)

Источник: [nnom_layers.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-30) · [Адаптер LMX: ml.lm2:7252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7252)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_554a1cd4c69ddf83"></a>
## `sub_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t sub_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`sub_run`](../ml.lm2#L7005):**

```lm2
ml\nnom\sub_run(input_layer)
```

**Реализация C:** [nnom_matrix.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-177)

Источник: [nnom_matrix.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a134d4333d7a7cac"></a>
## `sub_s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_matrix_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * sub_s ( const nnom_matrix_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`sub_s`](../ml.lm2#L6643):**

```lm2
ml\nnom\sub_s(input_config)
```

**Реализация C:** [nnom_matrix.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-38)

Источник: [nnom_matrix.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:6627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6627)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d48fceb1a8b718ef"></a>
## `sumpool_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t sumpool_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`sumpool_build`](../ml.lm2#L7011):**

```lm2
ml\nnom\sumpool_build(input_layer)
```

**Реализация C:** [nnom_sumpool.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-60)

Источник: [nnom_sumpool.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_sumpool.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_fdc32026d48dbc88"></a>
## `sumpool_run`

объединение сумм, format Q с динамическим изменением, должен использоваться на последнем уровне перед softmax в текущей версии

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t sumpool_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`sumpool_run`](../ml.lm2#L7017):**

```lm2
ml\nnom\sumpool_run(input_layer)
```

**Реализация C:** [nnom_sumpool.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-73)

Источник: [nnom_sumpool.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-72) · [nnom_sumpool.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_9ef586fe6bf43d25"></a>
## `sumpool_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_pool_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * sumpool_s ( const nnom_pool_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`sumpool_s`](../ml.lm2#L6666):**

```lm2
ml\nnom\sumpool_s(input_config)
```

**Реализация C:** [nnom_sumpool.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-22)

Источник: [nnom_sumpool.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648) · [nnom_sumpool.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-39) · [Адаптер LMX: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ab0516d24f265c71"></a>
## `tensor_chw2hwc_q7`

изменить format с CHW на HWC форму данных, входные данные, выходные данные

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `des` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |
| `src` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |

```c
void tensor_chw2hwc_q7 ( nnom_tensor_t * des , nnom_tensor_t * src )
```

**Нативный результат:** `void`.

**Форма вызова [`tensor_chw2hwc_q7`](../ml.lm2#L7212):**

```lm2
ml\nnom\tensor_chw2hwc_q7(input_des input_src)
```

<details>
<summary>Подробности из документации библиотеки</summary>

поддерживает только format изменения 3D-тензора с CHW на HWC

</details>

**Реализация C:** [nnom_tensor.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-183)

Источник: [nnom_tensor.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-181) · [nnom_tensor.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:7205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7205) · [nnom_tensor.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:7205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7205)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b0639746a6f726cf"></a>
## `tensor_cpy_attr`

перед этим этот method копирует атрибуты тензора в новый тензор, для src и des tensor уже должны быть установлены QTYPE и NUM_OF_DIM. Обратите внимание: тензоры должны иметь одинаковую длину. этот method не копирует данные pointer memory (мы назначим memory позже после сборки)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `des` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |
| `src` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |

**Тип результата LMX:** `@nnom_tensor_t`.

```c
nnom_tensor_t * tensor_cpy_attr ( nnom_tensor_t * des , nnom_tensor_t * src )
```

**Нативный результат:** `nnom_tensor_t *`.

**Форма вызова [`tensor_cpy_attr`](../ml.lm2#L7201):**

```lm2
ml\nnom\tensor_cpy_attr(input_des input_src)
```

**Реализация C:** [nnom_tensor.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-137)

Источник: [nnom_tensor.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-134) · [nnom_tensor.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-32) · [Адаптер LMX: ml.lm2:7191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7191)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_fb33e38e53a95107"></a>
## `tensor_get_num_channel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |

**Тип результата LMX:** `size_t`.

```c
size_t tensor_get_num_channel ( nnom_tensor_t * t )
```

**Нативный результат:** `size_t`.

**Форма вызова [`tensor_get_num_channel`](../ml.lm2#L7228):**

```lm2
ml\nnom\tensor_get_num_channel(input_t)
```

**Реализация C:** [nnom_tensor.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-39)

Источник: [nnom_tensor.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-33) · [Адаптер LMX: ml.lm2:7223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7223)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_3c3cc09a99052b75"></a>
## `tensor_hwc2chw_q7`

поддерживает только format изменения 3D-тензора с CHW на HWC форму данных, входные данные, выходные данные

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `des` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |
| `src` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |

```c
void tensor_hwc2chw_q7 ( nnom_tensor_t * des , nnom_tensor_t * src )
```

**Нативный результат:** `void`.

**Форма вызова [`tensor_hwc2chw_q7`](../ml.lm2#L7219):**

```lm2
ml\nnom\tensor_hwc2chw_q7(input_des input_src)
```

<details>
<summary>Подробности из документации библиотеки</summary>

изменить format с CHW на HWC форму данных, входные данные, выходные данные

</details>

**Реализация C:** [nnom_tensor.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-162)

Источник: [nnom_tensor.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-160) · [nnom_tensor.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:7205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7205) · [nnom_tensor.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:7205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7205)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_4038f098f9a3f9d1"></a>
## `tensor_set_attr`

установить тензор по pointer для тензора с квантованным type NNOM_QTYPE_PER_AXIS

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |
| `dec_bit` | `@nnom_qformat_param_t` | Числа дробных битов на тензор или по оси, задающие масштабы квантования. † |
| `offset` | `@nnom_qformat_param_t` | Смещения нулевой точки квантованных значений на тензор или по оси. † |
| `dim` | `@nnom_shape_data_t` | Массив длин измерений для формы тензора. † |
| `num_dim` | `uint32_t` | Количество элементов `dim`. † |
| `bitwidth` | `uint8_t` | Разрядность хранения каждого квантованного элемента тензора. † |

**Тип результата LMX:** `@nnom_tensor_t`.

```c
nnom_tensor_t * tensor_set_attr ( nnom_tensor_t * t , nnom_qformat_param_t * dec_bit , nnom_qformat_param_t * offset , nnom_shape_data_t * dim , uint32_t num_dim , uint8_t bitwidth )
```

**Нативный результат:** `nnom_tensor_t *`.

**Форма вызова [`tensor_set_attr`](../ml.lm2#L5534):**

```lm2
ml\nnom\tensor_set_attr(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
```

**Реализация C:** [nnom_tensor.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-111)

Источник: [nnom_tensor.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-109) · [nnom_tensor.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-30) · [Адаптер LMX: ml.lm2:5518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5518)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_de13283095be87dd"></a>
## `tensor_set_attr_v`

установить тензор по значению для тензора с квантованным type NNOM_QTYPE_PER_TENSOR

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |
| `dec_bit` | `nnom_qformat_param_t` | Общее число дробных битов для квантования на тензор. † |
| `offset` | `nnom_qformat_param_t` | Общее смещение нулевой точки для квантования на тензор. † |
| `dim` | `@nnom_shape_data_t` | Массив длин измерений для формы тензора. † |
| `num_dim` | `uint32_t` | Количество элементов `dim`. † |
| `bitwidth` | `uint8_t` | Разрядность хранения каждого квантованного элемента тензора. † |

**Тип результата LMX:** `@nnom_tensor_t`.

```c
nnom_tensor_t * tensor_set_attr_v ( nnom_tensor_t * t , nnom_qformat_param_t dec_bit , nnom_qformat_param_t offset , nnom_shape_data_t * dim , uint32_t num_dim , uint8_t bitwidth )
```

**Нативный результат:** `nnom_tensor_t *`.

**Форма вызова [`tensor_set_attr_v`](../ml.lm2#L5513):**

```lm2
ml\nnom\tensor_set_attr_v(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
```

**Реализация C:** [nnom_tensor.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-93)

Источник: [nnom_tensor.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-91) · [nnom_tensor.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-26) · [Адаптер LMX: ml.lm2:5497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5497) · [nnom_tensor.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-28) · [Адаптер LMX: ml.lm2:5497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5497)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5cf3220627d37216"></a>
## `tensor_size`

размер тензора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |

**Тип результата LMX:** `size_t`.

```c
size_t tensor_size ( nnom_tensor_t * t )
```

**Нативный результат:** `size_t`.

**Форма вызова [`tensor_size`](../ml.lm2#L7234):**

```lm2
ml\nnom\tensor_size(input_t)
```

<a id="worked-capi_5cf3220627d37216"></a>
**Пример на LMX · `tensor_size`**

Сравним результат `tensor_size` с порогом 16, включая саму границу.

```lm2
size_t: measured := ml\nnom\tensor_size(t)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [nnom_tensor.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-22)

Источник: [nnom_tensor.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-21) · [nnom_tensor.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:7223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7223)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_79ed823b5f4e47dd"></a>
## `tensor_size_byte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@nnom_tensor_t` | Тензор нейросети с формой и представлением данных. † |

**Тип результата LMX:** `size_t`.

```c
size_t tensor_size_byte ( nnom_tensor_t * t )
```

**Нативный результат:** `size_t`.

**Форма вызова [`tensor_size_byte`](../ml.lm2#L7239):**

```lm2
ml\nnom\tensor_size_byte(input_t)
```

**Реализация C:** [nnom_tensor.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-33)

Источник: [nnom_tensor.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:7223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7223)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_1046bf3cd132517e"></a>
## `upsample_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t upsample_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`upsample_build`](../ml.lm2#L7023):**

```lm2
ml\nnom\upsample_build(input_layer)
```

**Реализация C:** [nnom_upsample.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-64)

Источник: [nnom_upsample.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_upsample.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_43c8894fda28ba9b"></a>
## `upsample_run`

выборка, или так называемая развязка

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t upsample_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`upsample_run`](../ml.lm2#L7029):**

```lm2
ml\nnom\upsample_run(input_layer)
```

**Реализация C:** [nnom_upsample.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-88)

Источник: [nnom_upsample.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-87) · [nnom_upsample.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_c07555b84e2f3e15"></a>
## `upsample_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_upsample_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * upsample_s ( const nnom_upsample_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`upsample_s`](../ml.lm2#L6714):**

```lm2
ml\nnom\upsample_s(input_config)
```

**Реализация C:** [nnom_upsample.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-22)

Источник: [nnom_upsample.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:6707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6707) · [nnom_upsample.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-43) · [Адаптер LMX: ml.lm2:6707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6707)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d461d5fe332ab85e"></a>
## `zero_padding_build`

method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t zero_padding_build ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`zero_padding_build`](../ml.lm2#L7035):**

```lm2
ml\nnom\zero_padding_build(input_layer)
```

**Реализация C:** [nnom_zero_padding.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-64)

Источник: [nnom_zero_padding.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_zero_padding.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_aef3c1c3d0d1164b"></a>
## `zero_padding_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer` | `@nnom_layer_t` | Слой нейросети и его связи с тензорами. † |

**Тип результата LMX:** `nnom_status_t`.

```c
nnom_status_t zero_padding_run ( nnom_layer_t * layer )
```

**Нативный результат:** `nnom_status_t`.

**Форма вызова [`zero_padding_run`](../ml.lm2#L7040):**

```lm2
ml\nnom\zero_padding_run(input_layer)
```

**Реализация C:** [nnom_zero_padding.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-87)

Источник: [nnom_zero_padding.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_7f33310a0587c26f"></a>
## `zeropadding_s`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @nnom_zero_padding_config_t` | Подготовленные настройки слоя нейросети, передаваемые операции. † |

**Тип результата LMX:** `@nnom_layer_t`.

```c
nnom_layer_t * zeropadding_s ( const nnom_zero_padding_config_t * config )
```

**Нативный результат:** `nnom_layer_t *`.

**Форма вызова [`zeropadding_s`](../ml.lm2#L6726):**

```lm2
ml\nnom\zeropadding_s(input_config)
```

**Реализация C:** [nnom_zero_padding.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-22)

Источник: [nnom_zero_padding.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:6719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6719) · [nnom_zero_padding.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-43) · [Адаптер LMX: ml.lm2:6719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6719)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)
