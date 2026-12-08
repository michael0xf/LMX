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

Источник: [spng.h:444](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444) · [example.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L59)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_ctx_free](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444)


<a id="method-capi_392bf2aedb4d1f23"></a>
## `spng_ctx_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `int` | — |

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

Источник: [spng.h:442](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442) · [example.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_ctx_new](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442)


<a id="method-capi_88061e21f91406c0"></a>
## `spng_ctx_new2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alloc` | `@struct_spng_alloc` | — |
| `flags` | `int` | — |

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

Источник: [spng.h:443](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L443)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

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

Источник: [spng.h:471](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L471)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_decode_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L471)


<a id="method-capi_ff43f251bf1564b7"></a>
## `spng_decode_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `out` | `@` | Место для результата операции. † |
| `len` | `size_t` | — |
| `fmt` | `int` | — |
| `flags` | `int` | — |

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

Источник: [spng.h:465](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L465) · [spng.h:466](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L466) · [example.c:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L182)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_decode_image](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L466)


<a id="method-capi_9b1d4c0ba9c35ee1"></a>
## `spng_decode_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `out` | `@` | Место для результата операции. † |
| `len` | `size_t` | — |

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

Источник: [spng.h:470](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L470) · [example.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L200)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_decode_row](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L470)


<a id="method-capi_ec227e9e25325ecb"></a>
## `spng_decode_scanline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `out` | `@` | Место для результата операции. † |
| `len` | `size_t` | — |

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

Источник: [spng.h:468](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L468) · [spng.h:469](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L469)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_decode_scanline](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L469)


<a id="method-capi_990f3d70ee3bd816"></a>
## `spng_decoded_image_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `fmt` | `int` | — |
| `len` | `@size_t` | — |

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

Источник: [spng.h:463](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L463) · [example.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L163)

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

Источник: [spng.h:482](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L482)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_encode_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L482)


<a id="method-capi_07743c075eb49b7e"></a>
## `spng_encode_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `img` | `const_void_ptr` | — |
| `len` | `size_t` | — |
| `fmt` | `int` | — |
| `flags` | `int` | — |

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

Источник: [spng.h:476](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L476) · [spng.h:477](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L477) · [example.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L35)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_encode_image](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L477)


<a id="method-capi_05ef9982c7700f1a"></a>
## `spng_encode_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `row` | `const_void_ptr` | — |
| `len` | `size_t` | — |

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

Источник: [spng.h:481](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L481)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_encode_row](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L481)


<a id="method-capi_200cb244074c7024"></a>
## `spng_encode_scanline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `scanline` | `const_void_ptr` | — |
| `len` | `size_t` | — |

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

Источник: [spng.h:479](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L479) · [spng.h:480](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L480)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_encode_scanline](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L480)


<a id="method-capi_6fb9848c8f91d4d8"></a>
## `spng_get_bkgd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `bkgd` | `@struct_spng_bkgd` | — |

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

Источник: [spng.h:495](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_bkgd](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495)


<a id="method-capi_deaede90f813cb30"></a>
## `spng_get_chrm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chrm` | `@struct_spng_chrm` | — |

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

Источник: [spng.h:487](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_chrm](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487)


<a id="method-capi_d63205329bc59ec6"></a>
## `spng_get_chrm_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chrm_int` | `@struct_spng_chrm_int` | — |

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

Источник: [spng.h:488](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_chrm_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488)


<a id="method-capi_320bdd9d66326134"></a>
## `spng_get_chunk_limits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chunk_size` | `@size_t` | — |
| `cache_size` | `@size_t` | — |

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

Источник: [spng.h:456](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_chunk_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456)


<a id="method-capi_933bb68d5148cb4a"></a>
## `spng_get_exif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `exif` | `@struct_spng_exif` | — |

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

Источник: [spng.h:504](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_exif](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504)


<a id="method-capi_eee11fabec716af0"></a>
## `spng_get_gama`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `gamma` | `@double` | — |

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

Источник: [spng.h:489](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_gama](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489)


<a id="method-capi_b5d0a2e23610f60c"></a>
## `spng_get_gama_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `gama_int` | `@uint32_t` | — |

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

Источник: [spng.h:490](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_gama_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490)


<a id="method-capi_cd6e764b40429fae"></a>
## `spng_get_hist`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `hist` | `@struct_spng_hist` | — |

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

Источник: [spng.h:496](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_hist](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496)


<a id="method-capi_9cc24b9f62e4ac59"></a>
## `spng_get_iccp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `iccp` | `@struct_spng_iccp` | — |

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

Источник: [spng.h:491](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_iccp](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491)


<a id="method-capi_4a54a57ee691bae0"></a>
## `spng_get_ihdr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `ihdr` | `@struct_spng_ihdr` | — |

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

Источник: [spng.h:484](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484) · [example.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L118)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_ihdr](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484)


<a id="method-capi_cec89e3e64ed8afe"></a>
## `spng_get_image_limits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `width` | `@uint32_t` | — |
| `height` | `@uint32_t` | — |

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

Источник: [spng.h:453](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_image_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453)


<a id="method-capi_4215e13185174e81"></a>
## `spng_get_offs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `offs` | `@struct_spng_offs` | — |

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

Источник: [spng.h:502](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L502) · [spng.h:503](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_offs](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503)


<a id="method-capi_628c2043a9864fdc"></a>
## `spng_get_option`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `option` | `enum_spng_option` | — |
| `value` | `@int` | — |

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

Источник: [spng.h:461](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_option](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461)


<a id="method-capi_517f16e65effa478"></a>
## `spng_get_phys`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `phys` | `@struct_spng_phys` | — |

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

Источник: [spng.h:497](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_phys](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497)


<a id="method-capi_ea9cdf54a47dfa65"></a>
## `spng_get_plte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `plte` | `@struct_spng_plte` | — |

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

Источник: [spng.h:485](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485) · [example.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L140)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_plte](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485)


<a id="method-capi_c452e85c0ac33785"></a>
## `spng_get_png_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `len` | `@size_t` | — |
| `error` | `@int` | — |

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

Источник: [spng.h:450](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450) · [example.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L47)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_png_buffer](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450)


<a id="method-capi_e04feba715e4063b"></a>
## `spng_get_row_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `row_info` | `@struct_spng_row_info` | — |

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

Источник: [spng.h:473](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L473) · [spng.h:474](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474) · [example.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L197)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_row_info](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474)


<a id="method-capi_f47f9d8011342bcc"></a>
## `spng_get_sbit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `sbit` | `@struct_spng_sbit` | — |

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

Источник: [spng.h:492](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_sbit](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492)


<a id="method-capi_b2bc33c178583cec"></a>
## `spng_get_splt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `splt` | `@struct_spng_splt` | — |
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

Источник: [spng.h:498](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_splt](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498)


<a id="method-capi_5d4f8083ddb456a8"></a>
## `spng_get_srgb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `rendering_intent` | `@uint8_t` | — |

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

Источник: [spng.h:493](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_srgb](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493)


<a id="method-capi_85d86ee91fa46533"></a>
## `spng_get_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `text` | `@struct_spng_text` | — |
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

Источник: [spng.h:494](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494) · [example.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L217)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_text](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494)


<a id="method-capi_43883c54941048ea"></a>
## `spng_get_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `time` | `@struct_spng_time` | — |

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

Источник: [spng.h:499](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_time](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499)


<a id="method-capi_63204cdff044708e"></a>
## `spng_get_trns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `trns` | `@struct_spng_trns` | — |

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

Источник: [spng.h:486](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_trns](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486)


<a id="method-capi_d605b95fb618cd95"></a>
## `spng_get_unknown_chunks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chunks` | `@struct_spng_unknown_chunk` | — |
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

Источник: [spng.h:500](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_unknown_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500)


<a id="method-capi_20847bca5987fab3"></a>
## `spng_set_bkgd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `bkgd` | `@struct_spng_bkgd` | — |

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

Источник: [spng.h:518](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_bkgd](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518)


<a id="method-capi_d165cf79c69697a7"></a>
## `spng_set_chrm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chrm` | `@struct_spng_chrm` | — |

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

Источник: [spng.h:510](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_chrm](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510)


<a id="method-capi_ea4af888dd2f8b7f"></a>
## `spng_set_chrm_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chrm_int` | `@struct_spng_chrm_int` | — |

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

Источник: [spng.h:511](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_chrm_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511)


<a id="method-capi_c5cdda4b1ce8edfa"></a>
## `spng_set_chunk_limits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chunk_size` | `size_t` | — |
| `cache_size` | `size_t` | — |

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

Источник: [spng.h:455](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455) · [example.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L112)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_chunk_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455)


<a id="method-capi_3dbde7db46bafc02"></a>
## `spng_set_crc_action`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `critical` | `int` | — |
| `ancillary` | `int` | — |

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

Источник: [spng.h:458](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458) · [example.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_crc_action](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458)


<a id="method-capi_ef6e8b6578d40e63"></a>
## `spng_set_exif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `exif` | `@struct_spng_exif` | — |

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

Источник: [spng.h:527](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_exif](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527)


<a id="method-capi_872c65ae304a9c91"></a>
## `spng_set_gama`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `gamma` | `double` | — |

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

Источник: [spng.h:512](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_gama](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512)


<a id="method-capi_76554bfab8ea74de"></a>
## `spng_set_gama_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `gamma` | `uint32_t` | — |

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

Источник: [spng.h:513](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_gama_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513)


<a id="method-capi_432676ad50ad00a4"></a>
## `spng_set_hist`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `hist` | `@struct_spng_hist` | — |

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

Источник: [spng.h:519](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_hist](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519)


<a id="method-capi_4ad1202d5dfc8748"></a>
## `spng_set_iccp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `iccp` | `@struct_spng_iccp` | — |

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

Источник: [spng.h:514](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_iccp](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514)


<a id="method-capi_f0c3d40e83d63d10"></a>
## `spng_set_ihdr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `ihdr` | `@struct_spng_ihdr` | — |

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

Источник: [spng.h:507](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507) · [example.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L28)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_ihdr](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507)


<a id="method-capi_cce390d3e476e845"></a>
## `spng_set_image_limits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `width` | `uint32_t` | — |
| `height` | `uint32_t` | — |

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

Источник: [spng.h:452](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_image_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452)


<a id="method-capi_1faf385647f51d00"></a>
## `spng_set_offs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `offs` | `@struct_spng_offs` | — |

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

Источник: [spng.h:525](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L525) · [spng.h:526](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_offs](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526)


<a id="method-capi_9f4f202d67e4017f"></a>
## `spng_set_option`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `option` | `enum_spng_option` | — |
| `value` | `int` | — |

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

Источник: [spng.h:460](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460) · [example.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L17)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_option](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460)


<a id="method-capi_bb795d9db1b20869"></a>
## `spng_set_phys`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `phys` | `@struct_spng_phys` | — |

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

Источник: [spng.h:520](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_phys](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520)


<a id="method-capi_67e9e850aeea4636"></a>
## `spng_set_plte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `plte` | `@struct_spng_plte` | — |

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

Источник: [spng.h:508](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_plte](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508)


<a id="method-capi_552c6bea3d2b8eb0"></a>
## `spng_set_png_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `buf` | `const_void_ptr` | — |
| `size` | `size_t` | — |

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

Источник: [spng.h:446](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L446)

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

Источник: [spng.h:448](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448) · [example.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L115)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_png_file](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448)


<a id="method-capi_e907cbd398cc104f"></a>
## `spng_set_png_stream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `rw_func` | `@spng_rw_fn` | — |
| `user` | `@` | — |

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

Источник: [spng.h:447](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_png_stream](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447)


<a id="method-capi_8f430d3fee5d574c"></a>
## `spng_set_sbit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `sbit` | `@struct_spng_sbit` | — |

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

Источник: [spng.h:515](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_sbit](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515)


<a id="method-capi_4e4b724b67114884"></a>
## `spng_set_splt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `splt` | `@struct_spng_splt` | — |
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

Источник: [spng.h:521](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_splt](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521)


<a id="method-capi_584d1d5b95625ef9"></a>
## `spng_set_srgb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `rendering_intent` | `uint8_t` | — |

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

Источник: [spng.h:516](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_srgb](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516)


<a id="method-capi_4bce1856987fa2fe"></a>
## `spng_set_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `text` | `@struct_spng_text` | — |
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

Источник: [spng.h:517](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_text](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517)


<a id="method-capi_0561429a0da53c52"></a>
## `spng_set_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `time` | `@struct_spng_time` | — |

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

Источник: [spng.h:522](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_time](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522)


<a id="method-capi_68a86cf2ff716256"></a>
## `spng_set_trns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `trns` | `@struct_spng_trns` | — |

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

Источник: [spng.h:509](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_trns](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509)


<a id="method-capi_b1772870dbe4b966"></a>
## `spng_set_unknown_chunks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `chunks` | `@struct_spng_unknown_chunk` | — |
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

Источник: [spng.h:523](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_unknown_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523)


<a id="method-capi_62a2bb3ea6e3219e"></a>
## `spng_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | — |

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

Источник: [spng.h:530](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L530) · [example.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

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

Источник: [spng.h:531](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_version_string](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)
