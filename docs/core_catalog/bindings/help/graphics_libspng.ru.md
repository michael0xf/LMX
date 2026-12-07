# graphics:libspng — справка по методам

Закреплённая версия исходников: `v0.7.4`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_c6d7dccb26ef706d"></a>
## `spng_ctx_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |

```c
SPNG_API void spng_ctx_free ( spng_ctx * ctx )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
image\libspng\spng_ctx_free(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:444](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444) · [example.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_392bf2aedb4d1f23"></a>
## `spng_ctx_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flags` | `int` | Параметр исходного C-объявления. |

```c
SPNG_API spng_ctx * spng_ctx_new ( int flags )
```

**Native result:** `spng_ctx *`.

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

**Форма вызова:**

```lm2
image\libspng\spng_ctx_new(flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:442](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442) · [example.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88061e21f91406c0"></a>
## `spng_ctx_new2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alloc` | `struct spng_alloc *` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
SPNG_API spng_ctx * spng_ctx_new2 ( struct spng_alloc * alloc , int flags )
```

**Native result:** `spng_ctx *`.

**Форма вызова:**

```lm2
image\libspng\spng_ctx_new2(alloc := input_alloc; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:443](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L443)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8713fcb90bc83a7c"></a>
## `spng_decode_chunks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_decode_chunks ( spng_ctx * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_decode_chunks(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:471](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L471)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff43f251bf1564b7"></a>
## `spng_decode_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `out` | `void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `fmt` | `int` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_decode_image ( spng_ctx * ctx , void * out , size_t len , int fmt , int flags )
```

Декодировать

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_decode_image(ctx := input_ctx; out := input_out; len := input_len; fmt := input_fmt; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:465](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L465) · [spng.h:466](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L466) · [example.c:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L182)


<a id="method-capi_9b1d4c0ba9c35ee1"></a>
## `spng_decode_row`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `out` | `void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_decode_row ( spng_ctx * ctx , void * out , size_t len )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_decode_row(ctx := input_ctx; out := input_out; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:470](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L470) · [example.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L200)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec227e9e25325ecb"></a>
## `spng_decode_scanline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `out` | `void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_decode_scanline ( spng_ctx * ctx , void * out , size_t len )
```

Прогрессивное декодирование

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_decode_scanline(ctx := input_ctx; out := input_out; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:468](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L468) · [spng.h:469](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L469)


<a id="method-capi_990f3d70ee3bd816"></a>
## `spng_decoded_image_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `fmt` | `int` | Параметр исходного C-объявления. |
| `len` | `size_t *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_decoded_image_size ( spng_ctx * ctx , int fmt , size_t * len )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_decoded_image_size(ctx := input_ctx; fmt := input_fmt; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:463](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L463) · [example.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8f0e78507f64cd6"></a>
## `spng_encode_chunks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_encode_chunks ( spng_ctx * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_encode_chunks(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:482](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L482)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07743c075eb49b7e"></a>
## `spng_encode_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `img` | `const void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `fmt` | `int` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_encode_image ( spng_ctx * ctx , const void * img , size_t len , int fmt , int flags )
```

Кодировать

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_encode_image(ctx := input_ctx; img := input_img; len := input_len; fmt := input_fmt; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:476](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L476) · [spng.h:477](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L477) · [example.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L35)


<a id="method-capi_05ef9982c7700f1a"></a>
## `spng_encode_row`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `row` | `const void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_encode_row ( spng_ctx * ctx , const void * row , size_t len )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_encode_row(ctx := input_ctx; row := input_row; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:481](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L481)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_200cb244074c7024"></a>
## `spng_encode_scanline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `scanline` | `const void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_encode_scanline ( spng_ctx * ctx , const void * scanline , size_t len )
```

Прогрессивное кодирование

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_encode_scanline(ctx := input_ctx; scanline := input_scanline; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:479](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L479) · [spng.h:480](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L480)


<a id="method-capi_6fb9848c8f91d4d8"></a>
## `spng_get_bkgd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `bkgd` | `struct spng_bkgd *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_bkgd ( spng_ctx * ctx , struct spng_bkgd * bkgd )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_bkgd(ctx := input_ctx; bkgd := input_bkgd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:495](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_deaede90f813cb30"></a>
## `spng_get_chrm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `chrm` | `struct spng_chrm *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_chrm ( spng_ctx * ctx , struct spng_chrm * chrm )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_chrm(ctx := input_ctx; chrm := input_chrm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:487](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d63205329bc59ec6"></a>
## `spng_get_chrm_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `chrm_int` | `struct spng_chrm_int *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_chrm_int ( spng_ctx * ctx , struct spng_chrm_int * chrm_int )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_chrm_int(ctx := input_ctx; chrm_int := input_chrm_int)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:488](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_320bdd9d66326134"></a>
## `spng_get_chunk_limits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `chunk_size` | `size_t *` | Параметр исходного C-объявления. |
| `cache_size` | `size_t *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_chunk_limits ( spng_ctx * ctx , size_t * chunk_size , size_t * cache_size )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_chunk_limits(ctx := input_ctx; chunk_size := input_chunk_size; cache_size := input_cache_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:456](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_933bb68d5148cb4a"></a>
## `spng_get_exif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `exif` | `struct spng_exif *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_exif ( spng_ctx * ctx , struct spng_exif * exif )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_exif(ctx := input_ctx; exif := input_exif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:504](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eee11fabec716af0"></a>
## `spng_get_gama`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `gamma` | `double *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_gama ( spng_ctx * ctx , double * gamma )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_gama(ctx := input_ctx; gamma := input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:489](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b5d0a2e23610f60c"></a>
## `spng_get_gama_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `gama_int` | `uint32_t *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_gama_int ( spng_ctx * ctx , uint32_t * gama_int )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_gama_int(ctx := input_ctx; gama_int := input_gama_int)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:490](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd6e764b40429fae"></a>
## `spng_get_hist`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `hist` | `struct spng_hist *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_hist ( spng_ctx * ctx , struct spng_hist * hist )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_hist(ctx := input_ctx; hist := input_hist)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:496](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9cc24b9f62e4ac59"></a>
## `spng_get_iccp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `iccp` | `struct spng_iccp *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_iccp ( spng_ctx * ctx , struct spng_iccp * iccp )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_iccp(ctx := input_ctx; iccp := input_iccp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:491](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a54a57ee691bae0"></a>
## `spng_get_ihdr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `ihdr` | `struct spng_ihdr *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_ihdr ( spng_ctx * ctx , struct spng_ihdr * ihdr )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_get_ihdr(ctx := input_ctx; ihdr := input_ihdr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:484](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484) · [example.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cec89e3e64ed8afe"></a>
## `spng_get_image_limits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `width` | `uint32_t *` | Параметр исходного C-объявления. |
| `height` | `uint32_t *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_image_limits ( spng_ctx * ctx , uint32_t * width , uint32_t * height )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_image_limits(ctx := input_ctx; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:453](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4215e13185174e81"></a>
## `spng_get_offs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `offs` | `struct spng_offs *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

Официальные расширения

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_offs(ctx := input_ctx; offs := input_offs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:502](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L502) · [spng.h:503](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503)


<a id="method-capi_628c2043a9864fdc"></a>
## `spng_get_option`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `option` | `enum spng_option` | Параметр исходного C-объявления. |
| `value` | `int *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_option ( spng_ctx * ctx , enum spng_option option , int * value )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_option(ctx := input_ctx; option := input_option; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:461](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_517f16e65effa478"></a>
## `spng_get_phys`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `phys` | `struct spng_phys *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_phys ( spng_ctx * ctx , struct spng_phys * phys )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_phys(ctx := input_ctx; phys := input_phys)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:497](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea9cdf54a47dfa65"></a>
## `spng_get_plte`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `plte` | `struct spng_plte *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_plte ( spng_ctx * ctx , struct spng_plte * plte )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_get_plte(ctx := input_ctx; plte := input_plte)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:485](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485) · [example.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c452e85c0ac33785"></a>
## `spng_get_png_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `len` | `size_t *` | Параметр исходного C-объявления. |
| `error` | `int *` | Параметр исходного C-объявления. |

```c
SPNG_API void * spng_get_png_buffer ( spng_ctx * ctx , size_t * len , int * error )
```

**Native result:** `void *`.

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

**Форма вызова:**

```lm2
image\libspng\spng_get_png_buffer(ctx := input_ctx; len := input_len; error := input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:450](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450) · [example.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e04feba715e4063b"></a>
## `spng_get_row_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `row_info` | `struct spng_row_info *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_row_info ( spng_ctx * ctx , struct spng_row_info * row_info )
```

Кодировать/декодировать

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_get_row_info(ctx := input_ctx; row_info := input_row_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:473](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L473) · [spng.h:474](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474) · [example.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L197)


<a id="method-capi_f47f9d8011342bcc"></a>
## `spng_get_sbit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `sbit` | `struct spng_sbit *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_sbit ( spng_ctx * ctx , struct spng_sbit * sbit )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_sbit(ctx := input_ctx; sbit := input_sbit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:492](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2bc33c178583cec"></a>
## `spng_get_splt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `splt` | `struct spng_splt *` | Параметр исходного C-объявления. |
| `n_splt` | `uint32_t *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_splt ( spng_ctx * ctx , struct spng_splt * splt , uint32_t * n_splt )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_splt(ctx := input_ctx; splt := input_splt; n_splt := input_n_splt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:498](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d4f8083ddb456a8"></a>
## `spng_get_srgb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `rendering_intent` | `uint8_t *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_srgb ( spng_ctx * ctx , uint8_t * rendering_intent )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_srgb(ctx := input_ctx; rendering_intent := input_rendering_intent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:493](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85d86ee91fa46533"></a>
## `spng_get_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `text` | `struct spng_text *` | Параметр исходного C-объявления. |
| `n_text` | `uint32_t *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_text ( spng_ctx * ctx , struct spng_text * text , uint32_t * n_text )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_get_text(ctx := input_ctx; text := input_text; n_text := input_n_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:494](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494) · [example.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43883c54941048ea"></a>
## `spng_get_time`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `time` | `struct spng_time *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_time ( spng_ctx * ctx , struct spng_time * time )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_time(ctx := input_ctx; time := input_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:499](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63204cdff044708e"></a>
## `spng_get_trns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `trns` | `struct spng_trns *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_trns ( spng_ctx * ctx , struct spng_trns * trns )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_trns(ctx := input_ctx; trns := input_trns)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:486](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d605b95fb618cd95"></a>
## `spng_get_unknown_chunks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `chunks` | `struct spng_unknown_chunk *` | Параметр исходного C-объявления. |
| `n_chunks` | `uint32_t *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_get_unknown_chunks ( spng_ctx * ctx , struct spng_unknown_chunk * chunks , uint32_t * n_chunks )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_get_unknown_chunks(ctx := input_ctx; chunks := input_chunks; n_chunks := input_n_chunks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:500](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20847bca5987fab3"></a>
## `spng_set_bkgd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `bkgd` | `struct spng_bkgd *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_bkgd ( spng_ctx * ctx , struct spng_bkgd * bkgd )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_bkgd(ctx := input_ctx; bkgd := input_bkgd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:518](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d165cf79c69697a7"></a>
## `spng_set_chrm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `chrm` | `struct spng_chrm *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_chrm ( spng_ctx * ctx , struct spng_chrm * chrm )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_chrm(ctx := input_ctx; chrm := input_chrm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:510](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea4af888dd2f8b7f"></a>
## `spng_set_chrm_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `chrm_int` | `struct spng_chrm_int *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_chrm_int ( spng_ctx * ctx , struct spng_chrm_int * chrm_int )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_chrm_int(ctx := input_ctx; chrm_int := input_chrm_int)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:511](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5cdda4b1ce8edfa"></a>
## `spng_set_chunk_limits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `chunk_size` | `size_t` | Параметр исходного C-объявления. |
| `cache_size` | `size_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_chunk_limits ( spng_ctx * ctx , size_t chunk_size , size_t cache_size )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_set_chunk_limits(ctx := input_ctx; chunk_size := input_chunk_size; cache_size := input_cache_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:455](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455) · [example.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L112)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3dbde7db46bafc02"></a>
## `spng_set_crc_action`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `critical` | `int` | Параметр исходного C-объявления. |
| `ancillary` | `int` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_crc_action ( spng_ctx * ctx , int critical , int ancillary )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_set_crc_action(ctx := input_ctx; critical := input_critical; ancillary := input_ancillary)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:458](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458) · [example.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef6e8b6578d40e63"></a>
## `spng_set_exif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `exif` | `struct spng_exif *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_exif ( spng_ctx * ctx , struct spng_exif * exif )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_exif(ctx := input_ctx; exif := input_exif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:527](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_872c65ae304a9c91"></a>
## `spng_set_gama`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `gamma` | `double` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_gama ( spng_ctx * ctx , double gamma )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_gama(ctx := input_ctx; gamma := input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:512](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76554bfab8ea74de"></a>
## `spng_set_gama_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `gamma` | `uint32_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_gama_int ( spng_ctx * ctx , uint32_t gamma )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_gama_int(ctx := input_ctx; gamma := input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:513](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_432676ad50ad00a4"></a>
## `spng_set_hist`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `hist` | `struct spng_hist *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_hist ( spng_ctx * ctx , struct spng_hist * hist )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_hist(ctx := input_ctx; hist := input_hist)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:519](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ad1202d5dfc8748"></a>
## `spng_set_iccp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `iccp` | `struct spng_iccp *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_iccp ( spng_ctx * ctx , struct spng_iccp * iccp )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_iccp(ctx := input_ctx; iccp := input_iccp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:514](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0c3d40e83d63d10"></a>
## `spng_set_ihdr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `ihdr` | `struct spng_ihdr *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_ihdr ( spng_ctx * ctx , struct spng_ihdr * ihdr )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_set_ihdr(ctx := input_ctx; ihdr := input_ihdr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:507](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507) · [example.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cce390d3e476e845"></a>
## `spng_set_image_limits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `width` | `uint32_t` | Параметр исходного C-объявления. |
| `height` | `uint32_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_image_limits ( spng_ctx * ctx , uint32_t width , uint32_t height )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_image_limits(ctx := input_ctx; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:452](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1faf385647f51d00"></a>
## `spng_set_offs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `offs` | `struct spng_offs *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

Официальные расширения

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_offs(ctx := input_ctx; offs := input_offs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:525](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L525) · [spng.h:526](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526)


<a id="method-capi_9f4f202d67e4017f"></a>
## `spng_set_option`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `option` | `enum spng_option` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_option ( spng_ctx * ctx , enum spng_option option , int value )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_set_option(ctx := input_ctx; option := input_option; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:460](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460) · [example.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb795d9db1b20869"></a>
## `spng_set_phys`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `phys` | `struct spng_phys *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_phys ( spng_ctx * ctx , struct spng_phys * phys )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_phys(ctx := input_ctx; phys := input_phys)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:520](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67e9e850aeea4636"></a>
## `spng_set_plte`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `plte` | `struct spng_plte *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_plte ( spng_ctx * ctx , struct spng_plte * plte )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_plte(ctx := input_ctx; plte := input_plte)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:508](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_552c6bea3d2b8eb0"></a>
## `spng_set_png_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `buf` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_png_buffer ( spng_ctx * ctx , const void * buf , size_t size )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_png_buffer(ctx := input_ctx; buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:446](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L446)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_134d31867d5e71c0"></a>
## `spng_set_png_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `file` | `FILE *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_png_file ( spng_ctx * ctx , FILE * file )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
image\libspng\spng_set_png_file(ctx := input_ctx; file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:448](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448) · [example.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e907cbd398cc104f"></a>
## `spng_set_png_stream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `rw_func` | `spng_rw_fn *` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_png_stream ( spng_ctx * ctx , spng_rw_fn * rw_func , void * user )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_png_stream(ctx := input_ctx; rw_func := input_rw_func; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:447](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f430d3fee5d574c"></a>
## `spng_set_sbit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `sbit` | `struct spng_sbit *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_sbit ( spng_ctx * ctx , struct spng_sbit * sbit )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_sbit(ctx := input_ctx; sbit := input_sbit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:515](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e4b724b67114884"></a>
## `spng_set_splt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `splt` | `struct spng_splt *` | Параметр исходного C-объявления. |
| `n_splt` | `uint32_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_splt ( spng_ctx * ctx , struct spng_splt * splt , uint32_t n_splt )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_splt(ctx := input_ctx; splt := input_splt; n_splt := input_n_splt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:521](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_584d1d5b95625ef9"></a>
## `spng_set_srgb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `rendering_intent` | `uint8_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_srgb ( spng_ctx * ctx , uint8_t rendering_intent )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_srgb(ctx := input_ctx; rendering_intent := input_rendering_intent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:516](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bce1856987fa2fe"></a>
## `spng_set_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `text` | `struct spng_text *` | Параметр исходного C-объявления. |
| `n_text` | `uint32_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_text ( spng_ctx * ctx , struct spng_text * text , uint32_t n_text )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_text(ctx := input_ctx; text := input_text; n_text := input_n_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:517](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0561429a0da53c52"></a>
## `spng_set_time`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `time` | `struct spng_time *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_time ( spng_ctx * ctx , struct spng_time * time )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_time(ctx := input_ctx; time := input_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:522](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68a86cf2ff716256"></a>
## `spng_set_trns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `trns` | `struct spng_trns *` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_trns ( spng_ctx * ctx , struct spng_trns * trns )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_trns(ctx := input_ctx; trns := input_trns)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:509](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1772870dbe4b966"></a>
## `spng_set_unknown_chunks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `spng_ctx *` | Параметр исходного C-объявления. |
| `chunks` | `struct spng_unknown_chunk *` | Параметр исходного C-объявления. |
| `n_chunks` | `uint32_t` | Параметр исходного C-объявления. |

```c
SPNG_API int spng_set_unknown_chunks ( spng_ctx * ctx , struct spng_unknown_chunk * chunks , uint32_t n_chunks )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libspng\spng_set_unknown_chunks(ctx := input_ctx; chunks := input_chunks; n_chunks := input_n_chunks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:523](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62a2bb3ea6e3219e"></a>
## `spng_strerror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `err` | `int` | Параметр исходного C-объявления. |

```c
SPNG_API const char * spng_strerror ( int err )
```

**Native result:** `const char *`.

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

**Форма вызова:**

```lm2
image\libspng\spng_strerror(err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [spng.h:530](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L530) · [example.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9df1417cdd8fcdb"></a>
## `spng_version_string`

### Аргументы

Без аргументов.

```c
SPNG_API const char * spng_version_string ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\libspng\spng_version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [spng.h:531](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
