# documents:cgltf — справка по методам

Закреплённая версия исходников: `v1.15`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_26bdbde06744c159"></a>
## `cgltf_accessor_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_accessor` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_index ( const cgltf_data * data , const cgltf_accessor * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_index`](../image.lm2#L74360):**

```lm2
image\scene\cgltf\cgltf_accessor_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2550)

Источник: [cgltf.h:891](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L891)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_accessor_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L891)


<a id="method-capi_1a7cf4ba615bf17a"></a>
## `cgltf_accessor_read_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `@const_cgltf_accessor` | Описание доступа к данным с видом буфера, типами элементов и компонентов, шагом, нормализацией и необязательными разреженными заменами. † |
| `index` | `cgltf_size` | Индекс элемента внутри описания доступа, начиная с нуля. † |
| `out` | `@cgltf_float` | Выходной массив преобразованных компонентов с плавающей точкой. † |
| `element_size` | `cgltf_size` | Число доступных мест скалярных компонентов для возвращаемого элемента. † |

**Тип результата LMX:** `cgltf_bool`.

```c
cgltf_bool cgltf_accessor_read_float ( const cgltf_accessor * accessor , cgltf_size index , cgltf_float * out , cgltf_size element_size )
```

**Нативный результат:** `cgltf_bool`.

**Форма вызова [`cgltf_accessor_read_float`](../image.lm2#L74278):**

```lm2
image\scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2355)

Источник: [cgltf.h:875](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L875)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_accessor_read_float](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L875)


<a id="method-capi_bfbd00176ce64d81"></a>
## `cgltf_accessor_read_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `@const_cgltf_accessor` | Описание доступа к данным с видом буфера, типами элементов и компонентов, шагом, нормализацией и необязательными разреженными заменами. † |
| `index` | `cgltf_size` | Индекс элемента внутри описания доступа, начиная с нуля. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_read_index ( const cgltf_accessor * accessor , cgltf_size index )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_read_index`](../image.lm2#L74262):**

```lm2
image\scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2519)

Источник: [cgltf.h:877](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L877)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_accessor_read_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L877)


<a id="method-capi_b0d34facfba52ca6"></a>
## `cgltf_accessor_read_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `@const_cgltf_accessor` | Описание доступа к данным с видом буфера, типами элементов и компонентов, шагом, нормализацией и необязательными разреженными заменами. † |
| `index` | `cgltf_size` | Индекс элемента внутри описания доступа, начиная с нуля. † |
| `out` | `@cgltf_uint` | Выходной массив беззнаковых целочисленных компонентов. † |
| `element_size` | `cgltf_size` | Число доступных мест скалярных компонентов для возвращаемого элемента. † |

**Тип результата LMX:** `cgltf_bool`.

```c
cgltf_bool cgltf_accessor_read_uint ( const cgltf_accessor * accessor , cgltf_size index , cgltf_uint * out , cgltf_size element_size )
```

**Нативный результат:** `cgltf_bool`.

**Форма вызова [`cgltf_accessor_read_uint`](../image.lm2#L74294):**

```lm2
image\scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2499)

Источник: [cgltf.h:876](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L876)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_accessor_read_uint](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L876)


<a id="method-capi_d8b78ada0ce5b661"></a>
## `cgltf_accessor_unpack_floats`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `@const_cgltf_accessor` | Описание доступа к данным с видом буфера, типами элементов и компонентов, шагом, нормализацией и необязательными разреженными заменами. † |
| `out` | `@cgltf_float` | Выходной массив преобразованных компонентов с плавающей точкой. † |
| `float_count` | `cgltf_size` | Вместимость цели, измеренная скалярными значениями с плавающей точкой. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_unpack_floats ( const cgltf_accessor * accessor , cgltf_float * out , cgltf_size float_count )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_unpack_floats`](../image.lm2#L74324):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2375)

Источник: [cgltf.h:883](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L883)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_accessor_unpack_floats](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L883)


<a id="method-capi_1b650f772050df3e"></a>
## `cgltf_accessor_unpack_indices`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `accessor` | `@const_cgltf_accessor` | Описание доступа к данным с видом буфера, типами элементов и компонентов, шагом, нормализацией и необязательными разреженными заменами. † |
| `out` | `@` | Место для результата операции. † |
| `out_component_size` | `cgltf_size` | Ширина одного значения индекса в выходном представлении в байтах. † |
| `index_count` | `cgltf_size` | Максимальное число значений индексов, помещающихся в цели. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_unpack_indices ( const cgltf_accessor * accessor , void * out , cgltf_size out_component_size , cgltf_size index_count )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_accessor_unpack_indices`](../image.lm2#L74310):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2634)

Источник: [cgltf.h:884](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L884)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_accessor_unpack_indices](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L884)


<a id="method-capi_9ca5b42c229447fc"></a>
## `cgltf_animation_channel_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `animation` | `@const_cgltf_animation` | Объект анимации, массив каналов либо интерполяторов которого содержит выбранный объект. † |
| `object` | `@const_cgltf_animation_channel` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_animation_channel_index ( const cgltf_animation * animation , const cgltf_animation_channel * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_animation_channel_index`](../image.lm2#L74336):**

```lm2
image\scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2628)

Источник: [cgltf.h:904](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L904)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_animation_channel_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L904)


<a id="method-capi_f6fdee61f769c570"></a>
## `cgltf_animation_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_animation` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_animation_index ( const cgltf_data * data , const cgltf_animation * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_animation_index`](../image.lm2#L74372):**

```lm2
image\scene\cgltf\cgltf_animation_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2616)

Источник: [cgltf.h:902](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L902)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_animation_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L902)


<a id="method-capi_eb2e8ffe4929340e"></a>
## `cgltf_animation_sampler_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `animation` | `@const_cgltf_animation` | Объект анимации, массив каналов либо интерполяторов которого содержит выбранный объект. † |
| `object` | `@const_cgltf_animation_sampler` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_animation_sampler_index ( const cgltf_animation * animation , const cgltf_animation_sampler * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_animation_sampler_index`](../image.lm2#L74348):**

```lm2
image\scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2622)

Источник: [cgltf.h:903](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L903)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_animation_sampler_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L903)


<a id="method-capi_db2f8b5a4264cf92"></a>
## `cgltf_buffer_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_buffer` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_buffer_index ( const cgltf_data * data , const cgltf_buffer * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_buffer_index`](../image.lm2#L74384):**

```lm2
image\scene\cgltf\cgltf_buffer_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2562)

Источник: [cgltf.h:893](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L893)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_buffer_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L893)


<a id="method-capi_7334e23afc76799c"></a>
## `cgltf_buffer_view_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `@const_cgltf_buffer_view` | Срез буфера с родительским буфером, смещением и длиной в байтах, необязательным шагом. † |

**Тип результата LMX:** `const_uint8_t_ptr`.

```c
const uint8_t * cgltf_buffer_view_data ( const cgltf_buffer_view * view )
```

**Нативный результат:** `const uint8_t *`.

**Форма вызова [`cgltf_buffer_view_data`](../image.lm2#L74701):**

```lm2
image\scene\cgltf\cgltf_buffer_view_data(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2330)

Источник: [cgltf.h:871](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L871)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_buffer_view_data](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L871)


<a id="method-capi_fe3ca672e21d7856"></a>
## `cgltf_buffer_view_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_buffer_view` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_buffer_view_index ( const cgltf_data * data , const cgltf_buffer_view * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_buffer_view_index`](../image.lm2#L74396):**

```lm2
image\scene\cgltf\cgltf_buffer_view_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2556)

Источник: [cgltf.h:892](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L892)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_buffer_view_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L892)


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

**Форма вызова [`cgltf_calc_size`](../image.lm2#L74250):**

```lm2
image\scene\cgltf\cgltf_calc_size(input_type input_component_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:6336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6336)

Источник: [cgltf.h:881](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L881)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_calc_size](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L881)


<a id="method-capi_0876fd4ae0781d18"></a>
## `cgltf_camera_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_camera` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_camera_index ( const cgltf_data * data , const cgltf_camera * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_camera_index`](../image.lm2#L74408):**

```lm2
image\scene\cgltf\cgltf_camera_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2592)

Источник: [cgltf.h:898](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L898)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_camera_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L898)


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

**Форма вызова [`cgltf_component_size`](../image.lm2#L73958):**

```lm2
image\scene\cgltf\cgltf_component_size(input_component_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:6318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6318)

Источник: [cgltf.h:880](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L880)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_component_size](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L880)


<a id="method-capi_ec5d557425e57217"></a>
## `cgltf_copy_extras_json`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `extras` | `@const_cgltf_extras` | Метаданные расположения пользовательского JSON extras объекта. † |
| `dest` | `@char` | Целевое хранилище результата операции. † |
| `dest_size` | `@cgltf_size` | Длина или размер данных, на которые ссылается `dest`. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_copy_extras_json ( const cgltf_data * data , const cgltf_extras * extras , char * dest , cgltf_size * dest_size )
```

эта function устарела и будет удалена в будущем; вместо этого используйте cgltf_extras::data

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_copy_extras_json`](../image.lm2#L74425):**

```lm2
image\scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:1803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1803)

Источник: [cgltf.h:886](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L886) · [cgltf.h:887](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L887)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_copy_extras_json](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L887)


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

**Форма вызова [`cgltf_decode_string`](../image.lm2#L74682):**

```lm2
image\scene\cgltf\cgltf_decode_string(input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1376)

Источник: [cgltf.h:861](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L861)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_decode_string](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L861)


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

**Форма вызова [`cgltf_decode_uri`](../image.lm2#L74691):**

```lm2
image\scene\cgltf\cgltf_decode_uri(input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1447)

Источник: [cgltf.h:862](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L862)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_decode_uri](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L862)


<a id="method-capi_171cc78049b42f77"></a>
## `cgltf_find_accessor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prim` | `@const_cgltf_primitive` | Примитив сетки, именованные атрибуты вершин которого просматриваются. † |
| `type` | `cgltf_attribute_type` | Смысл атрибута, например позиция, нормаль, текстурная координата либо цвет. † |
| `index` | `cgltf_int` | Номер набора атрибута, различающий повторяющиеся назначения, например несколько наборов текстурных координат. † |

**Тип результата LMX:** `@const_cgltf_accessor`.

```c
const cgltf_accessor * cgltf_find_accessor ( const cgltf_primitive * prim , cgltf_attribute_type type , cgltf_int index )
```

**Нативный результат:** `const cgltf_accessor *`.

**Форма вызова [`cgltf_find_accessor`](../image.lm2#L74654):**

```lm2
image\scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2343)

Источник: [cgltf.h:873](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L873)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_find_accessor](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L873)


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

**Форма вызова [`cgltf_free`](../image.lm2#L74672):**

```lm2
image\scene\cgltf\cgltf_free(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1846)

Источник: [cgltf.h:866](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L866)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_free](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L866)


<a id="method-capi_1e9d0f5097a81139"></a>
## `cgltf_image_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_image` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_image_index ( const cgltf_data * data , const cgltf_image * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_image_index`](../image.lm2#L74437):**

```lm2
image\scene\cgltf\cgltf_image_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2568)

Источник: [cgltf.h:894](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L894)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_image_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L894)


<a id="method-capi_fc6b95275a286c3b"></a>
## `cgltf_light_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_light` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_light_index ( const cgltf_data * data , const cgltf_light * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_light_index`](../image.lm2#L74449):**

```lm2
image\scene\cgltf\cgltf_light_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2598)

Источник: [cgltf.h:899](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L899)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_light_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L899)


<a id="method-capi_3ecfdbde1ed5c3ff"></a>
## `cgltf_load_buffer_base64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `@const_cgltf_options` | Настройки обработки ресурса с выбором типа файла и пользовательскими обработчиками памяти и файлов. † |
| `size` | `cgltf_size` | Ожидаемая длина декодированного буфера в байтах. † |
| `base64` | `const_char_ptr` | Текст содержимого Base64 для декодирования в двоичные данные буфера. † |
| `out_data` | `@@` | Принимает выделенный декодированный двоичный буфер. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_load_buffer_base64 ( const cgltf_options * options , cgltf_size size , const char * base64 , void * * out_data )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_load_buffer_base64`](../image.lm2#L74566):**

```lm2
image\scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:1320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1320)

Источник: [cgltf.h:859](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L859)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_load_buffer_base64](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L859)


<a id="method-capi_d5ade72101be0f63"></a>
## `cgltf_load_buffers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `@const_cgltf_options` | Настройки обработки ресурса с выбором типа файла и пользовательскими обработчиками памяти и файлов. † |
| `data` | `@cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `gltf_path` | `const_char_ptr` | Путь файла ресурса, используемый как база разрешения URI внешних буферов. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_load_buffers ( const cgltf_options * options , cgltf_data * data , const char * gltf_path )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_load_buffers`](../image.lm2#L74624):**

```lm2
image\scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1478)

Источник: [cgltf.h:854](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L854)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_load_buffers](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L854)


<a id="method-capi_7279770fd6922458"></a>
## `cgltf_material_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_material` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_material_index ( const cgltf_data * data , const cgltf_material * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_material_index`](../image.lm2#L74461):**

```lm2
image\scene\cgltf\cgltf_material_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2544)

Источник: [cgltf.h:890](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L890)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_material_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L890)


<a id="method-capi_6fd247c65a86bf2c"></a>
## `cgltf_mesh_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_mesh` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_mesh_index ( const cgltf_data * data , const cgltf_mesh * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_mesh_index`](../image.lm2#L74473):**

```lm2
image\scene\cgltf\cgltf_mesh_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2538)

Источник: [cgltf.h:889](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L889)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_mesh_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L889)


<a id="method-capi_6765d7f87c6fcb47"></a>
## `cgltf_node_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_node` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_node_index ( const cgltf_data * data , const cgltf_node * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_node_index`](../image.lm2#L74485):**

```lm2
image\scene\cgltf\cgltf_node_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2604)

Источник: [cgltf.h:900](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L900)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_node_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L900)


<a id="method-capi_943678db7a8db365"></a>
## `cgltf_node_transform_local`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@const_cgltf_node` | Узел сцены с матрицей либо переносом, поворотом и масштабом, а также связью с родителем. † |
| `out_matrix` | `@cgltf_float` | Буфер локального преобразования узла 4×4 с хранением по столбцам. † |

```c
void cgltf_node_transform_local ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Нативный результат:** `void`.

**Форма вызова [`cgltf_node_transform_local`](../image.lm2#L74544):**

```lm2
image\scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2132)

Источник: [cgltf.h:868](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L868)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_node_transform_local](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L868)


<a id="method-capi_fc4a7701e044c46e"></a>
## `cgltf_node_transform_world`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@const_cgltf_node` | Узел сцены с матрицей либо переносом, поворотом и масштабом, а также связью с родителем. † |
| `out_matrix` | `@cgltf_float` | Буфер мирового преобразования 4×4 с учётом родителей и хранением по столбцам. † |

```c
void cgltf_node_transform_world ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Нативный результат:** `void`.

**Форма вызова [`cgltf_node_transform_world`](../image.lm2#L74550):**

```lm2
image\scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2177)

Источник: [cgltf.h:869](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L869)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_node_transform_world](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L869)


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

**Форма вызова [`cgltf_num_components`](../image.lm2#L74028):**

```lm2
image\scene\cgltf\cgltf_num_components(input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:6296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6296)

Источник: [cgltf.h:879](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L879)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_num_components](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L879)


<a id="method-capi_638011558c3e39a9"></a>
## `cgltf_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `@const_cgltf_options` | Настройки обработки ресурса с выбором типа файла и пользовательскими обработчиками памяти и файлов. † |
| `data` | `const_void_ptr` | Байты закодированного файла glTF JSON либо GLB для разбора. † |
| `size` | `cgltf_size` | Число доступных закодированных байтов ресурса во входе. † |
| `out_data` | `@@cgltf_data` | Принимает выделенный разобранный граф ресурса glTF. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_parse ( const cgltf_options * options , const void * data , cgltf_size size , cgltf_data * * out_data )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_parse`](../image.lm2#L74610):**

```lm2
image\scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:1111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1111)

Источник: [cgltf.h:843](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L843)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_parse](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L843)


<a id="method-capi_0e31ea90af83e755"></a>
## `cgltf_parse_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `@const_cgltf_options` | Настройки обработки ресурса с выбором типа файла и пользовательскими обработчиками памяти и файлов. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `out_data` | `@@cgltf_data` | Принимает выделенный разобранный граф ресурса glTF. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_parse_file ( const cgltf_options * options , const char * path , cgltf_data * * out_data )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_parse_file`](../image.lm2#L74594):**

```lm2
image\scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:1243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1243)

Источник: [cgltf.h:849](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L849)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_parse_file](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L849)


<a id="method-capi_11b85207d942ff09"></a>
## `cgltf_sampler_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_sampler` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_sampler_index ( const cgltf_data * data , const cgltf_sampler * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_sampler_index`](../image.lm2#L74497):**

```lm2
image\scene\cgltf\cgltf_sampler_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2580)

Источник: [cgltf.h:896](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L896)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_sampler_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L896)


<a id="method-capi_6aae2e916ef147b3"></a>
## `cgltf_scene_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_scene` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_scene_index ( const cgltf_data * data , const cgltf_scene * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_scene_index`](../image.lm2#L74509):**

```lm2
image\scene\cgltf\cgltf_scene_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2610)

Источник: [cgltf.h:901](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L901)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_scene_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L901)


<a id="method-capi_05c1d324e7c8a5c5"></a>
## `cgltf_skin_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_skin` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_skin_index ( const cgltf_data * data , const cgltf_skin * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_skin_index`](../image.lm2#L74521):**

```lm2
image\scene\cgltf\cgltf_skin_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2586)

Источник: [cgltf.h:897](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L897)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_skin_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L897)


<a id="method-capi_5cabe6041b41d7de"></a>
## `cgltf_texture_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |
| `object` | `@const_cgltf_texture` | Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_texture_index ( const cgltf_data * data , const cgltf_texture * object )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_texture_index`](../image.lm2#L74533):**

```lm2
image\scene\cgltf\cgltf_texture_index(input_data input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:2574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2574)

Источник: [cgltf.h:895](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L895)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_texture_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L895)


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

**Форма вызова [`cgltf_validate`](../image.lm2#L74664):**

```lm2
image\scene\cgltf\cgltf_validate(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1592)

Источник: [cgltf.h:864](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L864)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_validate](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L864)


<a id="method-capi_f19bd2a52afdf8d9"></a>
## `cgltf_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `@const_cgltf_options` | Параметр настроек, сохраняемый интерфейсом записи и не используемый реализацией записи JSON. † |
| `buffer` | `@char` | Буфер для сериализованного JSON либо ноль для запроса только требуемого размера. † |
| `size` | `cgltf_size` | Вместимость выходного буфера в байтах, включая завершающий ноль. † |
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |

**Тип результата LMX:** `cgltf_size`.

```c
cgltf_size cgltf_write ( const cgltf_options * options , char * buffer , cgltf_size size , const cgltf_data * data )
```

**Нативный результат:** `cgltf_size`.

**Форма вызова [`cgltf_write`](../image.lm2#L74640):**

```lm2
image\scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf_write.h:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-1334)

Источник: [cgltf_write.h:43](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L43)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_write](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L43)


<a id="method-capi_f9bda05ccc3cd4b0"></a>
## `cgltf_write_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `@const_cgltf_options` | Настройки обработки ресурса с выбором типа файла и пользовательскими обработчиками памяти и файлов. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `data` | `@const_cgltf_data` | Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами. † |

**Тип результата LMX:** `cgltf_result`.

```c
cgltf_result cgltf_write_file ( const cgltf_options * options , const char * path , const cgltf_data * data )
```

**Нативный результат:** `cgltf_result`.

**Форма вызова [`cgltf_write_file`](../image.lm2#L74580):**

```lm2
image\scene\cgltf\cgltf_write_file(input_options input_path input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cgltf_write.h:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-1245)

Источник: [cgltf_write.h:42](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L42)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: cgltf: cgltf_write_file](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L42)
