# graphics:libspng — справка по методам

Закреплённая версия исходников: `v0.7.4`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_c6d7dccb26ef706d"></a>
## `spng_ctx_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |

```c
SPNG_API void spng_ctx_free ( spng_ctx * ctx )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
    /* User owns the buffer after a successful call */
    free(png_buf);

encode_error:

    spng_ctx_free(ctx);

    return ret;
}

const char *color_type_str(enum spng_color_type color_type)
{
    switch(color_type)
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_ctx_free`](../image.lm2#L68317):**

```lm2
image\libspng\spng_ctx_free(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:4949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4949)

Источник: [spng.h:444](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444) · [example.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L59)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_ctx_free](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444)


<a id="method-capi_392bf2aedb4d1f23"></a>
## `spng_ctx_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `int` | Флаги возможностей контекста PNG, включая режим кодировщика. † |

**Тип результата LMX:** `@spng_ctx`.

```c
SPNG_API spng_ctx * spng_ctx_new ( int flags )
```

**Нативный результат:** `spng_ctx *`.

**Фрагмент исходного примера:**

```c
int ret = 0;
spng_ctx *ctx = NULL;
struct spng_ihdr ihdr = {0}; /* zero-initialize to set valid defaults */

/* Creating an encoder context requires a flag */
ctx = spng_ctx_new(SPNG_CTX_ENCODER);

/* Encode to internal buffer managed by the library */
spng_set_option(ctx, SPNG_ENCODE_TO_BUFFER, 1);

/* Alternatively you can set an output FILE* or stream with spng_set_png_file() or spng_set_png_stream() */

/* Set image properties, this determines the destination image format */
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_ctx_new`](../image.lm2#L67615):**

```lm2
image\libspng\spng_ctx_new(input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:4878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4878)

Источник: [spng.h:442](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442) · [example.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L14) · [spng.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L442)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_ctx_new](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442)


<a id="method-capi_88061e21f91406c0"></a>
## `spng_ctx_new2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alloc` | `@struct_spng_alloc` | Пользовательские функции выделения памяти контекста PNG. † |
| `flags` | `int` | Флаги возможностей контекста PNG, включая режим кодировщика. † |

**Тип результата LMX:** `@spng_ctx`.

```c
SPNG_API spng_ctx * spng_ctx_new2 ( struct spng_alloc * alloc , int flags )
```

**Нативный результат:** `spng_ctx *`.

**Форма вызова [`spng_ctx_new2`](../image.lm2#L68285):**

```lm2
image\libspng\spng_ctx_new2(input_alloc input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:4891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4891)

Источник: [spng.h:443](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L443) · [spng.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L443)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_ctx_new2](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L443)


<a id="method-capi_8713fcb90bc83a7c"></a>
## `spng_decode_chunks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_decode_chunks ( spng_ctx * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_decode_chunks`](../image.lm2#L68304):**

```lm2
image\libspng\spng_decode_chunks(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:3608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3608)

Источник: [spng.h:471](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L471)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_decode_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L471)


<a id="method-capi_ff43f251bf1564b7"></a>
## `spng_decode_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `out` | `@` | Место для результата операции. † |
| `len` | `size_t` | Вместимость целевого буфера пикселей в байтах. † |
| `fmt` | `int` | Запрошенный формат выходных пикселей. † |
| `flags` | `int` | Флаги декодирования PNG и последовательной обработки. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_decode_image ( spng_ctx * ctx , void * out , size_t len , int fmt , int flags )
```

Декодировать

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
    goto error;
}*/

/* Alternatively you can decode the image progressively,
   this requires an initialization step. */
ret = spng_decode_image(ctx, NULL, 0, fmt, SPNG_DECODE_PROGRESSIVE);

if(ret)
{
    printf("progressive spng_decode_image() error: %s\n", spng_strerror(ret));
    goto error;
}

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_decode_image`](../image.lm2#L67796):**

```lm2
image\libspng\spng_decode_image(input_ctx input_out input_len input_fmt input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:3618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3618)

Источник: [spng.h:465](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L465) · [spng.h:466](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L466) · [example.c:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L182) · [spng.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L466)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_decode_image](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L466)


<a id="method-capi_9b1d4c0ba9c35ee1"></a>
## `spng_decode_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `out` | `@` | Место для результата операции. † |
| `len` | `size_t` | Вместимость целевого буфера пикселей в байтах. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_decode_row ( spng_ctx * ctx , void * out , size_t len )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
do
{
    ret = spng_get_row_info(ctx, &row_info);
    if(ret) break;

    ret = spng_decode_row(ctx, image + row_info.row_num * image_width, image_width);
}
while(!ret);

if(ret != SPNG_EOI)
{
    printf("progressive decode error: %s\n", spng_strerror(ret));

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_decode_row`](../image.lm2#L67769):**

```lm2
image\libspng\spng_decode_row(input_ctx input_out input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:3551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3551)

Источник: [spng.h:470](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L470) · [example.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L200) · [spng.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L470)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_decode_row](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L470)


<a id="method-capi_ec227e9e25325ecb"></a>
## `spng_decode_scanline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `out` | `@` | Место для результата операции. † |
| `len` | `size_t` | Вместимость целевого буфера пикселей в байтах. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_decode_scanline ( spng_ctx * ctx , void * out , size_t len )
```

Прогрессивное декодирование

**Нативный результат:** `int`.

**Форма вызова [`spng_decode_scanline`](../image.lm2#L67777):**

```lm2
image\libspng\spng_decode_scanline(input_ctx input_out input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:3289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3289)

Источник: [spng.h:468](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L468) · [spng.h:469](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L469) · [spng.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L469)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_decode_scanline](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L469)


<a id="method-capi_990f3d70ee3bd816"></a>
## `spng_decoded_image_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `fmt` | `int` | Запрошенный формат выходных пикселей. † |
| `len` | `@size_t` | Место возврата требуемого размера декодированного изображения в байтах. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_decoded_image_size ( spng_ctx * ctx , int fmt , size_t * len )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c

/* With SPNG_FMT_PNG indexed color images are output as palette indices,
   pick another format to expand them. */
if(ihdr.color_type == SPNG_COLOR_TYPE_INDEXED) fmt = SPNG_FMT_RGB8;

ret = spng_decoded_image_size(ctx, fmt, &image_size);

if(ret) goto error;

image = malloc(image_size);

if(image == NULL) goto error;

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_decoded_image_size`](../image.lm2#L67743):**

```lm2
image\libspng\spng_decoded_image_size(input_ctx input_fmt input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5360)

Источник: [spng.h:463](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L463) · [example.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L163) · [spng.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L463)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_decoded_image_size](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L463)


<a id="method-capi_e8f0e78507f64cd6"></a>
## `spng_encode_chunks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_encode_chunks ( spng_ctx * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_encode_chunks`](../image.lm2#L68309):**

```lm2
image\libspng\spng_encode_chunks(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:4703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4703)

Источник: [spng.h:482](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L482)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_encode_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L482)


<a id="method-capi_07743c075eb49b7e"></a>
## `spng_encode_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `img` | `const_void_ptr` | Исходные пиксели изображения, строки или развёртки для кодирования. † |
| `len` | `size_t` | Длина передаваемого буфера исходных пикселей в байтах. † |
| `fmt` | `int` | Формат передаваемых исходных пикселей. † |
| `flags` | `int` | Флаги кодирования PNG и завершения записи. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_encode_image ( spng_ctx * ctx , const void * img , size_t len , int fmt , int flags )
```

Кодировать

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
/* When encoding fmt is the source format */
/* SPNG_FMT_PNG is a special value that matches the format in ihdr */
fmt = SPNG_FMT_PNG;

/* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);

if(ret)
{
    printf("spng_encode_image() error: %s\n", spng_strerror(ret));
    goto encode_error;
}

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_encode_image`](../image.lm2#L67675):**

```lm2
image\libspng\spng_encode_image(input_ctx input_img input_len input_fmt input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:4737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4737)

Источник: [spng.h:476](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L476) · [spng.h:477](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L477) · [example.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L35) · [spng.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L477)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_encode_image](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L477)


<a id="method-capi_05ef9982c7700f1a"></a>
## `spng_encode_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `row` | `const_void_ptr` | Исходные пиксели изображения, строки или развёртки для кодирования. † |
| `len` | `size_t` | Длина передаваемого буфера исходных пикселей в байтах. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_encode_row ( spng_ctx * ctx , const void * row , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_encode_row`](../image.lm2#L67642):**

```lm2
image\libspng\spng_encode_row(input_ctx input_row input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:4694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4694)

Источник: [spng.h:481](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L481) · [spng.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L481)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_encode_row](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L481)


<a id="method-capi_200cb244074c7024"></a>
## `spng_encode_scanline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `scanline` | `const_void_ptr` | Исходные пиксели изображения, строки или развёртки для кодирования. † |
| `len` | `size_t` | Длина передаваемого буфера исходных пикселей в байтах. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_encode_scanline ( spng_ctx * ctx , const void * scanline , size_t len )
```

Прогрессивное кодирование

**Нативный результат:** `int`.

**Форма вызова [`spng_encode_scanline`](../image.lm2#L67656):**

```lm2
image\libspng\spng_encode_scanline(input_ctx input_scanline input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:4685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4685)

Источник: [spng.h:479](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L479) · [spng.h:480](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L480) · [spng.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L480)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_encode_scanline](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L480)


<a id="method-capi_6fb9848c8f91d4d8"></a>
## `spng_get_bkgd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `bkgd` | `@struct_spng_bkgd` | Память результата для получения: рекомендуемый фоновый цвет PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_bkgd ( spng_ctx * ctx , struct spng_bkgd * bkgd )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_bkgd`](../image.lm2#L67862):**

```lm2
image\libspng\spng_get_bkgd(input_ctx input_bkgd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5508)

Источник: [spng.h:495](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495) · [spng.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_bkgd](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495)


<a id="method-capi_deaede90f813cb30"></a>
## `spng_get_chrm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chrm` | `@struct_spng_chrm` | Память результата для получения: координаты основных цветов и белой точки. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_chrm ( spng_ctx * ctx , struct spng_chrm * chrm )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_chrm`](../image.lm2#L67880):**

```lm2
image\libspng\spng_get_chrm(input_ctx input_chrm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5403)

Источник: [spng.h:487](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487) · [spng.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L487)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_chrm](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487)


<a id="method-capi_d63205329bc59ec6"></a>
## `spng_get_chrm_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chrm_int` | `@struct_spng_chrm_int` | Память результата для получения: координаты основных цветов и белой точки в целочисленном масштабе. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_chrm_int ( spng_ctx * ctx , struct spng_chrm_int * chrm_int )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_chrm_int`](../image.lm2#L67898):**

```lm2
image\libspng\spng_get_chrm_int(input_ctx input_chrm_int)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5419)

Источник: [spng.h:488](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488) · [spng.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L488)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_chrm_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488)


<a id="method-capi_320bdd9d66326134"></a>
## `spng_get_chunk_limits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chunk_size` | `@size_t` | Место возврата: предел размера отдельного блока в байтах. † |
| `cache_size` | `@size_t` | Место возврата: предел общего размера кэша блоков в байтах. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_chunk_limits ( spng_ctx * ctx , size_t * chunk_size , size_t * cache_size )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_chunk_limits`](../image.lm2#L67836):**

```lm2
image\libspng\spng_get_chunk_limits(input_ctx input_chunk_size input_cache_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5171)

Источник: [spng.h:456](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456) · [spng.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L456)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_chunk_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456)


<a id="method-capi_933bb68d5148cb4a"></a>
## `spng_get_exif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `exif` | `@struct_spng_exif` | Память результата для получения: метаданные Exif. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_exif ( spng_ctx * ctx , struct spng_exif * exif )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_exif`](../image.lm2#L67916):**

```lm2
image\libspng\spng_get_exif(input_ctx input_exif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5595)

Источник: [spng.h:504](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504) · [spng.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L504)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_exif](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504)


<a id="method-capi_eee11fabec716af0"></a>
## `spng_get_gama`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `gamma` | `@double` | Место возврата гаммы PNG в представлении, запрошенном этой функцией. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_gama ( spng_ctx * ctx , double * gamma )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_gama`](../image.lm2#L67808):**

```lm2
image\libspng\spng_get_gama(input_ctx input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5428)

Источник: [spng.h:489](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489) · [spng.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L489)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_gama](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489)


<a id="method-capi_b5d0a2e23610f60c"></a>
## `spng_get_gama_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `gama_int` | `@uint32_t` | Место возврата гаммы PNG в представлении, запрошенном этой функцией. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_gama_int ( spng_ctx * ctx , uint32_t * gama_int )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_gama_int`](../image.lm2#L68195):**

```lm2
image\libspng\spng_get_gama_int(input_ctx input_gama_int)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5438)

Источник: [spng.h:490](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490) · [spng.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L490)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_gama_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490)


<a id="method-capi_cd6e764b40429fae"></a>
## `spng_get_hist`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `hist` | `@struct_spng_hist` | Память результата для получения: гистограмма использования палитры PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_hist ( spng_ctx * ctx , struct spng_hist * hist )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_hist`](../image.lm2#L67934):**

```lm2
image\libspng\spng_get_hist(input_ctx input_hist)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5517)

Источник: [spng.h:496](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496) · [spng.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L496)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_hist](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496)


<a id="method-capi_9cc24b9f62e4ac59"></a>
## `spng_get_iccp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `iccp` | `@struct_spng_iccp` | Память результата для получения: встроенный цветовой профиль ICC. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_iccp ( spng_ctx * ctx , struct spng_iccp * iccp )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_iccp`](../image.lm2#L67952):**

```lm2
image\libspng\spng_get_iccp(input_ctx input_iccp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5448)

Источник: [spng.h:491](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491) · [spng.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L491)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_iccp](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491)


<a id="method-capi_4a54a57ee691bae0"></a>
## `spng_get_ihdr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `ihdr` | `@struct_spng_ihdr` | Память результата для получения: поля заголовка изображения PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_ihdr ( spng_ctx * ctx , struct spng_ihdr * ihdr )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c

/* Set source PNG */
spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

struct spng_ihdr ihdr;
ret = spng_get_ihdr(ctx, &ihdr);

if(ret)
{
    printf("spng_get_ihdr() error: %s\n", spng_strerror(ret));
    goto error;
}

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_get_ihdr`](../image.lm2#L67970):**

```lm2
image\libspng\spng_get_ihdr(input_ctx input_ihdr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5373)

Источник: [spng.h:484](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484) · [example.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L118) · [spng.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L484)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_ihdr](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484)


<a id="method-capi_cec89e3e64ed8afe"></a>
## `spng_get_image_limits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `width` | `@uint32_t` | Место возврата предела ширины изображения. † |
| `height` | `@uint32_t` | Место возврата предела высоты изображения. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_image_limits ( spng_ctx * ctx , uint32_t * width , uint32_t * height )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_image_limits`](../image.lm2#L68209):**

```lm2
image\libspng\spng_get_image_limits(input_ctx input_width input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5150)

Источник: [spng.h:453](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453) · [spng.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L453)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_image_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453)


<a id="method-capi_4215e13185174e81"></a>
## `spng_get_offs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `offs` | `@struct_spng_offs` | Память результата для получения: сведения о смещении изображения. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

Официальные расширения

**Нативный результат:** `int`.

**Форма вызова [`spng_get_offs`](../image.lm2#L67989):**

```lm2
image\libspng\spng_get_offs(input_ctx input_offs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5586)

Источник: [spng.h:502](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L502) · [spng.h:503](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503) · [spng.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L503)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_offs](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503)


<a id="method-capi_628c2043a9864fdc"></a>
## `spng_get_option`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `option` | `enum_spng_option` | Параметр обработки PNG, выбранный идентификатором spng_option. † |
| `value` | `@int` | Место возврата значения выбранного параметра обработки PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_option ( spng_ctx * ctx , enum spng_option option , int * value )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_option`](../image.lm2#L67715):**

```lm2
image\libspng\spng_get_option(input_ctx input_option input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5285)

Источник: [spng.h:461](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461) · [spng.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L461)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_option](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461)


<a id="method-capi_517f16e65effa478"></a>
## `spng_get_phys`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `phys` | `@struct_spng_phys` | Память результата для получения: физические размеры пикселей и их единицы. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_phys ( spng_ctx * ctx , struct spng_phys * phys )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_phys`](../image.lm2#L68008):**

```lm2
image\libspng\spng_get_phys(input_ctx input_phys)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5526)

Источник: [spng.h:497](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497) · [spng.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L497)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_phys](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497)


<a id="method-capi_ea9cdf54a47dfa65"></a>
## `spng_get_plte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `plte` | `@struct_spng_plte` | Память результата для получения: элементы палитры PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_plte ( spng_ctx * ctx , struct spng_plte * plte )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
       "filter method: %u\n"
       "interlace method: %u\n",
       ihdr.compression_method, ihdr.filter_method, ihdr.interlace_method);

struct spng_plte plte = {0};
ret = spng_get_plte(ctx, &plte);

if(ret && ret != SPNG_ECHUNKAVAIL)
{
    printf("spng_get_plte() error: %s\n", spng_strerror(ret));
    goto error;
}

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_get_plte`](../image.lm2#L68026):**

```lm2
image\libspng\spng_get_plte(input_ctx input_plte)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5385)

Источник: [spng.h:485](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485) · [example.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L140) · [spng.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L485)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_plte](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485)


<a id="method-capi_c452e85c0ac33785"></a>
## `spng_get_png_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `len` | `@size_t` | Место возврата длины буфера закодированного PNG. † |
| `error` | `@int` | Место возврата кода ошибки операции. † |

**Тип результата LMX:** `@`.

```c
SPNG_API void * spng_get_png_buffer ( spng_ctx * ctx , size_t * len , int * error )
```

**Нативный результат:** `void *`.

**Фрагмент исходного примера:**

```c

size_t png_size;
void *png_buf = NULL;

/* Get the internal buffer of the finished PNG */
png_buf = spng_get_png_buffer(ctx, &png_size, &ret);

if(png_buf == NULL)
{
    printf("spng_get_png_buffer() error: %s\n", spng_strerror(ret));
}

/* User owns the buffer after a successful call */
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_get_png_buffer`](../image.lm2#L67822):**

```lm2
image\libspng\spng_get_png_buffer(input_ctx input_len input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5113)

Источник: [spng.h:450](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450) · [example.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L47) · [spng.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L450)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_png_buffer](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450)


<a id="method-capi_e04feba715e4063b"></a>
## `spng_get_row_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `row_info` | `@struct_spng_row_info` | Структура результата с описанием текущей строки и прохода последовательной обработки изображения. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_row_info ( spng_ctx * ctx , struct spng_row_info * row_info )
```

Кодировать/декодировать

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c

struct spng_row_info row_info = {0};

do
{
    ret = spng_get_row_info(ctx, &row_info);
    if(ret) break;

    ret = spng_decode_row(ctx, image + row_info.row_num * image_width, image_width);
}
while(!ret);

if(ret != SPNG_EOI)
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_get_row_info`](../image.lm2#L68045):**

```lm2
image\libspng\spng_get_row_info(input_ctx input_row_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:4009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4009)

Источник: [spng.h:473](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L473) · [spng.h:474](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474) · [example.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L197) · [spng.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L474)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_row_info](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474)


<a id="method-capi_f47f9d8011342bcc"></a>
## `spng_get_sbit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `sbit` | `@struct_spng_sbit` | Память результата для получения: число значащих битов цветовых компонент. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_sbit ( spng_ctx * ctx , struct spng_sbit * sbit )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_sbit`](../image.lm2#L68057):**

```lm2
image\libspng\spng_get_sbit(input_ctx input_sbit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5457)

Источник: [spng.h:492](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492) · [spng.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L492)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_sbit](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492)


<a id="method-capi_b2bc33c178583cec"></a>
## `spng_get_splt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `splt` | `@struct_spng_splt` | Память результата для получения: рекомендуемые палитры PNG. † |
| `n_splt` | `@uint32_t` | Количество элементов `splt`. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_splt ( spng_ctx * ctx , struct spng_splt * splt , uint32_t * n_splt )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_splt`](../image.lm2#L68077):**

```lm2
image\libspng\spng_get_splt(input_ctx input_splt input_n_splt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5535)

Источник: [spng.h:498](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498) · [spng.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L498)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_splt](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498)


<a id="method-capi_5d4f8083ddb456a8"></a>
## `spng_get_srgb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `rendering_intent` | `@uint8_t` | Место возврата намерения цветопередачи sRGB. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_srgb ( spng_ctx * ctx , uint8_t * rendering_intent )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_srgb`](../image.lm2#L68221):**

```lm2
image\libspng\spng_get_srgb(input_ctx input_rendering_intent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5466)

Источник: [spng.h:493](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493) · [spng.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L493)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_srgb](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493)


<a id="method-capi_85d86ee91fa46533"></a>
## `spng_get_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `text` | `@struct_spng_text` | Память результата для получения: текстовые записи метаданных PNG. † |
| `n_text` | `@uint32_t` | Количество элементов `text`. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_text ( spng_ctx * ctx , struct spng_text * text , uint32_t * n_text )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
}

uint32_t n_text = 0;
struct spng_text *text = NULL;

ret = spng_get_text(ctx, NULL, &n_text);

if(ret == SPNG_ECHUNKAVAIL) /* No text chunks in file */
{
    ret = 0;
    goto no_text;
}

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_get_text`](../image.lm2#L68105):**

```lm2
image\libspng\spng_get_text(input_ctx input_text input_n_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5476)

Источник: [spng.h:494](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494) · [example.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L217) · [spng.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L494)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_text](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494)


<a id="method-capi_43883c54941048ea"></a>
## `spng_get_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `time` | `@struct_spng_time` | Память результата для получения: время последнего изменения PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_time ( spng_ctx * ctx , struct spng_time * time )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_time`](../image.lm2#L68131):**

```lm2
image\libspng\spng_get_time(input_ctx input_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5556)

Источник: [spng.h:499](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499) · [spng.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L499)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_time](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499)


<a id="method-capi_63204cdff044708e"></a>
## `spng_get_trns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `trns` | `@struct_spng_trns` | Память результата для получения: сведения о прозрачности PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_trns ( spng_ctx * ctx , struct spng_trns * trns )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_trns`](../image.lm2#L68149):**

```lm2
image\libspng\spng_get_trns(input_ctx input_trns)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5394)

Источник: [spng.h:486](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486) · [spng.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L486)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_trns](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486)


<a id="method-capi_d605b95fb618cd95"></a>
## `spng_get_unknown_chunks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chunks` | `@struct_spng_unknown_chunk` | Массив результата для сохранённых неизвестных блоков PNG. † |
| `n_chunks` | `@uint32_t` | Количество элементов `chunks`. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_unknown_chunks ( spng_ctx * ctx , struct spng_unknown_chunk * chunks , uint32_t * n_chunks )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_unknown_chunks`](../image.lm2#L68169):**

```lm2
image\libspng\spng_get_unknown_chunks(input_ctx input_chunks input_n_chunks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5565)

Источник: [spng.h:500](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500) · [spng.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L500)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_unknown_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500)


<a id="method-capi_20847bca5987fab3"></a>
## `spng_set_bkgd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `bkgd` | `@struct_spng_bkgd` | Передаваемые рекомендуемый фоновый цвет PNG для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_bkgd ( spng_ctx * ctx , struct spng_bkgd * bkgd )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_bkgd`](../image.lm2#L67868):**

```lm2
image\libspng\spng_set_bkgd(input_ctx input_bkgd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5870)

Источник: [spng.h:518](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518) · [spng.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L518)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_bkgd](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518)


<a id="method-capi_d165cf79c69697a7"></a>
## `spng_set_chrm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chrm` | `@struct_spng_chrm` | Передаваемые координаты основных цветов и белой точки для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_chrm ( spng_ctx * ctx , struct spng_chrm * chrm )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_chrm`](../image.lm2#L67886):**

```lm2
image\libspng\spng_set_chrm(input_ctx input_chrm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5671)

Источник: [spng.h:510](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510) · [spng.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L510)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_chrm](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510)


<a id="method-capi_ea4af888dd2f8b7f"></a>
## `spng_set_chrm_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chrm_int` | `@struct_spng_chrm_int` | Передаваемые координаты основных цветов и белой точки в целочисленном масштабе для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_chrm_int ( spng_ctx * ctx , struct spng_chrm_int * chrm_int )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_chrm_int`](../image.lm2#L67904):**

```lm2
image\libspng\spng_set_chrm_int(input_ctx input_chrm_int)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5696)

Источник: [spng.h:511](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511) · [spng.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L511)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_chrm_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511)


<a id="method-capi_c5cdda4b1ce8edfa"></a>
## `spng_set_chunk_limits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chunk_size` | `size_t` | Новый предел размера отдельного блока в байтах. † |
| `cache_size` | `size_t` | Новый предел общего размера кэша блоков в байтах. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_chunk_limits ( spng_ctx * ctx , size_t chunk_size , size_t cache_size )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
spng_set_crc_action(ctx, SPNG_CRC_USE, SPNG_CRC_USE);

/* Set memory usage limits for storing standard and unknown chunks,
   this is important when reading untrusted files! */
size_t limit = 1024 * 1024 * 64;
spng_set_chunk_limits(ctx, limit, limit);

/* Set source PNG */
spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

struct spng_ihdr ihdr;
ret = spng_get_ihdr(ctx, &ihdr);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_set_chunk_limits`](../image.lm2#L68235):**

```lm2
image\libspng\spng_set_chunk_limits(input_ctx input_chunk_size input_cache_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5160)

Источник: [spng.h:455](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455) · [example.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L112) · [spng.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L455)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_chunk_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455)


<a id="method-capi_3dbde7db46bafc02"></a>
## `spng_set_crc_action`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `critical` | `int` | Действие при ошибке CRC критического блока PNG. † |
| `ancillary` | `int` | Действие при ошибке CRC дополнительного блока PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_crc_action ( spng_ctx * ctx , int critical , int ancillary )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
    printf("spng_ctx_new() failed\n");
    goto error;
}

/* Ignore and don't calculate chunk CRC's */
spng_set_crc_action(ctx, SPNG_CRC_USE, SPNG_CRC_USE);

/* Set memory usage limits for storing standard and unknown chunks,
   this is important when reading untrusted files! */
size_t limit = 1024 * 1024 * 64;
spng_set_chunk_limits(ctx, limit, limit);

/* Set source PNG */
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_set_crc_action`](../image.lm2#L67729):**

```lm2
image\libspng\spng_set_crc_action(input_ctx input_critical input_ancillary)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5182)

Источник: [spng.h:458](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458) · [example.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L107) · [spng.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L458)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_crc_action](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458)


<a id="method-capi_ef6e8b6578d40e63"></a>
## `spng_set_exif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `exif` | `@struct_spng_exif` | Передаваемые метаданные Exif для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_exif ( spng_ctx * ctx , struct spng_exif * exif )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_exif`](../image.lm2#L67922):**

```lm2
image\libspng\spng_set_exif(input_ctx input_exif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:6025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6025)

Источник: [spng.h:527](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527) · [spng.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L527)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_exif](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527)


<a id="method-capi_872c65ae304a9c91"></a>
## `spng_set_gama`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `gamma` | `double` | Значение гаммы изображения, сохраняемое в метаданных PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_gama ( spng_ctx * ctx , double gamma )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_gama`](../image.lm2#L67687):**

```lm2
image\libspng\spng_set_gama(input_ctx input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5710)

Источник: [spng.h:512](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512) · [spng.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L512)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_gama](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512)


<a id="method-capi_76554bfab8ea74de"></a>
## `spng_set_gama_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `gamma` | `uint32_t` | Значение гаммы изображения, сохраняемое в метаданных PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_gama_int ( spng_ctx * ctx , uint32_t gamma )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_gama_int`](../image.lm2#L68247):**

```lm2
image\libspng\spng_set_gama_int(input_ctx input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5727)

Источник: [spng.h:513](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513) · [spng.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L513)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_gama_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513)


<a id="method-capi_432676ad50ad00a4"></a>
## `spng_set_hist`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `hist` | `@struct_spng_hist` | Передаваемые гистограмма использования палитры PNG для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_hist ( spng_ctx * ctx , struct spng_hist * hist )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_hist`](../image.lm2#L67940):**

```lm2
image\libspng\spng_set_hist(input_ctx input_hist)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5900)

Источник: [spng.h:519](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519) · [spng.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L519)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_hist](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519)


<a id="method-capi_4ad1202d5dfc8748"></a>
## `spng_set_iccp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `iccp` | `@struct_spng_iccp` | Передаваемые встроенный цветовой профиль ICC для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_iccp ( spng_ctx * ctx , struct spng_iccp * iccp )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_iccp`](../image.lm2#L67958):**

```lm2
image\libspng\spng_set_iccp(input_ctx input_iccp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5742)

Источник: [spng.h:514](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514) · [spng.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L514)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_iccp](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514)


<a id="method-capi_f0c3d40e83d63d10"></a>
## `spng_set_ihdr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `ihdr` | `@struct_spng_ihdr` | Передаваемые поля заголовка изображения PNG для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_ihdr ( spng_ctx * ctx , struct spng_ihdr * ihdr )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
ihdr.height = height;
ihdr.color_type = color_type;
ihdr.bit_depth = bit_depth;
/* Valid color type, bit depth combinations: https://www.w3.org/TR/2003/REC-PNG-20031110/#table111 */

spng_set_ihdr(ctx, &ihdr);

/* When encoding fmt is the source format */
/* SPNG_FMT_PNG is a special value that matches the format in ihdr */
fmt = SPNG_FMT_PNG;

/* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_set_ihdr`](../image.lm2#L67976):**

```lm2
image\libspng\spng_set_ihdr(input_ctx input_ihdr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5604)

Источник: [spng.h:507](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507) · [example.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L28) · [spng.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L507)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_ihdr](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507)


<a id="method-capi_cce390d3e476e845"></a>
## `spng_set_image_limits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `width` | `uint32_t` | Максимально допустимая ширина изображения. † |
| `height` | `uint32_t` | Максимально допустимая высота изображения. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_image_limits ( spng_ctx * ctx , uint32_t width , uint32_t height )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_image_limits`](../image.lm2#L68261):**

```lm2
image\libspng\spng_set_image_limits(input_ctx input_width input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5138)

Источник: [spng.h:452](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452) · [spng.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L452)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_image_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452)


<a id="method-capi_1faf385647f51d00"></a>
## `spng_set_offs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `offs` | `@struct_spng_offs` | Передаваемые сведения о смещении изображения для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

Официальные расширения

**Нативный результат:** `int`.

**Форма вызова [`spng_set_offs`](../image.lm2#L67996):**

```lm2
image\libspng\spng_set_offs(input_ctx input_offs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:6011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6011)

Источник: [spng.h:525](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L525) · [spng.h:526](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526) · [spng.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L526)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_offs](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526)


<a id="method-capi_9f4f202d67e4017f"></a>
## `spng_set_option`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `option` | `enum_spng_option` | Параметр обработки PNG, выбранный идентификатором spng_option. † |
| `value` | `int` | Новое значение выбранного параметра обработки PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_option ( spng_ctx * ctx , enum spng_option option , int value )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c

/* Creating an encoder context requires a flag */
ctx = spng_ctx_new(SPNG_CTX_ENCODER);

/* Encode to internal buffer managed by the library */
spng_set_option(ctx, SPNG_ENCODE_TO_BUFFER, 1);

/* Alternatively you can set an output FILE* or stream with spng_set_png_file() or spng_set_png_stream() */

/* Set image properties, this determines the destination image format */
ihdr.width = width;
ihdr.height = height;
ihdr.color_type = color_type;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_set_option`](../image.lm2#L67701):**

```lm2
image\libspng\spng_set_option(input_ctx input_option input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5198)

Источник: [spng.h:460](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460) · [example.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L17) · [spng.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L460)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_option](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460)


<a id="method-capi_bb795d9db1b20869"></a>
## `spng_set_phys`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `phys` | `@struct_spng_phys` | Передаваемые физические размеры пикселей и их единицы для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_phys ( spng_ctx * ctx , struct spng_phys * phys )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_phys`](../image.lm2#L68014):**

```lm2
image\libspng\spng_set_phys(input_ctx input_phys)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5914)

Источник: [spng.h:520](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520) · [spng.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L520)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_phys](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520)


<a id="method-capi_67e9e850aeea4636"></a>
## `spng_set_plte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `plte` | `@struct_spng_plte` | Передаваемые элементы палитры PNG для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_plte ( spng_ctx * ctx , struct spng_plte * plte )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_plte`](../image.lm2#L68032):**

```lm2
image\libspng\spng_set_plte(input_ctx input_plte)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5621)

Источник: [spng.h:508](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508) · [spng.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L508)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_plte](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508)


<a id="method-capi_552c6bea3d2b8eb0"></a>
## `spng_set_png_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `buf` | `const_void_ptr` | Буфер входных закодированных байтов PNG. † |
| `size` | `size_t` | Размер входного буфера PNG в байтах. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_png_buffer ( spng_ctx * ctx , const void * buf , size_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_png_buffer`](../image.lm2#L67629):**

```lm2
image\libspng\spng_set_png_buffer(input_ctx input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5048)

Источник: [spng.h:446](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L446) · [spng.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L446)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_png_buffer](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L446)


<a id="method-capi_134d31867d5e71c0"></a>
## `spng_set_png_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `file` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_png_file ( spng_ctx * ctx , FILE * file )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
   this is important when reading untrusted files! */
size_t limit = 1024 * 1024 * 64;
spng_set_chunk_limits(ctx, limit, limit);

/* Set source PNG */
spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

struct spng_ihdr ihdr;
ret = spng_get_ihdr(ctx, &ihdr);

if(ret)
{
    printf("spng_get_ihdr() error: %s\n", spng_strerror(ret));
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_set_png_file`](../image.lm2#L67755):**

```lm2
image\libspng\spng_set_png_file(input_ctx input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5104)

Источник: [spng.h:448](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448) · [example.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L115)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_png_file](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448)


<a id="method-capi_e907cbd398cc104f"></a>
## `spng_set_png_stream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `rw_func` | `@spng_rw_fn` | Функция обратного вызова потока ввода или вывода PNG. † |
| `user` | `@` | Пользовательский контекст функции ввода или вывода PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_png_stream ( spng_ctx * ctx , spng_rw_fn * rw_func , void * user )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_png_stream`](../image.lm2#L67850):**

```lm2
image\libspng\spng_set_png_stream(input_ctx input_rw_func input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5068)

Источник: [spng.h:447](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447) · [spng.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L447)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_png_stream](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447)


<a id="method-capi_8f430d3fee5d574c"></a>
## `spng_set_sbit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `sbit` | `@struct_spng_sbit` | Передаваемые число значащих битов цветовых компонент для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_sbit ( spng_ctx * ctx , struct spng_sbit * sbit )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_sbit`](../image.lm2#L68063):**

```lm2
image\libspng\spng_set_sbit(input_ctx input_sbit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5760)

Источник: [spng.h:515](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515) · [spng.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L515)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_sbit](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515)


<a id="method-capi_4e4b724b67114884"></a>
## `spng_set_splt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `splt` | `@struct_spng_splt` | Передаваемые рекомендуемые палитры PNG для добавления в контекст PNG. † |
| `n_splt` | `uint32_t` | Количество элементов `splt`. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_splt ( spng_ctx * ctx , struct spng_splt * splt , uint32_t n_splt )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_splt`](../image.lm2#L68091):**

```lm2
image\libspng\spng_set_splt(input_ctx input_splt input_n_splt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5928)

Источник: [spng.h:521](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521) · [spng.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L521)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_splt](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521)


<a id="method-capi_584d1d5b95625ef9"></a>
## `spng_set_srgb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `rendering_intent` | `uint8_t` | Сохраняемое намерение цветопередачи sRGB. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_srgb ( spng_ctx * ctx , uint8_t rendering_intent )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_srgb`](../image.lm2#L68273):**

```lm2
image\libspng\spng_set_srgb(input_ctx input_rendering_intent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5776)

Источник: [spng.h:516](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516) · [spng.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L516)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_srgb](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516)


<a id="method-capi_4bce1856987fa2fe"></a>
## `spng_set_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `text` | `@struct_spng_text` | Передаваемые текстовые записи метаданных PNG для добавления в контекст PNG. † |
| `n_text` | `uint32_t` | Количество элементов `text`. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_text ( spng_ctx * ctx , struct spng_text * text , uint32_t n_text )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_text`](../image.lm2#L68119):**

```lm2
image\libspng\spng_set_text(input_ctx input_text input_n_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5790)

Источник: [spng.h:517](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517) · [spng.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L517)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_text](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517)


<a id="method-capi_0561429a0da53c52"></a>
## `spng_set_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `time` | `@struct_spng_time` | Передаваемые время последнего изменения PNG для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_time ( spng_ctx * ctx , struct spng_time * time )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_time`](../image.lm2#L68137):**

```lm2
image\libspng\spng_set_time(input_ctx input_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5958)

Источник: [spng.h:522](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522) · [spng.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L522)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_time](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522)


<a id="method-capi_68a86cf2ff716256"></a>
## `spng_set_trns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `trns` | `@struct_spng_trns` | Передаваемые сведения о прозрачности PNG для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_trns ( spng_ctx * ctx , struct spng_trns * trns )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_trns`](../image.lm2#L68155):**

```lm2
image\libspng\spng_set_trns(input_ctx input_trns)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5639)

Источник: [spng.h:509](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509) · [spng.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L509)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_trns](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509)


<a id="method-capi_b1772870dbe4b966"></a>
## `spng_set_unknown_chunks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chunks` | `@struct_spng_unknown_chunk` | Неизвестные дополнительные блоки PNG для сохранения или записи. † |
| `n_chunks` | `uint32_t` | Количество элементов `chunks`. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_unknown_chunks ( spng_ctx * ctx , struct spng_unknown_chunk * chunks , uint32_t n_chunks )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_unknown_chunks`](../image.lm2#L68183):**

```lm2
image\libspng\spng_set_unknown_chunks(input_ctx input_chunks input_n_chunks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:5972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5972)

Источник: [spng.h:523](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523) · [spng.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L523)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_unknown_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523)


<a id="method-capi_62a2bb3ea6e3219e"></a>
## `spng_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | Код ошибки libspng, для которого нужно описание. † |

**Тип результата LMX:** `const_char_ptr`.

```c
SPNG_API const char * spng_strerror ( int err )
```

**Нативный результат:** `const char *`.

**Фрагмент исходного примера:**

```c
/* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);

if(ret)
{
    printf("spng_encode_image() error: %s\n", spng_strerror(ret));
    goto encode_error;
}

size_t png_size;
void *png_buf = NULL;

/* Get the internal buffer of the finished PNG */
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

**Форма вызова [`spng_strerror`](../image.lm2#L67606):**

```lm2
image\libspng\spng_strerror(input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spng.c:6041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6041)

Источник: [spng.h:530](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L530) · [example.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L39) · [spng.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L530)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_strerror](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L530)


<a id="method-capi_d9df1417cdd8fcdb"></a>
## `spng_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
SPNG_API const char * spng_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`spng_version_string`](../image.lm2#L68294):**

```lm2
image\libspng\spng_version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [spng.c:6137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6137)

Источник: [spng.h:531](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_version_string](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)
