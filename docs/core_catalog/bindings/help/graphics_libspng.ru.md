# graphics:libspng — справка по методам

Закреплённая версия исходников: `v0.7.4`. Лицензия: BSD-2-Clause.

<a id="example"></a>
## Пример на LMX · `spng_decoded_image_size`

Загрузим в декодер PNG размером 1 × 1. Для вывода выберем формат RGBA8 (код 1), в котором на цвет и прозрачность отведено четыре байта. Подготовим поле для размера.

```lm2
PixelStorage:
    @image\libspng\spng_ctx: decoder
    @size_t: byteCount
    return: int
    run:
        int: format := 1
        return: image\libspng\spng_decoded_image_size(decoder format byteCount)
```

При успехе функция вернёт 0, а в `byteCount` запишет 4. Размер выходного буфера читают только после проверки кода.

[`spng_decoded_image_size`](#method-capi_990f3d70ee3bd816)

## Практические примеры

- [Рассчитать буфер и декодировать PNG через libspng](#scenario-more_systems_spng_decode)

## Примеры вызовов

[`spng_get_bkgd`](#worked-capi_6fb9848c8f91d4d8) · [`spng_strerror`](#worked-capi_62a2bb3ea6e3219e)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_ctx_free`](../image.lm2#L67809):**

```lm2
image\libspng\spng_ctx_free(input_ctx)
```

**Реализация C:** [spng.c:4949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4949)

Источник: [spng.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-444) · [Адаптер LMX: image.lm2:67805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67805) · [example.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-59)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:444 (libspng: spng_ctx_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-444) · [Адаптер LMX: image.lm2:67805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67805)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_ctx_new`](../image.lm2#L67104):**

```lm2
image\libspng\spng_ctx_new(input_flags)
```

**Реализация C:** [spng.c:4878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4878)

Источник: [spng.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-442) · [Адаптер LMX: image.lm2:67099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67099) · [example.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-14) · [spng.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-442) · [Адаптер LMX: image.lm2:67099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67099)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:442 (libspng: spng_ctx_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-442) · [Адаптер LMX: image.lm2:67099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67099)

<a id="scenario-more_systems_spng_decode"></a>
**Рассчитать буфер и декодировать PNG через libspng**

Привяжем к контексту PNG из двух пикселей и запросим размер результата в RGBA8. Число 8 в RGBA8 означает восемь бит на канал.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/graphics_libspng.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsSpngDecode:
    return: int
    run:
        @image\libspng\spng_ctx: context := image\libspng\spng_ctx_new(0)
        Standard\assert(context != 0)
        Standard\assert(image\libspng\spng_set_png_buffer(context @SystemsFixtures\png[0] length(SystemsFixtures\png)) = 0)
        size_t: size := 0
        Standard\assert(image\libspng\spng_decoded_image_size(context SpngNative\SPNG_FMT_RGBA8() @size) = 0 && size = 8)
        [8]uchar: pixels
        []uchar: expected := [255 0 0 255 0 255 0 128]
        Standard\assert(image\libspng\spng_decode_image(context @pixels[0] 8 SpngNative\SPNG_FMT_RGBA8() 0) = 0)
        Standard\assert(Standard\memcmp(@pixels[0] @expected[0] 8) = 0)
        image\libspng\spng_ctx_free(context)
        Standard\puts("libspng: 8 RGBA bytes decoded")
        return: 0
```

Нужно восемь байтов. Декодирование сохраняет прозрачность зелёного пикселя и все остальные каналы; контекст освобождается отдельно от буфера приложения.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spng_decode.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spng_decode.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`spng_ctx_new2`](../image.lm2#L67777):**

```lm2
image\libspng\spng_ctx_new2(input_alloc input_flags)
```

**Реализация C:** [spng.c:4891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4891)

Источник: [spng.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:67770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67770) · [spng.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:67770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67770)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:443 (libspng: spng_ctx_new2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:67770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67770)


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

**Форма вызова [`spng_decode_chunks`](../image.lm2#L67796):**

```lm2
image\libspng\spng_decode_chunks(input_ctx)
```

**Реализация C:** [spng.c:3608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3608)

Источник: [spng.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:67791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67791)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:471 (libspng: spng_decode_chunks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:67791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67791)


<a id="method-capi_ff43f251bf1564b7"></a>
## `spng_decode_image`

Декодировать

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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_decode_image`](../image.lm2#L67285):**

```lm2
image\libspng\spng_decode_image(input_ctx input_out input_len input_fmt input_flags)
```

**Реализация C:** [spng.c:3618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3618)

Источник: [spng.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-465) · [Адаптер LMX: image.lm2:67271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67271) · [spng.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:67271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67271) · [example.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-182) · [spng.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:67271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67271)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:466 (libspng: spng_decode_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:67271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67271)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_decode_row`](../image.lm2#L67258):**

```lm2
image\libspng\spng_decode_row(input_ctx input_out input_len)
```

**Реализация C:** [spng.c:3551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3551)

Источник: [spng.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-470) · [Адаптер LMX: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249) · [example.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-200) · [spng.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-470) · [Адаптер LMX: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:470 (libspng: spng_decode_row)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-470) · [Адаптер LMX: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249)


<a id="method-capi_ec227e9e25325ecb"></a>
## `spng_decode_scanline`

Прогрессивное декодирование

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

**Нативный результат:** `int`.

**Форма вызова [`spng_decode_scanline`](../image.lm2#L67266):**

```lm2
image\libspng\spng_decode_scanline(input_ctx input_out input_len)
```

**Реализация C:** [spng.c:3289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3289)

Источник: [spng.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-468) · [Адаптер LMX: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249) · [spng.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-469) · [Адаптер LMX: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249) · [spng.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-469) · [Адаптер LMX: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:469 (libspng: spng_decode_scanline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-469) · [Адаптер LMX: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_decoded_image_size`](../image.lm2#L67232):**

```lm2
image\libspng\spng_decoded_image_size(input_ctx input_fmt input_len)
```

**Реализация C:** [spng.c:5360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5360)

Источник: [spng.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-463) · [Адаптер LMX: image.lm2:67223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67223) · [example.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-163) · [spng.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-463) · [Адаптер LMX: image.lm2:67223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67223)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:463 (libspng: spng_decoded_image_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-463) · [Адаптер LMX: image.lm2:67223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67223)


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

**Форма вызова [`spng_encode_chunks`](../image.lm2#L67801):**

```lm2
image\libspng\spng_encode_chunks(input_ctx)
```

**Реализация C:** [spng.c:4703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4703)

Источник: [spng.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-482) · [Адаптер LMX: image.lm2:67791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67791)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:482 (libspng: spng_encode_chunks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-482) · [Адаптер LMX: image.lm2:67791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67791)


<a id="method-capi_07743c075eb49b7e"></a>
## `spng_encode_image`

Кодировать

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `img` | `const: @` | Исходные пиксели изображения, строки или развёртки для кодирования. † |
| `len` | `size_t` | Длина передаваемого буфера исходных пикселей в байтах. † |
| `fmt` | `int` | Формат передаваемых исходных пикселей. † |
| `flags` | `int` | Флаги кодирования PNG и завершения записи. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_encode_image ( spng_ctx * ctx , const void * img , size_t len , int fmt , int flags )
```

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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_encode_image`](../image.lm2#L67164):**

```lm2
image\libspng\spng_encode_image(input_ctx input_img input_len input_fmt input_flags)
```

**Реализация C:** [spng.c:4737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4737)

Источник: [spng.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-476) · [Адаптер LMX: image.lm2:67150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67150) · [spng.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-477) · [Адаптер LMX: image.lm2:67150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67150) · [example.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-35) · [spng.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-477) · [Адаптер LMX: image.lm2:67150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67150)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:477 (libspng: spng_encode_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-477) · [Адаптер LMX: image.lm2:67150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67150)


<a id="method-capi_05ef9982c7700f1a"></a>
## `spng_encode_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `row` | `const: @` | Исходные пиксели изображения, строки или развёртки для кодирования. † |
| `len` | `size_t` | Длина передаваемого буфера исходных пикселей в байтах. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_encode_row ( spng_ctx * ctx , const void * row , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_encode_row`](../image.lm2#L67131):**

```lm2
image\libspng\spng_encode_row(input_ctx input_row input_len)
```

**Реализация C:** [spng.c:4694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4694)

Источник: [spng.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:67122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67122) · [spng.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:67122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67122)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:481 (libspng: spng_encode_row)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:67122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67122)


<a id="method-capi_200cb244074c7024"></a>
## `spng_encode_scanline`

Прогрессивное кодирование

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `scanline` | `const: @` | Исходные пиксели изображения, строки или развёртки для кодирования. † |
| `len` | `size_t` | Длина передаваемого буфера исходных пикселей в байтах. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_encode_scanline ( spng_ctx * ctx , const void * scanline , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_encode_scanline`](../image.lm2#L67145):**

```lm2
image\libspng\spng_encode_scanline(input_ctx input_scanline input_len)
```

**Реализация C:** [spng.c:4685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4685)

Источник: [spng.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:67135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67135) · [spng.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:67135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67135) · [spng.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:67135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67135)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:480 (libspng: spng_encode_scanline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:67135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67135)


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

**Форма вызова [`spng_get_bkgd`](../image.lm2#L67351):**

```lm2
image\libspng\spng_get_bkgd(input_ctx input_bkgd)
```

<a id="worked-capi_6fb9848c8f91d4d8"></a>
**Пример на LMX · `spng_get_bkgd`**

Сверим ответ `spng_get_bkgd` с контрольным значением `expected` того же типа.

```lm2
int: observed := image\libspng\spng_get_bkgd(ctx bkgd)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [spng.c:5508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5508)

Источник: [spng.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-495) · [Адаптер LMX: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344) · [spng.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-495) · [Адаптер LMX: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:495 (libspng: spng_get_bkgd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-495) · [Адаптер LMX: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344)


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

**Форма вызова [`spng_get_chrm`](../image.lm2#L67369):**

```lm2
image\libspng\spng_get_chrm(input_ctx input_chrm)
```

**Реализация C:** [spng.c:5403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5403)

Источник: [spng.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362) · [spng.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:487 (libspng: spng_get_chrm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362)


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

**Форма вызова [`spng_get_chrm_int`](../image.lm2#L67388):**

```lm2
image\libspng\spng_get_chrm_int(input_ctx input_chrm_int)
```

**Реализация C:** [spng.c:5419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5419)

Источник: [spng.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380) · [spng.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:488 (libspng: spng_get_chrm_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380)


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

**Форма вызова [`spng_get_chunk_limits`](../image.lm2#L67325):**

```lm2
image\libspng\spng_get_chunk_limits(input_ctx input_chunk_size input_cache_size)
```

**Реализация C:** [spng.c:5171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5171)

Источник: [spng.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-456) · [Адаптер LMX: image.lm2:67316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67316) · [spng.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-456) · [Адаптер LMX: image.lm2:67316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67316)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:456 (libspng: spng_get_chunk_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-456) · [Адаптер LMX: image.lm2:67316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67316)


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

**Форма вызова [`spng_get_exif`](../image.lm2#L67407):**

```lm2
image\libspng\spng_get_exif(input_ctx input_exif)
```

**Реализация C:** [spng.c:5595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5595)

Источник: [spng.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-504) · [Адаптер LMX: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400) · [spng.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-504) · [Адаптер LMX: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:504 (libspng: spng_get_exif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-504) · [Адаптер LMX: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400)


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

**Форма вызова [`spng_get_gama`](../image.lm2#L67297):**

```lm2
image\libspng\spng_get_gama(input_ctx input_gamma)
```

**Реализация C:** [spng.c:5428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5428)

Источник: [spng.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-489) · [Адаптер LMX: image.lm2:67290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67290) · [spng.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-489) · [Адаптер LMX: image.lm2:67290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67290)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:489 (libspng: spng_get_gama)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-489) · [Адаптер LMX: image.lm2:67290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67290)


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

**Форма вызова [`spng_get_gama_int`](../image.lm2#L67687):**

```lm2
image\libspng\spng_get_gama_int(input_ctx input_gama_int)
```

**Реализация C:** [spng.c:5438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5438)

Источник: [spng.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:67679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67679) · [spng.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:67679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:490 (libspng: spng_get_gama_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:67679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67679)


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

**Форма вызова [`spng_get_hist`](../image.lm2#L67425):**

```lm2
image\libspng\spng_get_hist(input_ctx input_hist)
```

**Реализация C:** [spng.c:5517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5517)

Источник: [spng.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-496) · [Адаптер LMX: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418) · [spng.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-496) · [Адаптер LMX: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:496 (libspng: spng_get_hist)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-496) · [Адаптер LMX: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418)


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

**Форма вызова [`spng_get_iccp`](../image.lm2#L67443):**

```lm2
image\libspng\spng_get_iccp(input_ctx input_iccp)
```

**Реализация C:** [spng.c:5448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5448)

Источник: [spng.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436) · [spng.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:491 (libspng: spng_get_iccp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_get_ihdr`](../image.lm2#L67461):**

```lm2
image\libspng\spng_get_ihdr(input_ctx input_ihdr)
```

**Реализация C:** [spng.c:5373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5373)

Источник: [spng.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-484) · [Адаптер LMX: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67454) · [example.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-118) · [spng.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-484) · [Адаптер LMX: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67454)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:484 (libspng: spng_get_ihdr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-484) · [Адаптер LMX: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67454)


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

**Форма вызова [`spng_get_image_limits`](../image.lm2#L67701):**

```lm2
image\libspng\spng_get_image_limits(input_ctx input_width input_height)
```

**Реализация C:** [spng.c:5150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5150)

Источник: [spng.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-453) · [Адаптер LMX: image.lm2:67692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67692) · [spng.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-453) · [Адаптер LMX: image.lm2:67692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67692)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:453 (libspng: spng_get_image_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-453) · [Адаптер LMX: image.lm2:67692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67692)


<a id="method-capi_4215e13185174e81"></a>
## `spng_get_offs`

Официальные расширения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `offs` | `@struct_spng_offs` | Память результата для получения: сведения о смещении изображения. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_get_offs`](../image.lm2#L67480):**

```lm2
image\libspng\spng_get_offs(input_ctx input_offs)
```

**Реализация C:** [spng.c:5586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5586)

Источник: [spng.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-502) · [Адаптер LMX: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472) · [spng.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-503) · [Адаптер LMX: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472) · [spng.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-503) · [Адаптер LMX: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:503 (libspng: spng_get_offs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-503) · [Адаптер LMX: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472)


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

**Форма вызова [`spng_get_option`](../image.lm2#L67204):**

```lm2
image\libspng\spng_get_option(input_ctx input_option input_value)
```

**Реализация C:** [spng.c:5285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5285)

Источник: [spng.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-461) · [Адаптер LMX: image.lm2:67195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67195) · [spng.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-461) · [Адаптер LMX: image.lm2:67195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67195)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:461 (libspng: spng_get_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-461) · [Адаптер LMX: image.lm2:67195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67195)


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

**Форма вызова [`spng_get_phys`](../image.lm2#L67499):**

```lm2
image\libspng\spng_get_phys(input_ctx input_phys)
```

**Реализация C:** [spng.c:5526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5526)

Источник: [spng.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492) · [spng.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:497 (libspng: spng_get_phys)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_get_plte`](../image.lm2#L67517):**

```lm2
image\libspng\spng_get_plte(input_ctx input_plte)
```

**Реализация C:** [spng.c:5385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5385)

Источник: [spng.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67510) · [example.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-140) · [spng.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67510)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:485 (libspng: spng_get_plte)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67510)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_get_png_buffer`](../image.lm2#L67311):**

```lm2
image\libspng\spng_get_png_buffer(input_ctx input_len input_error)
```

**Реализация C:** [spng.c:5113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5113)

Источник: [spng.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-450) · [Адаптер LMX: image.lm2:67302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67302) · [example.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-47) · [spng.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-450) · [Адаптер LMX: image.lm2:67302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67302)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:450 (libspng: spng_get_png_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-450) · [Адаптер LMX: image.lm2:67302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67302)


<a id="method-capi_e04feba715e4063b"></a>
## `spng_get_row_info`

Кодировать/декодировать

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `row_info` | `@struct_spng_row_info` | Структура результата с описанием текущей строки и прохода последовательной обработки изображения. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_get_row_info ( spng_ctx * ctx , struct spng_row_info * row_info )
```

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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_get_row_info`](../image.lm2#L67536):**

```lm2
image\libspng\spng_get_row_info(input_ctx input_row_info)
```

**Реализация C:** [spng.c:4009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4009)

Источник: [spng.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-473) · [Адаптер LMX: image.lm2:67528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67528) · [spng.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:67528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67528) · [example.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-197) · [spng.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:67528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67528)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:474 (libspng: spng_get_row_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:67528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67528)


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

**Форма вызова [`spng_get_sbit`](../image.lm2#L67548):**

```lm2
image\libspng\spng_get_sbit(input_ctx input_sbit)
```

**Реализация C:** [spng.c:5457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5457)

Источник: [spng.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541) · [spng.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:492 (libspng: spng_get_sbit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541)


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

**Форма вызова [`spng_get_splt`](../image.lm2#L67568):**

```lm2
image\libspng\spng_get_splt(input_ctx input_splt input_n_splt)
```

**Реализация C:** [spng.c:5535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5535)

Источник: [spng.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-498) · [Адаптер LMX: image.lm2:67559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67559) · [spng.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-498) · [Адаптер LMX: image.lm2:67559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67559)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:498 (libspng: spng_get_splt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-498) · [Адаптер LMX: image.lm2:67559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67559)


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

**Форма вызова [`spng_get_srgb`](../image.lm2#L67713):**

```lm2
image\libspng\spng_get_srgb(input_ctx input_rendering_intent)
```

**Реализация C:** [spng.c:5466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5466)

Источник: [spng.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-493) · [Адаптер LMX: image.lm2:67706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67706) · [spng.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-493) · [Адаптер LMX: image.lm2:67706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67706)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:493 (libspng: spng_get_srgb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-493) · [Адаптер LMX: image.lm2:67706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67706)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_get_text`](../image.lm2#L67596):**

```lm2
image\libspng\spng_get_text(input_ctx input_text input_n_text)
```

**Реализация C:** [spng.c:5476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5476)

Источник: [spng.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-494) · [Адаптер LMX: image.lm2:67587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67587) · [example.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-217) · [spng.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-494) · [Адаптер LMX: image.lm2:67587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67587)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:494 (libspng: spng_get_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-494) · [Адаптер LMX: image.lm2:67587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67587)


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

**Форма вызова [`spng_get_time`](../image.lm2#L67622):**

```lm2
image\libspng\spng_get_time(input_ctx input_time)
```

**Реализация C:** [spng.c:5556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5556)

Источник: [spng.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-499) · [Адаптер LMX: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615) · [spng.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-499) · [Адаптер LMX: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:499 (libspng: spng_get_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-499) · [Адаптер LMX: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615)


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

**Форма вызова [`spng_get_trns`](../image.lm2#L67640):**

```lm2
image\libspng\spng_get_trns(input_ctx input_trns)
```

**Реализация C:** [spng.c:5394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5394)

Источник: [spng.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-486) · [Адаптер LMX: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633) · [spng.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-486) · [Адаптер LMX: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:486 (libspng: spng_get_trns)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-486) · [Адаптер LMX: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633)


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

**Форма вызова [`spng_get_unknown_chunks`](../image.lm2#L67660):**

```lm2
image\libspng\spng_get_unknown_chunks(input_ctx input_chunks input_n_chunks)
```

**Реализация C:** [spng.c:5565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5565)

Источник: [spng.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-500) · [Адаптер LMX: image.lm2:67651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67651) · [spng.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-500) · [Адаптер LMX: image.lm2:67651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67651)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:500 (libspng: spng_get_unknown_chunks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-500) · [Адаптер LMX: image.lm2:67651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67651)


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

**Форма вызова [`spng_set_bkgd`](../image.lm2#L67357):**

```lm2
image\libspng\spng_set_bkgd(input_ctx input_bkgd)
```

**Реализация C:** [spng.c:5870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5870)

Источник: [spng.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-518) · [Адаптер LMX: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344) · [spng.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-518) · [Адаптер LMX: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:518 (libspng: spng_set_bkgd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-518) · [Адаптер LMX: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344)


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

**Форма вызова [`spng_set_chrm`](../image.lm2#L67375):**

```lm2
image\libspng\spng_set_chrm(input_ctx input_chrm)
```

**Реализация C:** [spng.c:5671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5671)

Источник: [spng.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-510) · [Адаптер LMX: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362) · [spng.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-510) · [Адаптер LMX: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:510 (libspng: spng_set_chrm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-510) · [Адаптер LMX: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362)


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

**Форма вызова [`spng_set_chrm_int`](../image.lm2#L67395):**

```lm2
image\libspng\spng_set_chrm_int(input_ctx input_chrm_int)
```

**Реализация C:** [spng.c:5696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5696)

Источник: [spng.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-511) · [Адаптер LMX: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380) · [spng.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-511) · [Адаптер LMX: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:511 (libspng: spng_set_chrm_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-511) · [Адаптер LMX: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_set_chunk_limits`](../image.lm2#L67727):**

```lm2
image\libspng\spng_set_chunk_limits(input_ctx input_chunk_size input_cache_size)
```

**Реализация C:** [spng.c:5160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5160)

Источник: [spng.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:67718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67718) · [example.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-112) · [spng.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:67718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67718)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:455 (libspng: spng_set_chunk_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:67718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67718)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_set_crc_action`](../image.lm2#L67218):**

```lm2
image\libspng\spng_set_crc_action(input_ctx input_critical input_ancillary)
```

**Реализация C:** [spng.c:5182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5182)

Источник: [spng.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:67209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67209) · [example.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-107) · [spng.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:67209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67209)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:458 (libspng: spng_set_crc_action)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:67209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67209)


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

**Форма вызова [`spng_set_exif`](../image.lm2#L67413):**

```lm2
image\libspng\spng_set_exif(input_ctx input_exif)
```

**Реализация C:** [spng.c:6025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6025)

Источник: [spng.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-527) · [Адаптер LMX: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400) · [spng.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-527) · [Адаптер LMX: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:527 (libspng: spng_set_exif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-527) · [Адаптер LMX: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400)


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

**Форма вызова [`spng_set_gama`](../image.lm2#L67176):**

```lm2
image\libspng\spng_set_gama(input_ctx input_gamma)
```

**Реализация C:** [spng.c:5710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5710)

Источник: [spng.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-512) · [Адаптер LMX: image.lm2:67169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67169) · [spng.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-512) · [Адаптер LMX: image.lm2:67169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67169)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:512 (libspng: spng_set_gama)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-512) · [Адаптер LMX: image.lm2:67169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67169)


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

**Форма вызова [`spng_set_gama_int`](../image.lm2#L67739):**

```lm2
image\libspng\spng_set_gama_int(input_ctx input_gamma)
```

**Реализация C:** [spng.c:5727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5727)

Источник: [spng.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-513) · [Адаптер LMX: image.lm2:67732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67732) · [spng.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-513) · [Адаптер LMX: image.lm2:67732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67732)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:513 (libspng: spng_set_gama_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-513) · [Адаптер LMX: image.lm2:67732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67732)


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

**Форма вызова [`spng_set_hist`](../image.lm2#L67431):**

```lm2
image\libspng\spng_set_hist(input_ctx input_hist)
```

**Реализация C:** [spng.c:5900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5900)

Источник: [spng.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-519) · [Адаптер LMX: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418) · [spng.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-519) · [Адаптер LMX: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:519 (libspng: spng_set_hist)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-519) · [Адаптер LMX: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418)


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

**Форма вызова [`spng_set_iccp`](../image.lm2#L67449):**

```lm2
image\libspng\spng_set_iccp(input_ctx input_iccp)
```

**Реализация C:** [spng.c:5742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5742)

Источник: [spng.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-514) · [Адаптер LMX: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436) · [spng.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-514) · [Адаптер LMX: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:514 (libspng: spng_set_iccp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-514) · [Адаптер LMX: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_set_ihdr`](../image.lm2#L67467):**

```lm2
image\libspng\spng_set_ihdr(input_ctx input_ihdr)
```

**Реализация C:** [spng.c:5604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5604)

Источник: [spng.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-507) · [Адаптер LMX: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67454) · [example.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-28) · [spng.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-507) · [Адаптер LMX: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67454)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:507 (libspng: spng_set_ihdr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-507) · [Адаптер LMX: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67454)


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

**Форма вызова [`spng_set_image_limits`](../image.lm2#L67753):**

```lm2
image\libspng\spng_set_image_limits(input_ctx input_width input_height)
```

**Реализация C:** [spng.c:5138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5138)

Источник: [spng.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:67744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67744) · [spng.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:67744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67744)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:452 (libspng: spng_set_image_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:67744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67744)


<a id="method-capi_1faf385647f51d00"></a>
## `spng_set_offs`

Официальные расширения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `offs` | `@struct_spng_offs` | Передаваемые сведения о смещении изображения для добавления в контекст PNG. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_offs`](../image.lm2#L67487):**

```lm2
image\libspng\spng_set_offs(input_ctx input_offs)
```

**Реализация C:** [spng.c:6011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6011)

Источник: [spng.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-525) · [Адаптер LMX: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472) · [spng.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-526) · [Адаптер LMX: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472) · [spng.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-526) · [Адаптер LMX: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:526 (libspng: spng_set_offs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-526) · [Адаптер LMX: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_set_option`](../image.lm2#L67190):**

```lm2
image\libspng\spng_set_option(input_ctx input_option input_value)
```

**Реализация C:** [spng.c:5198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5198)

Источник: [spng.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:67181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67181) · [example.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-17) · [spng.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:67181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67181)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:460 (libspng: spng_set_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:67181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67181)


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

**Форма вызова [`spng_set_phys`](../image.lm2#L67505):**

```lm2
image\libspng\spng_set_phys(input_ctx input_phys)
```

**Реализация C:** [spng.c:5914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5914)

Источник: [spng.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492) · [spng.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:520 (libspng: spng_set_phys)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492)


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

**Форма вызова [`spng_set_plte`](../image.lm2#L67523):**

```lm2
image\libspng\spng_set_plte(input_ctx input_plte)
```

**Реализация C:** [spng.c:5621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5621)

Источник: [spng.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-508) · [Адаптер LMX: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67510) · [spng.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-508) · [Адаптер LMX: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67510)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:508 (libspng: spng_set_plte)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-508) · [Адаптер LMX: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67510)


<a id="method-capi_552c6bea3d2b8eb0"></a>
## `spng_set_png_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@spng_ctx` | Контекст кодека PNG для чтения или записи изображения. † |
| `buf` | `const: @` | Буфер входных закодированных байтов PNG. † |
| `size` | `size_t` | Размер входного буфера PNG в байтах. † |

**Тип результата LMX:** `int`.

```c
SPNG_API int spng_set_png_buffer ( spng_ctx * ctx , const void * buf , size_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`spng_set_png_buffer`](../image.lm2#L67118):**

```lm2
image\libspng\spng_set_png_buffer(input_ctx input_buf input_size)
```

**Реализация C:** [spng.c:5048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5048)

Источник: [spng.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-446) · [Адаптер LMX: image.lm2:67109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67109) · [spng.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-446) · [Адаптер LMX: image.lm2:67109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67109)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:446 (libspng: spng_set_png_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-446) · [Адаптер LMX: image.lm2:67109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67109)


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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_set_png_file`](../image.lm2#L67244):**

```lm2
image\libspng\spng_set_png_file(input_ctx input_file)
```

**Реализация C:** [spng.c:5104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5104)

Источник: [spng.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-448) · [Адаптер LMX: image.lm2:67237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67237) · [example.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-115)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:448 (libspng: spng_set_png_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-448) · [Адаптер LMX: image.lm2:67237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67237)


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

**Форма вызова [`spng_set_png_stream`](../image.lm2#L67339):**

```lm2
image\libspng\spng_set_png_stream(input_ctx input_rw_func input_user)
```

**Реализация C:** [spng.c:5068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5068)

Источник: [spng.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:67330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67330) · [spng.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:67330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67330)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:447 (libspng: spng_set_png_stream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:67330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67330)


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

**Форма вызова [`spng_set_sbit`](../image.lm2#L67554):**

```lm2
image\libspng\spng_set_sbit(input_ctx input_sbit)
```

**Реализация C:** [spng.c:5760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5760)

Источник: [spng.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-515) · [Адаптер LMX: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541) · [spng.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-515) · [Адаптер LMX: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:515 (libspng: spng_set_sbit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-515) · [Адаптер LMX: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541)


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

**Форма вызова [`spng_set_splt`](../image.lm2#L67582):**

```lm2
image\libspng\spng_set_splt(input_ctx input_splt input_n_splt)
```

**Реализация C:** [spng.c:5928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5928)

Источник: [spng.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:67573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67573) · [spng.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:67573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67573)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:521 (libspng: spng_set_splt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:67573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67573)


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

**Форма вызова [`spng_set_srgb`](../image.lm2#L67765):**

```lm2
image\libspng\spng_set_srgb(input_ctx input_rendering_intent)
```

**Реализация C:** [spng.c:5776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5776)

Источник: [spng.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:67758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67758) · [spng.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:67758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67758)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:516 (libspng: spng_set_srgb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:67758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67758)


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

**Форма вызова [`spng_set_text`](../image.lm2#L67610):**

```lm2
image\libspng\spng_set_text(input_ctx input_text input_n_text)
```

**Реализация C:** [spng.c:5790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5790)

Источник: [spng.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-517) · [Адаптер LMX: image.lm2:67601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67601) · [spng.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-517) · [Адаптер LMX: image.lm2:67601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67601)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:517 (libspng: spng_set_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-517) · [Адаптер LMX: image.lm2:67601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67601)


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

**Форма вызова [`spng_set_time`](../image.lm2#L67628):**

```lm2
image\libspng\spng_set_time(input_ctx input_time)
```

**Реализация C:** [spng.c:5958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5958)

Источник: [spng.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-522) · [Адаптер LMX: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615) · [spng.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-522) · [Адаптер LMX: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:522 (libspng: spng_set_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-522) · [Адаптер LMX: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615)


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

**Форма вызова [`spng_set_trns`](../image.lm2#L67646):**

```lm2
image\libspng\spng_set_trns(input_ctx input_trns)
```

**Реализация C:** [spng.c:5639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5639)

Источник: [spng.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-509) · [Адаптер LMX: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633) · [spng.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-509) · [Адаптер LMX: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:509 (libspng: spng_set_trns)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-509) · [Адаптер LMX: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633)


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

**Форма вызова [`spng_set_unknown_chunks`](../image.lm2#L67674):**

```lm2
image\libspng\spng_set_unknown_chunks(input_ctx input_chunks input_n_chunks)
```

**Реализация C:** [spng.c:5972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5972)

Источник: [spng.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:67665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67665) · [spng.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:67665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67665)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:523 (libspng: spng_set_unknown_chunks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:67665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67665)


<a id="method-capi_62a2bb3ea6e3219e"></a>
## `spng_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | Код ошибки libspng, для которого нужно описание. † |

**Тип результата LMX:** `const: @char`.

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

Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

**Форма вызова [`spng_strerror`](../image.lm2#L67095):**

```lm2
image\libspng\spng_strerror(input_err)
```

<a id="worked-capi_62a2bb3ea6e3219e"></a>
**Пример на LMX · `spng_strerror`**

Сохраним адрес, возвращённый `spng_strerror`, и проверим его перед обращением к данным.

```lm2
const: @char: address := image\libspng\spng_strerror(err)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [spng.c:6041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6041)

Источник: [spng.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:67090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67090) · [example.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-39) · [spng.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:67090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67090)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:530 (libspng: spng_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:67090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67090)


<a id="method-capi_d9df1417cdd8fcdb"></a>
## `spng_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
SPNG_API const char * spng_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`spng_version_string`](../image.lm2#L67786):**

```lm2
image\libspng\spng_version_string()
```

**Реализация C:** [spng.c:6137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6137)

Источник: [spng.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:67781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67781)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:531 (libspng: spng_version_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:67781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67781)
