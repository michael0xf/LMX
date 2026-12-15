# documents:cgltf — справка по методам

Закреплённая версия исходников: `v1.15`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `cgltf_num_components`

Треугольник задан тремя вершинами. Для каждой вершины в модели glTF выбран тип `cgltf_type_vec3`.

```lm2
TriangleCoordinates:
    vectorType :image\scene\cgltf\cgltf_type
    return: image\scene\cgltf\cgltf_size
    run:
        components :image\scene\cgltf\cgltf_size image\scene\cgltf\cgltf_num_components(vectorType)
        return: components * 3
```

Функция даёт 3 координаты на вершину. Для треугольника потребуется 9 чисел.

[`cgltf_num_components`](#method-capi_0e4d6da9bdb099c2)

## Практические примеры

- [Прочитать преобразование узла glTF](#scenario-more_data_cgltf_transform)

## Примеры вызовов

[`cgltf_component_size`](#worked-capi_02de531a783504ac) · [`cgltf_mesh_index`](#worked-capi_6fd247c65a86bf2c)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_26bdbde06744c159"></a>
## `cgltf_accessor_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_accessor` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_index ( const cgltf_data * data , const cgltf_accessor * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_index`](../image.lm2#L70812):**

```lm2
image\scene\cgltf\cgltf_accessor_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2550) · [Адаптер LMX: image.lm2:70803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70803)

Источник: [cgltf.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-891) · [Адаптер LMX: image.lm2:70803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70803)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:891 (cgltf: cgltf_accessor_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-891) · [Адаптер LMX: image.lm2:70803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70803)


<a id="method-capi_1a7cf4ba615bf17a"></a>
## `cgltf_accessor_read_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `const: @cgltf_accessor` | Описание доступа к данным с видом буфера, типами элементов и компонентов, шагом, нормализацией и необязательными разреженными заменами. † |
| `index` | `cgltf_size` | Индекс элемента внутри описания доступа, начиная с нуля. † |
| `out` | `@cgltf_float` | Выходной массив преобразованных компонентов с плавающей точкой. † |
| `element_size` | `cgltf_size` | Число доступных мест скалярных компонентов для возвращаемого элемента. † |

**Тип результата LMX:** `cgltf_bool`.

```c
cgltf_bool cgltf_accessor_read_float ( const cgltf_accessor * accessor , cgltf_size index , cgltf_float * out , cgltf_size element_size )
```

**Нативный результат:** `cgltf_bool`.

**Форма вызова [`cgltf_accessor_read_float`](../image.lm2#L70724):**

```lm2
image\scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
```

**Реализация в заголовке:** [cgltf.h:2355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2355) · [Адаптер LMX: image.lm2:70712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70712)

Источник: [cgltf.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-875) · [Адаптер LMX: image.lm2:70712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70712)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:875 (cgltf: cgltf_accessor_read_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-875) · [Адаптер LMX: image.lm2:70712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70712)


<a id="method-capi_bfbd00176ce64d81"></a>
## `cgltf_accessor_read_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `const: @cgltf_accessor` | Описание доступа к данным с видом буфера, типами элементов и компонентов, шагом, нормализацией и необязательными разреженными заменами. † |
| `index` | `cgltf_size` | Индекс элемента внутри описания доступа, начиная с нуля. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_read_index ( const cgltf_accessor * accessor , cgltf_size index )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_read_index`](../image.lm2#L70707):**

```lm2
image\scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
```

**Реализация в заголовке:** [cgltf.h:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2519) · [Адаптер LMX: image.lm2:70699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70699)

Источник: [cgltf.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-877) · [Адаптер LMX: image.lm2:70699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70699)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:877 (cgltf: cgltf_accessor_read_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-877) · [Адаптер LMX: image.lm2:70699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70699)


<a id="method-capi_b0d34facfba52ca6"></a>
## `cgltf_accessor_read_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `const: @cgltf_accessor` | Описание доступа к данным с видом буфера, типами элементов и компонентов, шагом, нормализацией и необязательными разреженными заменами. † |
| `index` | `cgltf_size` | Индекс элемента внутри описания доступа, начиная с нуля. † |
| `out` | `@cgltf_uint` | Выходной массив беззнаковых целочисленных компонентов. † |
| `element_size` | `cgltf_size` | Число доступных мест скалярных компонентов для возвращаемого элемента. † |

**Тип результата LMX:** `cgltf_bool`.

```c
cgltf_bool cgltf_accessor_read_uint ( const cgltf_accessor * accessor , cgltf_size index , cgltf_uint * out , cgltf_size element_size )
```

**Нативный результат:** `cgltf_bool`.

**Форма вызова [`cgltf_accessor_read_uint`](../image.lm2#L70741):**

```lm2
image\scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
```

**Реализация в заголовке:** [cgltf.h:2499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2499) · [Адаптер LMX: image.lm2:70729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70729)

Источник: [cgltf.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-876) · [Адаптер LMX: image.lm2:70729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70729)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:876 (cgltf: cgltf_accessor_read_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-876) · [Адаптер LMX: image.lm2:70729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70729)


<a id="method-capi_d8b78ada0ce5b661"></a>
## `cgltf_accessor_unpack_floats`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `const: @cgltf_accessor` | Описание доступа к данным с видом буфера, типами элементов и компонентов, шагом, нормализацией и необязательными разреженными заменами. † |
| `out` | `@cgltf_float` | Выходной массив преобразованных компонентов с плавающей точкой. † |
| `float_count` | `cgltf_size` | Вместимость цели, измеренная скалярными значениями с плавающей точкой. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_unpack_floats ( const cgltf_accessor * accessor , cgltf_float * out , cgltf_size float_count )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_unpack_floats`](../image.lm2#L70772):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
```

**Реализация в заголовке:** [cgltf.h:2375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2375) · [Адаптер LMX: image.lm2:70762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70762)

Источник: [cgltf.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-883) · [Адаптер LMX: image.lm2:70762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70762)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:883 (cgltf: cgltf_accessor_unpack_floats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-883) · [Адаптер LMX: image.lm2:70762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70762)


<a id="method-capi_1b650f772050df3e"></a>
## `cgltf_accessor_unpack_indices`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `const: @cgltf_accessor` | Описание доступа к данным с видом буфера, типами элементов и компонентов, шагом, нормализацией и необязательными разреженными заменами. † |
| `out` | `@` | Место для результата операции. † |
| `out_component_size` | `cgltf_size` | Ширина одного значения индекса в выходном представлении в байтах. † |
| `index_count` | `cgltf_size` | Максимальное число значений индексов, помещающихся в цели. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_unpack_indices ( const cgltf_accessor * accessor , void * out , cgltf_size out_component_size , cgltf_size index_count )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_unpack_indices`](../image.lm2#L70757):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
```

**Реализация в заголовке:** [cgltf.h:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2634) · [Адаптер LMX: image.lm2:70746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70746)

Источник: [cgltf.h:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-884) · [Адаптер LMX: image.lm2:70746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70746)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:884 (cgltf: cgltf_accessor_unpack_indices)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-884) · [Адаптер LMX: image.lm2:70746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70746)


<a id="method-capi_9ca5b42c229447fc"></a>
## `cgltf_animation_channel_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `animation` | `const: @cgltf_animation` | Объект анимации, массив каналов либо интерполяторов которого содержит выбранный объект. † |
| `object` | `const: @cgltf_animation_channel` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_animation_channel_index ( const cgltf_animation * animation , const cgltf_animation_channel * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_animation_channel_index`](../image.lm2#L70785):**

```lm2
image\scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
```

**Реализация в заголовке:** [cgltf.h:2628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2628) · [Адаптер LMX: image.lm2:70777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70777)

Источник: [cgltf.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-904) · [Адаптер LMX: image.lm2:70777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70777)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:904 (cgltf: cgltf_animation_channel_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-904) · [Адаптер LMX: image.lm2:70777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70777)


<a id="method-capi_f6fdee61f769c570"></a>
## `cgltf_animation_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_animation` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_animation_index ( const cgltf_data * data , const cgltf_animation * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_animation_index`](../image.lm2#L70826):**

```lm2
image\scene\cgltf\cgltf_animation_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2616) · [Адаптер LMX: image.lm2:70817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70817)

Источник: [cgltf.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-902) · [Адаптер LMX: image.lm2:70817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70817)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:902 (cgltf: cgltf_animation_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-902) · [Адаптер LMX: image.lm2:70817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70817)


<a id="method-capi_eb2e8ffe4929340e"></a>
## `cgltf_animation_sampler_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `animation` | `const: @cgltf_animation` | Объект анимации, массив каналов либо интерполяторов которого содержит выбранный объект. † |
| `object` | `const: @cgltf_animation_sampler` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_animation_sampler_index ( const cgltf_animation * animation , const cgltf_animation_sampler * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_animation_sampler_index`](../image.lm2#L70798):**

```lm2
image\scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
```

**Реализация в заголовке:** [cgltf.h:2622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2622) · [Адаптер LMX: image.lm2:70790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70790)

Источник: [cgltf.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-903) · [Адаптер LMX: image.lm2:70790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70790)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:903 (cgltf: cgltf_animation_sampler_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-903) · [Адаптер LMX: image.lm2:70790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70790)


<a id="method-capi_db2f8b5a4264cf92"></a>
## `cgltf_buffer_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_buffer` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_buffer_index ( const cgltf_data * data , const cgltf_buffer * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_buffer_index`](../image.lm2#L70840):**

```lm2
image\scene\cgltf\cgltf_buffer_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2562) · [Адаптер LMX: image.lm2:70831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70831)

Источник: [cgltf.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-893) · [Адаптер LMX: image.lm2:70831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70831)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:893 (cgltf: cgltf_buffer_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-893) · [Адаптер LMX: image.lm2:70831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70831)


<a id="method-capi_7334e23afc76799c"></a>
## `cgltf_buffer_view_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `const: @cgltf_buffer_view` | Срез буфера с родительским буфером, смещением и длиной в байтах, необязательным шагом. † |

**Тип результата LMX:** `const: @uint8_t`.

```c
const uint8_t * cgltf_buffer_view_data ( const cgltf_buffer_view * view )
```

**Нативный результат:** `const uint8_t *`.

**Форма вызова [`cgltf_buffer_view_data`](../image.lm2#L71196):**

```lm2
image\scene\cgltf\cgltf_buffer_view_data(input_view)
```

**Реализация в заголовке:** [cgltf.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2330) · [Адаптер LMX: image.lm2:71190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71190)

Источник: [cgltf.h:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-871) · [Адаптер LMX: image.lm2:71190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71190)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:871 (cgltf: cgltf_buffer_view_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-871) · [Адаптер LMX: image.lm2:71190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71190)


<a id="method-capi_fe3ca672e21d7856"></a>
## `cgltf_buffer_view_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_buffer_view` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_buffer_view_index ( const cgltf_data * data , const cgltf_buffer_view * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_buffer_view_index`](../image.lm2#L70854):**

```lm2
image\scene\cgltf\cgltf_buffer_view_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2556) · [Адаптер LMX: image.lm2:70845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70845)

Источник: [cgltf.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-892) · [Адаптер LMX: image.lm2:70845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70845)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:892 (cgltf: cgltf_buffer_view_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-892) · [Адаптер LMX: image.lm2:70845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70845)


<a id="method-capi_528a5e1b0c4c5d28"></a>
## `cgltf_calc_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `cgltf_type` | Форма элемента доступа, например скаляр, вектор либо матрица. † |
| `component_type` | `cgltf_component_type` | Числовое представление каждого скалярного компонента, определяющее его ширину в байтах. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_calc_size ( cgltf_type type , cgltf_component_type component_type )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_calc_size`](../image.lm2#L70694):**

```lm2
image\scene\cgltf\cgltf_calc_size(input_type input_component_type)
```

**Реализация в заголовке:** [cgltf.h:6336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6336) · [Адаптер LMX: image.lm2:70686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70686)

Источник: [cgltf.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-881) · [Адаптер LMX: image.lm2:70686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70686)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:881 (cgltf: cgltf_calc_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-881) · [Адаптер LMX: image.lm2:70686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70686)


<a id="method-capi_0876fd4ae0781d18"></a>
## `cgltf_camera_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_camera` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_camera_index ( const cgltf_data * data , const cgltf_camera * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_camera_index`](../image.lm2#L70868):**

```lm2
image\scene\cgltf\cgltf_camera_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2592) · [Адаптер LMX: image.lm2:70859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70859)

Источник: [cgltf.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-898) · [Адаптер LMX: image.lm2:70859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70859)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:898 (cgltf: cgltf_camera_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-898) · [Адаптер LMX: image.lm2:70859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70859)


<a id="method-capi_02de531a783504ac"></a>
## `cgltf_component_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `component_type` | `cgltf_component_type` | Числовое представление каждого скалярного компонента, определяющее его ширину в байтах. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_component_size ( cgltf_component_type component_type )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_component_size`](../image.lm2#L70671):**

```lm2
image\scene\cgltf\cgltf_component_size(input_component_type)
```

<a id="worked-capi_02de531a783504ac"></a>
**Пример на LMX · `cgltf_component_size`**

Соберём входные данные для `cgltf_component_size` в одном описании метода.

```lm2
ReadCgltfComponentSize:
    component_type :image\scene\cgltf\cgltf_component_type
    return: image\scene\cgltf\cgltf_size
    run:
        return: image\scene\cgltf\cgltf_component_size(component_type)
```

При вызове `run` получим значение типа `cgltf_size`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [cgltf.h:6318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6318) · [Адаптер LMX: image.lm2:70665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70665)

Источник: [cgltf.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-880) · [Адаптер LMX: image.lm2:70665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70665)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:880 (cgltf: cgltf_component_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-880) · [Адаптер LMX: image.lm2:70665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70665)


<a id="method-capi_ec5d557425e57217"></a>
## `cgltf_copy_extras_json`

эта function устарела и будет удалена в будущем; вместо этого используйте cgltf_extras::data

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `extras` | `const: @cgltf_extras` | Метаданные расположения пользовательского JSON extras объекта. † |
| `dest` | `@char` | Целевое хранилище результата операции. † |
| `dest_size` | `@cgltf_size` | Длина или размер данных, на которые ссылается `dest`. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_copy_extras_json ( const cgltf_data * data , const cgltf_extras * extras , char * dest , cgltf_size * dest_size )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_copy_extras_json`](../image.lm2#L70886):**

```lm2
image\scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
```

**Реализация в заголовке:** [cgltf.h:1803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1803) · [Адаптер LMX: image.lm2:70873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70873)

Источник: [cgltf.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-886) · [Адаптер LMX: image.lm2:70873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70873) · [cgltf.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-887) · [Адаптер LMX: image.lm2:70873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70873)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:887 (cgltf: cgltf_copy_extras_json)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-887) · [Адаптер LMX: image.lm2:70873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70873)


<a id="method-capi_4b7ac177013ac904"></a>
## `cgltf_decode_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_decode_string ( char * string )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_decode_string`](../image.lm2#L71176):**

```lm2
image\scene\cgltf\cgltf_decode_string(input_string)
```

**Реализация в заголовке:** [cgltf.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1376) · [Адаптер LMX: image.lm2:71171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71171)

Источник: [cgltf.h:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-861) · [Адаптер LMX: image.lm2:71171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71171)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:861 (cgltf: cgltf_decode_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-861) · [Адаптер LMX: image.lm2:71171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71171)


<a id="method-capi_50c98a9ff743973d"></a>
## `cgltf_decode_uri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@char` | URI или URL ресурса, используемого операцией. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_decode_uri ( char * uri )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_decode_uri`](../image.lm2#L71185):**

```lm2
image\scene\cgltf\cgltf_decode_uri(input_uri)
```

**Реализация в заголовке:** [cgltf.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1447) · [Адаптер LMX: image.lm2:71180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71180)

Источник: [cgltf.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-862) · [Адаптер LMX: image.lm2:71180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71180)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:862 (cgltf: cgltf_decode_uri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-862) · [Адаптер LMX: image.lm2:71180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71180)


<a id="method-capi_171cc78049b42f77"></a>
## `cgltf_find_accessor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prim` | `const: @cgltf_primitive` | Примитив сетки, именованные атрибуты вершин которого просматриваются. † |
| `type` | `cgltf_attribute_type` | Смысл атрибута, например позиция, нормаль, текстурная координата либо цвет. † |
| `index` | `cgltf_int` | Номер набора атрибута, различающий повторяющиеся назначения, например несколько наборов текстурных координат. † |

**Тип результата LMX:** `const: @cgltf_accessor`.

```c
const cgltf_accessor * cgltf_find_accessor ( const cgltf_primitive * prim , cgltf_attribute_type type , cgltf_int index )
```

**Нативный результат:** `const cgltf_accessor *`.

**Форма вызова [`cgltf_find_accessor`](../image.lm2#L71146):**

```lm2
image\scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
```

**Реализация в заголовке:** [cgltf.h:2343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2343) · [Адаптер LMX: image.lm2:71136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71136)

Источник: [cgltf.h:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-873) · [Адаптер LMX: image.lm2:71136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71136)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:873 (cgltf: cgltf_find_accessor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-873) · [Адаптер LMX: image.lm2:71136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71136)


<a id="method-capi_3584c5cfd7558263"></a>
## `cgltf_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |

```c
void cgltf_free ( cgltf_data * data )
```

**Нативный результат:** `void`.

**Форма вызова [`cgltf_free`](../image.lm2#L71166):**

```lm2
image\scene\cgltf\cgltf_free(input_data)
```

**Реализация в заголовке:** [cgltf.h:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1846) · [Адаптер LMX: image.lm2:71161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71161)

Источник: [cgltf.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-866) · [Адаптер LMX: image.lm2:71161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71161)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:866 (cgltf: cgltf_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-866) · [Адаптер LMX: image.lm2:71161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71161)


<a id="method-capi_1e9d0f5097a81139"></a>
## `cgltf_image_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_image` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_image_index ( const cgltf_data * data , const cgltf_image * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_image_index`](../image.lm2#L70900):**

```lm2
image\scene\cgltf\cgltf_image_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2568) · [Адаптер LMX: image.lm2:70891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70891)

Источник: [cgltf.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-894) · [Адаптер LMX: image.lm2:70891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70891)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:894 (cgltf: cgltf_image_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-894) · [Адаптер LMX: image.lm2:70891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70891)


<a id="method-capi_fc6b95275a286c3b"></a>
## `cgltf_light_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_light` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_light_index ( const cgltf_data * data , const cgltf_light * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_light_index`](../image.lm2#L70914):**

```lm2
image\scene\cgltf\cgltf_light_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2598) · [Адаптер LMX: image.lm2:70905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70905)

Источник: [cgltf.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-899) · [Адаптер LMX: image.lm2:70905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70905)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:899 (cgltf: cgltf_light_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-899) · [Адаптер LMX: image.lm2:70905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70905)


<a id="method-capi_3ecfdbde1ed5c3ff"></a>
## `cgltf_load_buffer_base64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `const: @cgltf_options` | Настройки обработки ресурса с выбором типа файла и пользовательскими обработчиками памяти и файлов. † |
| `size` | `cgltf_size` | Ожидаемая длина декодированного буфера в байтах. † |
| `base64` | `const: @char` | Текст содержимого Base64 для декодирования в двоичные данные буфера. † |
| `out_data` | `@@` | Принимает выделенный декодированный двоичный буфер. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_load_buffer_base64 ( const cgltf_options * options , cgltf_size size , const char * base64 , void * * out_data )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_load_buffer_base64`](../image.lm2#L71049):**

```lm2
image\scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
```

**Реализация в заголовке:** [cgltf.h:1320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1320) · [Адаптер LMX: image.lm2:71037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71037)

Источник: [cgltf.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-859) · [Адаптер LMX: image.lm2:71037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71037)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:859 (cgltf: cgltf_load_buffer_base64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-859) · [Адаптер LMX: image.lm2:71037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71037)


<a id="method-capi_d5ade72101be0f63"></a>
## `cgltf_load_buffers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `const: @cgltf_options` | Настройки обработки ресурса с выбором типа файла и пользовательскими обработчиками памяти и файлов. † |
| `data` | `@cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `gltf_path` | `const: @char` | Путь файла ресурса, используемый как база разрешения URI внешних буферов. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_load_buffers ( const cgltf_options * options , cgltf_data * data , const char * gltf_path )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_load_buffers`](../image.lm2#L71113):**

```lm2
image\scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
```

**Реализация в заголовке:** [cgltf.h:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1478) · [Адаптер LMX: image.lm2:71102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71102)

Источник: [cgltf.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-854) · [Адаптер LMX: image.lm2:71102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71102)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:854 (cgltf: cgltf_load_buffers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-854) · [Адаптер LMX: image.lm2:71102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71102)


<a id="method-capi_7279770fd6922458"></a>
## `cgltf_material_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_material` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_material_index ( const cgltf_data * data , const cgltf_material * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_material_index`](../image.lm2#L70928):**

```lm2
image\scene\cgltf\cgltf_material_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2544) · [Адаптер LMX: image.lm2:70919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70919)

Источник: [cgltf.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-890) · [Адаптер LMX: image.lm2:70919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70919)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:890 (cgltf: cgltf_material_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-890) · [Адаптер LMX: image.lm2:70919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70919)


<a id="method-capi_6fd247c65a86bf2c"></a>
## `cgltf_mesh_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_mesh` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_mesh_index ( const cgltf_data * data , const cgltf_mesh * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_mesh_index`](../image.lm2#L70942):**

```lm2
image\scene\cgltf\cgltf_mesh_index(input_data input_object)
```

<a id="worked-capi_6fd247c65a86bf2c"></a>
**Пример на LMX · `cgltf_mesh_index`**

Соберём входные данные для `cgltf_mesh_index` в одном описании метода.

```lm2
ReadCgltfMeshIndex:
    const: data :@image\scene\cgltf\cgltf_data
    const: object :@image\scene\cgltf\cgltf_mesh
    return: image\scene\cgltf\cgltf_size
    run:
        return: image\scene\cgltf\cgltf_mesh_index(data object)
```

При вызове `run` получим значение типа `cgltf_size`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [cgltf.h:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2538) · [Адаптер LMX: image.lm2:70933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70933)

Источник: [cgltf.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-889) · [Адаптер LMX: image.lm2:70933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70933)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:889 (cgltf: cgltf_mesh_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-889) · [Адаптер LMX: image.lm2:70933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70933)


<a id="method-capi_6765d7f87c6fcb47"></a>
## `cgltf_node_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_node` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_node_index ( const cgltf_data * data , const cgltf_node * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_node_index`](../image.lm2#L70956):**

```lm2
image\scene\cgltf\cgltf_node_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2604) · [Адаптер LMX: image.lm2:70947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70947)

Источник: [cgltf.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-900) · [Адаптер LMX: image.lm2:70947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70947)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:900 (cgltf: cgltf_node_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-900) · [Адаптер LMX: image.lm2:70947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70947)


<a id="method-capi_943678db7a8db365"></a>
## `cgltf_node_transform_local`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `const: @cgltf_node` | Узел сцены с матрицей либо переносом, поворотом и масштабом, а также связью с родителем. † |
| `out_matrix` | `@cgltf_float` | Буфер локального преобразования узла 4×4 с хранением по столбцам. † |

```c
void cgltf_node_transform_local ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Нативный результат:** `void`.

**Форма вызова [`cgltf_node_transform_local`](../image.lm2#L71024):**

```lm2
image\scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
```

**Реализация в заголовке:** [cgltf.h:2132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2132) · [Адаптер LMX: image.lm2:71017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71017)

Источник: [cgltf.h:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-868) · [Адаптер LMX: image.lm2:71017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71017)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:868 (cgltf: cgltf_node_transform_local)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-868) · [Адаптер LMX: image.lm2:71017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71017)


<a id="method-capi_fc4a7701e044c46e"></a>
## `cgltf_node_transform_world`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `const: @cgltf_node` | Узел сцены с матрицей либо переносом, поворотом и масштабом, а также связью с родителем. † |
| `out_matrix` | `@cgltf_float` | Буфер мирового преобразования 4×4 с учётом родителей и хранением по столбцам. † |

```c
void cgltf_node_transform_world ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Нативный результат:** `void`.

**Форма вызова [`cgltf_node_transform_world`](../image.lm2#L71032):**

```lm2
image\scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
```

**Реализация в заголовке:** [cgltf.h:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2177) · [Адаптер LMX: image.lm2:71017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71017)

Источник: [cgltf.h:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-869) · [Адаптер LMX: image.lm2:71017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71017)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:869 (cgltf: cgltf_node_transform_world)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-869) · [Адаптер LMX: image.lm2:71017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71017)


<a id="method-capi_0e4d6da9bdb099c2"></a>
## `cgltf_num_components`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `cgltf_type` | Форма элемента доступа, например скаляр, вектор либо матрица. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_num_components ( cgltf_type type )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_num_components`](../image.lm2#L70681):**

```lm2
image\scene\cgltf\cgltf_num_components(input_type)
```

**Реализация в заголовке:** [cgltf.h:6296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6296) · [Адаптер LMX: image.lm2:70676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70676)

Источник: [cgltf.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-879) · [Адаптер LMX: image.lm2:70676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70676)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:879 (cgltf: cgltf_num_components)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-879) · [Адаптер LMX: image.lm2:70676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70676)


<a id="method-capi_638011558c3e39a9"></a>
## `cgltf_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `const: @cgltf_options` | Настройки обработки ресурса с выбором типа файла и пользовательскими обработчиками памяти и файлов. † |
| `data` | `const: @` | Байты закодированного файла glTF JSON либо GLB для разбора. † |
| `size` | `cgltf_size` | Число доступных закодированных байтов ресурса во входе. † |
| `out_data` | `@@cgltf_data` | Принимает выделенный разобранный граф ресурса glTF. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_parse ( const cgltf_options * options , const void * data , cgltf_size size , cgltf_data * * out_data )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_parse`](../image.lm2#L71097):**

```lm2
image\scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
```

**Реализация в заголовке:** [cgltf.h:1111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1111) · [Адаптер LMX: image.lm2:71085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71085)

Источник: [cgltf.h:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-843) · [Адаптер LMX: image.lm2:71085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71085)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:843 (cgltf: cgltf_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-843) · [Адаптер LMX: image.lm2:71085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71085)

<a id="scenario-more_data_cgltf_transform"></a>
**Прочитать преобразование узла glTF**

Разберём сцену glTF с одним узлом, смещённым на 2, 3 и 4 по трём осям. Мировая матрица объединяет собственное преобразование узла с преобразованиями родителей.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/documents_cgltf.lm2"

CgltfTransform:
    return: int
    run:
        json :[]char "{\"asset\":{\"version\":\"2.0\"},\"nodes\":[{\"translation\":[2,3,4]}],\"scenes\":[{\"nodes\":[0]}],\"scene\":0}\0"
        CgltfNative\Options: options
        Standard\memset(@options, 0, sizeof(options))
        data :@image\scene\cgltf\cgltf_data 0
        matrix :[16]float
        Standard\assert(image\scene\cgltf_parse(@options, @json[0], Standard\strlen(@json[0]), @data) = CgltfNative\cgltf_result_success())
        Standard\assert(image\scene\cgltf_validate(data) = CgltfNative\cgltf_result_success() && data\nodes_count = 1)
        image\scene\cgltf_node_transform_world(@(data\nodes[0]), @matrix[0])
        Standard\assert(matrix[0] = 1 && matrix[5] = 1 && matrix[10] = 1 && matrix[15] = 1)
        Standard\assert(matrix[12] = 2 && matrix[13] = 3 && matrix[14] = 4)
        image\scene\cgltf_free(data)
        Standard\puts("world translation: 2, 3, 4")
        return: 0
```

Проверим сцену и элементы матрицы: диагональ равна единице, смещение равно (2, 3, 4). Весь разобранный документ освобождается одним cgltf_free.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_0e31ea90af83e755"></a>
## `cgltf_parse_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `const: @cgltf_options` | Настройки обработки ресурса с выбором типа файла и пользовательскими обработчиками памяти и файлов. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `out_data` | `@@cgltf_data` | Принимает выделенный разобранный граф ресурса glTF. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_parse_file ( const cgltf_options * options , const char * path , cgltf_data * * out_data )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_parse_file`](../image.lm2#L71080):**

```lm2
image\scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
```

**Реализация в заголовке:** [cgltf.h:1243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1243) · [Адаптер LMX: image.lm2:71070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71070)

Источник: [cgltf.h:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-849) · [Адаптер LMX: image.lm2:71070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71070)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:849 (cgltf: cgltf_parse_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-849) · [Адаптер LMX: image.lm2:71070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71070)


<a id="method-capi_11b85207d942ff09"></a>
## `cgltf_sampler_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_sampler` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_sampler_index ( const cgltf_data * data , const cgltf_sampler * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_sampler_index`](../image.lm2#L70970):**

```lm2
image\scene\cgltf\cgltf_sampler_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2580) · [Адаптер LMX: image.lm2:70961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70961)

Источник: [cgltf.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-896) · [Адаптер LMX: image.lm2:70961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70961)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:896 (cgltf: cgltf_sampler_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-896) · [Адаптер LMX: image.lm2:70961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70961)


<a id="method-capi_6aae2e916ef147b3"></a>
## `cgltf_scene_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_scene` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_scene_index ( const cgltf_data * data , const cgltf_scene * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_scene_index`](../image.lm2#L70984):**

```lm2
image\scene\cgltf\cgltf_scene_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2610) · [Адаптер LMX: image.lm2:70975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70975)

Источник: [cgltf.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:70975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70975)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:901 (cgltf: cgltf_scene_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:70975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70975)


<a id="method-capi_05c1d324e7c8a5c5"></a>
## `cgltf_skin_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_skin` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_skin_index ( const cgltf_data * data , const cgltf_skin * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_skin_index`](../image.lm2#L70998):**

```lm2
image\scene\cgltf\cgltf_skin_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2586) · [Адаптер LMX: image.lm2:70989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70989)

Источник: [cgltf.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-897) · [Адаптер LMX: image.lm2:70989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70989)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:897 (cgltf: cgltf_skin_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-897) · [Адаптер LMX: image.lm2:70989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70989)


<a id="method-capi_5cabe6041b41d7de"></a>
## `cgltf_texture_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `const: @cgltf_texture` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_texture_index ( const cgltf_data * data , const cgltf_texture * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_texture_index`](../image.lm2#L71012):**

```lm2
image\scene\cgltf\cgltf_texture_index(input_data input_object)
```

**Реализация в заголовке:** [cgltf.h:2574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2574) · [Адаптер LMX: image.lm2:71003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71003)

Источник: [cgltf.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-895) · [Адаптер LMX: image.lm2:71003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71003)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:895 (cgltf: cgltf_texture_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-895) · [Адаптер LMX: image.lm2:71003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71003)


<a id="method-capi_fba943c21f20a301"></a>
## `cgltf_validate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_validate ( cgltf_data * data )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_validate`](../image.lm2#L71157):**

```lm2
image\scene\cgltf\cgltf_validate(input_data)
```

**Реализация в заголовке:** [cgltf.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1592) · [Адаптер LMX: image.lm2:71151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71151)

Источник: [cgltf.h:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-864) · [Адаптер LMX: image.lm2:71151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71151)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:864 (cgltf: cgltf_validate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-864) · [Адаптер LMX: image.lm2:71151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71151)


<a id="method-capi_f19bd2a52afdf8d9"></a>
## `cgltf_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `const: @cgltf_options` | Параметр настроек, сохраняемый интерфейсом записи и не используемый реализацией записи JSON. † |
| `buffer` | `@char` | Буфер для сериализованного JSON либо ноль для запроса только требуемого размера. † |
| `size` | `cgltf_size` | Вместимость выходного буфера в байтах, включая завершающий ноль. † |
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_write ( const cgltf_options * options , char * buffer , cgltf_size size , const cgltf_data * data )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_write`](../image.lm2#L71131):**

```lm2
image\scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
```

**Реализация в заголовке:** [cgltf_write.h:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-1334) · [Адаптер LMX: image.lm2:71118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71118)

Источник: [cgltf_write.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-43) · [Адаптер LMX: image.lm2:71118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71118)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf_write.h:43 (cgltf: cgltf_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-43) · [Адаптер LMX: image.lm2:71118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71118)


<a id="method-capi_f9bda05ccc3cd4b0"></a>
## `cgltf_write_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `const: @cgltf_options` | Настройки обработки ресурса с выбором типа файла и пользовательскими обработчиками памяти и файлов. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `data` | `const: @cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_write_file ( const cgltf_options * options , const char * path , const cgltf_data * data )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_write_file`](../image.lm2#L71065):**

```lm2
image\scene\cgltf\cgltf_write_file(input_options input_path input_data)
```

**Реализация в заголовке:** [cgltf_write.h:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-1245) · [Адаптер LMX: image.lm2:71054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71054)

Источник: [cgltf_write.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-42) · [Адаптер LMX: image.lm2:71054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71054)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf_write.h:42 (cgltf: cgltf_write_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-42) · [Адаптер LMX: image.lm2:71054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71054)
