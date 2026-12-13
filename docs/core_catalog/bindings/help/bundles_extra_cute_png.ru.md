# bundles_extra:cute_png — справка по методам

Закреплённая версия исходников: `1.06`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

<a id="example"></a>
## Пример на LMX · `cp_inflate`

Блок DEFLATE содержит байты `01 03 00 FC FF 61 62 63` в шестнадцатеричной записи. Выделим три байта под распакованные данные.

```lm2
UnpackLetters:
    @: block
    @: letters
    return: int
    run:
        int: packedBytes := 8
        int: capacity := 3
        return: image\cute_png\cp_inflate(block packedBytes letters capacity)
```

При результате 1 буфер `letters` содержит `abc`. Первые пять байтов исходного блока описывали способ хранения и длину.

[`cp_inflate`](#method-capi_aaeba1d4aaa853bc)

## Практические примеры

- [Умножить цвет PNG на прозрачность](#scenario-more_systems_cute_png_alpha)

## Примеры вызовов

[`cp_make_atlas`](#worked-capi_51dcaf983d581812)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_9686327f68b1fc15"></a>
## `cp_default_save_atlas`

Достойная function "default", готовая к использованию «из коробки». Сохраняет удобный для анализа текстовый информационный файл вместе с изображением атласа. Параметр `names` может быть опционально NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out_path_image` | `const: @char` | Выходной путь PNG-изображения атласа. † |
| `out_path_atlas_txt` | `const: @char` | Выходной путь текстового файла с размещением изображений в атласе. † |
| `atlas` | `const: @cp_image_t` | Готовое пиксельное изображение атласа для записи. † |
| `imgs` | `const: @cp_atlas_image_t` | Записи размещения в атласе, описывающие каждое упакованное исходное изображение. † |
| `img_count` | `int` | Число записываемых записей размещения изображений. † |
| `names` | `const: @@char` | Массив имён изображений, по индексам соответствующий записям размещения в атласе. † |

**Тип результата LMX:** `int`.

```c
int cp_default_save_atlas ( const char * out_path_image , const char * out_path_atlas_txt , const cp_image_t * atlas , const cp_atlas_image_t * imgs , int img_count , const char * * names )
```

**Нативный результат:** `int`.

**Форма вызова [`cp_default_save_atlas`](../image.lm2#L2378):**

```lm2
image\cute_png\cp_default_save_atlas(input_out_path_image input_out_path_atlas_txt input_atlas input_imgs input_img_count input_names)
```

**Реализация в заголовке:** [cute_png.h:1909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1909) · [Адаптер LMX: image.lm2:2361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2361)

Источник: [cute_png.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-163) · [Адаптер LMX: image.lm2:2361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2361) · [cute_png.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-165) · [Адаптер LMX: image.lm2:2361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2361)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_97f6352b0124b7f7"></a>
## `cp_depallete_indexed_image`

конвертирует изображение из палитры в стандартное изображение RGBA, бесплатно вызывая cp_image_t::pix после завершения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@cp_indexed_image_t` | Индексированное изображение с размерами, палитрой и индексами палитры для пикселей. † |

**Тип результата LMX:** `cp_image_t`.

```c
cp_image_t cp_depallete_indexed_image ( cp_indexed_image_t * img )
```

**Нативный результат:** `cp_image_t`.

**Форма вызова [`cp_depallete_indexed_image`](../image.lm2#L2512):**

```lm2
image\cute_png\cp_depallete_indexed_image(input_img)
```

**Реализация в заголовке:** [cute_png.h:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1551) · [Адаптер LMX: image.lm2:2506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2506)

Источник: [cute_png.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:2506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2506) · [cute_png.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-187) · [Адаптер LMX: image.lm2:2506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2506)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_87b5c4379f0af786"></a>
## `cp_flip_image_horizontal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@cp_image_t` | Размеры изображения и память пикселей RGBA, используемые операцией. † |

```c
void cp_flip_image_horizontal ( cp_image_t * img )
```

**Нативный результат:** `void`.

**Форма вызова [`cp_flip_image_horizontal`](../image.lm2#L2489):**

```lm2
image\cute_png\cp_flip_image_horizontal(input_img)
```

**Реализация в заголовке:** [cute_png.h:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1359) · [Адаптер LMX: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2485)

Источник: [cute_png.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-173) · [Адаптер LMX: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2485)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_abf6533300e25000"></a>
## `cp_free_indexed_png`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@cp_indexed_image_t` | Индексированное изображение с размерами, палитрой и индексами палитры для пикселей. † |

```c
void cp_free_indexed_png ( cp_indexed_image_t * img )
```

**Нативный результат:** `void`.

**Форма вызова [`cp_free_indexed_png`](../image.lm2#L2520):**

```lm2
image\cute_png\cp_free_indexed_png(input_img)
```

**Реализация в заголовке:** [cute_png.h:1544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1544) · [Адаптер LMX: image.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2516)

Источник: [cute_png.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-183) · [Адаптер LMX: image.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2516)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4f6ded70ef9f9e9e"></a>
## `cp_free_png`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@cp_image_t` | Размеры изображения и память пикселей RGBA, используемые операцией. † |

```c
void cp_free_png ( cp_image_t * img )
```

**Нативный результат:** `void`.

**Форма вызова [`cp_free_png`](../image.lm2#L2494):**

```lm2
image\cute_png\cp_free_png(input_img)
```

**Реализация в заголовке:** [cute_png.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1352) · [Адаптер LMX: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2485)

Источник: [cute_png.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2485)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_aaeba1d4aaa853bc"></a>
## `cp_inflate`

верните 1 в случае успеха, 0 в случае неудачи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@` | Входные байты, сжатые DEFLATE, для распаковки. † |
| `in_bytes` | `int` | Число доступных сжатых входных байтов. † |
| `out` | `@` | Место для результата операции. † |
| `out_bytes` | `int` | Вместимость буфера распакованного вывода в байтах. † |

**Тип результата LMX:** `int`.

```c
int cp_inflate ( void * in , int in_bytes , void * out , int out_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`cp_inflate`](../image.lm2#L2469):**

```lm2
image\cute_png\cp_inflate(input_in input_in_bytes input_out input_out_bytes)
```

**Реализация в заголовке:** [cute_png.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-661) · [Адаптер LMX: image.lm2:2457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2457)

Источник: [cute_png.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-141) · [Адаптер LMX: image.lm2:2457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2457) · [cute_png.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-142) · [Адаптер LMX: image.lm2:2457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2457)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c045a2adb353bc95"></a>
## `cp_load_blank`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `w` | `int` | Ширина нового пустого изображения в пикселях. † |
| `h` | `int` | Высота нового пустого изображения в пикселях. † |

**Тип результата LMX:** `cp_image_t`.

```c
cp_image_t cp_load_blank ( int w , int h )
```

**Нативный результат:** `cp_image_t`.

**Форма вызова [`cp_load_blank`](../image.lm2#L2356):**

```lm2
image\cute_png\cp_load_blank(input_w input_h)
```

**Реализация в заголовке:** [cute_png.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1332) · [Адаптер LMX: image.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2349)

Источник: [cute_png.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-171) · [Адаптер LMX: image.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2349)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d6624ab61d095213"></a>
## `cp_load_indexed_png`

загружает индексированные (с палитрой) png-файлы, но не разделяет изображение на пиксели RGBA. Эти две function возвращают cp_indexed_image_t::pix как 0. В случае ошибок вызовите бесплатно cp_indexed_image_t::pix, когда закончите, или вызовите cp_free_indexed_png.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `cp_indexed_image_t`.

```c
cp_indexed_image_t cp_load_indexed_png ( const char * file_name )
```

**Нативный результат:** `cp_indexed_image_t`.

**Форма вызова [`cp_load_indexed_png`](../image.lm2#L2304):**

```lm2
image\cute_png\cp_load_indexed_png(input_file_name)
```

**Реализация в заголовке:** [cute_png.h:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1407) · [Адаптер LMX: image.lm2:2296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2296)

Источник: [cute_png.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:2296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2296) · [cute_png.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-181) · [Адаптер LMX: image.lm2:2296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2296)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_91c3e3dc9376e220"></a>
## `cp_load_indexed_png_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `png_data` | `const: @` | Закодированные байты PNG для декодирования из памяти. † |
| `png_length` | `int` | Число доступных в памяти закодированных байтов PNG. † |

**Тип результата LMX:** `cp_indexed_image_t`.

```c
cp_indexed_image_t cp_load_indexed_png_mem ( const void * png_data , int png_length )
```

**Нативный результат:** `cp_indexed_image_t`.

**Форма вызова [`cp_load_indexed_png_mem`](../image.lm2#L2413):**

```lm2
image\cute_png\cp_load_indexed_png_mem(input_png_data input_png_length)
```

**Реализация в заголовке:** [cute_png.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1445) · [Адаптер LMX: image.lm2:2406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2406)

Источник: [cute_png.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-182) · [Адаптер LMX: image.lm2:2406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2406)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c45af86eae44e39f"></a>
## `cp_load_png`

эти две function возвращают cp_image_t::pix как 0 в случае ошибок, вызовите бесплатно cp_image_t::pix после завершения или вызовите cp_free_png

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `cp_image_t`.

```c
cp_image_t cp_load_png ( const char * file_name )
```

**Нативный результат:** `cp_image_t`.

**Форма вызова [`cp_load_png`](../image.lm2#L2292):**

```lm2
image\cute_png\cp_load_png(input_file_name)
```

**Реализация в заголовке:** [cute_png.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1341) · [Адаптер LMX: image.lm2:2285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2285)

Источник: [cute_png.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-167) · [Адаптер LMX: image.lm2:2285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2285) · [cute_png.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-169) · [Адаптер LMX: image.lm2:2285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2285)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_45d4b590b141bf91"></a>
## `cp_load_png_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `png_data` | `const: @` | Закодированные байты PNG для декодирования из памяти. † |
| `png_length` | `int` | Число доступных в памяти закодированных байтов PNG. † |

**Тип результата LMX:** `cp_image_t`.

```c
cp_image_t cp_load_png_mem ( const void * png_data , int png_length )
```

**Нативный результат:** `cp_image_t`.

**Форма вызова [`cp_load_png_mem`](../image.lm2#L2402):**

```lm2
image\cute_png\cp_load_png_mem(input_png_data input_png_length)
```

**Реализация в заголовке:** [cute_png.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1217) · [Адаптер LMX: image.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2395)

Источник: [cute_png.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-170) · [Адаптер LMX: image.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2395)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

<a id="scenario-more_systems_cute_png_alpha"></a>
**Умножить цвет PNG на прозрачность**

Прочитаем PNG из двух пикселей и умножим цветовые каналы на альфа-канал. Такое представление удобно для последующего смешивания изображений.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsCutePngAlpha:
    return: int
    run:
        image\cute_png\cp_image_t: pixels := image\cute_png\cp_load_png_mem(@SystemsFixtures\png[0] length(SystemsFixtures\png))
        Standard\assert(pixels\pix != 0 && pixels\w = 2 && pixels\h = 1)
        image\cute_png\cp_premultiply(@pixels)
        Standard\assert(pixels\pix[0]\r = 255 && pixels\pix[0]\a = 255)
        Standard\assert(pixels\pix[1]\g = 128 && pixels\pix[1]\a = 128)
        image\cute_png\cp_saved_png_t: encoded := image\cute_png\cp_save_png_to_memory(@pixels)
        Standard\assert(encoded\data != 0 && encoded\size > 0)
        image\cute_png\cp_image_t: restored := image\cute_png\cp_load_png_mem(encoded\data encoded\size)
        Standard\assert(restored\pix != 0 && restored\w = 2 && restored\h = 1)
        Standard\assert(Standard\memcmp(restored\pix pixels\pix 8) = 0)
        image\cute_png\cp_free_png(@restored)
        Standard\free(encoded\data)
        image\cute_png\cp_free_png(@pixels)
        Standard\puts("premultiplied green = 128; alpha = 128")
        return: 0
```

Зелёный канал полупрозрачного пикселя меняется с 255 на 128, его альфа остаётся 128. Запись и повторное чтение PNG сохраняют эти байты.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_png_alpha.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_png_alpha.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_1f6c5ef8d872f001"></a>
## `cp_load_png_wh`

Считывает w/h png без выполнения какой-либо другой распаковки или анализа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `png_data` | `const: @` | Закодированные байты PNG для декодирования из памяти. † |
| `png_length` | `int` | Число доступных в памяти закодированных байтов PNG. † |
| `w` | `@int` | Принимает ширину изображения PNG в пикселях. † |
| `h` | `@int` | Принимает высоту изображения PNG в пикселях. † |

```c
void cp_load_png_wh ( const void * png_data , int png_length , int * w , int * h )
```

**Нативный результат:** `void`.

**Форма вызова [`cp_load_png_wh`](../image.lm2#L2429):**

```lm2
image\cute_png\cp_load_png_wh(input_png_data input_png_length input_w input_h)
```

**Реализация в заголовке:** [cute_png.h:1380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1380) · [Адаптер LMX: image.lm2:2418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2418)

Источник: [cute_png.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-175) · [Адаптер LMX: image.lm2:2418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2418) · [cute_png.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:2418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2418)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_51dcaf983d581812"></a>
## `cp_make_atlas`

Создает изображение атласа в memory. Пиксели атласа сохраняются в возвращенном изображении. освободите пиксели, когда закончите с ними. Пользователь должен предоставить array cp_atlas_image_t для параметра `imgs`. `imgs` содержит информацию об ультрафиолетовых координатах связанного изображения в array `pngs`. Выходное изображение имеет buffer пикселей NULL на случай ошибок.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atlasWidth` | `int` | Запрошенная ширина атласа в пикселях. † |
| `atlasHeight` | `int` | Запрошенная высота атласа в пикселях. † |
| `pngs` | `const: @cp_image_t` | Массив исходных пиксельных изображений для упаковки в атлас. † |
| `png_count` | `int` | Число исходных изображений для упаковки. † |
| `imgs_out` | `@cp_atlas_image_t` | Целевой массив для положения и границ текстурных координат каждого изображения в атласе. † |

**Тип результата LMX:** `cp_image_t`.

```c
cp_image_t cp_make_atlas ( int atlasWidth , int atlasHeight , const cp_image_t * pngs , int png_count , cp_atlas_image_t * imgs_out )
```

**Нативный результат:** `cp_image_t`.

**Форма вызова [`cp_make_atlas`](../image.lm2#L2452):**

```lm2
image\cute_png\cp_make_atlas(input_atlasWidth input_atlasHeight input_pngs input_png_count input_imgs_out)
```

<a id="worked-capi_51dcaf983d581812"></a>
**Пример на LMX · `cp_make_atlas`**

Соберём входные данные для `cp_make_atlas` в одном описании метода.

```lm2
ReadCpMakeAtlas:
    int: atlasWidth
    int: atlasHeight
    const: @image\cute_png\cp_image_t: pngs
    int: png_count
    @image\cute_png\cp_atlas_image_t: imgs_out
    return: image\cute_png\cp_image_t
    run:
        return: image\cute_png\cp_make_atlas(atlasWidth atlasHeight pngs png_count imgs_out)
```

При вызове `run` получим значение типа `cp_image_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [cute_png.h:1706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1706) · [Адаптер LMX: image.lm2:2434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2434)

Источник: [cute_png.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-157) · [Адаптер LMX: image.lm2:2434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2434) · [cute_png.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-161) · [Адаптер LMX: image.lm2:2434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2434)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1a750512c208ee2c"></a>
## `cp_premultiply`

Предварительно обработайте пиксели, чтобы преобразовать данные изображения в предварительно умноженный альфа-format. Ресурс: http://www.essentialmath.com/GDC2015/VanVerth_Jim_DoingMathwRGB.pdf

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@cp_image_t` | Размеры изображения и память пикселей RGBA, используемые операцией. † |

```c
void cp_premultiply ( cp_image_t * img )
```

**Нативный результат:** `void`.

**Форма вызова [`cp_premultiply`](../image.lm2#L2501):**

```lm2
image\cute_png\cp_premultiply(input_img)
```

**Реализация в заголовке:** [cute_png.h:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1654) · [Адаптер LMX: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2485)

Источник: [cute_png.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-189) · [Адаптер LMX: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2485) · [cute_png.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-191) · [Адаптер LMX: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2485)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_37079dffbc2f0d45"></a>
## `cp_save_png`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `img` | `const: @cp_image_t` | Размеры изображения и память пикселей RGBA, используемые операцией. † |

**Тип результата LMX:** `int`.

```c
int cp_save_png ( const char * file_name , const cp_image_t * img )
```

**Нативный результат:** `int`.

**Форма вызова [`cp_save_png`](../image.lm2#L2390):**

```lm2
image\cute_png\cp_save_png(input_file_name input_img)
```

**Реализация в заголовке:** [cute_png.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1058) · [Адаптер LMX: image.lm2:2383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2383)

Источник: [cute_png.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-143) · [Адаптер LMX: image.lm2:2383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2383)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6e4e61fa1afc35de"></a>
## `cp_save_png_to_memory`

Сохраняет файл PNG в memory. Когда закончите, вызовите CUTE_PNG_FREE в .data.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `const: @cp_image_t` | Размеры изображения и память пикселей RGBA, используемые операцией. † |

**Тип результата LMX:** `cp_saved_png_t`.

```c
cp_saved_png_t cp_save_png_to_memory ( const cp_image_t * img )
```

**Нативный результат:** `cp_saved_png_t`.

**Форма вызова [`cp_save_png_to_memory`](../image.lm2#L2480):**

```lm2
image\cute_png\cp_save_png_to_memory(input_img)
```

**Реализация в заголовке:** [cute_png.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1020) · [Адаптер LMX: image.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2474)

Источник: [cute_png.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-153) · [Адаптер LMX: image.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2474) · [cute_png.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-155) · [Адаптер LMX: image.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2474)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)
