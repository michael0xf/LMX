# bundles_extra:cute_png — справка по методам

Закреплённая версия исходников: `1.06`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_9686327f68b1fc15"></a>
## `cp_default_save_atlas`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out_path_image` | `const_char_ptr` | Выходной путь PNG-изображения атласа. † |
| `out_path_atlas_txt` | `const_char_ptr` | Выходной путь текстового файла с размещением изображений в атласе. † |
| `atlas` | `@const_cp_image_t` | Готовое пиксельное изображение атласа для записи. † |
| `imgs` | `@const_cp_atlas_image_t` | Записи размещения в атласе, описывающие каждое упакованное исходное изображение. † |
| `img_count` | `int` | Число записываемых записей размещения изображений. † |
| `names` | `const_char_ptr_ptr` | Массив имён изображений, по индексам соответствующий записям размещения в атласе. † |

**Тип результата LMX:** `int`.

```c
int cp_default_save_atlas ( const char * out_path_image , const char * out_path_atlas_txt , const cp_image_t * atlas , const cp_atlas_image_t * imgs , int img_count , const char * * names )
```

Достойная function "default", готовая к использованию «из коробки». Сохраняет удобный для анализа текстовый информационный файл вместе с изображением атласа. Параметр `names` может быть опционально NULL.

**Нативный результат:** `int`.

**Форма вызова [`cp_default_save_atlas`](../image.lm2#L2453):**

```lm2
image\cute_png\cp_default_save_atlas(input_out_path_image input_out_path_atlas_txt input_atlas input_imgs input_img_count input_names)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1909)

Источник: [cute_png.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L163) · [cute_png.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L165)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_97f6352b0124b7f7"></a>
## `cp_depallete_indexed_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@cp_indexed_image_t` | Индексированное изображение с размерами, палитрой и индексами палитры для пикселей. † |

**Тип результата LMX:** `cp_image_t`.

```c
cp_image_t cp_depallete_indexed_image ( cp_indexed_image_t * img )
```

конвертирует изображение из палитры в стандартное изображение RGBA, бесплатно вызывая cp_image_t::pix после завершения

**Нативный результат:** `cp_image_t`.

**Форма вызова [`cp_depallete_indexed_image`](../image.lm2#L2586):**

```lm2
image\cute_png\cp_depallete_indexed_image(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1551)

Источник: [cute_png.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L185) · [cute_png.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L187)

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

**Форма вызова [`cp_flip_image_horizontal`](../image.lm2#L2563):**

```lm2
image\cute_png\cp_flip_image_horizontal(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1359)

Источник: [cute_png.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L173)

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

**Форма вызова [`cp_free_indexed_png`](../image.lm2#L2594):**

```lm2
image\cute_png\cp_free_indexed_png(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1544)

Источник: [cute_png.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L183)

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

**Форма вызова [`cp_free_png`](../image.lm2#L2568):**

```lm2
image\cute_png\cp_free_png(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1352)

Источник: [cute_png.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L172)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_aaeba1d4aaa853bc"></a>
## `cp_inflate`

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

верните 1 в случае успеха, 0 в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`cp_inflate`](../image.lm2#L2543):**

```lm2
image\cute_png\cp_inflate(input_in input_in_bytes input_out input_out_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-661)

Источник: [cute_png.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L141) · [cute_png.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L142)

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

**Форма вызова [`cp_load_blank`](../image.lm2#L2431):**

```lm2
image\cute_png\cp_load_blank(input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1332)

Источник: [cute_png.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L171)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d6624ab61d095213"></a>
## `cp_load_indexed_png`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `cp_indexed_image_t`.

```c
cp_indexed_image_t cp_load_indexed_png ( const char * file_name )
```

загружает индексированные (с палитрой) png-файлы, но не разделяет изображение на пиксели RGBA. Эти две function возвращают cp_indexed_image_t::pix как 0. В случае ошибок вызовите бесплатно cp_indexed_image_t::pix, когда закончите, или вызовите cp_free_indexed_png.

**Нативный результат:** `cp_indexed_image_t`.

**Форма вызова [`cp_load_indexed_png`](../image.lm2#L2359):**

```lm2
image\cute_png\cp_load_indexed_png(input_file_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1407)

Источник: [cute_png.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L178) · [cute_png.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L181)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_91c3e3dc9376e220"></a>
## `cp_load_indexed_png_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `png_data` | `const_void_ptr` | Закодированные байты PNG для декодирования из памяти. † |
| `png_length` | `int` | Число доступных в памяти закодированных байтов PNG. † |

**Тип результата LMX:** `cp_indexed_image_t`.

```c
cp_indexed_image_t cp_load_indexed_png_mem ( const void * png_data , int png_length )
```

**Нативный результат:** `cp_indexed_image_t`.

**Форма вызова [`cp_load_indexed_png_mem`](../image.lm2#L2488):**

```lm2
image\cute_png\cp_load_indexed_png_mem(input_png_data input_png_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1445)

Источник: [cute_png.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L182)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c45af86eae44e39f"></a>
## `cp_load_png`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `cp_image_t`.

```c
cp_image_t cp_load_png ( const char * file_name )
```

эти две function возвращают cp_image_t::pix как 0 в случае ошибок, вызовите бесплатно cp_image_t::pix после завершения или вызовите cp_free_png

**Нативный результат:** `cp_image_t`.

**Форма вызова [`cp_load_png`](../image.lm2#L2347):**

```lm2
image\cute_png\cp_load_png(input_file_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1341)

Источник: [cute_png.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L167) · [cute_png.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L169)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_45d4b590b141bf91"></a>
## `cp_load_png_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `png_data` | `const_void_ptr` | Закодированные байты PNG для декодирования из памяти. † |
| `png_length` | `int` | Число доступных в памяти закодированных байтов PNG. † |

**Тип результата LMX:** `cp_image_t`.

```c
cp_image_t cp_load_png_mem ( const void * png_data , int png_length )
```

**Нативный результат:** `cp_image_t`.

**Форма вызова [`cp_load_png_mem`](../image.lm2#L2477):**

```lm2
image\cute_png\cp_load_png_mem(input_png_data input_png_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1217)

Источник: [cute_png.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L170)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1f6c5ef8d872f001"></a>
## `cp_load_png_wh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `png_data` | `const_void_ptr` | Закодированные байты PNG для декодирования из памяти. † |
| `png_length` | `int` | Число доступных в памяти закодированных байтов PNG. † |
| `w` | `@int` | Принимает ширину изображения PNG в пикселях. † |
| `h` | `@int` | Принимает высоту изображения PNG в пикселях. † |

```c
void cp_load_png_wh ( const void * png_data , int png_length , int * w , int * h )
```

Считывает w/h png без выполнения какой-либо другой распаковки или анализа.

**Нативный результат:** `void`.

**Форма вызова [`cp_load_png_wh`](../image.lm2#L2504):**

```lm2
image\cute_png\cp_load_png_wh(input_png_data input_png_length input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1380)

Источник: [cute_png.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L175) · [cute_png.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L176)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_51dcaf983d581812"></a>
## `cp_make_atlas`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atlasWidth` | `int` | Запрошенная ширина атласа в пикселях. † |
| `atlasHeight` | `int` | Запрошенная высота атласа в пикселях. † |
| `pngs` | `@const_cp_image_t` | Массив исходных пиксельных изображений для упаковки в атлас. † |
| `png_count` | `int` | Число исходных изображений для упаковки. † |
| `imgs_out` | `@cp_atlas_image_t` | Целевой массив для положения и границ текстурных координат каждого изображения в атласе. † |

**Тип результата LMX:** `cp_image_t`.

```c
cp_image_t cp_make_atlas ( int atlasWidth , int atlasHeight , const cp_image_t * pngs , int png_count , cp_atlas_image_t * imgs_out )
```

Создает изображение атласа в memory. Пиксели атласа сохраняются в возвращенном изображении. освободите пиксели, когда закончите с ними. Пользователь должен предоставить array cp_atlas_image_t для параметра `imgs`. `imgs` содержит информацию об ультрафиолетовых координатах связанного изображения в array `pngs`. Выходное изображение имеет buffer пикселей NULL на случай ошибок.

**Нативный результат:** `cp_image_t`.

**Форма вызова [`cp_make_atlas`](../image.lm2#L2526):**

```lm2
image\cute_png\cp_make_atlas(input_atlasWidth input_atlasHeight input_pngs input_png_count input_imgs_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1706)

Источник: [cute_png.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L157) · [cute_png.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L161)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1a750512c208ee2c"></a>
## `cp_premultiply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@cp_image_t` | Размеры изображения и память пикселей RGBA, используемые операцией. † |

```c
void cp_premultiply ( cp_image_t * img )
```

Предварительно обработайте пиксели, чтобы преобразовать данные изображения в предварительно умноженный альфа-format. Ресурс: http://www.essentialmath.com/GDC2015/VanVerth_Jim_DoingMathwRGB.pdf

**Нативный результат:** `void`.

**Форма вызова [`cp_premultiply`](../image.lm2#L2575):**

```lm2
image\cute_png\cp_premultiply(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1654)

Источник: [cute_png.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L189) · [cute_png.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L191)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_37079dffbc2f0d45"></a>
## `cp_save_png`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file_name` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `img` | `@const_cp_image_t` | Размеры изображения и память пикселей RGBA, используемые операцией. † |

**Тип результата LMX:** `int`.

```c
int cp_save_png ( const char * file_name , const cp_image_t * img )
```

**Нативный результат:** `int`.

**Форма вызова [`cp_save_png`](../image.lm2#L2465):**

```lm2
image\cute_png\cp_save_png(input_file_name input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1058)

Источник: [cute_png.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L143)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6e4e61fa1afc35de"></a>
## `cp_save_png_to_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `@const_cp_image_t` | Размеры изображения и память пикселей RGBA, используемые операцией. † |

**Тип результата LMX:** `cp_saved_png_t`.

```c
cp_saved_png_t cp_save_png_to_memory ( const cp_image_t * img )
```

Сохраняет файл PNG в memory. Когда закончите, вызовите CUTE_PNG_FREE в .data.

**Нативный результат:** `cp_saved_png_t`.

**Форма вызова [`cp_save_png_to_memory`](../image.lm2#L2554):**

```lm2
image\cute_png\cp_save_png_to_memory(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_png.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1020)

Источник: [cute_png.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L153) · [cute_png.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L155)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)
