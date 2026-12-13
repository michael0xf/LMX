# media:libwebp — справка по методам

Закреплённая версия исходников: `1.6.0`. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

<a id="example"></a>
## Пример на LMX · `WebPGetDecoderVersion`

Версия декодера WebP представлена тремя байтами. Например, 1.6.0 записана как `0x010600`.

```lm2
WebpMajorVersion:
    return: int
    run:
        int: version := image\libwebp\WebPGetDecoderVersion()
        return: version >> 16
```

Сдвиг на два байта оставляет 1. Этого достаточно, чтобы определить основную ветку декодера.

[`WebPGetDecoderVersion`](#method-capi_b4fa37c89c11a23d)

## Практические примеры

- [Сохранить RGBA без потерь в WebP](#scenario-more_systems_webp_lossless)

## Примеры вызовов

[`SharpYuvGetConversionMatrix`](#worked-capi_5306b2a0a522c21d) · [`WebPAnimDecoderGetInfo`](#worked-capi_02dde58c9e069586) · [`WebPAnimDecoderHasMoreFrames`](#worked-capi_dfcac8f66bb386c1) · [`WebPAnimEncoderGetError`](#worked-capi_32e7b163ed690ccb)

[`WebPBlendAlpha`](#worked-capi_9f8553d3d6c17151) · [`WebPDataInit`](#worked-capi_ed404817c844e0d8) · [`WebPFree`](#worked-capi_3cb9e938104f69fa) · [`WebPGetDemuxVersion`](#worked-capi_63dd141c89e87558)

[`WebPGetEncoderVersion`](#worked-capi_c90284965b3412c7) · [`WebPMuxSetCanvasSize`](#worked-capi_71108fe4dc023c97) · [`WebPValidateConfig`](#worked-capi_c415a924a107d3a6)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_17429466862cc877"></a>
## `SharpYuvComputeConversionMatrix`

Заполняет 'matrix' для данного YUVColorSpace.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `yuv_color_space` | `const: @SharpYuvColorSpace` | Определение цветового пространства YUV с коэффициентами яркости, разрядностью отсчётов и диапазоном. † |
| `matrix` | `@SharpYuvConversionMatrix` | Буфер для вычисленных коэффициентов преобразования RGB в YUV. † |

```c
SHARPYUV_EXTERN void SharpYuvComputeConversionMatrix ( const SharpYuvColorSpace * yuv_color_space , SharpYuvConversionMatrix * matrix )
```

**Нативный результат:** `void`.

**Форма вызова [`SharpYuvComputeConversionMatrix`](../image.lm2#L69196):**

```lm2
image\libwebp\SharpYuvComputeConversionMatrix(input_yuv_color_space input_matrix)
```

**Реализация C:** [sharpyuv_csp.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=ru#line-22)

Источник: [sharpyuv_csp.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=ru#line-37) · [Адаптер LMX: image.lm2:69188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69188) · [sharpyuv_csp.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=ru#line-38) · [Адаптер LMX: image.lm2:69188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69188)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_aa936809a761bd06"></a>
## `SharpYuvConvert`

Преобразует RGB в YUV420 с использованием алгоритма понижающей дискретизации, который минимизирует артефакты, вызванные субдискретизацией цветности. Это медленнее, чем стандартная понижающая дискретизация (усреднение значений 4 UV ). Предполагается, что изображение будет подвергнуто повышению дискретизации с использованием билинейного фильтра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r_ptr` | `const: @` | Указатель на исходный канал r. При rgb_bit_depth = 8 он должен указывать на буфер uint8_t, иначе — на буфер uint16_t. |
| `g_ptr` | `const: @` | Указатель на исходный канал g. При rgb_bit_depth = 8 он должен указывать на буфер uint8_t, иначе — на буфер uint16_t. |
| `b_ptr` | `const: @` | Указатель на исходный канал b. При rgb_bit_depth = 8 он должен указывать на буфер uint8_t, иначе — на буфер uint16_t. |
| `rgb_step` | `int` | расстояние в byte между двумя соседними по горизонтали пикселями на |
| `rgb_stride` | `int` | расстояние в byte между двумя соседними по вертикали пикселями на |
| `rgb_bit_depth` | `int` | количество bit для каждого значения r/g/b. Один из: 8, 10, 12, 16. |
| `y_ptr` | `@` | Указатель на выходной канал y. При yuv_bit_depth = 8 он должен указывать на буфер uint8_t, иначе — на буфер uint16_t. |
| `y_stride` | `int` | Расстояние в байтах между двумя соседними по вертикали пикселями канала y. При yuv_bit_depth > 8 оно должно быть кратно 2. |
| `u_ptr` | `@` | Указатель на выходной канал u. При yuv_bit_depth = 8 он должен указывать на буфер uint8_t, иначе — на буфер uint16_t. |
| `u_stride` | `int` | Расстояние в байтах между двумя соседними по вертикали пикселями канала u. При yuv_bit_depth > 8 оно должно быть кратно 2. |
| `v_ptr` | `@` | Указатель на выходной канал v. При yuv_bit_depth = 8 он должен указывать на буфер uint8_t, иначе — на буфер uint16_t. |
| `v_stride` | `int` | Расстояние в байтах между двумя соседними по вертикали пикселями канала v. При yuv_bit_depth > 8 оно должно быть кратно 2. |
| `yuv_bit_depth` | `int` | количество bit для каждого значения y/u/v. Один из: 8, 10, 12. |
| `width` | `int` | Ширина изображения в пикселях; 1-й параметр группы `width, height`. |
| `height` | `int` | Высота изображения в пикселях; 2-й параметр группы `width, height`. |
| `yuv_matrix` | `const: @SharpYuvConversionMatrix` | Матрица преобразования RGB в YUV. Значения матрицы обычно |

**Тип результата LMX:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvConvert ( const void * r_ptr , const void * g_ptr , const void * b_ptr , int rgb_step , int rgb_stride , int rgb_bit_depth , void * y_ptr , int y_stride , void * u_ptr , int u_stride , void * v_ptr , int v_stride , int yuv_bit_depth , int width , int height , const SharpYuvConversionMatrix * yuv_matrix )
```

**Нативный результат:** `int`.

**Форма вызова [`SharpYuvConvert`](../image.lm2#L68557):**

```lm2
image\libwebp\SharpYuvConvert(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_yuv_matrix)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразует RGB в YUV420 с использованием алгоритма понижающей дискретизации, который минимизирует артефакты, вызванные субдискретизацией цветности. Это медленнее, чем стандартная понижающая дискретизация (усреднение значений 4 UV ). Предполагается, что изображение будет подвергнуто повышению дискретизации с использованием билинейного фильтра.

Если вместо этого используется ближайший сосед, изображение с повышенным разрешением может выглядеть хуже, чем при стандартном понижении разрешения. r_ptr, g_ptr, b_ptr:  pointer на исходные каналы r, g и b. Должен указывать на buffer uint8_t, если rgb_bit_depth — это 8, или на buffer uint16_t в противном случае. каналы r, g и b. Если rgb_bit_depth > 8, оно должно быть кратно 2. каналы r, g и b.

Если rgb_bit_depth > 8, оно должно быть кратно 2. Примечание. Входной bit 16 усекается до bit 14 перед преобразованием в yuv. y_ptr, u_ptr, v_ptr: pointer на каналы назначения y, u и v.

Должен указывать на buffer uint8_t, если yuv_bit_depth — это 8, или на buffer uint16_t в противном случае. y_stride, u_stride, v_stride: Расстояние в byte между двумя соседними по вертикали пикселями в каналах y, u и v. Если yuv_bit_depth > 8, , они должны быть кратны 2. ширина, высота: ширина и высота изображения в пикселях зависят от входного rgb_bit_depth. Эта function вызывает SharpYuvConvertWithOptions с function передачи по умолчанию kSharpYuvTransferFunctionSrgb.

</details>

**Реализация C:** [sharpyuv.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=ru#line-482)

Источник: [sharpyuv.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-113) · [Адаптер LMX: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68514) · [sharpyuv.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-141) · [Адаптер LMX: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68514) · [sharpyuv.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-119) · [Адаптер LMX: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68514) · [sharpyuv.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-136) · [Адаптер LMX: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68514) · [sharpyuv.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-130) · [Адаптер LMX: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68514) · [sharpyuv.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68514)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a3f16b6895972261"></a>
## `SharpYuvConvertWithOptions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r_ptr` | `const: @` | Входные отсчёты красного канала в 8- либо 16-битных элементах согласно rgb_bit_depth. † |
| `g_ptr` | `const: @` | Входные отсчёты зелёного канала в 8- либо 16-битных элементах согласно rgb_bit_depth. † |
| `b_ptr` | `const: @` | Входные отсчёты синего канала в 8- либо 16-битных элементах согласно rgb_bit_depth. † |
| `rgb_step` | `int` | Расстояние в байтах между соседними по горизонтали входными пикселями каждого RGB-канала. † |
| `rgb_stride` | `int` | Расстояние в байтах между последовательными входными строками каждого RGB-канала. † |
| `rgb_bit_depth` | `int` | Разрядность входной RGB-компоненты: 8, 10, 12 либо 16 бит. † |
| `y_ptr` | `@` | Выходные отсчёты яркости, хранимые согласно yuv_bit_depth. † |
| `y_stride` | `int` | Расстояние в байтах между строками выходной плоскости яркости. † |
| `u_ptr` | `@` | Выходные отсчёты цветности U, хранимые согласно yuv_bit_depth. † |
| `u_stride` | `int` | Расстояние в байтах между строками выходной плоскости цветности U. † |
| `v_ptr` | `@` | Выходные отсчёты цветности V, хранимые согласно yuv_bit_depth. † |
| `v_stride` | `int` | Расстояние в байтах между строками выходной плоскости цветности V. † |
| `yuv_bit_depth` | `int` | Разрядность выходной YUV-компоненты: 8, 10 либо 12 бит. † |
| `width` | `int` | Ширина изображения в пикселях до прореживания цветности. † |
| `height` | `int` | Высота изображения в пикселях до прореживания цветности. † |
| `options` | `const: @SharpYuvOptions` | Настройки преобразования, выбирающие матрицу RGB в YUV и передаточную функцию. † |

**Тип результата LMX:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvConvertWithOptions ( const void * r_ptr , const void * g_ptr , const void * b_ptr , int rgb_step , int rgb_stride , int rgb_bit_depth , void * y_ptr , int y_stride , void * u_ptr , int u_stride , void * v_ptr , int v_stride , int yuv_bit_depth , int width , int height , const SharpYuvOptions * options )
```

**Нативный результат:** `int`.

**Форма вызова [`SharpYuvConvertWithOptions`](../image.lm2#L68593):**

```lm2
image\libwebp\SharpYuvConvertWithOptions(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_options)
```

**Реализация C:** [sharpyuv.c:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=ru#line-510)

Источник: [sharpyuv.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-168) · [Адаптер LMX: image.lm2:68562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68562)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_5306b2a0a522c21d"></a>
## `SharpYuvGetConversionMatrix`

Возвращает pointer на матрицу для одного из предопределенных цветовых пространств.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matrix_type` | `SharpYuvMatrixType` | Идентификатор выбираемой предопределённой матрицы цветового пространства YUV. † |

**Тип результата LMX:** `const: @SharpYuvConversionMatrix`.

```c
SHARPYUV_EXTERN const SharpYuvConversionMatrix * SharpYuvGetConversionMatrix ( SharpYuvMatrixType matrix_type )
```

**Нативный результат:** `const SharpYuvConversionMatrix *`.

**Форма вызова [`SharpYuvGetConversionMatrix`](../image.lm2#L67506):**

```lm2
image\libwebp\SharpYuvGetConversionMatrix(input_matrix_type)
```

<a id="worked-capi_5306b2a0a522c21d"></a>
**Пример на LMX · `SharpYuvGetConversionMatrix`**

Сохраним адрес, возвращённый `SharpYuvGetConversionMatrix`, и проверим его перед обращением к данным.

```lm2
const: @image\libwebp\SharpYuvConversionMatrix: address := image\libwebp\SharpYuvGetConversionMatrix(matrix_type)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [sharpyuv_csp.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=ru#line-99)

Источник: [sharpyuv_csp.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=ru#line-57) · [Адаптер LMX: image.lm2:67500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67500) · [sharpyuv_csp.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=ru#line-58) · [Адаптер LMX: image.lm2:67500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67500)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_923c374bd2f7b612"></a>
## `SharpYuvGetVersion`

Возвращает номер версии библиотеки, упакованный в шестнадцатеричном формате. См. SHARPYUV_VERSION.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvGetVersion ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`SharpYuvGetVersion`](../image.lm2#L69770):**

```lm2
image\libwebp\SharpYuvGetVersion()
```

**Реализация C:** [sharpyuv.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=ru#line-29)

Источник: [sharpyuv.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-64) · [Адаптер LMX: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764) · [sharpyuv.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-66) · [Адаптер LMX: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_59aa25eea6cdbcaa"></a>
## `SharpYuvOptionsInit`

Всегда следует вызывать для инициализации новой structure SharpYuvOptions перед изменением. Перед использованием object 'options' необходимо, чтобы функция SharpYuvOptionsInit() завершилась успешно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `yuv_matrix` | `const: @SharpYuvConversionMatrix` | Матрица коэффициентов RGB в YUV, сохраняемая в настройках преобразования. † |
| `options` | `@SharpYuvOptions` | Объект настроек, инициализируемый матрицей и передаточной функцией по умолчанию. † |

**Тип результата LMX:** `int`.

```c
static SHARPYUV_INLINE int SharpYuvOptionsInit ( const SharpYuvConversionMatrix * yuv_matrix , SharpYuvOptions * options )
```

**Нативный результат:** `SHARPYUV_INLINE int`.

**Форма вызова [`SharpYuvOptionsInit`](../image.lm2#L69212):**

```lm2
image\libwebp\SharpYuvOptionsInit(input_yuv_matrix input_options)
```

**Реализация в заголовке:** [sharpyuv.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-163) · [Адаптер LMX: image.lm2:69201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69201)

Источник: [sharpyuv.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-160) · [Адаптер LMX: image.lm2:69201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69201) · [sharpyuv.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-163) · [Адаптер LMX: image.lm2:69201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69201)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ec3ae1364141ef06"></a>
## `SharpYuvOptionsInitInternal`

Внутренняя, с проверкой версии, точка входа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @SharpYuvConversionMatrix` | Матрица коэффициентов RGB в YUV, сохраняемая в настройках преобразования. † |
| `arg2` | `@SharpYuvOptions` | Объект настроек, инициализируемый матрицей и передаточной функцией по умолчанию. † |
| `arg3` | `int` | Версия ABI вызывающего кода для проверки совместимости с подключённой библиотекой SharpYuv. † |

**Тип результата LMX:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvOptionsInitInternal ( const SharpYuvConversionMatrix * , SharpYuvOptions * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`SharpYuvOptionsInitInternal`](../image.lm2#L69228):**

```lm2
image\libwebp\SharpYuvOptionsInitInternal(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [sharpyuv.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=ru#line-495)

Источник: [sharpyuv.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-156) · [Адаптер LMX: image.lm2:69217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69217) · [sharpyuv.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-157) · [Адаптер LMX: image.lm2:69217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69217) · [sharpyuv.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=ru#line-495)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_66075bf45dd6b172"></a>
## `WebPAnimDecoderDelete`

Удаляет object WebPAnimDecoder. parameter: dec - instance декодера (вход/выход), который необходимо удалить.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@WebPAnimDecoder` | [in,out] Decoder instance, который требуется удалить. |

```c
WEBP_EXTERN void WebPAnimDecoderDelete ( WebPAnimDecoder * dec )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPAnimDecoderDelete`](../image.lm2#L69826):**

```lm2
image\libwebp\WebPAnimDecoderDelete(input_dec)
```

**Реализация C:** [anim_decode.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-473)

Источник: [demux.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-360) · [Адаптер LMX: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69821) · [demux.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-363) · [Адаптер LMX: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69821) · [demux.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-362) · [Адаптер LMX: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69821)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_18d57f56c95fea96"></a>
## `WebPAnimDecoderGetDemuxer`

Возьмите внутренний object демультиплексора. Получение object демультиплексора может быть полезно, если вы хотите использовать операции, доступные только через демультиплексор; например чтобы получить метаданные XMP/EXIF/ICC . Возвращенный object демультиплексора принадлежит 'dec' и действителен только до следующего вызова WebPAnimDecoderDelete().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @WebPAnimDecoder` | [in] Decoder instance, из которого извлекается demuxer object. |

**Тип результата LMX:** `@WEBP_NODISCARD_const_WebPDemuxer`.

```c
WEBP_NODISCARD WEBP_EXTERN const WebPDemuxer * WebPAnimDecoderGetDemuxer ( const WebPAnimDecoder * dec )
```

**Нативный результат:** `WEBP_NODISCARD const WebPDemuxer *`.

**Форма вызова [`WebPAnimDecoderGetDemuxer`](../image.lm2#L70153):**

```lm2
image\libwebp\WebPAnimDecoderGetDemuxer(input_dec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter:
dec — instance декодера (in), из которого должен быть получен object демультиплексора.

</details>

**Реализация C:** [anim_decode.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-468)

Источник: [demux.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-349) · [Адаптер LMX: image.lm2:70145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70145) · [demux.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-357) · [Адаптер LMX: image.lm2:70145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70145) · [demux.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-356) · [Адаптер LMX: image.lm2:70145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70145)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_02dde58c9e069586"></a>
## `WebPAnimDecoderGetInfo`

Получите глобальную информацию об анимации. parameter: dec - instance декодера (in), из которого нужно получить информацию. info — глобальная информация (out), полученная из анимации.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @WebPAnimDecoder` | [in] Decoder instance, сведения о котором запрашиваются. |
| `info` | `@WebPAnimInfo` | [out] Общие сведения об animation. |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderGetInfo ( const WebPAnimDecoder * dec , WebPAnimInfo * info )
```

**Результат:** Правда об успехе.

**Форма вызова [`WebPAnimDecoderGetInfo`](../image.lm2#L69243):**

```lm2
image\libwebp\WebPAnimDecoderGetInfo(input_dec input_info)
```

<a id="worked-capi_02dde58c9e069586"></a>
**Пример на LMX · `WebPAnimDecoderGetInfo`**

Соберём входные данные для `WebPAnimDecoderGetInfo` в одном описании метода.

```lm2
ReadWebPAnimDecoderGetInfo:
    const: @image\libwebp\WebPAnimDecoder: dec
    @image\libwebp\WebPAnimInfo: info
    return: image\libwebp\WEBP_NODISCARD_int
    run:
        return: image\libwebp\WebPAnimDecoderGetInfo(dec info)
```

При вызове `run` получим значение типа `WEBP_NODISCARD_int`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [anim_decode.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-153)

Источник: [demux.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-307) · [Адаптер LMX: image.lm2:69233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69233) · [demux.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-313) · [Адаптер LMX: image.lm2:69233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69233) · [demux.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-309) · [Адаптер LMX: image.lm2:69233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69233) · [demux.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-310) · [Адаптер LMX: image.lm2:69233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69233)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_13a135dceeaaa027"></a>
## `WebPAnimDecoderGetNext`

Получите следующий frame из 'dec' на основе parameter, предоставленных WebPAnimDecoderNew(). Это будет полностью реконструированный холст размера canvas_width * 4 * canvas_height, а не только подпрямоугольник frame. Возвращенный buffer 'buf' действителен только до следующего вызова WebPAnimDecoderGetNext(), WebPAnimDecoderReset() или WebPAnimDecoderDelete(). parameter: dec - instance декодера (вход/выход), из которого должен быть получен следующий frame. buf — декодированный frame (out). timestamp — (out) timestamp frame в миллисекундах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@WebPAnimDecoder` | [in,out] Decoder instance, из которого извлекается следующий frame. |
| `buf` | `@@uint8_t` | [out] Decoded frame. |
| `timestamp` | `@int` | [out] Timestamp frame, в миллисекундах. |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderGetNext ( WebPAnimDecoder * dec , uint8_t * * buf , int * timestamp )
```

**Результат:** Ложь, если какой-либо из argument равен NULL, или если произошла ошибка синтаксического анализа или декодирования, или если frame больше нет. В противном случае возвращает true.

**Форма вызова [`WebPAnimDecoderGetNext`](../image.lm2#L68661):**

```lm2
image\libwebp\WebPAnimDecoderGetNext(input_dec input_buf input_timestamp)
```

**Реализация C:** [anim_decode.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-331)

Источник: [demux.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-316) · [Адаптер LMX: image.lm2:68646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68646) · [demux.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-328) · [Адаптер LMX: image.lm2:68646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68646) · [demux.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-323) · [Адаптер LMX: image.lm2:68646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68646) · [demux.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-322) · [Адаптер LMX: image.lm2:68646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68646) · [demux.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-324) · [Адаптер LMX: image.lm2:68646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68646)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_dfcac8f66bb386c1"></a>
## `WebPAnimDecoderHasMoreFrames`

Проверьте, осталось ли еще frame для декодирования. parameter: dec - instance декодера (in), который необходимо проверить.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @WebPAnimDecoder` | [in] Decoder instance для проверки. |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderHasMoreFrames ( const WebPAnimDecoder * dec )
```

**Результат:** Верно, если 'dec' не является NULL и некоторые frame еще не декодированы.
В противном случае возвращает ложь.

**Форма вызова [`WebPAnimDecoderHasMoreFrames`](../image.lm2#L70141):**

```lm2
image\libwebp\WebPAnimDecoderHasMoreFrames(input_dec)
```

<a id="worked-capi_dfcac8f66bb386c1"></a>
**Пример на LMX · `WebPAnimDecoderHasMoreFrames`**

Соберём входные данные для `WebPAnimDecoderHasMoreFrames` в одном описании метода.

```lm2
ReadWebPAnimDecoderHasMoreFrames:
    const: @image\libwebp\WebPAnimDecoder: dec
    return: image\libwebp\WEBP_NODISCARD_int
    run:
        return: image\libwebp\WebPAnimDecoderHasMoreFrames(dec)
```

При вызове `run` получим значение типа `WEBP_NODISCARD_int`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [anim_decode.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-453)

Источник: [demux.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-332) · [Адаптер LMX: image.lm2:70134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70134) · [demux.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-338) · [Адаптер LMX: image.lm2:70134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70134) · [demux.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-334) · [Адаптер LMX: image.lm2:70134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70134)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_95db820e57ddacec"></a>
## `WebPAnimDecoderNew`

Создает и инициализирует object WebPAnimDecoder. parameter: битовый поток webp_data - (in) WebP. Это должно оставаться неизменным в течение всего срока существования выходного object WebPAnimDecoder. dec_options - (in) parameter декодирования. Можно передать NULL, чтобы выбрать разумные значения по умолчанию (в частности, будет выбран цветовой режим MODE_RGBA).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `webp_data` | `const: @WebPData` | [in] WebP bitstream; должен оставаться неизменным всё время жизни созданного WebPAnimDecoder. |
| `dec_options` | `const: @WebPAnimDecoderOptions` | [in] Decoding options; NULL выбирает defaults, в частности color mode MODE_RGBA. |

**Тип результата LMX:** `@WEBP_NODISCARD_WEBP_INLINE_WebPAnimDecoder`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPAnimDecoder * WebPAnimDecoderNew ( const WebPData * webp_data , const WebPAnimDecoderOptions * dec_options )
```

**Результат:** pointer на вновь созданный object WebPAnimDecoder или NULL в случае ошибки синтаксического анализа, недопустимой опции или ошибки memory.

**Форма вызова [`WebPAnimDecoderNew`](../image.lm2#L69376):**

```lm2
image\libwebp\WebPAnimDecoderNew(input_webp_data input_dec_options)
```

**Реализация в заголовке:** [demux.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-291) · [Адаптер LMX: image.lm2:69362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69362)

Источник: [demux.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-281) · [Адаптер LMX: image.lm2:69362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69362) · [demux.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-291) · [Адаптер LMX: image.lm2:69362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69362) · [demux.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-285) · [Адаптер LMX: image.lm2:69362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69362) · [demux.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-283) · [Адаптер LMX: image.lm2:69362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69362)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e22a86c2433a1f0e"></a>
## `WebPAnimDecoderNewInternal`

Внутренняя точка входа с проверкой версии.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @WebPData` | Описание байтового буфера WebP с данными и длиной. † |
| `arg2` | `const: @WebPAnimDecoderOptions` | Настройки декодера анимации, включая выходной цветовой режим и использование потоков. † |
| `arg3` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WebPAnimDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPAnimDecoder * WebPAnimDecoderNewInternal ( const WebPData * , const WebPAnimDecoderOptions * , int )
```

**Нативный результат:** `WEBP_NODISCARD WebPAnimDecoder *`.

**Форма вызова [`WebPAnimDecoderNewInternal`](../image.lm2#L69392):**

```lm2
image\libwebp\WebPAnimDecoderNewInternal(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [anim_decode.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-99)

Источник: [demux.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-277) · [Адаптер LMX: image.lm2:69381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69381) · [demux.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-278) · [Адаптер LMX: image.lm2:69381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69381) · [anim_decode.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-99)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_942e9c1c9740dc84"></a>
## `WebPAnimDecoderOptionsInit`

Всегда следует вызывать для инициализации новой structure WebPAnimDecoderOptions перед изменением. Возвращает false в случае несоответствия версий. Прежде чем использовать object 'dec_options', WebPAnimDecoderOptionsInit() должен завершиться успешно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec_options` | `@WebPAnimDecoderOptions` | Настройки декодера анимации, включая выходной цветовой режим и использование потоков. † |

**Тип результата LMX:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPAnimDecoderOptionsInit ( WebPAnimDecoderOptions * dec_options )
```

**Нативный результат:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова [`WebPAnimDecoderOptionsInit`](../image.lm2#L69848):**

```lm2
image\libwebp\WebPAnimDecoderOptionsInit(input_dec_options)
```

**Реализация в заголовке:** [demux.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-271) · [Адаптер LMX: image.lm2:69839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69839)

Источник: [demux.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-267) · [Адаптер LMX: image.lm2:69839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69839) · [demux.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-271) · [Адаптер LMX: image.lm2:69839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69839)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_30b8d87f1888b07c"></a>
## `WebPAnimDecoderOptionsInitInternal`

Внутренняя точка входа с проверкой версии.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@WebPAnimDecoderOptions` | Настройки декодера анимации, включая выходной цветовой режим и использование потоков. † |
| `arg2` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderOptionsInitInternal ( WebPAnimDecoderOptions * , int )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPAnimDecoderOptionsInitInternal`](../image.lm2#L68641):**

```lm2
image\libwebp\WebPAnimDecoderOptionsInitInternal(input_arg1 input_arg2)
```

**Реализация C:** [anim_decode.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-64)

Источник: [demux.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-263) · [Адаптер LMX: image.lm2:68632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68632) · [demux.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-264) · [Адаптер LMX: image.lm2:68632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68632) · [anim_decode.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-64)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_98afffb434fd0f73"></a>
## `WebPAnimDecoderReset`

Сбрасывает object WebPAnimDecoder, чтобы следующий вызов WebPAnimDecoderGetNext() перезапустил декодирование с 1-го frame. Это будет полезно, когда все frame необходимо декодировать несколько раз (например, info.loop_count раз) без разрушения и воссоздания object 'dec'. parameter: dec - instance декодера (вход/выход), который необходимо сбросить.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@WebPAnimDecoder` | [in,out] Decoder instance, state которого требуется сбросить. |

```c
WEBP_EXTERN void WebPAnimDecoderReset ( WebPAnimDecoder * dec )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPAnimDecoderReset`](../image.lm2#L69834):**

```lm2
image\libwebp\WebPAnimDecoderReset(input_dec)
```

**Реализация C:** [anim_decode.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-458)

Источник: [demux.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-341) · [Адаптер LMX: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69821) · [demux.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-347) · [Адаптер LMX: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69821) · [demux.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-346) · [Адаптер LMX: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69821)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8ac153563341d092"></a>
## `WebPAnimEncoderAdd`

Оптимизируйте данный frame для WebP, закодируйте его и добавьте в object WebPAnimEncoder. Последний вызов 'WebPAnimEncoderAdd' должен иметь значение Frame = NULL, что указывает на то, что больше фреймы добавляться не будут. Этот вызов также используется для определения продолжительности последнего frame. parameter: enc - (входной/выходной) object, к которому должен быть добавлен frame. frame - (входящие/исходящие) данные frame в format ARGB или YUV(A).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | [in,out] Object, к которому добавляется frame. |
| `frame` | `@struct_WebPPicture` | [in,out] Frame data в ARGB или YUV(A). YUV(A) преобразуется в ARGB с небольшой потерей точности. |
| `timestamp_ms` | `int` | [in] Timestamp frame, в миллисекундах. Duration равна разности timestamps следующего и текущего frames, поэтому timestamps должны идти по неубыванию. |
| `config` | `const: @struct_WebPConfig` | [in] Encoding options; NULL выбирает defaults. |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimEncoderAdd ( WebPAnimEncoder * enc , struct WebPPicture * frame , int timestamp_ms , const struct WebPConfig * config )
```

**Результат:** В случае ошибки возвращается false, и frame->error_code устанавливается соответствующим образом.
В противном случае возвращает true.

**Форма вызова [`WebPAnimEncoderAdd`](../image.lm2#L68755):**

```lm2
image\libwebp\WebPAnimEncoderAdd(input_enc input_frame input_timestamp_ms input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Оптимизируйте данный frame для WebP, закодируйте его и добавьте в object WebPAnimEncoder. Последний вызов 'WebPAnimEncoderAdd' должен иметь значение Frame = NULL, что указывает на то, что больше фреймы добавляться не будут. Этот вызов также используется для определения продолжительности последнего frame. parameter: enc - (входной/выходной) object, к которому должен быть добавлен frame. frame - (входящие/исходящие) данные frame в format ARGB или YUV(A).

Если он имеет format YUV(A), он будет преобразован в ARGB, что приведет к небольшой потере. timestamp_ms - (in) timestamp этого frame в миллисекундах. Продолжительность frame будет рассчитываться как "timestamp of next frame - timestamp of this frame". Следовательно, timestamp должны быть в неубывающем порядке. config — parameter кодировки (in); можно передать NULL, чтобы выбрать разумные значения по умолчанию.

</details>

**Реализация C:** [anim_encode.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1340)

Источник: [mux.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68737) · [mux.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-503) · [Адаптер LMX: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68737) · [mux.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-498) · [Адаптер LMX: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68737) · [mux.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68737) · [mux.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68737) · [mux.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-494) · [Адаптер LMX: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68737)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_331ec3ec049d6de6"></a>
## `WebPAnimEncoderAssemble`

Соберите все добавленные frame в битовый поток WebP. Этому вызову должен предшествовать вызов 'WebPAnimEncoderAdd' с фреймом = NULL; в противном случае продолжительность последнего frame будет оценена внутренне. parameter: enc - (входной/выходной) object, из которого собираются frame. webp_data - (out)  сгенерировал битовый поток WebP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | [in,out] Object, из которого собираются frames. |
| `webp_data` | `@WebPData` | [out] Сформированный WebP bitstream. |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimEncoderAssemble ( WebPAnimEncoder * enc , WebPData * webp_data )
```

**Результат:** Правда об успехе.

**Форма вызова [`WebPAnimEncoderAssemble`](../image.lm2#L68732):**

```lm2
image\libwebp\WebPAnimEncoderAssemble(input_enc input_webp_data)
```

**Реализация C:** [anim_encode.c:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1532)

Источник: [mux.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-507) · [Адаптер LMX: image.lm2:68720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68720) · [mux.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:68720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68720) · [mux.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-512) · [Адаптер LMX: image.lm2:68720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68720) · [mux.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-513) · [Адаптер LMX: image.lm2:68720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68720)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_77e7f4934113d429"></a>
## `WebPAnimEncoderDelete`

Удаляет object WebPAnimEncoder. parameter: enc - (входной/выходной) object, который необходимо удалить.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | [in,out] Object, который требуется удалить. |

```c
WEBP_EXTERN void WebPAnimEncoderDelete ( WebPAnimEncoder * enc )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPAnimEncoderDelete`](../image.lm2#L69872):**

```lm2
image\libwebp\WebPAnimEncoderDelete(input_enc)
```

**Реализация C:** [anim_encode.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-321)

Источник: [mux.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-529) · [Адаптер LMX: image.lm2:69867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69867) · [mux.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:69867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69867) · [mux.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:69867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69867)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_dc7c09c5d15e6571"></a>
## `WebPAnimEncoderDeleteChunk`

Удаляет чанк с заданным 'fourcc' из object enc. parameter: enc - object (входной/выходной), из которого необходимо удалить чанк. fourcc - (in) array символов, содержащий Fourcc чанка; например, "ICCP", "XMP ", "EXIF", и т. д.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | [in,out] Object, из которого удаляется chunk. |
| `fourcc` | `const: @[]char` | [in] Character array с FOURCC chunk, например ICCP, XMP или EXIF. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderDeleteChunk ( WebPAnimEncoder * enc , const char fourcc [ 4 ] )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если enc или fourcc — это NULL.
WEBP_MUX_NOT_FOUND - , если enc не содержит чанка с заданным fourcc.
WEBP_MUX_OK - об успехе.

**Форма вызова [`WebPAnimEncoderDeleteChunk`](../image.lm2#L68693):**

```lm2
image\libwebp\WebPAnimEncoderDeleteChunk(input_enc input_fourcc)
```

**Реализация C:** [anim_encode.c:1608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1608)

Источник: [mux.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-573) · [Адаптер LMX: image.lm2:68680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68680) · [mux.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-582) · [Адаптер LMX: image.lm2:68680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68680) · [mux.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-575) · [Адаптер LMX: image.lm2:68680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68680) · [mux.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-576) · [Адаптер LMX: image.lm2:68680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68680)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_47df5d34aefabc8f"></a>
## `WebPAnimEncoderGetChunk`

Получает ссылку на данные чанка с идентификатором 'fourcc' в object enc. Вызывающая сторона не должна освобождать возвращенные данные. parameter: enc — object (in), из которого должны быть извлечены данные чанка; fourcc — (in) array символов, содержащий Fourcc чанка; например, "ICCP", "XMP ", "EXIF", и т. д. chunk_data - (out)  вернул данные фрагмента

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `const: @WebPAnimEncoder` | [in] Object, из которого извлекаются chunk data. |
| `fourcc` | `const: @[]char` | [in] Character array с FOURCC chunk, например ICCP, XMP или EXIF. |
| `chunk_data` | `@WebPData` | [out] Возвращаемые chunk data. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderGetChunk ( const WebPAnimEncoder * enc , const char fourcc [ 4 ] , WebPData * chunk_data )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если enc, fourcc или chunk_data — это NULL.
WEBP_MUX_NOT_FOUND - , если enc не содержит чанка с заданным идентификатором.
WEBP_MUX_OK - об успехе.

**Форма вызова [`WebPAnimEncoderGetChunk`](../image.lm2#L69264):**

```lm2
image\libwebp\WebPAnimEncoderGetChunk(input_enc input_fourcc input_chunk_data)
```

**Реализация C:** [anim_encode.c:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1602)

Источник: [mux.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:69248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69248) · [mux.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-570) · [Адаптер LMX: image.lm2:69248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69248) · [mux.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-565) · [Адаптер LMX: image.lm2:69248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69248) · [mux.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-562) · [Адаптер LMX: image.lm2:69248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69248) · [mux.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-563) · [Адаптер LMX: image.lm2:69248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69248)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_32e7b163ed690ccb"></a>
## `WebPAnimEncoderGetError`

Получите string ошибки, соответствующую самому последнему вызову, используя 'enc'. Возвращенная string принадлежит 'enc' и действительна только до следующего вызова WebPAnimEncoderAdd(), WebPAnimEncoderAssemble() или WebPAnimEncoderDelete(). parameter: enc - object (вход/выход), из которого должна быть получена string ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | [in,out] Object, из которого извлекается error string. |

**Тип результата LMX:** `const: @char`.

```c
WEBP_EXTERN const char * WebPAnimEncoderGetError ( WebPAnimEncoder * enc )
```

**Результат:** NULL, если 'enc' равен NULL. В противном случае возвращается string ошибки, если при последнем вызове 'enc' произошла ошибка, или пустая string, если последний вызов был успешным.

**Форма вызова [`WebPAnimEncoderGetError`](../image.lm2#L69863):**

```lm2
image\libwebp\WebPAnimEncoderGetError(input_enc)
```

<a id="worked-capi_32e7b163ed690ccb"></a>
**Пример на LMX · `WebPAnimEncoderGetError`**

Сохраним адрес, возвращённый `WebPAnimEncoderGetError`, и проверим его перед обращением к данным.

```lm2
const: @char: address := image\libwebp\WebPAnimEncoderGetError(enc)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [anim_encode.c:1590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1590)

Источник: [mux.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-519) · [Адаптер LMX: image.lm2:69853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69853) · [mux.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-527) · [Адаптер LMX: image.lm2:69853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69853) · [mux.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:69853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69853)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_eddeea7843a4610a"></a>
## `WebPAnimEncoderNew`

Создает и инициализирует object WebPAnimEncoder. parameter: ширина/высота - ширина холста (in) и высота анимации. enc_options - (in) parameter кодирования; можно передать NULL, чтобы выбрать разумные значения по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |
| `enc_options` | `const: @WebPAnimEncoderOptions` | [in] Encoding options; NULL выбирает defaults. |

**Тип результата LMX:** `@WebPAnimEncoder`.

```c
static WEBP_INLINE WebPAnimEncoder * WebPAnimEncoderNew ( int width , int height , const WebPAnimEncoderOptions * enc_options )
```

**Результат:** pointer на вновь созданный object WebPAnimEncoder.
Или NULL в случае ошибки memory.

**Форма вызова [`WebPAnimEncoderNew`](../image.lm2#L68610):**

```lm2
image\libwebp\WebPAnimEncoderNew(input_width input_height input_enc_options)
```

**Реализация в заголовке:** [mux.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:68598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68598)

Источник: [mux.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:68598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68598) · [mux.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:68598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68598) · [mux.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:68598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68598)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d730e3cbc79234f2"></a>
## `WebPAnimEncoderNewInternal`

Внутренняя точка входа с проверкой версии.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Ширина изображения WebP. † |
| `arg2` | `int` | Высота изображения WebP. † |
| `arg3` | `const: @WebPAnimEncoderOptions` | Настройки кодера анимации, управляющие повтором, ключевыми кадрами, сжатием и сообщениями. † |
| `arg4` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `@WebPAnimEncoder`.

```c
WEBP_EXTERN WebPAnimEncoder * WebPAnimEncoderNewInternal ( int , int , const WebPAnimEncoderOptions * , int )
```

**Нативный результат:** `WebPAnimEncoder *`.

**Форма вызова [`WebPAnimEncoderNewInternal`](../image.lm2#L68627):**

```lm2
image\libwebp\WebPAnimEncoderNewInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [anim_encode.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-240)

Источник: [mux.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-467) · [Адаптер LMX: image.lm2:68615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68615) · [mux.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-468) · [Адаптер LMX: image.lm2:68615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68615) · [anim_encode.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-240)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_1f31a2390d092af0"></a>
## `WebPAnimEncoderOptionsInit`

Всегда следует вызывать для инициализации новой structure WebPAnimEncoderOptions перед изменением. Возвращает false в случае несоответствия версий. Прежде чем использовать object 'enc_options', WebPAnimEncoderOptionsInit() должен завершиться успешно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc_options` | `@WebPAnimEncoderOptions` | Настройки кодера анимации, управляющие повтором, ключевыми кадрами, сжатием и сообщениями. † |

**Тип результата LMX:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPAnimEncoderOptionsInit ( WebPAnimEncoderOptions * enc_options )
```

**Нативный результат:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова [`WebPAnimEncoderOptionsInit`](../image.lm2#L69886):**

```lm2
image\libwebp\WebPAnimEncoderOptionsInit(input_enc_options)
```

**Реализация в заголовке:** [mux.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-462) · [Адаптер LMX: image.lm2:69877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69877)

Источник: [mux.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:69877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69877) · [mux.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-462) · [Адаптер LMX: image.lm2:69877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69877)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a11af4e57cb8981c"></a>
## `WebPAnimEncoderOptionsInitInternal`

Внутренняя точка входа с проверкой версии.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@WebPAnimEncoderOptions` | Настройки кодера анимации, управляющие повтором, ключевыми кадрами, сжатием и сообщениями. † |
| `arg2` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `int`.

```c
WEBP_EXTERN int WebPAnimEncoderOptionsInitInternal ( WebPAnimEncoderOptions * , int )
```

**Нативный результат:** `int`.

**Форма вызова [`WebPAnimEncoderOptionsInitInternal`](../image.lm2#L68675):**

```lm2
image\libwebp\WebPAnimEncoderOptionsInitInternal(input_arg1 input_arg2)
```

**Реализация C:** [anim_encode.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-186)

Источник: [mux.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-454) · [Адаптер LMX: image.lm2:68666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68666) · [mux.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:68666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68666) · [anim_encode.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-186)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_19887ada13b0669f"></a>
## `WebPAnimEncoderSetChunk`

------------------------------------------------------------------------------ Фрагменты, не являющиеся изображениями.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | [in,out] Object, к которому добавляется chunk. |
| `fourcc` | `const: @[]char` | [in] Character array с FOURCC указанного chunk, например ICCP, XMP или EXIF. |
| `chunk_data` | `const: @WebPData` | [in] Chunk data, которые требуется добавить. |
| `copy_data` | `int` | [in] Copy flag: 1 копирует данные в enc object, 0 сохраняет reference. Без копирования данные должны существовать до WebPAnimEncoderAssemble(). |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderSetChunk ( WebPAnimEncoder * enc , const char fourcc [ 4 ] , const WebPData * chunk_data , int copy_data )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если enc, fourcc или chunk_data — это ошибка распределения memory NULL.
WEBP_MUX_MEMORY_ERROR - on.
WEBP_MUX_OK - об успехе.

**Форма вызова [`WebPAnimEncoderSetChunk`](../image.lm2#L68715):**

```lm2
image\libwebp\WebPAnimEncoderSetChunk(input_enc input_fourcc input_chunk_data input_copy_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Через API фрагментов следует управлять только фрагментами, не связанными с изображениями.
(Часки, связанные с изображением: "ANMF", "VP8 ", "VP8L"  и "ALPH").

Добавляет чанк с идентификатором 'fourcc' и данными 'chunk_data' в object enc.
Любой существующий фрагмент(ы) с таким же идентификатором будет удален.
parameter:
enc - object (входной/выходной), к которому должен быть добавлен чанк fourcc - (in) array символов, содержащий fourcc данного чанка; например, "ICCP", "XMP ", "EXIF", и т. д.
chunk_data - (in)  данные фрагмента, которые необходимо добавить.
Значение copy_data - (in)  1 указывает, что данные WILL будут скопированы в object enc, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPAnimEncoderAssemble().

</details>

**Реализация C:** [anim_encode.c:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1595)

Источник: [mux.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-534) · [Адаптер LMX: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68698) · [mux.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-555) · [Адаптер LMX: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68698) · [mux.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-546) · [Адаптер LMX: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68698) · [mux.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-547) · [Адаптер LMX: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68698) · [mux.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-543) · [Адаптер LMX: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68698) · [mux.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-544) · [Адаптер LMX: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68698)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_9f8553d3d6c17151"></a>
## `WebPBlendAlpha`

Удалите информацию о прозрачности (если она присутствует), смешав цвет с цветом фона 'background_rgb' (указанным как 24-битный триплет RGB). После этого вызова все альфа-значения сбрасываются на 0xff.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `background_rgb` | `uint32_t` | Цвет фона, упакованный в 24-битную тройку RGB, для смешивания прозрачных пикселей. † |

```c
WEBP_EXTERN void WebPBlendAlpha ( WebPPicture * picture , uint32_t background_rgb )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPBlendAlpha`](../image.lm2#L69183):**

```lm2
image\libwebp\WebPBlendAlpha(input_picture input_background_rgb)
```

<a id="worked-capi_9f8553d3d6c17151"></a>
**Пример на LMX · `WebPBlendAlpha`**

Посчитаем вызовы `WebPBlendAlpha` при обработке очередного элемента.

```lm2
if: hasItem
    image\libwebp\WebPBlendAlpha(picture background_rgb)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [picture_tools_enc.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=ru#line-198)

Источник: [encode.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:69174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69174) · [encode.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-536) · [Адаптер LMX: image.lm2:69174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69174)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0660ce97ef65a01f"></a>
## `WebPCleanupTransparentArea`

Вспомогательная function: учитывая плоскость ширины x высоты образцов RGBA или YUV(A), очищайте или сглаживайте образцы YUV или RGB в полностью прозрачной области, чтобы улучшить сжимаемость (хотя никаких гарантий нет).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |

```c
WEBP_EXTERN void WebPCleanupTransparentArea ( WebPPicture * picture )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPCleanupTransparentArea`](../image.lm2#L70121):**

```lm2
image\libwebp\WebPCleanupTransparentArea(input_picture)
```

**Реализация C:** [picture_tools_enc.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=ru#line-104)

Источник: [encode.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:70115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70115) · [encode.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-526) · [Адаптер LMX: image.lm2:70115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70115)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bcedf8aa6239e448"></a>
## `WebPConfigInit`

Всегда следует вызывать для инициализации новой structure WebPConfig перед изменением. Возвращает false в случае несоответствия версий. WebPConfigInit() должен завершиться успешно, прежде чем использовать object 'config'. Обратите внимание, что значения по умолчанию — без потерь = 0 и качество = 75.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `@WebPConfig` | Параметры кодирования WebP и настройки качества. † |

**Тип результата LMX:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPConfigInit ( WebPConfig * config )
```

**Нативный результат:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова [`WebPConfigInit`](../image.lm2#L69926):**

```lm2
image\libwebp\WebPConfigInit(input_config)
```

**Реализация в заголовке:** [encode.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:69918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69918)

Источник: [encode.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:69918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69918) · [encode.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:69918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69918)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_6ff3241037a0669c"></a>
## `WebPConfigInitInternal`

Внутренняя, с проверкой версии, точка входа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@WebPConfig` | Параметры кодирования WebP и настройки качества. † |
| `arg2` | `WebPPreset` | Пресет содержимого изображения для начальной настройки кодера. † |
| `arg3` | `float` | Начальный коэффициент качества кодирования для выбранного пресета. † |
| `arg4` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPConfigInitInternal ( WebPConfig * , WebPPreset , float , int )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPConfigInitInternal`](../image.lm2#L68789):**

```lm2
image\libwebp\WebPConfigInitInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

<details>
<summary>Подробности из документации библиотеки</summary>

------------------------------------------------------------------------------ WebPConfig
------------------------------------------------------------------------------

</details>

**Реализация C:** [config_enc.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=ru#line-27)

Источник: [config_enc.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=ru#line-23) · [encode.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-168) · [Адаптер LMX: image.lm2:68777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68777) · [encode.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-169) · [Адаптер LMX: image.lm2:68777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68777) · [config_enc.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=ru#line-27)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_282e1e9e6eda26bd"></a>
## `WebPConfigLosslessPreset`

Активируйте режим сжатия без потерь с желаемым уровнем эффективности между 0 (самое быстрое, самое низкое сжатие) и 9 (медленное, лучшее сжатие). Хорошим уровнем по умолчанию является '6', обеспечивающий справедливый компромисс между скоростью сжатия и конечным размером сжатого файла. Эта function перезапишет несколько field из конфигурации: 'method', 'quality'  и 'lossless'. Возвращает false в случае ошибки parameter.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `@WebPConfig` | Параметры кодирования WebP и настройки качества. † |
| `level` | `int` | Уровень затрат сжатия без потерь: от 0 для самого быстрого кодирования до 9 для наибольшего сжатия. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPConfigLosslessPreset ( WebPConfig * config , int level )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPConfigLosslessPreset`](../image.lm2#L68805):**

```lm2
image\libwebp\WebPConfigLosslessPreset(input_config input_level)
```

**Реализация C:** [config_enc.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=ru#line-148)

Источник: [encode.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-192) · [Адаптер LMX: image.lm2:68794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68794) · [encode.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-198) · [Адаптер LMX: image.lm2:68794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68794)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3645636bbc685ea3"></a>
## `WebPConfigPreset`

Эта function инициализирует конфигурацию в соответствии с заранее определенным набором parameter (обозначаемых 'preset') и заданным коэффициентом качества. Эту function можно вызвать как замену WebPConfigInit(). Вернет false в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `@WebPConfig` | Параметры кодирования WebP и настройки качества. † |
| `preset` | `WebPPreset` | Пресет содержимого изображения для начальной настройки кодера. † |
| `quality` | `float` | Начальный коэффициент качества кодирования для выбранного пресета. † |

**Тип результата LMX:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPConfigPreset ( WebPConfig * config , WebPPreset preset , float quality )
```

**Нативный результат:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова [`WebPConfigPreset`](../image.lm2#L68772):**

```lm2
image\libwebp\WebPConfigPreset(input_config input_preset input_quality)
```

**Реализация в заголовке:** [encode.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:68760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68760)

Источник: [encode.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-181) · [Адаптер LMX: image.lm2:68760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68760) · [encode.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:68760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68760)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_33279b1754e93e04"></a>
## `WebPDataClear`

Очищает содержимое object 'webp_data' путем вызова WebPFree(). Не освобождает сам object.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `webp_data` | `@WebPData` | Описание байтового буфера WebP с данными и длиной. † |

```c
static WEBP_INLINE void WebPDataClear ( WebPData * webp_data )
```

**Нативный результат:** `WEBP_INLINE void`.

**Фрагмент исходного примера:**

```c

void ExUtilDeleteCommandLineArguments(CommandLineArguments* const args) {
  if (args != NULL) {
    if (args->own_argv) {
      WebPFree((void*)args->argv);
      WebPDataClear(&args->argv_data);
    }
    ResetCommandLineArguments(0, NULL, args);
  }
}

#define MAX_ARGC 16384
int ExUtilInitCommandLineArguments(int argc, const char* argv[],
```

Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPDataClear`](../image.lm2#L69936):**

```lm2
image\libwebp\WebPDataClear(input_webp_data)
```

**Реализация в заголовке:** [mux_types.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-74) · [Адаптер LMX: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931)

Источник: [mux_types.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-72) · [Адаптер LMX: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931) · [mux_types.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-74) · [Адаптер LMX: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931) · [example_util.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fexample_util.c&lang=ru#line-80)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7144bfcf73b1bf73"></a>
## `WebPDataCopy`

Выделяет необходимое пространство для 'dst' и копирует содержимое 'src'. Возвращает true в случае успеха.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @WebPData` | Описание байтового буфера WebP с данными и длиной. † |
| `dst` | `@WebPData` | Описание байтового буфера WebP с данными и длиной. † |

**Тип результата LMX:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPDataCopy ( const WebPData * src , WebPData * dst )
```

**Нативный результат:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова [`WebPDataCopy`](../image.lm2#L69340):**

```lm2
image\libwebp\WebPDataCopy(input_src input_dst)
```

**Реализация в заголовке:** [mux_types.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-83) · [Адаптер LMX: image.lm2:69332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69332)

Источник: [mux_types.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-81) · [Адаптер LMX: image.lm2:69332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69332) · [mux_types.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-83) · [Адаптер LMX: image.lm2:69332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69332)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ed404817c844e0d8"></a>
## `WebPDataInit`

Инициализирует содержимое object 'webp_data' значениями по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `webp_data` | `@WebPData` | Описание байтового буфера WebP с данными и длиной. † |

```c
static WEBP_INLINE void WebPDataInit ( WebPData * webp_data )
```

**Нативный результат:** `WEBP_INLINE void`.

**Фрагмент исходного примера:**

```c
                                      CommandLineArguments* const args) {
  assert(args != NULL);
  args->argc = argc;
  args->argv = argv;
  args->own_argv = 0;
  WebPDataInit(&args->argv_data);
}

void ExUtilDeleteCommandLineArguments(CommandLineArguments* const args) {
  if (args != NULL) {
    if (args->own_argv) {
      WebPFree((void*)args->argv);
      WebPDataClear(&args->argv_data);
```

Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPDataInit`](../image.lm2#L69942):**

```lm2
image\libwebp\WebPDataInit(input_webp_data)
```

<a id="worked-capi_ed404817c844e0d8"></a>
**Пример на LMX · `WebPDataInit`**

Вызовем `WebPDataInit` только при изменении настроек.

```lm2
if: settingsChanged
    image\libwebp\WebPDataInit(webp_data)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация в заголовке:** [mux_types.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-66) · [Адаптер LMX: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931)

Источник: [mux_types.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-65) · [Адаптер LMX: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931) · [mux_types.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-66) · [Адаптер LMX: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931) · [example_util.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fexample_util.c&lang=ru#line-73)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_591f64bd91e96981"></a>
## `WebPDecode`

Неинкрементная версия. Эта версия декодирует сразу все данные с учетом 'config'. Возвращает статус декодирования (который должен быть VP8_STATUS_OK, если декодирование прошло успешно). Обратите внимание, что 'config' не может быть NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `config` | `@WebPDecoderConfig` | Настройки декодера WebP и описание выходных данных. † |

**Тип результата LMX:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPDecode ( const uint8_t * data , size_t data_size , WebPDecoderConfig * config )
```

**Нативный результат:** `VP8StatusCode`.

**Форма вызова [`WebPDecode`](../image.lm2#L68281):**

```lm2
image\libwebp\WebPDecode(input_data input_data_size input_config)
```

**Реализация C:** [webp_dec.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-822)

Источник: [decode.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-505) · [Адаптер LMX: image.lm2:68269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68269) · [decode.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-508) · [Адаптер LMX: image.lm2:68269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68269)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_cc476b7a228e3ee0"></a>
## `WebPDecodeARGB`

То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные A, R, G, B, A, R, G, B....

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `width` | `@int` | Ширина изображения WebP. † |
| `height` | `@int` | Высота изображения WebP. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeARGB ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeARGB`](../image.lm2#L68348):**

```lm2
image\libwebp\WebPDecodeARGB(input_data input_data_size input_width input_height)
```

**Реализация C:** [webp_dec.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-656)

Источник: [decode.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-64) · [Адаптер LMX: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68337) · [decode.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-65) · [Адаптер LMX: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68337)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7050e504f2cc5009"></a>
## `WebPDecodeARGBInto`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `output_buffer` | `@uint8_t` | Выделенный вызывающим кодом буфер для декодированных пикселей в порядке каналов выбранной функции. † |
| `output_buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `output_buffer`. † |
| `output_stride` | `int` | Расстояние в байтах между последовательными строками выходного буфера пикселей. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeARGBInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeARGBInto`](../image.lm2#L68431):**

```lm2
image\libwebp\WebPDecodeARGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

**Реализация C:** [webp_dec.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-570)

Источник: [decode.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-106) · [Адаптер LMX: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68417)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_acf44acd46b24af9"></a>
## `WebPDecodeBGR`

То же, что и WebPDecodeRGB, но возвращает упорядоченные данные B, G, R, B, G, R....

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `width` | `@int` | Ширина изображения WebP. † |
| `height` | `@int` | Высота изображения WebP. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGR ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeBGR`](../image.lm2#L68357):**

```lm2
image\libwebp\WebPDecodeBGR(input_data input_data_size input_width input_height)
```

**Реализация C:** [webp_dec.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-661)

Источник: [decode.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-77) · [Адаптер LMX: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68337) · [decode.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-78) · [Адаптер LMX: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68337)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_02837e3b1257497e"></a>
## `WebPDecodeBGRA`

То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные B, G, R, A, B, G, R, A....

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `width` | `@int` | Ширина изображения WebP. † |
| `height` | `@int` | Высота изображения WebP. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRA ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeBGRA`](../image.lm2#L68366):**

```lm2
image\libwebp\WebPDecodeBGRA(input_data input_data_size input_width input_height)
```

**Реализация C:** [webp_dec.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-666)

Источник: [decode.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-68) · [Адаптер LMX: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68337) · [decode.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-69) · [Адаптер LMX: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68337)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c82e687311322e00"></a>
## `WebPDecodeBGRAInto`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `output_buffer` | `@uint8_t` | Выделенный вызывающим кодом буфер для декодированных пикселей в порядке каналов выбранной функции. † |
| `output_buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `output_buffer`. † |
| `output_stride` | `int` | Расстояние в байтах между последовательными строками выходного буфера пикселей. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRAInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeBGRAInto`](../image.lm2#L68441):**

```lm2
image\libwebp\WebPDecodeBGRAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

**Реализация C:** [webp_dec.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-580)

Источник: [decode.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-109) · [Адаптер LMX: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68417)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_dfc8b2d3fbe836af"></a>
## `WebPDecodeBGRInto`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `output_buffer` | `@uint8_t` | Выделенный вызывающим кодом буфер для декодированных пикселей в порядке каналов выбранной функции. † |
| `output_buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `output_buffer`. † |
| `output_stride` | `int` | Расстояние в байтах между последовательными строками выходного буфера пикселей. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeBGRInto`](../image.lm2#L68451):**

```lm2
image\libwebp\WebPDecodeBGRInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

**Реализация C:** [webp_dec.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-575)

Источник: [decode.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-118) · [Адаптер LMX: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68417)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_4b9f63238488dda1"></a>
## `WebPDecodeRGB`

То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные R, G, B, R, G, B.... Если битовый поток содержит прозрачность, он игнорируется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `width` | `@int` | Ширина изображения WebP. † |
| `height` | `@int` | Высота изображения WebP. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGB ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeRGB`](../image.lm2#L68376):**

```lm2
image\libwebp\WebPDecodeRGB(input_data input_data_size input_width input_height)
```

**Реализация C:** [webp_dec.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-646)

Источник: [decode.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-72) · [Адаптер LMX: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68337) · [decode.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-74) · [Адаптер LMX: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68337)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bc8d3e78c0477a13"></a>
## `WebPDecodeRGBA`

Декодирует изображения WebP, на которые указывает 'data', и возвращает образцы RGBA вместе с размерами *ширины и *высоты. Выборки в memory располагаются в следующем порядке: R, G, B, A, R, G, B, A... в порядке сканирования (независимо от порядка байтов). Возвращенный pointer следует удалить, вызвав WebPFree(). Возвращает NULL в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `width` | `@int` | Ширина изображения WebP. † |
| `height` | `@int` | Высота изображения WebP. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBA ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeRGBA`](../image.lm2#L68387):**

```lm2
image\libwebp\WebPDecodeRGBA(input_data input_data_size input_width input_height)
```

**Реализация C:** [webp_dec.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-651)

Источник: [decode.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-56) · [Адаптер LMX: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68337) · [decode.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-61) · [Адаптер LMX: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68337)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c1b65e9bbb83cc6d"></a>
## `WebPDecodeRGBAInto`

Эти пять function являются вариантами предыдущих и декодируют изображение непосредственно в заранее выделенный buffer 'output_buffer'. Максимальный объем памяти, доступный в этом buffer, обозначается 'output_buffer_size'. Если этого storage недостаточно (или произошла ошибка), возвращается NULL. В противном случае для удобства возвращается output_buffer. parameter 'output_stride' определяет расстояние (в byte) между строками развертки. Следовательно, ожидается, что output_buffer_size будет как минимум output_stride x высота изображения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `output_buffer` | `@uint8_t` | Выделенный вызывающим кодом буфер для декодированных пикселей в порядке каналов выбранной функции. † |
| `output_buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `output_buffer`. † |
| `output_stride` | `int` | Расстояние в байтах между последовательными строками выходного буфера пикселей. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBAInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeRGBAInto`](../image.lm2#L68464):**

```lm2
image\libwebp\WebPDecodeRGBAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

**Реализация C:** [webp_dec.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-565)

Источник: [decode.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-95) · [Адаптер LMX: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68417) · [decode.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-103) · [Адаптер LMX: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68417)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_45e3764ce25cc545"></a>
## `WebPDecodeRGBInto`

Варианты RGB и BGR. Здесь также информация о прозрачности, если она присутствует, будет удалена и проигнорирована.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `output_buffer` | `@uint8_t` | Выделенный вызывающим кодом буфер для декодированных пикселей в порядке каналов выбранной функции. † |
| `output_buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `output_buffer`. † |
| `output_stride` | `int` | Расстояние в байтах между последовательными строками выходного буфера пикселей. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeRGBInto`](../image.lm2#L68475):**

```lm2
image\libwebp\WebPDecodeRGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

**Реализация C:** [webp_dec.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-560)

Источник: [decode.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-113) · [Адаптер LMX: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68417) · [decode.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-115) · [Адаптер LMX: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68417)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_fc1103b16018c4f2"></a>
## `WebPDecodeYUV`

Декодируйте изображения WebP, на которые указывает 'data', в format Y'UV(*).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `width` | `@int` | Ширина изображения WebP. † |
| `height` | `@int` | Высота изображения WebP. † |
| `u` | `@@uint8_t` | Плоскость цветности U декодированного изображения. † |
| `v` | `@@uint8_t` | Плоскость цветности V декодированного изображения. † |
| `stride` | `@int` | Принимает расстояние в байтах между последовательными строками декодированной плоскости яркости. † |
| `uv_stride` | `@int` | Принимает общее расстояние в байтах между последовательными строками плоскостей цветности U и V. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeYUV ( const uint8_t * data , size_t data_size , int * width , int * height , uint8_t * * u , uint8_t * * v , int * stride , int * uv_stride )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeYUV`](../image.lm2#L68412):**

```lm2
image\libwebp\WebPDecodeYUV(input_data input_data_size input_width input_height input_u input_v input_stride input_uv_stride)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Декодируйте изображения WebP, на которые указывает 'data', в format Y'UV(*). Возвращаемый pointer — это buffer выборок Y. По возвращении *u и *v будут указывать на данные цветности U и V. Эти buffer U и V не нужно передавать в WebPFree(), в отличие от возвращаемого buffer Y luma. Размеры плоскостей U и V равны (*width + 1) / 2  и (*height + 1) / 2. ). При возврате buffer Y имеет stride, возвращаемый как «*stride», а U и V имеют общий stride, возвращаемый как «*uv_stride». 'width' и 'height' могут быть NULL, остальные pointer быть не должны. Возвращает NULL в случае ошибки. (*) Также называется Y'CbCr. См.: https://en.wikipedia.org/wiki/YCbCr.

</details>

**Реализация C:** [webp_dec.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-671)

Источник: [decode.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-81) · [Адаптер LMX: image.lm2:68392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68392) · [decode.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-91) · [Адаптер LMX: image.lm2:68392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68392)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2a8dbbe51df85a97"></a>
## `WebPDecodeYUVInto`

WebPDecodeYUVInto() — это вариант WebPDecodeYUV(), который работает непосредственно с предварительно выделенными buffer плоскостей яркости/цветности. Эта function требует передачи stride: одного для плоскости яркости и по одному для каждой из цветных. Размер каждого buffer плоскости передается как 'luma_size', 'u_size'  и 'v_size' соответственно. Возвращается pointer на плоскость яркости ('*luma') или NULL, если во время декодирования произошла ошибка (или если некоторые buffer оказались слишком маленькими).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `luma` | `@uint8_t` | Плоскость яркости декодированного изображения. † |
| `luma_size` | `size_t` | Длина или размер данных, на которые ссылается `luma`. † |
| `luma_stride` | `int` | Расстояние в байтах между строками целевой плоскости яркости. † |
| `u` | `@uint8_t` | Плоскость цветности U декодированного изображения. † |
| `u_size` | `size_t` | Длина или размер данных, на которые ссылается `u`. † |
| `u_stride` | `int` | Расстояние в байтах между строками целевой плоскости цветности U. † |
| `v` | `@uint8_t` | Плоскость цветности V декодированного изображения. † |
| `v_size` | `size_t` | Длина или размер данных, на которые ссылается `v`. † |
| `v_stride` | `int` | Расстояние в байтах между строками целевой плоскости цветности V. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeYUVInto ( const uint8_t * data , size_t data_size , uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPDecodeYUVInto`](../image.lm2#L68509):**

```lm2
image\libwebp\WebPDecodeYUVInto(input_data input_data_size input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
```

**Реализация C:** [webp_dec.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-585)

Источник: [decode.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-122) · [Адаптер LMX: image.lm2:68480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68480) · [decode.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-129) · [Адаптер LMX: image.lm2:68480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68480)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3204c87f4198c840"></a>
## `WebPDemux`

Анализирует полный файл WebP, заданный 'data'. Для отдельных изображений может отсутствовать только заголовок файла WebP или заголовок файла и заголовок фрагмента. Возвращает object WebPDemuxer при успешном анализе, в противном случае — NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @WebPData` | Описание байтового буфера WebP с данными и длиной. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WEBP_INLINE_WebPDemuxer`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPDemuxer * WebPDemux ( const WebPData * data )
```

**Нативный результат:** `WEBP_NODISCARD WEBP_INLINE WebPDemuxer *`.

**Форма вызова [`WebPDemux`](../image.lm2#L70176):**

```lm2
image\libwebp\WebPDemux(input_data)
```

**Реализация в заголовке:** [demux.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-97) · [Адаптер LMX: image.lm2:70169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70169)

Источник: [demux.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-94) · [Адаптер LMX: image.lm2:70169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70169) · [demux.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-97) · [Адаптер LMX: image.lm2:70169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70169)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_fdd599e080b05f82"></a>
## `WebPDemuxDelete`

Освобождает memory, связанную с 'dmux'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dmux` | `@WebPDemuxer` | Состояние демультиплексора контейнера WebP. † |

```c
WEBP_EXTERN void WebPDemuxDelete ( WebPDemuxer * dmux )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPDemuxDelete`](../image.lm2#L69999):**

```lm2
image\libwebp\WebPDemuxDelete(input_dmux)
```

**Реализация C:** [demux.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-767)

Источник: [demux.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-114) · [Адаптер LMX: image.lm2:69994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69994) · [demux.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-115) · [Адаптер LMX: image.lm2:69994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69994)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b6c544d4c0221619"></a>
## `WebPDemuxGetChunk`

Извлекает instance 'chunk_number' чанка с идентификатором 'fourcc' из 'dmux'. 'fourcc'  — array символов, содержащего Fourcc возвращаемого чанка, например "ICCP", "XMP ", "EXIF", etc. Установка 'chunk_number' равным 0 вернет последний фрагмент в наборе. Возвращает true, если чанк найден, и false в противном случае. Доступ к payload фрагмента изображения осуществляется через WebPDemuxGetFrame() и связанные function. Вызовите WebPDemuxReleaseChunkIterator(), когда использование iterator будет завершено. примечание: 'dmux' должен сохраняться на протяжении всего lifetime iterator.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dmux` | `const: @WebPDemuxer` | Состояние демультиплексора контейнера WebP. † |
| `fourcc` | `const: @[]char` | Четырёхбайтный идентификатор блока, например ICCP, EXIF либо XMP с пробелом в конце. † |
| `chunk_number` | `int` | Номер вхождения требуемого блока, начиная с единицы, либо ноль для последнего вхождения. † |
| `iter` | `@WebPChunkIterator` | Итератор по блокам контейнера WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxGetChunk ( const WebPDemuxer * dmux , const char fourcc [ 4 ] , int chunk_number , WebPChunkIterator * iter )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPDemuxGetChunk`](../image.lm2#L69429):**

```lm2
image\libwebp\WebPDemuxGetChunk(input_dmux input_fourcc input_chunk_number input_iter)
```

**Реализация C:** [demux.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-947)

Источник: [demux.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-199) · [Адаптер LMX: image.lm2:69414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69414) · [demux.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-208) · [Адаптер LMX: image.lm2:69414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69414)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_91749a3286fe859c"></a>
## `WebPDemuxGetFrame`

Извлекает frame 'frame_number' из 'dmux'. 'iter->fragment' указывает на frame при возврате из этой function. Установка 'frame_number' равным 0 вернет последний frame изображения. Возвращает false, если 'dmux' равен NULL или frame 'frame_number' отсутствует. Вызовите WebPDemuxReleaseIterator() после завершения использования iterator. примечание: 'dmux' должен сохраняться в течение всего срока службы 'iter'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dmux` | `const: @WebPDemuxer` | Состояние демультиплексора контейнера WebP. † |
| `frame_number` | `int` | Номер кадра анимации, начиная с единицы, либо ноль для последнего кадра. † |
| `iter` | `@WebPIterator` | Итератор по кадрам контейнера изображений WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxGetFrame ( const WebPDemuxer * dmux , int frame_number , WebPIterator * iter )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPDemuxGetFrame`](../image.lm2#L69447):**

```lm2
image\libwebp\WebPDemuxGetFrame(input_dmux input_frame_number input_iter)
```

**Реализация C:** [demux.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-875)

Источник: [demux.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:69434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69434) · [demux.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-170) · [Адаптер LMX: image.lm2:69434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69434)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_299a4f1be02a42b0"></a>
## `WebPDemuxGetI`

Получите значение 'feature' из 'dmux'. примечание: значения действительны только в том случае, если использовался WebPDemux() или WebPDemuxPartial() вернул состояние > WEBP_DEMUX_PARSING_HEADER. Если 'feature' — WEBP_FF_FORMAT_FLAGS, возвращаемое значение представляет собой побитовую комбинацию значений WebPFeatureFlags. Если 'feature' — WEBP_FF_LOOP_COUNT, WEBP_FF_BACKGROUND_COLOR, , возвращаемое значение имеет смысл только в том случае, если битовый поток анимирован.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dmux` | `const: @WebPDemuxer` | Состояние демультиплексора контейнера WebP. † |
| `feature` | `WebPFormatFeature` | Запрашиваемое свойство контейнера, например размеры холста, число повторов либо флаги формата. † |

**Тип результата LMX:** `uint32_t`.

```c
WEBP_EXTERN uint32_t WebPDemuxGetI ( const WebPDemuxer * dmux , WebPFormatFeature feature )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`WebPDemuxGetI`](../image.lm2#L69409):**

```lm2
image\libwebp\WebPDemuxGetI(input_dmux input_feature)
```

**Реализация C:** [demux.c:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-787)

Источник: [demux.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:69397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69397) · [demux.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-140) · [Адаптер LMX: image.lm2:69397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69397)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7d7641b573db065d"></a>
## `WebPDemuxInternal`

Внутренняя, с проверкой версии, точка входа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @WebPData` | Описание байтового буфера WebP с данными и длиной. † |
| `arg2` | `int` | Ненулевое значение разрешает создавать демультиплексор по неполным данным контейнера. † |
| `arg3` | `@WebPDemuxState` | Принимает состояние разбора контейнера: ход чтения заголовка, завершение либо ошибку. † |
| `arg4` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WebPDemuxer`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPDemuxer * WebPDemuxInternal ( const WebPData * , int , WebPDemuxState * , int )
```

**Нативный результат:** `WEBP_NODISCARD WebPDemuxer *`.

**Форма вызова [`WebPDemuxInternal`](../image.lm2#L69327):**

```lm2
image\libwebp\WebPDemuxInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [demux.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-708)

Источник: [demux.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-90) · [Адаптер LMX: image.lm2:69315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69315) · [demux.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-91) · [Адаптер LMX: image.lm2:69315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69315) · [demux.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_10a1fda2e3ec0ba4"></a>
## `WebPDemuxNextChunk`

Устанавливает 'iter->chunk' так, чтобы он указывал на следующий ('iter->chunk_num' + 1) или предыдущий ('iter->chunk_num' - 1) чанк. Эти function не зацикливаются. Возвращает true в случае успеха и false в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@WebPChunkIterator` | Итератор по блокам контейнера WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxNextChunk ( WebPChunkIterator * iter )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPDemuxNextChunk`](../image.lm2#L69898):**

```lm2
image\libwebp\WebPDemuxNextChunk(input_iter)
```

**Реализация C:** [demux.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-957)

Источник: [demux.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-213) · [Адаптер LMX: image.lm2:69891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69891) · [demux.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-216) · [Адаптер LMX: image.lm2:69891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69891)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_5524db8ae23c92ae"></a>
## `WebPDemuxNextFrame`

Устанавливает 'iter->fragment' так, чтобы он указывал на следующий ('iter->frame_num' + 1) или предыдущий ('iter->frame_num' - 1) frame. Эти function не зацикливаются. Возвращает true в случае успеха и false в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@WebPIterator` | Итератор по кадрам контейнера изображений WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxNextFrame ( WebPIterator * iter )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPDemuxNextFrame`](../image.lm2#L70022):**

```lm2
image\libwebp\WebPDemuxNextFrame(input_iter)
```

**Реализация C:** [demux.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-883)

Источник: [demux.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-173) · [Адаптер LMX: image.lm2:70015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70015) · [demux.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:70015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70015)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8fd0075f38566ecf"></a>
## `WebPDemuxPartial`

Анализирует возможно неполный файл WebP, заданный 'data'. Если 'state' не NULL, он будет установлен для указания состояния демультиплексора. Возвращает NULL в случае ошибки или если данных недостаточно для начала анализа; и object WebPDemuxer при успешном анализе. Обратите внимание, что WebPDemuxer сохраняет внутренние pointer на сегмент memory 'data'. Если эти данные нестабильны, object демультиплексора следует удалить (путем вызова WebPDemuxDelete()) и повторного вызова WebPDemuxPartial() для новых данных. Обычно это недорогая операция.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @WebPData` | Описание байтового буфера WebP с данными и длиной. † |
| `state` | `@WebPDemuxState` | Принимает состояние разбора контейнера: ход чтения заголовка, завершение либо ошибку. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WEBP_INLINE_WebPDemuxer`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPDemuxer * WebPDemuxPartial ( const WebPData * data , WebPDemuxState * state )
```

**Нативный результат:** `WEBP_NODISCARD WEBP_INLINE WebPDemuxer *`.

**Форма вызова [`WebPDemuxPartial`](../image.lm2#L69357):**

```lm2
image\libwebp\WebPDemuxPartial(input_data input_state)
```

**Реализация в заголовке:** [demux.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-109) · [Адаптер LMX: image.lm2:69345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69345)

Источник: [demux.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-101) · [Адаптер LMX: image.lm2:69345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69345) · [demux.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-109) · [Адаптер LMX: image.lm2:69345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69345)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_698356ffdf68dc4a"></a>
## `WebPDemuxPrevChunk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@WebPChunkIterator` | Итератор по блокам контейнера WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxPrevChunk ( WebPChunkIterator * iter )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPDemuxPrevChunk`](../image.lm2#L69903):**

```lm2
image\libwebp\WebPDemuxPrevChunk(input_iter)
```

**Реализация C:** [demux.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-966)

Источник: [demux.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-217) · [Адаптер LMX: image.lm2:69891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69891)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_76f0738567f8ad79"></a>
## `WebPDemuxPrevFrame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@WebPIterator` | Итератор по кадрам контейнера изображений WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxPrevFrame ( WebPIterator * iter )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPDemuxPrevFrame`](../image.lm2#L70027):**

```lm2
image\libwebp\WebPDemuxPrevFrame(input_iter)
```

**Реализация C:** [demux.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-888)

Источник: [demux.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:70015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70015)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_20a1b105fc736cfa"></a>
## `WebPDemuxReleaseChunkIterator`

Освобождает всю memory, связанную с 'iter'. Должен быть вызван перед уничтожением связанного WebPDemuxer с помощью WebPDemuxDelete().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@WebPChunkIterator` | Итератор по блокам контейнера WebP. † |

```c
WEBP_EXTERN void WebPDemuxReleaseChunkIterator ( WebPChunkIterator * iter )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPDemuxReleaseChunkIterator`](../image.lm2#L69913):**

```lm2
image\libwebp\WebPDemuxReleaseChunkIterator(input_iter)
```

**Реализация C:** [demux.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-975)

Источник: [demux.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-219) · [Адаптер LMX: image.lm2:69907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69907) · [demux.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-222) · [Адаптер LMX: image.lm2:69907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69907)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ad8121c5f1924fc7"></a>
## `WebPDemuxReleaseIterator`

Освобождает всю memory, связанную с 'iter'. Должен вызываться перед любыми последующими вызовами WebPDemuxGetChunk() на том же итере. Кроме того, его необходимо вызывать перед уничтожением связанного WebPDemuxer с помощью WebPDemuxDelete().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@WebPIterator` | Итератор по кадрам контейнера изображений WebP. † |

```c
WEBP_EXTERN void WebPDemuxReleaseIterator ( WebPIterator * iter )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPDemuxReleaseIterator`](../image.lm2#L70037):**

```lm2
image\libwebp\WebPDemuxReleaseIterator(input_iter)
```

**Реализация C:** [demux.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-894)

Источник: [demux.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-179) · [Адаптер LMX: image.lm2:70031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70031) · [demux.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-183) · [Адаптер LMX: image.lm2:70031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70031)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3a66edfca53c289c"></a>
## `WebPEncode`

------------------------------------------------------------------------------ Главный вызов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @WebPConfig` | Параметры кодирования WebP и настройки качества. † |
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPEncode ( const WebPConfig * config , WebPPicture * picture )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPEncode`](../image.lm2#L69277):**

```lm2
image\libwebp\WebPEncode(input_config input_picture)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Основной вызов кодирования после инициализации конфигурации и изображения. Размер 'picture' должен быть меньше 16384x16384 (см. WEBP_MAX_DIMENSION), а object 'config' должен быть допустимым.

Возвращает false в случае ошибки, в противном случае — true. В случае ошибки картинка->error_code соответствующим образом обновляется.
'picture' может хранить исходные сэмплы как на входе YUV(A), так и на входе ARGB, в зависимости от значения 'picture->use_argb'. Настоятельно рекомендуется использовать первое для кодирования с потерями, а второе — для кодирования без потерь (когда config.lossless имеет значение true).

Обеспечивается автоматическое преобразование из одного format в другой, но оба они несут некоторые потери.

</details>

**Реализация C:** [webp_enc.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=ru#line-334)

Источник: [encode.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-538) · [Адаптер LMX: image.lm2:69269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69269) · [encode.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-551) · [Адаптер LMX: image.lm2:69269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69269)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_11353bcd24426031"></a>
## `WebPEncodeBGR`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bgr` | `const: @uint8_t` | Входные пиксели с порядком компонентов BGR. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |
| `stride` | `int` | Расстояние в байтах между последовательными строками входных пикселей. † |
| `quality_factor` | `float` | Качество сжатия с потерями от 0 до 100: большие значения сохраняют больше деталей. † |
| `output` | `@@uint8_t` | Место для результата операции. † |

**Тип результата LMX:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeBGR ( const uint8_t * bgr , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

**Нативный результат:** `size_t`.

**Форма вызова [`WebPEncodeBGR`](../image.lm2#L68080):**

```lm2
image\libwebp\WebPEncodeBGR(input_bgr input_width input_height input_stride input_quality_factor input_output)
```

**Реализация через макрос:** [picture_enc.c:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-284) · [тело макроса: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-275)

Источник: [encode.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-54) · [Адаптер LMX: image.lm2:68067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68067)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_21425cae84b9447b"></a>
## `WebPEncodeBGRA`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bgra` | `const: @uint8_t` | Входные пиксели с порядком компонентов BGRA. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |
| `stride` | `int` | Расстояние в байтах между последовательными строками входных пикселей. † |
| `quality_factor` | `float` | Качество сжатия с потерями от 0 до 100: большие значения сохраняют больше деталей. † |
| `output` | `@@uint8_t` | Место для результата операции. † |

**Тип результата LMX:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeBGRA ( const uint8_t * bgra , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

**Нативный результат:** `size_t`.

**Форма вызова [`WebPEncodeBGRA`](../image.lm2#L68097):**

```lm2
image\libwebp\WebPEncodeBGRA(input_bgra input_width input_height input_stride input_quality_factor input_output)
```

**Реализация через макрос:** [picture_enc.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-285) · [тело макроса: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-275)

Источник: [encode.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-60) · [Адаптер LMX: image.lm2:68084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68084)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a034e6bffe8912dd"></a>
## `WebPEncodeLosslessBGR`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bgr` | `const: @uint8_t` | Входные пиксели с порядком компонентов BGR. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |
| `stride` | `int` | Расстояние в байтах между последовательными строками входных пикселей. † |
| `output` | `@@uint8_t` | Место для результата операции. † |

**Тип результата LMX:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessBGR ( const uint8_t * bgr , int width , int height , int stride , uint8_t * * output )
```

**Нативный результат:** `size_t`.

**Форма вызова [`WebPEncodeLosslessBGR`](../image.lm2#L68149):**

```lm2
image\libwebp\WebPEncodeLosslessBGR(input_bgr input_width input_height input_stride input_output)
```

**Реализация через макрос:** [picture_enc.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-299) · [тело макроса: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-291)

Источник: [encode.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-74) · [Адаптер LMX: image.lm2:68138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68138)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e5a390aaaab8bf80"></a>
## `WebPEncodeLosslessBGRA`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bgra` | `const: @uint8_t` | Входные пиксели с порядком компонентов BGRA. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |
| `stride` | `int` | Расстояние в байтах между последовательными строками входных пикселей. † |
| `output` | `@@uint8_t` | Место для результата операции. † |

**Тип результата LMX:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessBGRA ( const uint8_t * bgra , int width , int height , int stride , uint8_t * * output )
```

**Нативный результат:** `size_t`.

**Форма вызова [`WebPEncodeLosslessBGRA`](../image.lm2#L68164):**

```lm2
image\libwebp\WebPEncodeLosslessBGRA(input_bgra input_width input_height input_stride input_output)
```

**Реализация через макрос:** [picture_enc.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-300) · [тело макроса: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-291)

Источник: [encode.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-80) · [Адаптер LMX: image.lm2:68153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68153)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8f3f71e28ae90bc4"></a>
## `WebPEncodeLosslessRGB`

Эти function эквивалентны вышеописанным, но сжимают без потерь. Файлы обычно больше format с потерями, но не страдают от потерь при сжатии. Обратите внимание, что эти function, как и версии с потерями, используют настройки библиотеки по умолчанию. Для режима без потерь это означает, что 'exact' отключен. Значения RGB в прозрачных областях будут изменены для улучшения сжатия. Чтобы избежать этого, используйте WebPEncode() и установите для WebPConfig::exact значение 1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rgb` | `const: @uint8_t` | Входные пиксели с порядком компонентов RGB. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |
| `stride` | `int` | Расстояние в байтах между последовательными строками входных пикселей. † |
| `output` | `@@uint8_t` | Место для результата операции. † |

**Тип результата LMX:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessRGB ( const uint8_t * rgb , int width , int height , int stride , uint8_t * * output )
```

**Нативный результат:** `size_t`.

**Форма вызова [`WebPEncodeLosslessRGB`](../image.lm2#L68182):**

```lm2
image\libwebp\WebPEncodeLosslessRGB(input_rgb input_width input_height input_stride input_output)
```

**Реализация через макрос:** [picture_enc.c:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-296) · [тело макроса: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-291)

Источник: [encode.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-64) · [Адаптер LMX: image.lm2:68168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68168) · [encode.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-71) · [Адаптер LMX: image.lm2:68168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68168)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_9c0f880d78e94f4e"></a>
## `WebPEncodeLosslessRGBA`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rgba` | `const: @uint8_t` | Входные пиксели с порядком компонентов RGBA. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |
| `stride` | `int` | Расстояние в байтах между последовательными строками входных пикселей. † |
| `output` | `@@uint8_t` | Место для результата операции. † |

**Тип результата LMX:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessRGBA ( const uint8_t * rgba , int width , int height , int stride , uint8_t * * output )
```

**Нативный результат:** `size_t`.

**Форма вызова [`WebPEncodeLosslessRGBA`](../image.lm2#L68197):**

```lm2
image\libwebp\WebPEncodeLosslessRGBA(input_rgba input_width input_height input_stride input_output)
```

**Реализация через макрос:** [picture_enc.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-297) · [тело макроса: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-291)

Источник: [encode.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-77) · [Адаптер LMX: image.lm2:68186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68186)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

<a id="scenario-more_systems_webp_lossless"></a>
**Сохранить RGBA без потерь в WebP**

Закодируем два RGBA-пикселя через WebPEncodeLosslessRGBA. Передадим шаг строки 8 байтов — расстояние от начала одной строки до следующей.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"

MoreSystemsWebpLossless:
    return: int
    run:
        []uchar: pixels := [20 40 60 255 90 120 150 128]
        @uchar: encoded := 0
        size_t: size := image\libwebp\WebPEncodeLosslessRGBA(@pixels[0] 2 1 8 @encoded)
        Standard\assert(size > 0 && encoded != 0)
        int:
            width := 0
            height := 0
        @uchar: restored := image\libwebp\WebPDecodeRGBA(encoded size @width @height)
        Standard\assert(restored != 0 && width = 2 && height = 1)
        Standard\assert(Standard\memcmp(restored @pixels[0] 8) = 0)
        image\libwebp\WebPFree(restored)
        image\libwebp\WebPFree(encoded)
        Standard\puts("WebP lossless: 2 RGBA pixels preserved")
        return: 0
```

Декодирование восстанавливает размеры 2 × 1 и все восемь байтов. Оба выделенных буфера освобождаются через WebPFree.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webp_lossless.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webp_lossless.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_4e3a9aecffd47348"></a>
## `WebPEncodeRGB`

------------------------------------------------------------------------------ Звонок из одного окна! Без вопросов:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rgb` | `const: @uint8_t` | Входные пиксели с порядком компонентов RGB. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |
| `stride` | `int` | Расстояние в байтах между последовательными строками входных пикселей. † |
| `quality_factor` | `float` | Качество сжатия с потерями от 0 до 100: большие значения сохраняют больше деталей. † |
| `output` | `@@uint8_t` | Место для результата операции. † |

**Тип результата LMX:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeRGB ( const uint8_t * rgb , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

**Нативный результат:** `size_t`.

**Форма вызова [`WebPEncodeRGB`](../image.lm2#L68116):**

```lm2
image\libwebp\WebPEncodeRGB(input_rgb input_width input_height input_stride input_quality_factor input_output)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает размер сжатых данных (на который указывает *output) или 0, если произошла ошибка. Сжатые данные должны быть освобождены вызывающей стороной с помощью вызова «WebPFree(*output)».
Эти function сжимают с использованием format с потерями, а quality_factor может изменяться от 0 (меньший выходной файл, более низкое качество) до 100 (лучшее качество, больший выходной результат).

</details>

**Реализация через макрос:** [picture_enc.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-281) · [тело макроса: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-275)

Источник: [encode.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-42) · [Адаптер LMX: image.lm2:68101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68101) · [encode.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-51) · [Адаптер LMX: image.lm2:68101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68101)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7a9b281277c1c9f6"></a>
## `WebPEncodeRGBA`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rgba` | `const: @uint8_t` | Входные пиксели с порядком компонентов RGBA. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |
| `stride` | `int` | Расстояние в байтах между последовательными строками входных пикселей. † |
| `quality_factor` | `float` | Качество сжатия с потерями от 0 до 100: большие значения сохраняют больше деталей. † |
| `output` | `@@uint8_t` | Место для результата операции. † |

**Тип результата LMX:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeRGBA ( const uint8_t * rgba , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

**Нативный результат:** `size_t`.

**Форма вызова [`WebPEncodeRGBA`](../image.lm2#L68133):**

```lm2
image\libwebp\WebPEncodeRGBA(input_rgba input_width input_height input_stride input_quality_factor input_output)
```

**Реализация через макрос:** [picture_enc.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-282) · [тело макроса: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-275)

Источник: [encode.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-57) · [Адаптер LMX: image.lm2:68120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68120)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3cb9e938104f69fa"></a>
## `WebPFree`

Освобождает memory, возвращаемую function WebPDecode*() (из decode.h).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Буфер, выделенный функцией памяти либо декодирования WebP, для освобождения. † |

```c
WEBP_EXTERN void WebPFree ( void * ptr )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
}

void ExUtilDeleteCommandLineArguments(CommandLineArguments* const args) {
  if (args != NULL) {
    if (args->own_argv) {
      WebPFree((void*)args->argv);
      WebPDataClear(&args->argv_data);
    }
    ResetCommandLineArguments(0, NULL, args);
  }
}

#define MAX_ARGC 16384
```

Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPFree`](../image.lm2#L69816):**

```lm2
image\libwebp\WebPFree(input_ptr)
```

<a id="worked-capi_3cb9e938104f69fa"></a>
**Пример на LMX · `WebPFree`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    image\libwebp\WebPFree(ptr)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `WebPFree`.

**Реализация C:** [utils.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=ru#line-230)

Источник: [types.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=ru#line-86) · [Адаптер LMX: image.lm2:69811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69811) · [types.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=ru#line-87) · [Адаптер LMX: image.lm2:69811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69811) · [example_util.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fexample_util.c&lang=ru#line-79)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d20537252f8d2b7d"></a>
## `WebPFreeDecBuffer`

Освободите всю memory, связанную с buffer. Всегда должен вызываться последним.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@WebPDecBuffer` | Описание буфера декодированных пикселей WebP. † |

```c
WEBP_EXTERN void WebPFreeDecBuffer ( WebPDecBuffer * buffer )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPFreeDecBuffer`](../image.lm2#L69964):**

```lm2
image\libwebp\WebPFreeDecBuffer(input_buffer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Освободите всю memory, связанную с buffer. Всегда должен вызываться последним.

Примечание: не освобождает саму structure 'buffer'.

</details>

**Реализация C:** [buffer_dec.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=ru#line-242)

Источник: [decode.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-228) · [Адаптер LMX: image.lm2:69958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69958) · [decode.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-230) · [Адаптер LMX: image.lm2:69958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69958)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b4fa37c89c11a23d"></a>
## `WebPGetDecoderVersion`

Возвращает номер версии декодера, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной/версии. Например: v2.5.7 — 0x020507.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
WEBP_EXTERN int WebPGetDecoderVersion ( void )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
  } else if (!strcmp(argv[c], "-summary")) {
    show_summary = 1;
  } else if (!strcmp(argv[c], "-bitstream_info")) {
    parse_bitstream = 1;
  } else if (!strcmp(argv[c], "-version")) {
    const int version = WebPGetDecoderVersion();
    printf("WebP Decoder version: %d.%d.%d\n",
           (version >> 16) & 0xff, (version >> 8) & 0xff, version & 0xff);
    FREE_WARGV_AND_RETURN(EXIT_SUCCESS);
  } else {  // Assume the remaining are all input files.
    break;
  }
}
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Пример LMX:**

```lm2
image\libwebp\WebPGetDecoderVersion()
```

Ожидаемый результат — `67072`.

**Форма вызова [`WebPGetDecoderVersion`](../image.lm2#L69777):**

```lm2
image\libwebp\WebPGetDecoderVersion()
```

**Реализация C:** [vp8_dec.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fvp8_dec.c&lang=ru#line-36)

Источник: [decode.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-39) · [Адаптер LMX: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764) · [decode.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-41) · [Адаптер LMX: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764) · [webpinfo.c:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpinfo.c&lang=ru#line-1155)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_63dd141c89e87558"></a>
## `WebPGetDemuxVersion`

------------------------------------------------------------------------------

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
WEBP_EXTERN int WebPGetDemuxVersion ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`WebPGetDemuxVersion`](../image.lm2#L69783):**

```lm2
image\libwebp\WebPGetDemuxVersion()
```

<a id="worked-capi_63dd141c89e87558"></a>
**Пример на LMX · `WebPGetDemuxVersion`**

Проверим, совпадает ли числовая версия с сохранённой в `expectedVersion`.

```lm2
int:
    versionCode := image\libwebp\WebPGetDemuxVersion()
    sameVersion := versionCode = expectedVersion
```

При несовпадении у нас есть оба номера версии, их можно вывести вместе.

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает номер версии демультиплексной библиотеки, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной/версии. Например: v2.5.7 — 0x020507.

</details>

**Реализация C:** [demux.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-105)

Источник: [demux.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-73) · [Адаптер LMX: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764) · [demux.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-77) · [Адаптер LMX: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c90284965b3412c7"></a>
## `WebPGetEncoderVersion`

Возвращает номер версии кодировщика, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной/версии. Например: v2.5.7 — 0x020507.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
WEBP_EXTERN int WebPGetEncoderVersion ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`WebPGetEncoderVersion`](../image.lm2#L69790):**

```lm2
image\libwebp\WebPGetEncoderVersion()
```

<a id="worked-capi_c90284965b3412c7"></a>
**Пример на LMX · `WebPGetEncoderVersion`**

Проверим, совпадает ли числовая версия с сохранённой в `expectedVersion`.

```lm2
int:
    versionCode := image\libwebp\WebPGetEncoderVersion()
    sameVersion := versionCode = expectedVersion
```

При несовпадении у нас есть оба номера версии, их можно вывести вместе.

**Реализация C:** [webp_enc.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=ru#line-36)

Источник: [encode.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-38) · [Адаптер LMX: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764) · [encode.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-40) · [Адаптер LMX: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c741ecf142d92c30"></a>
## `WebPGetFeatures`

Извлеките function из битового потока. structure *features заполняется информацией, полученной из битового потока.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `features` | `@WebPBitstreamFeatures` | Принимает свойства потока: размеры изображения, наличие прозрачности и анимации, формат. † |

**Тип результата LMX:** `VP8StatusCode`.

```c
static WEBP_INLINE VP8StatusCode WebPGetFeatures ( const uint8_t * data , size_t data_size , WebPBitstreamFeatures * features )
```

**Нативный результат:** `WEBP_INLINE VP8StatusCode`.

**Фрагмент исходного примера:**

```c
static WebPInfoStatus ProcessImageChunk(const ChunkData* const chunk_data,
                                        WebPInfo* const webp_info) {
  const uint8_t* data = chunk_data->payload - CHUNK_HEADER_SIZE;
  WebPBitstreamFeatures features;
  const VP8StatusCode vp8_status =
      WebPGetFeatures(data, chunk_data->size, &features);
  if (vp8_status != VP8_STATUS_OK) {
    LOG_ERROR("VP8/VP8L bitstream error.");
    return WEBP_INFO_BITSTREAM_ERROR;
  }
  if (!webp_info->quiet) {
    assert(features.format >= 0 && features.format <= 2);
    printf("  Width: %d\n  Height: %d\n  Alpha: %d\n  Animation: %d\n"
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPGetFeatures`](../image.lm2#L68246):**

```lm2
image\libwebp\WebPGetFeatures(input_data input_data_size input_features)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Извлеките function из битового потока. structure *features заполняется информацией, полученной из битового потока. Возвращает VP8_STATUS_OK при успешном извлечении объектов. Возвращает VP8_STATUS_NOT_ENOUGH_DATA, когда для извлечения объектов из заголовков требуется больше данных. В остальных случаях возвращает ошибку. Примечание. Следующие последовательности фрагментов (до необработанных данных VP8/VP8L ) считаются допустимыми для этой function: RIFF + VP8(L) RIFF + VP8X + (необязательные фрагменты) + VP8(L) ALPH + VP8 <-- Недопустимый format WebP: разрешен только для внутренних целей. VP8(L) <-- Недопустимый format WebP: разрешен только для внутренних целей.

</details>

**Реализация в заголовке:** [decode.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:68232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68232)

Источник: [decode.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-429) · [Адаптер LMX: image.lm2:68232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68232) · [decode.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:68232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68232) · [webpinfo.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpinfo.c&lang=ru#line-800)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_16104e47d61a86fa"></a>
## `WebPGetFeaturesInternal`

Внутренняя, с проверкой версии, точка входа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `arg2` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `arg3` | `@WebPBitstreamFeatures` | Принимает свойства потока: размеры изображения, наличие прозрачности и анимации, формат. † |
| `arg4` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPGetFeaturesInternal ( const uint8_t * , size_t , WebPBitstreamFeatures * , int )
```

**Нативный результат:** `VP8StatusCode`.

**Форма вызова [`WebPGetFeaturesInternal`](../image.lm2#L68264):**

```lm2
image\libwebp\WebPGetFeaturesInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [webp_dec.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-810)

Источник: [decode.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-425) · [Адаптер LMX: image.lm2:68251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68251) · [decode.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-426) · [Адаптер LMX: image.lm2:68251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68251) · [webp_dec.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-810)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7c1bbc2db18b2bae"></a>
## `WebPGetInfo`

Получите основную информацию заголовка: ширину, высоту.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `width` | `@int` | Ширина изображения WebP. † |
| `height` | `@int` | Высота изображения WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPGetInfo ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPGetInfo`](../image.lm2#L68333):**

```lm2
image\libwebp\WebPGetInfo(input_data input_data_size input_width input_height)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получите основную информацию заголовка: ширину, высоту. Эта function также проверяет заголовок, возвращая true в случае успеха и false в противном случае. '*width' и '*height' действительны только при успешном возврате. pointer 'width' и 'height' могут передаваться NULL, если они считаются нерелевантными. Примечание. Следующие последовательности фрагментов (до необработанных данных VP8/VP8L ) считаются допустимыми для этой function: RIFF + VP8(L) RIFF + VP8X + (необязательные фрагменты) + VP8(L) ALPH + VP8 <-- Недопустимый format WebP: разрешен только для внутренних целей. VP8(L) <- Недопустимый format WebP: разрешен только для внутренних целей.

------------------------------------------------------------------------------ WebPGetInfo()

</details>

**Реализация C:** [webp_dec.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-718)

Источник: [webp_dec.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-715) · [decode.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-43) · [Адаптер LMX: image.lm2:68319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68319) · [decode.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-53) · [Адаптер LMX: image.lm2:68319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68319)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_876e6ad063c417b6"></a>
## `WebPGetMuxVersion`

------------------------------------------------------------------------------

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
WEBP_EXTERN int WebPGetMuxVersion ( void )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
  PrintHelp();
  DeleteConfig(config);
  LOCAL_FREE((W_CHAR** const)unicode_argv);
  exit(0);
} else if (!strcmp(argv[i], "-version")) {
  const int version = WebPGetMuxVersion();
  printf("%d.%d.%d\n",
         (version >> 16) & 0xff, (version >> 8) & 0xff, version & 0xff);
  DeleteConfig(config);
  LOCAL_FREE((W_CHAR** const)unicode_argv);
  exit(0);
} else if (!strcmp(argv[i], "--")) {
  if (i < argc - 1) {
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPGetMuxVersion`](../image.lm2#L69796):**

```lm2
image\libwebp\WebPGetMuxVersion()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает номер версии библиотеки мультиплексирования, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной версии/версии. Например: v2.5.7 — 0x020507.

</details>

**Реализация C:** [muxinternal.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxinternal.c&lang=ru#line-45)

Источник: [mux.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-98) · [Адаптер LMX: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764) · [mux.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-102) · [Адаптер LMX: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764) · [webpmux.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-741)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bf53114ed94e0da4"></a>
## `WebPIAppend`

Копирует и декодирует следующие доступные данные. Возвращает VP8_STATUS_OK, когда изображение успешно декодировано. Возвращает VP8_STATUS_SUSPENDED, если ожидается больше данных. В остальных случаях возвращает ошибку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `idec` | `@WebPIDecoder` | Состояние поэтапного декодера WebP. † |
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |

**Тип результата LMX:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPIAppend ( WebPIDecoder * idec , const uint8_t * data , size_t data_size )
```

**Нативный результат:** `VP8StatusCode`.

**Форма вызова [`WebPIAppend`](../image.lm2#L68847):**

```lm2
image\libwebp\WebPIAppend(input_idec input_data input_data_size)
```

**Реализация C:** [idec_dec.c:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-804)

Источник: [decode.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-330) · [Адаптер LMX: image.lm2:68836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68836) · [decode.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-333) · [Адаптер LMX: image.lm2:68836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68836)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c2c085d0415ee669"></a>
## `WebPIDecGetRGB`

Возвращает декодированное на данный момент изображение RGB/A. Возвращает NULL, если выходные параметры еще не инициализированы. type вывода RGB/A соответствует цветовому пространству, указанному во время вызова WebPINewDecoder() или WebPINewRGB(). *last_y — index последней декодированной строки в порядке растрового сканирования. Некоторые pointer (*last_y, *width и т. д.) могут иметь вид NULL, если соответствующая информация не требуется. Значения в этих pointer действительны только при успешном возврате (не NULL).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `idec` | `const: @WebPIDecoder` | Состояние поэтапного декодера WebP. † |
| `last_y` | `@int` | Принимает последнюю строку, достигнутую пошаговым декодером. † |
| `width` | `@int` | Ширина изображения WebP. † |
| `height` | `@int` | Высота изображения WebP. † |
| `stride` | `@int` | Принимает расстояние в байтах между строками декодированного RGB-буфера. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPIDecGetRGB ( const WebPIDecoder * idec , int * last_y , int * width , int * height , int * stride )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPIDecGetRGB`](../image.lm2#L69466):**

```lm2
image\libwebp\WebPIDecGetRGB(input_idec input_last_y input_width input_height input_stride)
```

**Реализация C:** [idec_dec.c:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-877)

Источник: [decode.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-344) · [Адаптер LMX: image.lm2:69452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69452) · [decode.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-351) · [Адаптер LMX: image.lm2:69452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69452)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b2d698f8b40eca13"></a>
## `WebPIDecGetYUV`

Устаревшая версия WebPIDecGetYUVA() без альфа-версии: она будет игнорировать информацию об альфа-версии (если она присутствует). Сохранено для обратной совместимости.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `idec` | `const: @WebPIDecoder` | Состояние поэтапного декодера WebP. † |
| `last_y` | `@int` | Принимает последнюю строку, достигнутую пошаговым декодером. † |
| `u` | `@@uint8_t` | Плоскость цветности U декодированного изображения. † |
| `v` | `@@uint8_t` | Плоскость цветности V декодированного изображения. † |
| `width` | `@int` | Ширина изображения WebP. † |
| `height` | `@int` | Высота изображения WebP. † |
| `stride` | `@int` | Принимает расстояние в байтах между последовательными строками декодированной плоскости яркости. † |
| `uv_stride` | `@int` | Принимает общее расстояние в байтах между последовательными строками плоскостей цветности U и V. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WEBP_INLINE_uint8_t`.

```c
WEBP_NODISCARD static WEBP_INLINE uint8_t * WebPIDecGetYUV ( const WebPIDecoder * idec , int * last_y , uint8_t * * u , uint8_t * * v , int * width , int * height , int * stride , int * uv_stride )
```

**Нативный результат:** `WEBP_NODISCARD WEBP_INLINE uint8_t *`.

**Форма вызова [`WebPIDecGetYUV`](../image.lm2#L69530):**

```lm2
image\libwebp\WebPIDecGetYUV(input_idec input_last_y input_u input_v input_width input_height input_stride input_uv_stride)
```

**Реализация в заголовке:** [decode.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-365) · [Адаптер LMX: image.lm2:69513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69513)

Источник: [decode.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-363) · [Адаптер LMX: image.lm2:69513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69513) · [decode.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-365) · [Адаптер LMX: image.lm2:69513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69513)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_40d124326ab6c82f"></a>
## `WebPIDecGetYUVA`

То же, что и выше, для получения изображения YUVA. Возвращает pointer на плоскость яркости или NULL в случае ошибки. Если информация об альфе отсутствует, будет возвращен pointer альфа «*a» NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `idec` | `const: @WebPIDecoder` | Состояние поэтапного декодера WebP. † |
| `last_y` | `@int` | Принимает последнюю строку, достигнутую пошаговым декодером. † |
| `u` | `@@uint8_t` | Плоскость цветности U декодированного изображения. † |
| `v` | `@@uint8_t` | Плоскость цветности V декодированного изображения. † |
| `a` | `@@uint8_t` | Принимает указатель на плоскость прозрачности либо нулевой указатель при её отсутствии. † |
| `width` | `@int` | Ширина изображения WebP. † |
| `height` | `@int` | Высота изображения WebP. † |
| `stride` | `@int` | Принимает расстояние в байтах между последовательными строками декодированной плоскости яркости. † |
| `uv_stride` | `@int` | Принимает общее расстояние в байтах между последовательными строками плоскостей цветности U и V. † |
| `a_stride` | `@int` | Принимает расстояние в байтах между строками плоскости прозрачности. † |

**Тип результата LMX:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPIDecGetYUVA ( const WebPIDecoder * idec , int * last_y , uint8_t * * u , uint8_t * * v , uint8_t * * a , int * width , int * height , int * stride , int * uv_stride , int * a_stride )
```

**Нативный результат:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова [`WebPIDecGetYUVA`](../image.lm2#L69508):**

```lm2
image\libwebp\WebPIDecGetYUVA(input_idec input_last_y input_u input_v input_a input_width input_height input_stride input_uv_stride input_a_stride)
```

**Реализация C:** [idec_dec.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-893)

Источник: [decode.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-355) · [Адаптер LMX: image.lm2:69489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69489) · [decode.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-358) · [Адаптер LMX: image.lm2:69489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69489)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b7074d203398c28e"></a>
## `WebPIDecode`

Создайте экземпляр нового object инкрементного декодера с запрошенной конфигурацией. Битовый поток можно передать с помощью parameter 'data' и 'data_size', и в этом случае функции будут проанализированы и сохранены в config->input. В противном случае 'data' может быть NULL, и анализ не произойдет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `config` | `@WebPDecoderConfig` | Настройки декодера WebP и описание выходных данных. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPIDecode ( const uint8_t * data , size_t data_size , WebPDecoderConfig * config )
```

**Нативный результат:** `WEBP_NODISCARD WebPIDecoder *`.

**Форма вызова [`WebPIDecode`](../image.lm2#L68298):**

```lm2
image\libwebp\WebPIDecode(input_data input_data_size input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создайте экземпляр нового object инкрементного декодера с запрошенной конфигурацией. Битовый поток можно передать с помощью parameter 'data' и 'data_size', и в этом случае функции будут проанализированы и сохранены в config->input. В противном случае 'data' может быть NULL, и анализ не произойдет.

Обратите внимание, что 'config' также может быть NULL, и в этом случае используется конфигурация по умолчанию. Если 'config' не NULL, он должен пережить object WebPIDecoder, поскольку будут использоваться некоторые ссылки на его field. Внутренняя копия 'config' не создается.

Возвращаемый object WebPIDecoder всегда необходимо удалять, вызывая WebPIDelete(). Возвращает NULL в случае ошибки (и config->status тогда будет отражать состояние ошибки, если оно доступно).

</details>

**Реализация C:** [idec_dec.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-665)

Источник: [decode.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:68285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68285) · [decode.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-502) · [Адаптер LMX: image.lm2:68285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68285)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3decc44ce71f3c18"></a>
## `WebPIDecodedArea`

Общий вызов для получения информации об отображаемой области. Если это не NULL, pointer влево/вправо/ширина/высота заполняются видимой прямоугольной областью. Возвращает NULL в случае, если object инкрементального декодера находится в недопустимом состоянии. В противном случае возвращает pointer на внутреннее представление. Эта structure доступна read-only, привязана к сроку службы WebPIDecoder и не должна изменяться.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `idec` | `const: @WebPIDecoder` | Состояние поэтапного декодера WebP. † |
| `left` | `@int` | Принимает левую координату в пикселях области, которую уже можно отображать. † |
| `top` | `@int` | Принимает верхнюю координату в пикселях области, которую уже можно отображать. † |
| `width` | `@int` | Ширина изображения WebP. † |
| `height` | `@int` | Высота изображения WebP. † |

**Тип результата LMX:** `@WEBP_NODISCARD_const_WebPDecBuffer`.

```c
WEBP_NODISCARD WEBP_EXTERN const WebPDecBuffer * WebPIDecodedArea ( const WebPIDecoder * idec , int * left , int * top , int * width , int * height )
```

**Нативный результат:** `WEBP_NODISCARD const WebPDecBuffer *`.

**Форма вызова [`WebPIDecodedArea`](../image.lm2#L69484):**

```lm2
image\libwebp\WebPIDecodedArea(input_idec input_left input_top input_width input_height)
```

**Реализация C:** [idec_dec.c:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-861)

Источник: [decode.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-372) · [Адаптер LMX: image.lm2:69470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69470) · [decode.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-378) · [Адаптер LMX: image.lm2:69470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69470)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bce7062b00b5902f"></a>
## `WebPIDelete`

Удаляет object WebPIDecoder и связанную с ним memory. Всегда должен вызываться, если WebPINewDecoder, WebPINewRGB или WebPINewYUV завершились успешно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `idec` | `@WebPIDecoder` | Состояние поэтапного декодера WebP. † |

```c
WEBP_EXTERN void WebPIDelete ( WebPIDecoder * idec )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPIDelete`](../image.lm2#L70010):**

```lm2
image\libwebp\WebPIDelete(input_idec)
```

**Реализация C:** [idec_dec.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-693)

Источник: [decode.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-326) · [Адаптер LMX: image.lm2:70004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70004) · [decode.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-328) · [Адаптер LMX: image.lm2:70004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70004)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0c211d5c4434c924"></a>
## `WebPINewDecoder`

Создает новый инкрементный декодер с предоставленным parameter buffer. Этому output_buffer можно передать NULL, и в этом случае используется output buffer по умолчанию (с MODE_RGB). В противном случае сохраняется внутренняя ссылка на 'output_buffer', а это означает, что срок жизни 'output_buffer' должен быть больше, чем у возвращаемого object WebPIDecoder.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output_buffer` | `@WebPDecBuffer` | Описание буфера декодированных пикселей WebP. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewDecoder ( WebPDecBuffer * output_buffer )
```

**Нативный результат:** `WEBP_NODISCARD WebPIDecoder *`.

**Форма вызова [`WebPINewDecoder`](../image.lm2#L69977):**

```lm2
image\libwebp\WebPINewDecoder(input_output_buffer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создает новый инкрементный декодер с предоставленным parameter buffer. Этому output_buffer можно передать NULL, и в этом случае используется output buffer по умолчанию (с MODE_RGB). В противном случае сохраняется внутренняя ссылка на 'output_buffer', а это означает, что срок жизни 'output_buffer' должен быть больше, чем у возвращаемого object WebPIDecoder.

Предоставленное содержимое 'output_buffer' не должно изменяться между вызовами WebPIAppend() или WebPIUpdate(), если для parameter output_buffer.is_external_memory не установлено значение 0. В таком случае разрешено изменять pointer, размер и stride output_buffer.u.RGBA или output_buffer.u.YUVA при условии, что они остаются в допустимых пределах. Все остальные field WebPDecBuffer должны оставаться постоянными между вызовами.

Возвращает NULL, если выделение не удалось.

------------------------------------------------------------------------------ Публичные function

</details>

**Реализация C:** [idec_dec.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-661)

Источник: [idec_dec.c:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-658) · [decode.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-273) · [Адаптер LMX: image.lm2:69968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69968) · [decode.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-285) · [Адаптер LMX: image.lm2:69968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69968)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7ff7f15c485b24fd"></a>
## `WebPINewRGB`

Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить выборки RGB/A, указанные 'csp', в предварительно выделенный buffer 'output_buffer'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `csp` | `WEBP_CSP_MODE` | Выходной цветовой режим, выбирающий порядок каналов, обработку прозрачности и упаковку отсчётов. † |
| `output_buffer` | `@uint8_t` | Необязательный заранее выделенный буфер пикселей либо ноль для внутреннего выделения при начале декодирования. † |
| `output_buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `output_buffer`. † |
| `output_stride` | `int` | Расстояние в байтах между последовательными строками выходного буфера пикселей. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewRGB ( WEBP_CSP_MODE csp , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Нативный результат:** `WEBP_NODISCARD WebPIDecoder *`.

**Форма вызова [`WebPINewRGB`](../image.lm2#L68062):**

```lm2
image\libwebp\WebPINewRGB(input_csp input_output_buffer input_output_buffer_size input_output_stride)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить выборки RGB/A, указанные 'csp', в предварительно выделенный buffer 'output_buffer'. Размер этого buffer составляет не менее 'output_buffer_size', а stride (расстояние в byte между двумя строками развертки) определяется 'output_stride'. Кроме того, output_buffer можно передать NULL, и в этом случае output buffer будет выделен автоматически при запуске декодирования. Цветовое пространство 'csp' учитывается при выделении этого buffer. Все остальные parameter игнорируются. Возвращает NULL, если выделение не удалось или некоторые parameter недействительны.

------------------------------------------------------------------------------ Обертка для WebPINewDecoder

</details>

**Реализация C:** [idec_dec.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-715)

Источник: [idec_dec.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-712) · [decode.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-288) · [Адаптер LMX: image.lm2:68046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68046) · [decode.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-298) · [Адаптер LMX: image.lm2:68046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68046)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0059a7469d5b820e"></a>
## `WebPINewYUV`

Устаревшая версия выше, без альфа-плоскости. Сохранено для обратной совместимости.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `luma` | `@uint8_t` | Плоскость яркости декодированного изображения. † |
| `luma_size` | `size_t` | Длина или размер данных, на которые ссылается `luma`. † |
| `luma_stride` | `int` | Расстояние в байтах между строками целевой плоскости яркости. † |
| `u` | `@uint8_t` | Плоскость цветности U декодированного изображения. † |
| `u_size` | `size_t` | Длина или размер данных, на которые ссылается `u`. † |
| `u_stride` | `int` | Расстояние в байтах между строками целевой плоскости цветности U. † |
| `v` | `@uint8_t` | Плоскость цветности V декодированного изображения. † |
| `v_size` | `size_t` | Длина или размер данных, на которые ссылается `v`. † |
| `v_stride` | `int` | Расстояние в байтах между строками целевой плоскости цветности V. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewYUV ( uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride )
```

**Нативный результат:** `WEBP_NODISCARD WebPIDecoder *`.

**Форма вызова [`WebPINewYUV`](../image.lm2#L69760):**

```lm2
image\libwebp\WebPINewYUV(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
```

**Реализация C:** [idec_dec.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-782)

Источник: [decode.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-319) · [Адаптер LMX: image.lm2:69738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69738) · [decode.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-321) · [Адаптер LMX: image.lm2:69738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69738)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2cee5b557c32f941"></a>
## `WebPINewYUVA`

Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить необработанные образцы яркости/цветности в предварительно выделенные плоскости, если они предоставлены. Плоскость яркости определяется pointer 'luma', размером 'luma_size' и stride 'luma_stride'. Аналогично, плоскость цветности-u задается parameter 'u', 'u_size'  и 'u_stride', а плоскость цветности-v — 'v' и 'v_size'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `luma` | `@uint8_t` | Плоскость яркости декодированного изображения. † |
| `luma_size` | `size_t` | Длина или размер данных, на которые ссылается `luma`. † |
| `luma_stride` | `int` | Расстояние в байтах между строками целевой плоскости яркости. † |
| `u` | `@uint8_t` | Плоскость цветности U декодированного изображения. † |
| `u_size` | `size_t` | Длина или размер данных, на которые ссылается `u`. † |
| `u_stride` | `int` | Расстояние в байтах между строками целевой плоскости цветности U. † |
| `v` | `@uint8_t` | Плоскость цветности V декодированного изображения. † |
| `v_size` | `size_t` | Длина или размер данных, на которые ссылается `v`. † |
| `v_stride` | `int` | Расстояние в байтах между строками целевой плоскости цветности V. † |
| `a` | `@uint8_t` | Необязательная выходная плоскость прозрачности либо ноль при отсутствии предоставленного буфера прозрачности. † |
| `a_size` | `size_t` | Длина или размер данных, на которые ссылается `a`. † |
| `a_stride` | `int` | Расстояние в байтах между строками предоставленной плоскости прозрачности. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewYUVA ( uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride , uint8_t * a , size_t a_size , int a_stride )
```

**Нативный результат:** `WEBP_NODISCARD WebPIDecoder *`.

**Форма вызова [`WebPINewYUVA`](../image.lm2#L69733):**

```lm2
image\libwebp\WebPINewYUVA(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride input_a input_a_size input_a_stride)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить необработанные образцы яркости/цветности в предварительно выделенные плоскости, если они предоставлены. Плоскость яркости определяется pointer 'luma', размером 'luma_size' и stride 'luma_stride'. Аналогично, плоскость цветности-u задается parameter 'u', 'u_size'  и 'u_stride', а плоскость цветности-v — 'v' и 'v_size'.

То же самое и с альфа-плоскостью. pointer 'a' можно передать через NULL, если плоскость прозрачности не интересует. И наоборот, 'luma' может быть передан NULL, если предварительно выделенные плоскости не указаны. В этом случае output buffer будет автоматически выделен (с помощью MODE_YUVA) при запуске декодирования.

Все parameter тогда игнорируются. Возвращает NULL, если выделение не удалось или parameter недействителен.

</details>

**Реализация C:** [idec_dec.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-739)

Источник: [decode.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-302) · [Адаптер LMX: image.lm2:69703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69703) · [decode.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-313) · [Адаптер LMX: image.lm2:69703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69703)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ef922be3d8759220"></a>
## `WebPIUpdate`

Вариант вышеуказанной function, который будет использоваться, когда buffer данных с самого начала содержит частичные данные. В этом случае buffer данных не копируется во внутреннюю memory. Обратите внимание, что значение pointer 'data' может меняться между вызовами WebPIUpdate, например, когда размер buffer данных изменяется для соответствия большим данным.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `idec` | `@WebPIDecoder` | Состояние поэтапного декодера WebP. † |
| `data` | `const: @uint8_t` | Закодированные данные изображения WebP. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |

**Тип результата LMX:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPIUpdate ( WebPIDecoder * idec , const uint8_t * data , size_t data_size )
```

**Нативный результат:** `VP8StatusCode`.

**Форма вызова [`WebPIUpdate`](../image.lm2#L68857):**

```lm2
image\libwebp\WebPIUpdate(input_idec input_data input_data_size)
```

**Реализация C:** [idec_dec.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-825)

Источник: [decode.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-336) · [Адаптер LMX: image.lm2:68836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68836) · [decode.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-341) · [Адаптер LMX: image.lm2:68836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68836)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_1b850d7d394cb499"></a>
## `WebPInitDecBuffer`

Инициализируйте structure как пустую. Должен быть вызван перед любым другим использованием. Возвращает false в случае несоответствия версий

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@WebPDecBuffer` | Описание буфера декодированных пикселей WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPInitDecBuffer ( WebPDecBuffer * buffer )
```

**Нативный результат:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова [`WebPInitDecBuffer`](../image.lm2#L69954):**

```lm2
image\libwebp\WebPInitDecBuffer(input_buffer)
```

**Реализация в заголовке:** [decode.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-224) · [Адаптер LMX: image.lm2:69947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69947)

Источник: [decode.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-222) · [Адаптер LMX: image.lm2:69947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69947) · [decode.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-224) · [Адаптер LMX: image.lm2:69947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69947)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_75c532d2ee127464"></a>
## `WebPInitDecBufferInternal`

Внутренняя, с проверкой версии, точка входа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@WebPDecBuffer` | Описание буфера декодированных пикселей WebP. † |
| `arg2` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPInitDecBufferInternal ( WebPDecBuffer * , int )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPInitDecBufferInternal`](../image.lm2#L68818):**

```lm2
image\libwebp\WebPInitDecBufferInternal(input_arg1 input_arg2)
```

<details>
<summary>Подробности из документации библиотеки</summary>

-------------------------------------------------------------- Конструкторы/деструкторы

</details>

**Реализация C:** [buffer_dec.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=ru#line-233)

Источник: [buffer_dec.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=ru#line-230) · [decode.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-219) · [Адаптер LMX: image.lm2:68810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68810) · [decode.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-220) · [Адаптер LMX: image.lm2:68810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68810) · [buffer_dec.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=ru#line-233)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_f5a5d54ac7373102"></a>
## `WebPInitDecoderConfig`

Инициализируйте конфигурацию как пустую. Эту function всегда следует вызывать первой, если не требуется вызывать WebPGetFeatures(). Возвращает false в случае несоответствующей версии.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `@WebPDecoderConfig` | Настройки декодера WebP и описание выходных данных. † |

**Тип результата LMX:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPInitDecoderConfig ( WebPDecoderConfig * config )
```

**Нативный результат:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова [`WebPInitDecoderConfig`](../image.lm2#L69989):**

```lm2
image\libwebp\WebPInitDecoderConfig(input_config)
```

**Реализация в заголовке:** [decode.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:69982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69982)

Источник: [decode.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-478) · [Адаптер LMX: image.lm2:69982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69982) · [decode.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:69982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69982)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a70d581cb47c50cf"></a>
## `WebPInitDecoderConfigInternal`

Внутренняя, с проверкой версии, точка входа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@WebPDecoderConfig` | Настройки декодера WebP и описание выходных данных. † |
| `arg2` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPInitDecoderConfigInternal ( WebPDecoderConfig * , int )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPInitDecoderConfigInternal`](../image.lm2#L68831):**

```lm2
image\libwebp\WebPInitDecoderConfigInternal(input_arg1 input_arg2)
```

<details>
<summary>Подробности из документации библиотеки</summary>

------------------------------------------------------------------------------ Расширенное декодирование API

</details>

**Реализация C:** [webp_dec.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-739)

Источник: [webp_dec.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-736) · [decode.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:68823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68823) · [decode.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-475) · [Адаптер LMX: image.lm2:68823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68823) · [webp_dec.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-739)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_f6024dfd2dc0da83"></a>
## `WebPIsAlphaMode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mode` | `WEBP_CSP_MODE` | Цветовой режим, проверяемый на наличие прозрачности, предварительного умножения компонентов либо представления RGB. † |

**Тип результата LMX:** `int`.

```c
static WEBP_INLINE int WebPIsAlphaMode ( WEBP_CSP_MODE mode )
```

**Нативный результат:** `WEBP_INLINE int`.

**Форма вызова [`WebPIsAlphaMode`](../image.lm2#L67552):**

```lm2
image\libwebp\WebPIsAlphaMode(input_mode)
```

**Реализация в заголовке:** [decode.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-171) · [Адаптер LMX: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67547)

Источник: [decode.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-171) · [Адаптер LMX: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67547)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_488d43f9ec949f60"></a>
## `WebPIsPremultipliedMode`

Несколько полезных макросов:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mode` | `WEBP_CSP_MODE` | Цветовой режим, проверяемый на наличие прозрачности, предварительного умножения компонентов либо представления RGB. † |

**Тип результата LMX:** `int`.

```c
static WEBP_INLINE int WebPIsPremultipliedMode ( WEBP_CSP_MODE mode )
```

**Нативный результат:** `WEBP_INLINE int`.

**Форма вызова [`WebPIsPremultipliedMode`](../image.lm2#L67558):**

```lm2
image\libwebp\WebPIsPremultipliedMode(input_mode)
```

**Реализация в заголовке:** [decode.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-166) · [Адаптер LMX: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67547)

Источник: [decode.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-165) · [Адаптер LMX: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67547) · [decode.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-166) · [Адаптер LMX: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67547)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2dee8587081f65cc"></a>
## `WebPIsRGBMode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mode` | `WEBP_CSP_MODE` | Цветовой режим, проверяемый на наличие прозрачности, предварительного умножения компонентов либо представления RGB. † |

**Тип результата LMX:** `int`.

```c
static WEBP_INLINE int WebPIsRGBMode ( WEBP_CSP_MODE mode )
```

**Нативный результат:** `WEBP_INLINE int`.

**Форма вызова [`WebPIsRGBMode`](../image.lm2#L67563):**

```lm2
image\libwebp\WebPIsRGBMode(input_mode)
```

**Реализация в заголовке:** [decode.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67547)

Источник: [decode.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67547)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_07bd0548b060a900"></a>
## `WebPMalloc`

Выделяет 'size' byte memory. Возвращает NULL в случае ошибки. memory необходимо освободить, вызвав WebPFree(). Эта function доступна в базовой библиотеке 'libwebp'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Число байтов выделяемого буфера, впоследствии освобождаемого через WebPFree. † |

**Тип результата LMX:** `@WEBP_NODISCARD_void`.

```c
WEBP_NODISCARD WEBP_EXTERN void * WebPMalloc ( size_t size )
```

**Нативный результат:** `WEBP_NODISCARD void *`.

**Фрагмент исходного примера:**

```c

if (!ExUtilReadFileToWebPData(argv[0], &args->argv_data)) {
  return 0;
}
args->own_argv = 1;
args->argv = (const char**)WebPMalloc(MAX_ARGC * sizeof(*args->argv));
if (args->argv == NULL) {
  ExUtilDeleteCommandLineArguments(args);
  return 0;
}

argc = 0;
for (cur = strtok((char*)args->argv_data.bytes, sep);
```

Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMalloc`](../image.lm2#L70217):**

```lm2
image\libwebp\WebPMalloc(input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Публичные function API.

</details>

**Реализация C:** [utils.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=ru#line-226)

Источник: [utils.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=ru#line-224) · [types.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=ru#line-81) · [Адаптер LMX: image.lm2:70210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70210) · [types.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=ru#line-84) · [Адаптер LMX: image.lm2:70210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70210) · [example_util.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fexample_util.c&lang=ru#line-106)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_338aa5b20e2e9a84"></a>
## `WebPMemoryWrite`

Пользовательский модуль записи, который будет использоваться с WebPMemoryWriter, как custom_ptr. По завершении write.mem и write.size будут хранить закодированные данные. write.mem необходимо освободить, вызвав WebPMemoryWriterClear.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uint8_t` | Очередной блок закодированных байтов WebP для добавления в записываемый буфер памяти. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `picture` | `const: @WebPPicture` | Описание изображения WebP, используемое кодером. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPMemoryWrite ( const uint8_t * data , size_t data_size , const WebPPicture * picture )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPMemoryWrite`](../image.lm2#L68314):**

```lm2
image\libwebp\WebPMemoryWrite(input_data input_data_size input_picture)
```

**Реализация C:** [picture_enc.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-197)

Источник: [encode.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-261) · [Адаптер LMX: image.lm2:68303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68303) · [encode.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-264) · [Адаптер LMX: image.lm2:68303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68303)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_112432d11545be18"></a>
## `WebPMemoryWriterClear`

Для освобождения memory write->mem необходимо вызвать следующую команду. Сам object 'writer' не освобождается.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@WebPMemoryWriter` | Состояние записи в память с накопленным закодированным буфером, его размером и вместимостью. † |

```c
WEBP_EXTERN void WebPMemoryWriterClear ( WebPMemoryWriter * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPMemoryWriterClear`](../image.lm2#L70048):**

```lm2
image\libwebp\WebPMemoryWriterClear(input_writer)
```

**Реализация C:** [picture_enc.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-229)

Источник: [encode.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-258) · [Адаптер LMX: image.lm2:70042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70042) · [encode.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-260) · [Адаптер LMX: image.lm2:70042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70042)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d1f8d903f7ae051a"></a>
## `WebPMemoryWriterInit`

Перед любым использованием необходимо сначала вызвать следующее.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@WebPMemoryWriter` | Состояние записи в память с накопленным закодированным буфером, его размером и вместимостью. † |

```c
WEBP_EXTERN void WebPMemoryWriterInit ( WebPMemoryWriter * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPMemoryWriterInit`](../image.lm2#L70055):**

```lm2
image\libwebp\WebPMemoryWriterInit(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

------------------------------------------------------------------------------
WebPMemoryWriter: запись в memory.

</details>

**Реализация C:** [picture_enc.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-191)

Источник: [picture_enc.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-188) · [encode.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-255) · [Адаптер LMX: image.lm2:70042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70042) · [encode.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-256) · [Адаптер LMX: image.lm2:70042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70042)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_92cd8b0256c94397"></a>
## `WebPMuxAssemble`

Собирает все фрагменты в format WebP RIFF и возвращает в format 'assembled_data'. Эта function также проверяет object мультиплексора. Примечание. Содержимое 'assembled_data' будет проигнорировано и перезаписано. Кроме того, содержимое 'assembled_data' выделяется с помощью WebPMalloc() и не принадлежит object 'mux'. Он должен быть освобожден вызывающей стороной путем вызова WebPDataClear(). Всегда безопасно вызывать WebPDataClear() по возвращении, даже в случае ошибки. parameter: mux - object (вход/выход), фрагменты которого должны быть собраны. assembled_data - (out) assembled данные WebP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `@WebPMux` | [in,out] Object, chunks которого требуется собрать. |
| `assembled_data` | `@WebPData` | [out] Собранные WebP data. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxAssemble ( WebPMux * mux , WebPData * assembled_data )
```

**Результат:** WEBP_MUX_BAD_DATA — если object мультиплексирования недействителен.
WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или assembled_data — ошибка распределения memory NULL.
WEBP_MUX_MEMORY_ERROR - on.
WEBP_MUX_OK - об успехе.

**Фрагмент исходного примера:**

```c
}

static int WriteWebP(WebPMux* const mux, const char* filename) {
  int ok;
  WebPData webp_data;
  const WebPMuxError err = WebPMuxAssemble(mux, &webp_data);
  if (err != WEBP_MUX_OK) {
    fprintf(stderr, "Error (%s) assembling the WebP file.\n", ErrorString(err));
    return 0;
  }
  ok = WriteData(filename, &webp_data);
  WebPDataClear(&webp_data);
  return ok;
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxAssemble`](../image.lm2#L68930):**

```lm2
image\libwebp\WebPMuxAssemble(input_mux input_assembled_data)
```

**Реализация C:** [muxedit.c:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-610)

Источник: [mux.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-386) · [Адаптер LMX: image.lm2:68917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68917) · [mux.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-401) · [Адаптер LMX: image.lm2:68917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68917) · [webpmux.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-434) · [mux.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-395) · [Адаптер LMX: image.lm2:68917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68917) · [mux.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-394) · [Адаптер LMX: image.lm2:68917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68917)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_4e495e7a65bdb14b"></a>
## `WebPMuxCreate`

Создает object мультиплексирования из необработанных данных, заданных в format WebP RIFF. parameter: битовый поток - (in) данные битового потока в format WebP RIFF copy_data - (in) value 1 указывает, что данные WILL копируются в object мультиплексора, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать в течение всего времени существования object мультиплексирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bitstream` | `const: @WebPData` | [in] Bitstream data в формате WebP RIFF. |
| `copy_data` | `int` | [in] Copy flag: 1 копирует данные в mux object, 0 сохраняет reference. Без копирования данные должны существовать всё время жизни mux object. |

**Тип результата LMX:** `@WEBP_NODISCARD_WEBP_INLINE_WebPMux`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPMux * WebPMuxCreate ( const WebPData * bitstream , int copy_data )
```

**Результат:** pointer на object мультиплексирования, созданный на основе заданных данных — в случае успеха.
NULL — В случае неверных данных или ошибки memory.

**Фрагмент исходного примера:**

```c

static int CreateMux(const char* const filename, WebPMux** mux) {
  WebPData bitstream;
  assert(mux != NULL);
  if (!ExUtilReadFileToWebPData(filename, &bitstream)) return 0;
  *mux = WebPMuxCreate(&bitstream, 1);
  WebPDataClear(&bitstream);
  if (*mux != NULL) return 1;
  WFPRINTF(stderr, "Failed to create mux object from file %s.\n",
           (const W_CHAR*)filename);
  return 0;
}

```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxCreate`](../image.lm2#L69295):**

```lm2
image\libwebp\WebPMuxCreate(input_bitstream input_copy_data)
```

**Реализация в заголовке:** [mux.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-140) · [Адаптер LMX: image.lm2:69282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69282)

Источник: [mux.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-130) · [Адаптер LMX: image.lm2:69282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69282) · [mux.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-140) · [Адаптер LMX: image.lm2:69282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69282) · [webpmux.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-403) · [mux.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-132) · [Адаптер LMX: image.lm2:69282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69282) · [mux.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:69282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69282)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c67f2c99f5ae8dc2"></a>
## `WebPMuxCreateInternal`

------------------------------------------------------------------------------ Создайте мультиплексный object из данных WebP-RIFF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @WebPData` | Описание байтового буфера WebP с данными и длиной. † |
| `arg2` | `int` | Ненулевое значение копирует переданные данные WebP, ноль разрешает объекту контейнера ссылаться на них. † |
| `arg3` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WebPMux`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPMux * WebPMuxCreateInternal ( const WebPData * , int , int )
```

**Нативный результат:** `WEBP_NODISCARD WebPMux *`.

**Форма вызова [`WebPMuxCreateInternal`](../image.lm2#L69310):**

```lm2
image\libwebp\WebPMuxCreateInternal(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [muxread.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-187)

Источник: [muxread.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-184) · [mux.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-127) · [Адаптер LMX: image.lm2:69300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69300) · [muxread.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-187)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_4ae08005508cae8b"></a>
## `WebPMuxDelete`

Удаляет object мультиплексирования. parameter: mux - object (вход/выход), который необходимо удалить.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `@WebPMux` | [in,out] Object, который требуется удалить. |

```c
WEBP_EXTERN void WebPMuxDelete ( WebPMux * mux )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
    }
  }

 End:
  if (!ok) {
    WebPMuxDelete(new_mux);
    new_mux = NULL;
  }
  return new_mux;
}

static int ParseFrameArgs(const char* args, WebPMuxFrameInfo* const info) {
  int dispose_method, unused;
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxDelete`](../image.lm2#L70065):**

```lm2
image\libwebp\WebPMuxDelete(input_mux)
```

**Реализация C:** [muxedit.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-65)

Источник: [mux.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-118) · [Адаптер LMX: image.lm2:70060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70060) · [mux.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-121) · [Адаптер LMX: image.lm2:70060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70060) · [webpmux.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-478) · [mux.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-120) · [Адаптер LMX: image.lm2:70060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70060)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7b617a39a3d0712a"></a>
## `WebPMuxDeleteChunk`

Удаляет чанк с заданным 'fourcc' из object мультиплексирования. parameter: mux - object (входной/выходной), из которого необходимо удалить чанк fourcc - (in) array символов, содержащий Fourcc чанка; например, "ICCP", "XMP ", "EXIF" и т. д.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `@WebPMux` | [in,out] Object, из которого удаляется chunk. |
| `fourcc` | `const: @[]char` | [in] Character array с FOURCC chunk, например ICCP, XMP или EXIF. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxDeleteChunk ( WebPMux * mux , const char fourcc [ 4 ] )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если mux или fourcc равен NULL или fourcc соответствует фрагменту изображения.
WEBP_MUX_NOT_FOUND — если мультиплексор не содержит чанка с заданным fourcc.
WEBP_MUX_OK - об успехе.

**Фрагмент исходного примера:**

```c
case ACTION_STRIP: {
  ok = CreateMux(config->input, &mux);
  if (!ok) goto Err2;
  if (config->type == FEATURE_ICCP || config->type == FEATURE_EXIF ||
      config->type == FEATURE_XMP) {
    err = WebPMuxDeleteChunk(mux, kFourccList[config->type]);
    if (err != WEBP_MUX_OK) {
      ERROR_GOTO3("ERROR (%s): Could not strip the %s.\n",
                  ErrorString(err), kDescriptions[config->type], Err2);
    }
  } else {
    ERROR_GOTO1("ERROR: Invalid feature for action 'strip'.\n", Err2);
    break;
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxDeleteChunk`](../image.lm2#L68875):**

```lm2
image\libwebp\WebPMuxDeleteChunk(input_mux input_fourcc)
```

<details>
<summary>Подробности из документации библиотеки</summary>

------------------------------------------------------------------------------ Удалить API(s).

</details>

**Реализация C:** [muxedit.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-386)

Источник: [muxedit.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-383) · [mux.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-188) · [Адаптер LMX: image.lm2:68862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68862) · [mux.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-198) · [Адаптер LMX: image.lm2:68862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68862) · [webpmux.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-1213) · [mux.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-191) · [Адаптер LMX: image.lm2:68862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68862) · [mux.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-190) · [Адаптер LMX: image.lm2:68862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68862)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b1f340c9d7d08b34"></a>
## `WebPMuxDeleteFrame`

Удаляет frame из object мультиплексирования. nth=0 имеет особое значение — последняя позиция. parameter: mux - object (входной/выходной), из которого должен быть удален frame nth - (in) Позиция, из которой должен быть удален frame

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `@WebPMux` | [in,out] Object, из которого удаляется frame. |
| `nth` | `uint32_t` | [in] Position удаляемого frame. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxDeleteFrame ( WebPMux * mux , uint32_t nth )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор равен NULL.
WEBP_MUX_NOT_FOUND - . Если перед удалением в object мультиплексирования меньше n-ных frame.
WEBP_MUX_OK - об успехе.

**Форма вызова [`WebPMuxDeleteFrame`](../image.lm2#L69004):**

```lm2
image\libwebp\WebPMuxDeleteFrame(input_mux input_nth)
```

**Реализация C:** [muxedit.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-391)

Источник: [mux.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-275) · [Адаптер LMX: image.lm2:68993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68993) · [mux.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-285) · [Адаптер LMX: image.lm2:68993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68993) · [mux.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-278) · [Адаптер LMX: image.lm2:68993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68993) · [mux.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-279) · [Адаптер LMX: image.lm2:68993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68993)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0d295b5817b0c8a5"></a>
## `WebPMuxGetAnimationParams`

Получает parameter анимации из object мультиплексирования. parameter: mux — object (in), из которого извлекаются parameter анимации. params — parameter анимации (out), извлеченные из фрагмента ANIM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `const: @WebPMux` | [in] Object, из которого извлекаются animation parameters. |
| `params` | `@WebPMuxAnimParams` | [out] Animation parameters, извлечённые из ANIM chunk. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetAnimationParams ( const WebPMux * mux , WebPMuxAnimParams * params )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или параметры равны NULL.
WEBP_MUX_NOT_FOUND - , если чанк ANIM отсутствует в object мультиплексирования.
WEBP_MUX_OK - об успехе.

**Фрагмент исходного примера:**

```c
const WebPChunkId id = WEBP_CHUNK_ANMF;
const char* const type_str = "frame";
int nFrames;

WebPMuxAnimParams params;
err = WebPMuxGetAnimationParams(mux, &params);
assert(err == WEBP_MUX_OK);
printf("Background color : 0x%.8X  Loop Count : %d\n",
       params.bgcolor, params.loop_count);

err = WebPMuxNumChunks(mux, id, &nFrames);
assert(err == WEBP_MUX_OK);

```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxGetAnimationParams`](../image.lm2#L69585):**

```lm2
image\libwebp\WebPMuxGetAnimationParams(input_mux input_params)
```

**Реализация C:** [muxread.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-515)

Источник: [mux.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-312) · [Адаптер LMX: image.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69574) · [mux.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-320) · [Адаптер LMX: image.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69574) · [webpmux.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-223) · [mux.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-314) · [Адаптер LMX: image.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69574) · [mux.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-315) · [Адаптер LMX: image.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69574)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2e8cb8d63b3f2d90"></a>
## `WebPMuxGetCanvasSize`

Получает размер холста из object мультиплексирования. Примечание. Этот method предполагает, что чанк VP8X, если он присутствует, обновлен. То есть object мультиплексора не изменялся с момента последнего вызова WebPMuxAssemble() или WebPMuxCreate(). parameter: mux — object (in), из которого нужно получить размер холста, ширина — ширина холста (out), высота — высота холста (out).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `const: @WebPMux` | [in] Object, из которого извлекается canvas size. |
| `width` | `@int` | [out] Ширина canvas. |
| `height` | `@int` | [out] Высота canvas. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetCanvasSize ( const WebPMux * mux , int * width , int * height )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор, ширина или высота равны NULL.
WEBP_MUX_BAD_DATA - , если фрагмент VP8X/VP8/VP8L  или размер холста недействителен.
WEBP_MUX_OK - об успехе.

**Фрагмент исходного примера:**

```c

static WebPMuxError DisplayInfo(const WebPMux* mux) {
  int width, height;
  uint32_t flag;

  WebPMuxError err = WebPMuxGetCanvasSize(mux, &width, &height);
  assert(err == WEBP_MUX_OK);  // As WebPMuxCreate() was successful earlier.
  printf("Canvas size: %d x %d\n", width, height);

  err = WebPMuxGetFeatures(mux, &flag);
  RETURN_IF_ERROR("Failed to retrieve features\n");

  if (flag == 0) {
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxGetCanvasSize`](../image.lm2#L69603):**

```lm2
image\libwebp\WebPMuxGetCanvasSize(input_mux input_width input_height)
```

**Реализация C:** [muxread.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-374)

Источник: [mux.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-344) · [Адаптер LMX: image.lm2:69590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69590) · [mux.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-356) · [Адаптер LMX: image.lm2:69590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69590) · [webpmux.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-196) · [mux.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-351) · [Адаптер LMX: image.lm2:69590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69590) · [mux.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-349) · [Адаптер LMX: image.lm2:69590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69590) · [mux.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-350) · [Адаптер LMX: image.lm2:69590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69590)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_52e3cd93051553c8"></a>
## `WebPMuxGetChunk`

Получает ссылку на данные фрагмента с идентификатором 'fourcc' в object mux. Вызывающий код НЕ должен освобождать возвращённые данные. parameter: mux — (in) object, из которого извлекаются данные фрагмента; fourcc — (in) array символов с кодом fourcc фрагмента, например "ICCP", "XMP ", "EXIF"; chunk_data — (out) возвращаемые данные фрагмента.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `const: @WebPMux` | [in] Object, из которого извлекаются chunk data. |
| `fourcc` | `const: @[]char` | [in] Character array с FOURCC chunk, например ICCP, XMP или EXIF. |
| `chunk_data` | `@WebPData` | [out] Возвращаемые chunk data. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetChunk ( const WebPMux * mux , const char fourcc [ 4 ] , WebPData * chunk_data )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если mux, fourcc или chunk_data — это NULL или если fourcc соответствует фрагменту изображения.
WEBP_MUX_NOT_FOUND — если мультиплексор не содержит чанка с заданным идентификатором.
WEBP_MUX_OK - об успехе.

**Фрагмент исходного примера:**

```c
  }
}

if (flag & ICCP_FLAG) {
  WebPData icc_profile;
  err = WebPMuxGetChunk(mux, "ICCP", &icc_profile);
  assert(err == WEBP_MUX_OK);
  printf("Size of the ICC profile data: %d\n", (int)icc_profile.size);
}

if (flag & EXIF_FLAG) {
  WebPData exif;
  err = WebPMuxGetChunk(mux, "EXIF", &exif);
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxGetChunk`](../image.lm2#L69569):**

```lm2
image\libwebp\WebPMuxGetChunk(input_mux input_fourcc input_chunk_data)
```

**Реализация C:** [muxread.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-437)

Источник: [mux.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-173) · [Адаптер LMX: image.lm2:69553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69553) · [mux.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:69553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69553) · [webpmux.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-270) · [mux.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-179) · [Адаптер LMX: image.lm2:69553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69553) · [mux.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:69553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69553) · [mux.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:69553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69553)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8f8c59b620975263"></a>
## `WebPMuxGetFeatures`

Получает flag функций из object мультиплексирования. Примечание. Этот method предполагает, что чанк VP8X, если он присутствует, обновлен. То есть object мультиплексора не изменялся с момента последнего вызова WebPMuxAssemble() или WebPMuxCreate(). parameter: mux — object (in), из которого должны быть извлечены функции, flag — (out) flag, указывающие, какие функции присутствуют в object мультиплексирования. Это будет OR с различными значениями flag. Enum 'WebPFeatureFlags' можно использовать для проверки отдельных значений flag.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `const: @WebPMux` | [in] Object, из которого извлекаются features. |
| `flags` | `@uint32_t` | [out] Bitwise OR flags присутствующих features mux object; отдельные flags проверяются через enum WebPFeatureFlags. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetFeatures ( const WebPMux * mux , uint32_t * flags )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или flag имеют значение NULL.
WEBP_MUX_BAD_DATA - , если фрагмент VP8X/VP8/VP8L  или размер холста недействителен.
WEBP_MUX_OK - об успехе.

**Фрагмент исходного примера:**

```c

WebPMuxError err = WebPMuxGetCanvasSize(mux, &width, &height);
assert(err == WEBP_MUX_OK);  // As WebPMuxCreate() was successful earlier.
printf("Canvas size: %d x %d\n", width, height);

err = WebPMuxGetFeatures(mux, &flag);
RETURN_IF_ERROR("Failed to retrieve features\n");

if (flag == 0) {
  printf("No features present.\n");
  return err;
}

```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxGetFeatures`](../image.lm2#L69622):**

```lm2
image\libwebp\WebPMuxGetFeatures(input_mux input_flags)
```

**Реализация C:** [muxread.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-381)

Источник: [mux.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-359) · [Адаптер LMX: image.lm2:69608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69608) · [mux.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-372) · [Адаптер LMX: image.lm2:69608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69608) · [webpmux.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-200) · [mux.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-365) · [Адаптер LMX: image.lm2:69608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69608) · [mux.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-364) · [Адаптер LMX: image.lm2:69608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69608)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_546caf516e3a1cb7"></a>
## `WebPMuxGetFrame`

Получает n-й frame из object мультиплексирования. Содержимое «frame->bitstream» выделяется с помощью WebPMalloc() и не принадлежит object 'mux'. Он должен быть освобожден вызывающей стороной путем вызова WebPDataClear(). nth=0 имеет особое значение — последняя позиция. parameter: mux — object (in), из которого должна быть получена информация nth — index (in) frame в frame object мультиплексирования — (out) данные возвращенного frame

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `const: @WebPMux` | [in] Object, из которого извлекаются сведения. |
| `nth` | `uint32_t` | [in] Index frame в mux object. |
| `frame` | `@WebPMuxFrameInfo` | [out] Данные возвращаемого frame. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetFrame ( const WebPMux * mux , uint32_t nth , WebPMuxFrameInfo * frame )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или frame равен NULL.
WEBP_MUX_NOT_FOUND - , если в object мультиплексирования меньше n-ных frame.
WEBP_MUX_BAD_DATA — если n-й фрагмент frame в мультиплексоре недействителен.
WEBP_MUX_MEMORY_ERROR - ошибка memory allocation.
WEBP_MUX_OK - об успехе.

**Фрагмент исходного примера:**

```c
printf("No.: width height alpha x_offset y_offset ");
printf("duration   dispose blend ");
printf("image_size  compression\n");
for (i = 1; i <= nFrames; i++) {
  WebPMuxFrameInfo frame;
  err = WebPMuxGetFrame(mux, i, &frame);
  if (err == WEBP_MUX_OK) {
    WebPBitstreamFeatures features;
    const VP8StatusCode status = WebPGetFeatures(
        frame.bitstream.bytes, frame.bitstream.size, &features);
    assert(status == VP8_STATUS_OK);  // Checked by WebPMuxCreate().
    (void)status;
    printf("%3d: %5d %5d %5s %8d %8d ", i, features.width,
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxGetFrame`](../image.lm2#L69643):**

```lm2
image\libwebp\WebPMuxGetFrame(input_mux input_nth input_frame)
```

**Реализация C:** [muxread.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-494)

Источник: [mux.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-257) · [Адаптер LMX: image.lm2:69627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69627) · [mux.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-272) · [Адаптер LMX: image.lm2:69627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69627) · [webpmux.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-239) · [mux.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-265) · [Адаптер LMX: image.lm2:69627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69627) · [mux.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-263) · [Адаптер LMX: image.lm2:69627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69627) · [mux.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-264) · [Адаптер LMX: image.lm2:69627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69627)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_98e2050dd796478f"></a>
## `WebPMuxNew`

Создает пустой object мультиплексирования.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@WEBP_NODISCARD_WEBP_INLINE_WebPMux`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPMux * WebPMuxNew ( void )
```

**Результат:** pointer на вновь созданный пустой object мультиплексора.
Или NULL в случае ошибки memory.

**Фрагмент исходного примера:**

```c
  WebPDataClear(&webp_data);
  return ok;
}

static WebPMux* DuplicateMuxHeader(const WebPMux* const mux) {
  WebPMux* new_mux = WebPMuxNew();
  WebPMuxAnimParams p;
  WebPMuxError err;
  int i;
  int ok = 1;

  if (new_mux == NULL) return NULL;

```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxNew`](../image.lm2#L69806):**

```lm2
image\libwebp\WebPMuxNew()
```

**Реализация в заголовке:** [mux.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-114) · [Адаптер LMX: image.lm2:69799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69799)

Источник: [mux.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-110) · [Адаптер LMX: image.lm2:69799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69799) · [mux.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-114) · [Адаптер LMX: image.lm2:69799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69799) · [webpmux.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-445)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_553417cff9b70485"></a>
## `WebPMuxNumChunks`

Получает количество фрагментов с заданным 'id' в object мультиплексирования. parameter: mux - object (in), из которого должна быть получена информация. id - идентификатор чанка (in), указывающий type чанка. num_elements - (out) Количество чанков с заданным идентификатором чанка.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `const: @WebPMux` | [in] Object, из которого извлекаются сведения. |
| `id` | `WebPChunkId` | [in] Chunk ID, определяющий тип chunk. |
| `num_elements` | `@int` | [out] Число chunks с заданным chunk ID. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxNumChunks ( const WebPMux * mux , WebPChunkId id , int * num_elements )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор, или num_elements — NULL.
WEBP_MUX_OK - on успешно.

**Фрагмент исходного примера:**

```c
err = WebPMuxGetAnimationParams(mux, &params);
assert(err == WEBP_MUX_OK);
printf("Background color : 0x%.8X  Loop Count : %d\n",
       params.bgcolor, params.loop_count);

err = WebPMuxNumChunks(mux, id, &nFrames);
assert(err == WEBP_MUX_OK);

printf("Number of %ss: %d\n", type_str, nFrames);
if (nFrames > 0) {
  int i;
  printf("No.: width height alpha x_offset y_offset ");
  printf("duration   dispose blend ");
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxNumChunks`](../image.lm2#L69548):**

```lm2
image\libwebp\WebPMuxNumChunks(input_mux input_id input_num_elements)
```

**Реализация C:** [muxread.c:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-553)

Источник: [mux.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:69535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69535) · [mux.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-383) · [Адаптер LMX: image.lm2:69535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69535) · [webpmux.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-228) · [mux.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-378) · [Адаптер LMX: image.lm2:69535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69535) · [mux.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-377) · [Адаптер LMX: image.lm2:69535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69535) · [mux.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-379) · [Адаптер LMX: image.lm2:69535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69535)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b86c576fa2d14c62"></a>
## `WebPMuxPushFrame`

Добавляет frame в конец object мультиплексирования. Примечания: (1)frame.id должен быть WEBP_CHUNK_ANMF (2) . Для установки неанимированного изображения вместо этого используйте WebPMuxSetImage(). (3) type отправляемого frame должен совпадать с type frame в мультиплексоре. (4) Поскольку WebP поддерживает только четные offset, любое нечетное offset будет привязано к четному местоположению с помощью: offset &= ~1 parameter: mux - object (входной/выходной), к которому должен быть добавлен frame frame - данные frame (in).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `@WebPMux` | [in,out] Object, к которому добавляется frame. |
| `frame` | `const: @WebPMuxFrameInfo` | [in] Frame data. |
| `copy_data` | `int` | [in] Copy flag: 1 копирует данные в mux object, 0 сохраняет reference. Без копирования данные должны существовать до WebPMuxAssemble(). |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxPushFrame ( WebPMux * mux , const WebPMuxFrameInfo * frame , int copy_data )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или frame имеет значение NULL или если содержимое 'frame' недействительно.
WEBP_MUX_MEMORY_ERROR - ошибка memory allocation.
WEBP_MUX_OK - об успехе.

**Фрагмент исходного примера:**

```c
  if (!ok) {
    WebPDataClear(&frame.bitstream);
    ERROR_GOTO1("ERROR: Could not parse frame properties.\n",
                Err2);
  }
  err = WebPMuxPushFrame(mux, &frame, 1);
  WebPDataClear(&frame.bitstream);
  if (err != WEBP_MUX_OK) {
    ERROR_GOTO3("ERROR (%s): Could not add a frame at index %d."
                "\n", ErrorString(err), i, Err2);
  }
  break;
}
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxPushFrame`](../image.lm2#L68988):**

```lm2
image\libwebp\WebPMuxPushFrame(input_mux input_frame input_copy_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Добавляет frame в конец object мультиплексирования. Примечания: (1)frame.id должен быть WEBP_CHUNK_ANMF (2) . Для установки неанимированного изображения вместо этого используйте WebPMuxSetImage(). (3) type отправляемого frame должен совпадать с type frame в мультиплексоре. (4) Поскольку WebP поддерживает только четные offset, любое нечетное offset будет привязано к четному местоположению с помощью: offset &= ~1 parameter: mux - object (входной/выходной), к которому должен быть добавлен frame frame - данные frame (in).

Значение copy_data - (in)  1 указывает, что данные WILL будут скопированы в object мультиплексора, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

</details>

**Реализация C:** [muxedit.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-275)

Источник: [mux.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-236) · [Адаптер LMX: image.lm2:68972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68972) · [mux.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-254) · [Адаптер LMX: image.lm2:68972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68972) · [webpmux.c:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-1031) · [mux.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-245) · [Адаптер LMX: image.lm2:68972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68972) · [mux.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-244) · [Адаптер LMX: image.lm2:68972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68972) · [mux.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-243) · [Адаптер LMX: image.lm2:68972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68972)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e2f8107d9aa69ed5"></a>
## `WebPMuxSetAnimationParams`

Устанавливает parameter анимации в object мультиплексирования. Все существующие фрагменты ANIM будут удалены. parameter: mux - object (вход/выход), в котором должен быть установлен/добавлен чанк ANIM params - parameter анимации (in).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `@WebPMux` | [in,out] Object, в котором устанавливается или добавляется ANIM chunk. |
| `params` | `const: @WebPMuxAnimParams` | [in] Animation parameters. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxSetAnimationParams ( WebPMux * mux , const WebPMuxAnimParams * params )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или параметры имеют значение NULL.
WEBP_MUX_MEMORY_ERROR - on, ошибка memory allocation.
WEBP_MUX_OK - об успехе.

**Фрагмент исходного примера:**

```c

if (new_mux == NULL) return NULL;

err = WebPMuxGetAnimationParams(mux, &p);
if (err == WEBP_MUX_OK) {
  err = WebPMuxSetAnimationParams(new_mux, &p);
  if (err != WEBP_MUX_OK) {
    ERROR_GOTO2("Error (%s) handling animation params.\n",
                ErrorString(err), End);
  }
} else {
  /* it might not be an animation. Just keep moving. */
}
```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxSetAnimationParams`](../image.lm2#L68967):**

```lm2
image\libwebp\WebPMuxSetAnimationParams(input_mux input_params)
```

**Реализация C:** [muxedit.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-336)

Источник: [mux.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-300) · [Адаптер LMX: image.lm2:68956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68956) · [mux.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-309) · [Адаптер LMX: image.lm2:68956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68956) · [webpmux.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-455) · [mux.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-303) · [Адаптер LMX: image.lm2:68956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68956) · [mux.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-304) · [Адаптер LMX: image.lm2:68956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68956)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_71108fe4dc023c97"></a>
## `WebPMuxSetCanvasSize`

------------------------------------------------------------------------------ Разные утилиты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `@WebPMux` | [in] Object, которому задаётся canvas size. |
| `width` | `int` | [in] Ширина canvas. |
| `height` | `int` | [in] Высота canvas. |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxSetCanvasSize ( WebPMux * mux , int width , int height )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор NULL; или ширина или высота недействительны или выходят за пределы WEBP_MUX_OK — в случае успеха.

**Форма вызова [`WebPMuxSetCanvasSize`](../image.lm2#L68912):**

```lm2
image\libwebp\WebPMuxSetCanvasSize(input_mux input_width input_height)
```

<a id="worked-capi_71108fe4dc023c97"></a>
**Пример на LMX · `WebPMuxSetCanvasSize`**

Соберём входные данные для `WebPMuxSetCanvasSize` в одном описании метода.

```lm2
ReadWebPMuxSetCanvasSize:
    @image\libwebp\WebPMux: mux
    int: width height
    return: image\libwebp\WebPMuxError
    run:
        return: image\libwebp\WebPMuxSetCanvasSize(mux width height)
```

При вызове `run` получим значение типа `WebPMuxError`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Устанавливает размер холста для object мультиплексирования. Ширину и высоту можно указать явно или оставить равными нулю (0, 0).
* . Когда ширина и высота указаны явно, эта граница frame применяется во время последующих вызовов WebPMuxAssemble(), и выдается сообщение об ошибке, если какой-либо анимированный frame не полностью помещается в холст.
* Если не указано (0, 0), ), построенный холст получит границы frame из ограничительной рамки для всех frame после вызова WebPMuxAssemble().
parameter:
Mux - object (in), для которого должен быть установлен размер холста width - ширина холста (in) высота - высота холста (in)

</details>

**Реализация C:** [muxedit.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-357)

Источник: [mux.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-323) · [Адаптер LMX: image.lm2:68901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68901) · [mux.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-341) · [Адаптер LMX: image.lm2:68901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68901) · [mux.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-336) · [Адаптер LMX: image.lm2:68901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68901) · [mux.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-334) · [Адаптер LMX: image.lm2:68901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68901) · [mux.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-335) · [Адаптер LMX: image.lm2:68901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68901)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_55e09cd02e043d3a"></a>
## `WebPMuxSetChunk`

------------------------------------------------------------------------------ Фрагменты, не являющиеся изображениями.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `@WebPMux` | [in,out] Object, к которому добавляется chunk. |
| `fourcc` | `const: @[]char` | [in] Character array с FOURCC указанного chunk, например ICCP, XMP или EXIF. |
| `chunk_data` | `const: @WebPData` | [in] Chunk data, которые требуется добавить. |
| `copy_data` | `int` | [in] Copy flag: 1 копирует данные в mux object, 0 сохраняет reference. Без копирования данные должны существовать до WebPMuxAssemble(). |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxSetChunk ( WebPMux * mux , const char fourcc [ 4 ] , const WebPData * chunk_data , int copy_data )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если mux, fourcc или chunk_data — это NULL или если fourcc соответствует фрагменту изображения.
WEBP_MUX_MEMORY_ERROR - ошибка memory allocation.
WEBP_MUX_OK - об успехе.

**Фрагмент исходного примера:**

```c

for (i = 1; i <= 3; ++i) {
  WebPData metadata;
  err = WebPMuxGetChunk(mux, kFourccList[i], &metadata);
  if (err == WEBP_MUX_OK && metadata.size > 0) {
    err = WebPMuxSetChunk(new_mux, kFourccList[i], &metadata, 1);
    if (err != WEBP_MUX_OK) {
      ERROR_GOTO1("Error transferring metadata in DuplicateMuxHeader().",
                  End);
    }
  }
}

```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxSetChunk`](../image.lm2#L68896):**

```lm2
image\libwebp\WebPMuxSetChunk(input_mux input_fourcc input_chunk_data input_copy_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Через API фрагментов следует управлять только фрагментами, не связанными с изображениями.
(Часки, связанные с изображением: "ANMF", "VP8 ", "VP8L"  и "ALPH").
Чтобы добавлять, получать и удалять изображения, используйте WebPMuxSetImage(), WebPMuxPushFrame(), WebPMuxGetFrame() и WebPMuxDeleteFrame().

Добавляет чанк с идентификатором 'fourcc' и данными 'chunk_data' в object мультиплексирования.
Любой существующий фрагмент(ы) с таким же идентификатором будет удален.
parameter:
mux - object (вход/выход), к которому должен быть добавлен фрагмент
fourcc - (in) array символов, содержащий fourcc данного фрагмента; например, "ICCP", "XMP ", "EXIF" и т. д.
chunk_data - (in)  — данные фрагмента, которые необходимо добавить. copy_data - (in) Значение 1 указывает, что данные WILL будут скопированы в object мультиплексирования, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

------------------------------------------------------------------------------ Установите API(s).

</details>

**Реализация C:** [muxedit.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-189)

Источник: [muxedit.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-186) · [mux.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-145) · [Адаптер LMX: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68880) · [mux.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-169) · [Адаптер LMX: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68880) · [webpmux.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-468) · [mux.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-159) · [Адаптер LMX: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68880) · [mux.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-160) · [Адаптер LMX: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68880) · [mux.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-157) · [Адаптер LMX: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68880) · [mux.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-156) · [Адаптер LMX: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68880)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7d7fc335f32bad84"></a>
## `WebPMuxSetImage`

Задаёт изображение без анимации в mux object.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mux` | `@WebPMux` | [in,out] Object, в котором устанавливается image. |
| `bitstream` | `const: @WebPData` | [in] Raw VP8/VP8L bitstream либо WebP file с одним image без animation. |
| `copy_data` | `int` | [in] Copy flag: 1 копирует данные в mux object, 0 сохраняет reference. Без копирования данные должны существовать до WebPMuxAssemble(). |

**Тип результата LMX:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxSetImage ( WebPMux * mux , const WebPData * bitstream , int copy_data )
```

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор — NULL или битовый поток — NULL.
WEBP_MUX_MEMORY_ERROR - on, ошибка memory allocation.
WEBP_MUX_OK - об успехе.

**Фрагмент исходного примера:**

```c
if (mux_single == NULL) {
  err = WEBP_MUX_MEMORY_ERROR;
  ERROR_GOTO2("ERROR (%s): Could not allocate a mux object.\n",
              ErrorString(err), ErrGet);
}
err = WebPMuxSetImage(mux_single, &info.bitstream, 1);
if (err != WEBP_MUX_OK) {
  ERROR_GOTO2("ERROR (%s): Could not create single image mux object.\n",
              ErrorString(err), ErrGet);
}

ok = WriteWebP(mux_single, config->output);

```

Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Форма вызова [`WebPMuxSetImage`](../image.lm2#L68951):**

```lm2
image\libwebp\WebPMuxSetImage(input_mux input_bitstream input_copy_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Задаёт изображение без анимации в mux object.

Примечание: все существующие изображения, включая frames, будут удалены. Parameters: mux - (in/out) object, в котором нужно задать изображение; bitstream - (in) может быть raw VP8/VP8L bitstream либо WebP-файлом с одним изображением без анимации; copy_data - (in) значение 1 означает обязательное копирование данных (WILL) в mux object, а значение 0 — отсутствие копирования. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

</details>

**Реализация C:** [muxedit.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-244)

Источник: [mux.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-219) · [Адаптер LMX: image.lm2:68935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68935) · [mux.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-233) · [Адаптер LMX: image.lm2:68935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68935) · [webpmux.c:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=ru#line-934) · [mux.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-223) · [Адаптер LMX: image.lm2:68935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68935) · [mux.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-225) · [Адаптер LMX: image.lm2:68935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68935) · [mux.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-222) · [Адаптер LMX: image.lm2:68935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68935)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_5e113a2544a5e9d5"></a>
## `WebPNewInternal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `@WEBP_NODISCARD_WebPMux`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPMux * WebPNewInternal ( int )
```

**Нативный результат:** `WEBP_NODISCARD WebPMux *`.

**Форма вызова [`WebPNewInternal`](../image.lm2#L68041):**

```lm2
image\libwebp\WebPNewInternal(input_arg1)
```

**Реализация C:** [muxedit.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-37)

Источник: [mux.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-108) · [Адаптер LMX: image.lm2:68036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68036) · [muxedit.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-37)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3855bbfb12460cb1"></a>
## `WebPPictureARGBToYUVA`

Преобразует данные изображения->argb в format YUV420A. parameter 'colorspace' устарел и должен быть равен WEBP_YUV420. По возвращении для Picture->use_argb устанавливается значение false. Обнаруживается наличие реальных непрозрачных прозрачных значений, и 'colorspace' будет соответствующим образом скорректирован. Обратите внимание, что этот method является method с потерями. Возвращает false в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `arg2` | `WebPEncCSP` | Colorspace WEBP_YUV420. |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureARGBToYUVA ( WebPPicture * picture , WebPEncCSP )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureARGBToYUVA`](../image.lm2#L69020):**

```lm2
image\libwebp\WebPPictureARGBToYUVA(input_picture input_arg2)
```

**Реализация C:** [picture_csp_enc.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-657)

Источник: [encode.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:69009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69009) · [encode.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-496) · [Адаптер LMX: image.lm2:69009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69009) · [encode.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:69009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69009)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_efc7ce8b34c5de44"></a>
## `WebPPictureARGBToYUVADithered`

То же, что и WebPPictureARGBToYUVA(), но преобразование выполняется с использованием псевдослучайного сглаживания с силой 'dithering' между 0.0 (без сглаживания) и 1.0 (максимальное сглаживание). Это полезно для фотографического изображения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `colorspace` | `WebPEncCSP` | Выбор целевого цветового пространства YUV и режима прозрачности. † |
| `dithering` | `float` | Сила дизеринга от 0 при его отсутствии до 1 при максимальной силе. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureARGBToYUVADithered ( WebPPicture * picture , WebPEncCSP colorspace , float dithering )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureARGBToYUVADithered`](../image.lm2#L69036):**

```lm2
image\libwebp\WebPPictureARGBToYUVADithered(input_picture input_colorspace input_dithering)
```

**Реализация C:** [picture_csp_enc.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-652)

Источник: [encode.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-499) · [Адаптер LMX: image.lm2:69025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69025) · [encode.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-503) · [Адаптер LMX: image.lm2:69025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69025)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c6293a0054d472f3"></a>
## `WebPPictureAlloc`

------------------------------------------------------------------------------ Утилиты WebPPicture

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureAlloc ( WebPPicture * picture )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureAlloc`](../image.lm2#L70088):**

```lm2
image\libwebp\WebPPictureAlloc(input_picture)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Удобство распределения/освобождения на основе изображения->ширины/высоты:
Выделите buffer y/u/v в соответствии со спецификацией цветового пространства/ширины/высоты.
Примечание! Эта function при необходимости освободит предыдущий buffer.
Возвращает false в случае ошибки memory.

</details>

**Реализация C:** [picture_enc.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-167)

Источник: [encode.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-383) · [Адаптер LMX: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70082) · [encode.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-390) · [Адаптер LMX: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70082)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b0af5fbd0891501e"></a>
## `WebPPictureCopy`

Скопируйте пиксели из *src в *dst, используя WebPPictureAlloc. По возвращении *dst будет полностью владеть скопированными пикселями (это не представление). Изображение 'dst' не нужно инициализировать, поскольку его содержимое перезаписывается. Возвращает false в случае ошибки memory allocation.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `dst` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureCopy ( const WebPPicture * src , WebPPicture * dst )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureCopy`](../image.lm2#L69679):**

```lm2
image\libwebp\WebPPictureCopy(input_src input_dst)
```

**Реализация C — варианты исходников:** [picture_rescale_enc.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-63) · [picture_rescale_enc.c:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-284)

Источник: [encode.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-399) · [Адаптер LMX: image.lm2:69669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69669) · [encode.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-403) · [Адаптер LMX: image.lm2:69669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69669)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_554798a652cb77cd"></a>
## `WebPPictureCrop`

самостоятельно обрезает изображение до прямоугольника, определяемого параметрами сверху/слева/ширины/высоты. Возвращает false в случае ошибки распределения memory или если прямоугольник находится за пределами исходного изображения. Прямоугольник представления определяется координатами пикселя верхнего левого угла (слева, сверху), а также его шириной и высотой. Этот прямоугольник должен полностью находиться внутри исходного изображения 'src'. Если исходное изображение использует цветовое пространство YUV420, верхняя и левая координаты будут привязаны к четным значениям.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `left` | `int` | Левая координата требуемого прямоугольника в пикселях исходного изображения. † |
| `top` | `int` | Верхняя координата требуемого прямоугольника в пикселях исходного изображения. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureCrop ( WebPPicture * picture , int left , int top , int width , int height )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureCrop`](../image.lm2#L69169):**

```lm2
image\libwebp\WebPPictureCrop(input_picture input_left input_top input_width input_height)
```

<details>
<summary>Подробности из документации библиотеки</summary>

------------------------------------------------------------------------------ Обрезка изображения

</details>

**Реализация C — варианты исходников:** [picture_rescale_enc.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-132) · [picture_rescale_enc.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-290)

Источник: [picture_rescale_enc.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-129) · [encode.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-429) · [Адаптер LMX: image.lm2:69155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69155) · [encode.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-437) · [Адаптер LMX: image.lm2:69155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69155)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2e616f07a958eee0"></a>
## `WebPPictureDistortion`

Вычислите метрику искажения PSNR, SSIM  или LSIM между двумя изображениями. Результаты находятся в dB и сохраняются в result[] в порядке B/G/R/A/All. Искажение всегда выполняется с использованием сэмплов ARGB. Следовательно, если на входе YUV(A), изображение будет внутренне преобразовано в ARGB (только для измерения).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `ref` | `const: @WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `metric_type` | `int` | Метрика сравнения: 0 — PSNR, 1 — SSIM, 2 — LSIM. |
| `result` | `@[]float` | Пять выходных значений искажения в децибелах в порядке B, G, R, прозрачность и все каналы. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureDistortion ( const WebPPicture * src , const WebPPicture * ref , int metric_type , float result [ 5 ] )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureDistortion`](../image.lm2#L69698):**

```lm2
image\libwebp\WebPPictureDistortion(input_src input_ref input_metric_type input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычислите метрику искажения PSNR, SSIM  или LSIM между двумя изображениями. Результаты находятся в dB и сохраняются в result[] в порядке B/G/R/A/All. Искажение всегда выполняется с использованием сэмплов ARGB. Следовательно, если на входе YUV(A), изображение будет внутренне преобразовано в ARGB (только для измерения).

Внимание: эта function довольно требовательна к CPU.

</details>

**Реализация C — варианты исходников:** [picture_psnr_enc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=ru#line-180) · [picture_psnr_enc.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=ru#line-248)

Источник: [encode.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-419) · [Адаптер LMX: image.lm2:69684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69684) · [encode.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-424) · [Адаптер LMX: image.lm2:69684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69684) · [encode.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-426) · [Адаптер LMX: image.lm2:69684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69684)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d68dbbff80857238"></a>
## `WebPPictureFree`

Освободите memory, выделенную function WebPPictureAlloc() или WebPPictureImport*(). Обратите внимание, что эта function _not_ освобождает memory, используемую самим object 'picture'. Помимо memory (которая освобождается), все остальные field 'picture' сохраняются.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |

```c
WEBP_EXTERN void WebPPictureFree ( WebPPicture * picture )
```

**Нативный результат:** `void`.

**Форма вызова [`WebPPictureFree`](../image.lm2#L70129):**

```lm2
image\libwebp\WebPPictureFree(input_picture)
```

**Реализация C:** [picture_enc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-180)

Источник: [encode.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-392) · [Адаптер LMX: image.lm2:70115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70115) · [encode.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-397) · [Адаптер LMX: image.lm2:70115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70115)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_82525eb4e2140649"></a>
## `WebPPictureHasTransparency`

Сканируйте изображение 'picture' на наличие не полностью непрозрачных значений альфа. В таком случае возвращает true. В противном случае возвращается false (указывая, что альфа-плоскость можно вообще игнорировать, например).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `const: @WebPPicture` | Описание изображения WebP, используемое кодером. † |

**Тип результата LMX:** `int`.

```c
WEBP_EXTERN int WebPPictureHasTransparency ( const WebPPicture * picture )
```

**Нативный результат:** `int`.

**Форма вызова [`WebPPictureHasTransparency`](../image.lm2#L70199):**

```lm2
image\libwebp\WebPPictureHasTransparency(input_picture)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Проверка наличия непрозрачной альфа.

</details>

**Реализация C:** [picture_csp_enc.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-72)

Источник: [picture_csp_enc.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-71) · [encode.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-528) · [Адаптер LMX: image.lm2:70192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70192) · [encode.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:70192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70192)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_9b6600820a66fa70"></a>
## `WebPPictureImportBGR`

Варианты вышеописанного, но с входом BGR(A|X).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `bgr` | `const: @uint8_t` | Входные пиксели с порядком компонентов BGR. † |
| `bgr_stride` | `int` | Расстояние в байтах между строками входных пикселей BGR. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGR ( WebPPicture * picture , const uint8_t * bgr , int bgr_stride )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureImportBGR`](../image.lm2#L69051):**

```lm2
image\libwebp\WebPPictureImportBGR(input_picture input_bgr input_bgr_stride)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Публичный API

</details>

**Реализация C:** [picture_csp_enc.c:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-804)

Источник: [picture_csp_enc.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-800) · [encode.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-482) · [Адаптер LMX: image.lm2:69041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69041) · [encode.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-483) · [Адаптер LMX: image.lm2:69041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69041)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3fabaaadcf2b9009"></a>
## `WebPPictureImportBGRA`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `bgra` | `const: @uint8_t` | Входные пиксели с порядком компонентов BGRA. † |
| `bgra_stride` | `int` | Расстояние в байтах между строками входных пикселей BGRA. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGRA ( WebPPicture * picture , const uint8_t * bgra , int bgra_stride )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureImportBGRA`](../image.lm2#L69064):**

```lm2
image\libwebp\WebPPictureImportBGRA(input_picture input_bgra input_bgra_stride)
```

**Реализация C:** [picture_csp_enc.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-811)

Источник: [encode.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:69055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69055)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0b4ffb27024b6476"></a>
## `WebPPictureImportBGRX`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `bgrx` | `const: @uint8_t` | Входные пиксели с порядком компонентов BGRX; компонент X игнорируется. † |
| `bgrx_stride` | `int` | Расстояние в байтах между строками входных пикселей BGRX. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGRX ( WebPPicture * picture , const uint8_t * bgrx , int bgrx_stride )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureImportBGRX`](../image.lm2#L69077):**

```lm2
image\libwebp\WebPPictureImportBGRX(input_picture input_bgrx input_bgrx_stride)
```

**Реализация C:** [picture_csp_enc.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-819)

Источник: [encode.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:69068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69068)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ef4ae24ae06a305d"></a>
## `WebPPictureImportRGB`

function преобразования цветового пространства для импорта образцов RGB. Предыдущий buffer будет освобожден, если таковой имеется. *buffer RGB должен иметь размер не менее высоты * rgb_stride. Возвращает false в случае ошибки memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `rgb` | `const: @uint8_t` | Входные пиксели с порядком компонентов RGB. † |
| `rgb_stride` | `int` | Расстояние в байтах между строками входных пикселей RGB. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGB ( WebPPicture * picture , const uint8_t * rgb , int rgb_stride )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureImportRGB`](../image.lm2#L69092):**

```lm2
image\libwebp\WebPPictureImportRGB(input_picture input_rgb input_rgb_stride)
```

**Реализация C:** [picture_csp_enc.c:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-828)

Источник: [encode.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-467) · [Адаптер LMX: image.lm2:69081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69081) · [encode.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:69081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69081)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_46fff7a4c70ddf21"></a>
## `WebPPictureImportRGBA`

То же, но для buffer RGBA.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `rgba` | `const: @uint8_t` | Входные пиксели с порядком компонентов RGBA. † |
| `rgba_stride` | `int` | Расстояние в байтах между строками входных пикселей RGBA. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGBA ( WebPPicture * picture , const uint8_t * rgba , int rgba_stride )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureImportRGBA`](../image.lm2#L69106):**

```lm2
image\libwebp\WebPPictureImportRGBA(input_picture input_rgba input_rgba_stride)
```

**Реализация C:** [picture_csp_enc.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-835)

Источник: [encode.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-473) · [Адаптер LMX: image.lm2:69096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69096) · [encode.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:69096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69096)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a920d631d26adc6b"></a>
## `WebPPictureImportRGBX`

То же, но для buffer RGBA. Импортирует RGB напрямую из input buffer битового format 32, игнорируя альфа-канал. Избегает необходимости копировать данные во временный 24-битовый buffer RGB для импорта только RGB.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `rgbx` | `const: @uint8_t` | Входные пиксели с порядком компонентов RGBX; компонент X игнорируется. † |
| `rgbx_stride` | `int` | Расстояние в байтах между строками входных пикселей RGBX. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGBX ( WebPPicture * picture , const uint8_t * rgbx , int rgbx_stride )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureImportRGBX`](../image.lm2#L69121):**

```lm2
image\libwebp\WebPPictureImportRGBX(input_picture input_rgbx input_rgbx_stride)
```

**Реализация C:** [picture_csp_enc.c:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-842)

Источник: [encode.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-476) · [Адаптер LMX: image.lm2:69110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69110) · [encode.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:69110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69110)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_363ed8a9161e8e96"></a>
## `WebPPictureInit`

Всегда следует вызывать для инициализации structure. Возвращает false в случае несоответствия версий. Прежде чем использовать object 'picture', WebPPictureInit() должен завершиться успешно. Обратите внимание, что по умолчанию use_argb имеет значение false, а цветовое пространство — WEBP_YUV420.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |

**Тип результата LMX:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPPictureInit ( WebPPicture * picture )
```

**Нативный результат:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова [`WebPPictureInit`](../image.lm2#L70078):**

```lm2
image\libwebp\WebPPictureInit(input_picture)
```

**Реализация в заголовке:** [encode.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-379) · [Адаптер LMX: image.lm2:70070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70070)

Источник: [encode.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:70070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70070) · [encode.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-379) · [Адаптер LMX: image.lm2:70070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70070)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e5338d740ac471af"></a>
## `WebPPictureInitInternal`

Внутренняя, с проверкой версии, точка входа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `arg2` | `int` | Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureInitInternal ( WebPPicture * , int )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureInitInternal`](../image.lm2#L69134):**

```lm2
image\libwebp\WebPPictureInitInternal(input_arg1 input_arg2)
```

**Реализация C:** [picture_enc.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-37)

Источник: [encode.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-372) · [Адаптер LMX: image.lm2:69126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69126) · [encode.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-373) · [Адаптер LMX: image.lm2:69126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69126) · [picture_enc.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-37)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b0d4e07f72c1625e"></a>
## `WebPPictureIsView`

Возвращает true, если 'picture' на самом деле является представлением и, следовательно, не владеет memory для пикселей.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `const: @WebPPicture` | Описание изображения WebP, используемое кодером. † |

**Тип результата LMX:** `int`.

```c
WEBP_EXTERN int WebPPictureIsView ( const WebPPicture * picture )
```

**Нативный результат:** `int`.

**Форма вызова [`WebPPictureIsView`](../image.lm2#L70205):**

```lm2
image\libwebp\WebPPictureIsView(input_picture)
```

**Реализация C:** [picture_rescale_enc.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-90)

Источник: [encode.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:70192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70192) · [encode.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-457) · [Адаптер LMX: image.lm2:70192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70192)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_26c23d0e50a69b94"></a>
## `WebPPictureRescale`

Измените масштаб изображения до нового размера по ширине x высоте. Если 'width' или 'height' (но не оба) равны 0, соответствующий размер будет рассчитан с сохранением соотношения сторон. Гамма-коррекция не применяется. Возвращает false в случае ошибки (неверный parameter или недостаточно memory).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureRescale ( WebPPicture * picture , int width , int height )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureRescale`](../image.lm2#L69150):**

```lm2
image\libwebp\WebPPictureRescale(input_picture input_width input_height)
```

**Реализация C — варианты исходников:** [picture_rescale_enc.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-209) · [picture_rescale_enc.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-300)

Источник: [encode.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-459) · [Адаптер LMX: image.lm2:69139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69139) · [encode.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-464) · [Адаптер LMX: image.lm2:69139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69139)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_fadabf15267dc761"></a>
## `WebPPictureSharpARGBToYUVA`

Выполняет понижающую дискретизацию 'sharp' RGBA->YUVA420  и преобразование цветового пространства. В случае обрезки цвета понижающая дискретизация выполняется с особой осторожностью. Этот method примерно в 2 раза медленнее, чем WebPPictureARGBToYUVA(), но обеспечивает лучшее и четкое представление YUV. Возвращает false в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureSharpARGBToYUVA ( WebPPicture * picture )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureSharpARGBToYUVA`](../image.lm2#L70096):**

```lm2
image\libwebp\WebPPictureSharpARGBToYUVA(input_picture)
```

**Реализация C:** [picture_csp_enc.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-661)

Источник: [encode.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-506) · [Адаптер LMX: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70082) · [encode.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-511) · [Адаптер LMX: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70082)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_6dde8040c7426fc4"></a>
## `WebPPictureSmartARGBToYUVA`

сохранено для обратной совместимости:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureSmartARGBToYUVA ( WebPPicture * picture )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureSmartARGBToYUVA`](../image.lm2#L70102):**

```lm2
image\libwebp\WebPPictureSmartARGBToYUVA(input_picture)
```

<details>
<summary>Подробности из документации библиотеки</summary>

для обратной совместимости

</details>

**Реализация C:** [picture_csp_enc.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-665)

Источник: [picture_csp_enc.c:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-664) · [encode.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-512) · [Адаптер LMX: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70082) · [encode.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-513) · [Адаптер LMX: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70082)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_21241bef99fb79c2"></a>
## `WebPPictureView`

Извлекает вид из изображения 'src' в 'dst'. Прямоугольник представления определяется координатами пикселя верхнего левого угла (слева, сверху), а также его шириной и высотой. Этот прямоугольник должен полностью находиться внутри исходного изображения 'src'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @WebPPicture` | Описание изображения WebP, используемое кодером. † |
| `left` | `int` | Левая координата требуемого прямоугольника в пикселях исходного изображения. † |
| `top` | `int` | Верхняя координата требуемого прямоугольника в пикселях исходного изображения. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |
| `dst` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureView ( const WebPPicture * src , int left , int top , int width , int height , WebPPicture * dst )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureView`](../image.lm2#L69664):**

```lm2
image\libwebp\WebPPictureView(input_src input_left input_top input_width input_height input_dst)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Извлекает вид из изображения 'src' в 'dst'. Прямоугольник представления определяется координатами пикселя верхнего левого угла (слева, сверху), а также его шириной и высотой. Этот прямоугольник должен полностью находиться внутри исходного изображения 'src'.

Если исходное изображение использует цветовое пространство YUV420, верхняя и левая координаты будут привязаны к четным значениям. Изображение 'src' должно пережить изображение 'dst'. Допускается самоизвлечение изображения ('src' равно 'dst') как средство быстрого кадрирования (но учтите, что при этом исходный размер будет потерян).

Изображение 'dst' не нужно инициализировать с помощью WebPPictureInit(), если оно отличается от 'src', поскольку его содержимое будет перезаписано. Возвращает false в случае недопустимых parameter.

</details>

**Реализация C:** [picture_rescale_enc.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-98)

Источник: [encode.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:69648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69648) · [encode.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-451) · [Адаптер LMX: image.lm2:69648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69648)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d49fe368a3e3a503"></a>
## `WebPPictureYUVAToARGB`

Преобразует изображение->yuv в изображение->argb и устанавливает для изображения->use_argb значение true. format ввода должен быть YUV_420 или YUV_420A. Преобразование из YUV420 в ARGB также несет небольшие потери. Обратите внимание, что использование этого цветового пространства не рекомендуется, если у вас есть доступ к необработанным образцам ARGB, поскольку использование YUV420 приводит к сравнительно большим потерям. Возвращает false в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `picture` | `@WebPPicture` | Описание изображения WebP, используемое кодером. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureYUVAToARGB ( WebPPicture * picture )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPictureYUVAToARGB`](../image.lm2#L70111):**

```lm2
image\libwebp\WebPPictureYUVAToARGB(input_picture)
```

<details>
<summary>Подробности из документации библиотеки</summary>

------------------------------------------------------------------------------ вызов для конвертации YUVA -> ARGB

</details>

**Реализация C:** [picture_csp_enc.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-672)

Источник: [picture_csp_enc.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-669) · [encode.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-515) · [Адаптер LMX: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70082) · [encode.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70082)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_efc409fc96fe2be2"></a>
## `WebPPlaneDistortion`

Вычислите одиночное искажение для упакованных плоскостей образцов. 'src' будет сравниваться с 'ref', а необработанное искажение будет сохранено в «*distortion». Уточненная метрика (log(MSE), log(1 - ssim),...» будет сохранена в «*result». 'x_step' — это горизонтальный stride (в byte) между выборками. «src/ref_stride» — расстояние в byte между строками. Возвращает false в случае ошибки (неправильный parameter, ошибка memory allocation, ...).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @uint8_t` | Отсчёты исходной плоскости изображения для сравнения с эталоном. † |
| `src_stride` | `size_t` | Расстояние в байтах между строками соответствующей исходной либо эталонной плоскости. † |
| `ref` | `const: @uint8_t` | Отсчёты эталонной плоскости изображения для расчёта искажения. † |
| `ref_stride` | `size_t` | Расстояние в байтах между строками соответствующей исходной либо эталонной плоскости. † |
| `width` | `int` | Ширина изображения WebP. † |
| `height` | `int` | Высота изображения WebP. † |
| `x_step` | `size_t` | Расстояние в байтах между соседними по горизонтали отсчётами сравниваемых плоскостей. † |
| `type` | `int` | Метрика сравнения: 0 — PSNR, 1 — SSIM, 2 — LSIM. |
| `distortion` | `@float` | Принимает исходное накопленное искажение до преобразования в итоговую метрику. † |
| `result` | `@float` | Принимает итоговую логарифмическую метрику искажения. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPlaneDistortion ( const uint8_t * src , size_t src_stride , const uint8_t * ref , size_t ref_stride , int width , int height , size_t x_step , int type , float * distortion , float * result )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPPlaneDistortion`](../image.lm2#L68227):**

```lm2
image\libwebp\WebPPlaneDistortion(input_src input_src_stride input_ref input_ref_stride input_width input_height input_x_step input_type input_distortion input_result)
```

**Реализация C — варианты исходников:** [picture_psnr_enc.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=ru#line-133) · [picture_psnr_enc.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=ru#line-230)

Источник: [encode.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-406) · [Адаптер LMX: image.lm2:68202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68202) · [encode.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-413) · [Адаптер LMX: image.lm2:68202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68202) · [encode.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-416) · [Адаптер LMX: image.lm2:68202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68202)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c415a924a107d3a6"></a>
## `WebPValidateConfig`

Возвращает true, если 'config' не NULL и все parameter конфигурации находятся в допустимых диапазонах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @WebPConfig` | Параметры кодирования WebP и настройки качества. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPValidateConfig ( const WebPConfig * config )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPValidateConfig`](../image.lm2#L70164):**

```lm2
image\libwebp\WebPValidateConfig(input_config)
```

<a id="worked-capi_c415a924a107d3a6"></a>
**Пример на LMX · `WebPValidateConfig`**

Соберём входные данные для `WebPValidateConfig` в одном описании метода.

```lm2
ReadWebPValidateConfig:
    const: @image\libwebp\WebPConfig: config
    return: image\libwebp\WEBP_NODISCARD_int
    run:
        return: image\libwebp\WebPValidateConfig(config)
```

При вызове `run` получим значение типа `WEBP_NODISCARD_int`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [config_enc.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=ru#line-100)

Источник: [encode.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-201) · [Адаптер LMX: image.lm2:70158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70158) · [encode.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-203) · [Адаптер LMX: image.lm2:70158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70158)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_08225e06c96dde3f"></a>
## `WebPValidateDecoderConfig`

Возвращает true, если 'config' не NULL и все parameter конфигурации находятся в допустимых диапазонах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `const: @WebPDecoderConfig` | Настройки декодера WebP и описание выходных данных. † |

**Тип результата LMX:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPValidateDecoderConfig ( const WebPDecoderConfig * config )
```

**Нативный результат:** `WEBP_NODISCARD int`.

**Форма вызова [`WebPValidateDecoderConfig`](../image.lm2#L70187):**

```lm2
image\libwebp\WebPValidateDecoderConfig(input_config)
```

**Реализация C:** [webp_dec.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-759)

Источник: [decode.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-486) · [Адаптер LMX: image.lm2:70181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70181) · [decode.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:70181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70181)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)
