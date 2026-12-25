# netsurf_extra:libnsgif — справка по методам

Закреплённая версия исходников: `1.0.0`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `nsgif_local_palette`

В разобранном GIF первый кадр использует общую палитру. Запросим палитру кадра 0, предоставив массив на `NSGIF_MAX_COLOURS` цветов и поле количества.

```lm2
HasLocalPalette:
    const: gif :@image.libnsgif\nsgif_t
    palette :@[]uint32_t
    entries :@size_t
    return: native_bool
    run:
        frame :uint32_t 0
        return: image.libnsgif\nsgif_local_palette(gif frame palette entries)
```

Метод вернёт ложь. Отдельной палитры у кадра нет, поэтому нужно взять общую палитру файла.

[`nsgif_local_palette`](#method-capi_7824027916fd19fc)

## Практические примеры

- [Декодировать кадр GIF](#scenario-more_data_nsgif_frame)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_98e336c155c20086"></a>
## `nsgif_create`

Создайте object NSGIF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bitmap_vt` | `const: @nsgif_bitmap_cb_vt` | [in] function работы с растровыми изображениями v-таблица. |
| `bitmap_fmt` | `nsgif_bitmap_fmt_t` | [in] Спецификация format пикселей растрового изображения. |
| `gif_out` | `@@nsgif_t` | [out] Возвращает object `nsgif_t` в случае успеха. |

**Тип результата LMX:** `nsgif_error`.

```c
nsgif_error nsgif_create ( const nsgif_bitmap_cb_vt * bitmap_vt , nsgif_bitmap_fmt_t bitmap_fmt , nsgif_t * * gif_out )
```

**Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

**Форма вызова [`nsgif_create`](../image.lm2#L64404):**

```lm2
image.libnsgif\nsgif_create(input_bitmap_vt input_bitmap_fmt input_gif_out)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1492)

Источник: [gif.c:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1491) · [nsgif.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-251) · [LMX adapter: image.lm2:64393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64393) · [nsgif.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-260) · [LMX adapter: image.lm2:64393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64393)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_246cd58d9ad18755"></a>
## `nsgif_data_complete`

Сообщите libnsgif, что все данные gif предоставлены.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@nsgif_t` | [in] object `nsgif_t`. |

```c
void nsgif_data_complete ( nsgif_t * gif )
```

**Нативный результат:** `void`.

**Форма вызова [`nsgif_data_complete`](../image.lm2#L64558):**

```lm2
image.libnsgif\nsgif_data_complete(input_gif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вызовите это после вызова `nsgif_data_scan` со всеми исходными данными GIF. Вы можете вызывать `nsgif_data_scan` несколько раз, пока это не будет вызвано, и после этого `nsgif_data_scan` вернет ошибку.

Вы можете декодировать GIF до его вызова, однако он не сможет декодировать какие-либо усеченные данные конечного frame и не будет выполнять циклы при управлении через `nsgif_frame_prepare` (поскольку он не знает, будут ли в будущих данных предоставлены еще frame).

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1767)

Источник: [gif.c:1766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1766) · [nsgif.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-306) · [LMX adapter: image.lm2:64553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64553) · [nsgif.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-321) · [LMX adapter: image.lm2:64553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64553)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_2c56dfa10ef8b568"></a>
## `nsgif_data_scan`

Сканируйте данные исходного изображения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@nsgif_t` | [in] object `nsgif_t`. |
| `size` | `size_t` | [in] Количество byte в данных. |
| `data` | `const: @uint8_t` | [in] Необработанные исходные данные GIF. |

**Тип результата LMX:** `nsgif_error`.

```c
nsgif_error nsgif_data_scan ( nsgif_t * gif , size_t size , const uint8_t * data )
```

**Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

**Форма вызова [`nsgif_data_scan`](../image.lm2#L64483):**

```lm2
image.libnsgif\nsgif_data_scan(input_gif input_size input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это используется для подачи исходных данных в LibNSGIF. Это необходимо вызвать перед вызовом `nsgif_frame_decode`.

Его можно вызывать несколько раз с увеличением размера. Если он вызывается несколько раз, поскольку доступно больше данных (например, медленная выборка по сети), каждый раз необходимо предоставлять данные, уже переданные в `nsgif_data_scan`.

Как только все данные будут предоставлены, позвоните по `nsgif_data_complete`.

Например, если вы вызываете `nsgif_data_scan` с byte данных 25, а затем извлекаете другие byte 10, вам нужно будет вызвать `nsgif_data_scan` с размером 35 byte, и все byte 35 должны находиться в непрерывной memory. Безопасно использовать `realloc` в исходном buffer между вызовами `nsgif_data_scan`.
(Фактический pointer данных может быть другим.)

В случае возникновения ошибки все ранее отсканированные frame сохраняются.

Обратите внимание, что ошибка, возвращаемая этой function, носит чисто информационный характер.
Пока доступен хотя бы один frame, вы можете отображать frame.

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1612)

Источник: [gif.c:1611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1611) · [nsgif.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-272) · [LMX adapter: image.lm2:64472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64472) · [nsgif.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-301) · [LMX adapter: image.lm2:64472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64472)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_f91738f806f53732"></a>
## `nsgif_destroy`

Освободите object NSGIF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@nsgif_t` | [in] NSGIF бесплатно. |

```c
void nsgif_destroy ( nsgif_t * gif )
```

**Нативный результат:** `void`.

**Форма вызова [`nsgif_destroy`](../image.lm2#L64564):**

```lm2
image.libnsgif\nsgif_destroy(input_gif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:1387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1387)

Источник: [gif.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1386) · [nsgif.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-265) · [LMX adapter: image.lm2:64553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64553) · [nsgif.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-270) · [LMX adapter: image.lm2:64553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64553)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_bf297ee77f7bb39e"></a>
## `nsgif_frame_decode`

Декодирует frame GIF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@nsgif_t` | [in] object `nsgif_t`. |
| `frame` | `uint32_t` | [in] Номер frame для декодирования. |
| `bitmap` | `@@nsgif_bitmap_t` | [out] В случае успеха возвращает pointer на structure растрового изображения, выделенную клиенту и принадлежащую nsgif. |

**Тип результата LMX:** `nsgif_error`.

```c
nsgif_error nsgif_frame_decode ( nsgif_t * gif , uint32_t frame , nsgif_bitmap_t * * bitmap )
```

**Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

**Форма вызова [`nsgif_frame_decode`](../image.lm2#L64513):**

```lm2
image.libnsgif\nsgif_frame_decode(input_gif input_frame input_bitmap)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1951)

Источник: [gif.c:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1950) · [nsgif.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-348) · [LMX adapter: image.lm2:64501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64501) · [nsgif.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-358) · [LMX adapter: image.lm2:64501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64501)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="scenario-more_data_nsgif_frame"></a>
**Декодировать кадр GIF**

Передадим декодеру встроенный GIF и явно отметим окончание данных. После сканирования можно проверить размеры и число кадров, прежде чем выделять изображение кадра.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libnsgif.lm2"
include: "fixtures/more_data_nsgif_frame.lm3"

NsgifFrame:
    return: int
    run:
        netsurf_extra_libnsgif.BitmapCallbacks: callbacks := netsurf_extra_libnsgif.bitmapCallbacks()
        decoder :@image.libnsgif\nsgif_t
        bitmap :@image.libnsgif\nsgif_bitmap_t
        standard.assert(image.nsgif_create(@callbacks, netsurf_extra_libnsgif.NSGIF_BITMAP_FMT_R8G8B8A8(), @decoder) = netsurf_extra_libnsgif.NSGIF_OK())
        standard.assert(image.nsgif_data_scan(decoder, 35, @(more_data_nsgif_frame.GifFrameFixture\bytes[0])) = netsurf_extra_libnsgif.NSGIF_OK())
        image.nsgif_data_complete(decoder)
        const: info :@image.libnsgif\nsgif_info_t image.nsgif_get_info(decoder)
        standard.assert(info != 0 && info\width = 1 && info\height = 1 && info\frame_count = 1)
        standard.assert(image.nsgif_frame_decode(decoder, 0, @bitmap) = netsurf_extra_libnsgif.NSGIF_OK())
        pixel :@uint8_t netsurf_extra_libnsgif.pixelBuffer(bitmap)
        standard.assert(pixel[0] = 255 && pixel[1] = 0 && pixel[2] = 0 && pixel[3] = 255)
        image.nsgif_destroy(decoder)
        standard.puts("GIF frame 0: RGBA 255, 0, 0, 255")
        return: 0
```

GIF содержит один кадр размером 1×1 с непрозрачным красным пикселем. Декодер владеет буфером кадра и освобождает его через переданные обработчики.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsgif_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsgif_frame.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_f79d51bb6df6f93e"></a>
## `nsgif_frame_prepare`

Приготовьтесь показать frame.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@nsgif_t` | [in] object `nsgif_t`. |
| `area` | `@nsgif_rect_t` | [out] Область в пикселях, которую необходимо перерисовать. |
| `delay_cs` | `@uint32_t` | [out] Время ожидания после frame_new перед следующим frame в CS. |
| `frame_new` | `@uint32_t` | [out] frame для декодирования. |

**Тип результата LMX:** `nsgif_error`.

```c
nsgif_error nsgif_frame_prepare ( nsgif_t * gif , nsgif_rect_t * area , uint32_t * delay_cs , uint32_t * frame_new )
```

**Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

**Форма вызова [`nsgif_frame_prepare`](../image.lm2#L64467):**

```lm2
image.libnsgif\nsgif_frame_prepare(input_gif input_area input_delay_cs input_frame_new)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если это последний frame анимации с конечным количеством циклов, возвращаемый `delay_cs` будет `NSGIF_INFINITE`, что указывает на то, что frame должен отображаться вечно.

Обратите внимание: если для этого gif-файла не был вызван `nsgif_data_complete`, анимированные GIF-файлы не будут возвращаться к началу. Вместо этого он вернет NSGIF_ERR_END_OF_DATA.

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:1877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1877)

Источник: [gif.c:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1876) · [nsgif.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-324) · [LMX adapter: image.lm2:64455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64455) · [nsgif.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-342) · [LMX adapter: image.lm2:64455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64455)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_033b2f8e2b6ab4f6"></a>
## `nsgif_get_frame_info`

Получите информацию о GIF из object `nsgif_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `const: @nsgif_t` | [in] object `nsgif_t`, для которого требуется получить информацию о frame. |
| `frame` | `uint32_t` | [in] Номер frame, для которого требуется получить информацию. |

**Тип результата LMX:** `const: @nsgif_frame_info_t`.

```c
const nsgif_frame_info_t * nsgif_get_frame_info ( const nsgif_t * gif , uint32_t frame )
```

**Результат:** Информация о frame gif или NULL в случае ошибки.

**Форма вызова [`nsgif_get_frame_info`](../image.lm2#L64418):**

```lm2
image.libnsgif\nsgif_get_frame_info(input_gif input_frame)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1994)

Источник: [gif.c:1993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1993) · [nsgif.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-452) · [LMX adapter: image.lm2:64409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64409) · [nsgif.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-460) · [LMX adapter: image.lm2:64409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64409)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_ee651b4a8b37800a"></a>
## `nsgif_get_info`

Получите информацию о GIF из object `nsgif_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `const: @nsgif_t` | [in] object `nsgif_t`, для которого требуется получить информацию. |

**Тип результата LMX:** `const: @nsgif_info_t`.

```c
const nsgif_info_t * nsgif_get_info ( const nsgif_t * gif )
```

**Результат:** Информация о gif или NULL в случае ошибки.

**Форма вызова [`nsgif_get_info`](../image.lm2#L64537):**

```lm2
image.libnsgif\nsgif_get_info(input_gif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1988)

Источник: [gif.c:1987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1987) · [nsgif.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-443) · [LMX adapter: image.lm2:64530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64530) · [nsgif.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-450) · [LMX adapter: image.lm2:64530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64530)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_7ced7007f6340456"></a>
## `nsgif_global_palette`

Получите глобальную цветовую палитру.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `const: @nsgif_t` | [in] object `nsgif_t`. |
| `table` | `@[]uint32_t` | [out] Клиентский buffer для хранения таблицы цветов. |
| `entries` | `@size_t` | [out] Количество используемых записей в таблице цветов. |

```c
void nsgif_global_palette ( const nsgif_t * gif , uint32_t table [ NSGIF_MAX_COLOURS ] , size_t * entries )
```

**Нативный результат:** `void`.

**Форма вызова [`nsgif_global_palette`](../image.lm2#L64432):**

```lm2
image.libnsgif\nsgif_global_palette(input_gif input_table input_entries)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если у GIF нет глобальной таблицы цветов, будет возвращена цветовая палитра по умолчанию.

Цвета в том же format пикселей, что и `nsgif_bitmap_t`.

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2006)

Источник: [gif.c:2005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2005) · [nsgif.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-464) · [LMX adapter: image.lm2:64423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64423) · [nsgif.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-476) · [LMX adapter: image.lm2:64423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64423)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_7824027916fd19fc"></a>
## `nsgif_local_palette`

Получите локальную цветовую палитру для frame.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `const: @nsgif_t` | [in] object `nsgif_t`. |
| `frame` | `uint32_t` | [in] Рамка, для которой нужно получить палитру. |
| `table` | `@[]uint32_t` | [out] Клиентский buffer для хранения таблицы цветов. |
| `entries` | `@size_t` | [out] Количество используемых записей в таблице цветов. |

**Тип результата LMX:** `native_bool`.

```c
bool nsgif_local_palette ( const nsgif_t * gif , uint32_t frame , uint32_t table [ NSGIF_MAX_COLOURS ] , size_t * entries )
```

**Результат:** true, если возвращается палитра, в противном случае — false.

**Форма вызова [`nsgif_local_palette`](../image.lm2#L64450):**

```lm2
image.libnsgif\nsgif_local_palette(input_gif input_frame input_table input_entries)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Фреймы могут не иметь локальной палитры. В этом случае они используют глобальную палитру.
Эта function возвращает false, если у фрейма нет локальной палитры.

Цвета в том же format пикселей, что и `nsgif_bitmap_t`.

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:2018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2018)

Источник: [gif.c:2017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2017) · [nsgif.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-481) · [LMX adapter: image.lm2:64437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64437) · [nsgif.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-495) · [LMX adapter: image.lm2:64437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64437)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_5acdbee38771f57c"></a>
## `nsgif_reset`

Сбросьте анимацию GIF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@nsgif_t` | [in] object `nsgif_t`. |

**Тип результата LMX:** `nsgif_error`.

```c
nsgif_error nsgif_reset ( nsgif_t * gif )
```

**Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

**Форма вызова [`nsgif_reset`](../image.lm2#L64549):**

```lm2
image.libnsgif\nsgif_reset(input_gif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Некоторые анимации предназначены для повторения только N раз, а затем навсегда показывают последний frame. Эта function сбрасывает счетчики циклов и frame, чтобы анимацию можно было воспроизвести без затрат на воссоздание object `nsgif_t` и повторное сканирование необработанных данных.

</details>

**Реализация C:** [gif.c:1867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1867)

Источник: [nsgif.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-363) · [LMX adapter: image.lm2:64542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64542) · [nsgif.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-375) · [LMX adapter: image.lm2:64542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64542)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_d009b30a7b436657"></a>
## `nsgif_set_frame_delay_behaviour`

Настройте обработку небольших задержек frame.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@nsgif_t` | [in] object `nsgif_t` для настройки. |
| `delay_min` | `uint16_t` | [in] Минимальная задержка frame в сантисекундах. |
| `delay_default` | `uint16_t` | [in] Задержка, используемая, если задержка frame меньше `delay_min`. |

```c
void nsgif_set_frame_delay_behaviour ( nsgif_t * gif , uint16_t delay_min , uint16_t delay_default )
```

**Нативный результат:** `void`.

**Форма вызова [`nsgif_set_frame_delay_behaviour`](../image.lm2#L64496):**

```lm2
image.libnsgif\nsgif_set_frame_delay_behaviour(input_gif input_delay_min input_delay_default)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Исторически люди создавали GIF-файлы с небольшой задержкой frame, однако из-за медленного оборудования того времени они фактически воспроизводились намного медленнее. По мере того, как компьютеры ускорялись, декодеры стали игнорировать слишком малые задержки frame, чтобы предотвратить воспроизведение анимации быстрее, чем предполагалось.

По умолчанию управляемая анимация `nsgif_frame_prepare`() переопределяет задержки frame менее 2 сантисекунд с задержкой frame по умолчанию 10 сантисекунд. Это соответствует поведению веб-браузеров и других средств визуализации.

Как минимальные значения, так и значения по умолчанию могут быть переопределены клиентом для данного GIF. Чтобы получить задержки frame точно так, как указано в файле GIF, установите `delay_min` на ноль.

Обратите внимание, что это не влияет на задержку frame в structure информации о frame (`nsgif_frame_info_t`), которая всегда будет содержать значения, указанные в GIF.

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1518)

Источник: [gif.c:1517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1517) · [nsgif.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-501) · [LMX adapter: image.lm2:64488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64488) · [nsgif.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-527) · [LMX adapter: image.lm2:64488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64488)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_2c8edb29c9478e34"></a>
## `nsgif_str_disposal`

Преобразуйте method удаления в string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `disposal` | `enum_nsgif_disposal` | [in] method утилизации для преобразования. |

**Тип результата LMX:** `const: @char`.

```c
const char * nsgif_str_disposal ( enum nsgif_disposal disposal )
```

**Результат:** Строковое представление данного method утилизации.

**Форма вызова [`nsgif_str_disposal`](../image.lm2#L64388):**

```lm2
image.libnsgif\nsgif_str_disposal(input_disposal)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:2065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2065)

Источник: [gif.c:2064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2064) · [nsgif.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-414) · [LMX adapter: image.lm2:64381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64381) · [nsgif.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-420) · [LMX adapter: image.lm2:64381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64381)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_8e35f8b1b5e35732"></a>
## `nsgif_strerror`

Преобразуйте error code в string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `nsgif_error` | [in] error code для преобразования. |

**Тип результата LMX:** `const: @char`.

```c
const char * nsgif_strerror ( nsgif_error err )
```

**Результат:** Строковое представление данного error code.

**Форма вызова [`nsgif_strerror`](../image.lm2#L64525):**

```lm2
image.libnsgif\nsgif_strerror(input_err)
```

<details>
<summary>Подробности из документации библиотеки</summary>

экспортированная function, описанная в nsgif.h

</details>

**Реализация C:** [gif.c:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2043)

Источник: [gif.c:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2042) · [nsgif.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-243) · [LMX adapter: image.lm2:64518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64518) · [nsgif.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-249) · [LMX adapter: image.lm2:64518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64518)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)
