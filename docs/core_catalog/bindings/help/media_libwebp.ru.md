# media:libwebp — справка по методам

Закреплённая версия исходников: `1.6.0`. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_17429466862cc877"></a>
## `SharpYuvComputeConversionMatrix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `yuv_color_space` | `const SharpYuvColorSpace *` | Параметр исходного C-объявления. |
| `matrix` | `SharpYuvConversionMatrix *` | Параметр исходного C-объявления. |

```c
SHARPYUV_EXTERN void SharpYuvComputeConversionMatrix ( const SharpYuvColorSpace * yuv_color_space , SharpYuvConversionMatrix * matrix )
```

Заполняет 'matrix' для данного YUVColorSpace.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\SharpYuvComputeConversionMatrix(yuv_color_space := input_yuv_color_space; matrix := input_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sharpyuv_csp.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L37) · [sharpyuv_csp.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L38)


<a id="method-capi_aa936809a761bd06"></a>
## `SharpYuvConvert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r_ptr` | `const void *` | Параметр исходного C-объявления. |
| `g_ptr` | `const void *` | Параметр исходного C-объявления. |
| `b_ptr` | `const void *` | Параметр исходного C-объявления. |
| `rgb_step` | `int` | расстояние в byte между двумя соседними по горизонтали пикселями на |
| `rgb_stride` | `int` | расстояние в byte между двумя соседними по вертикали пикселями на |
| `rgb_bit_depth` | `int` | количество bit для каждого значения r/g/b. Один из: 8, 10, 12, 16. |
| `y_ptr` | `void *` | Параметр исходного C-объявления. |
| `y_stride` | `int` | Параметр исходного C-объявления. |
| `u_ptr` | `void *` | Параметр исходного C-объявления. |
| `u_stride` | `int` | Параметр исходного C-объявления. |
| `v_ptr` | `void *` | Параметр исходного C-объявления. |
| `v_stride` | `int` | Параметр исходного C-объявления. |
| `yuv_bit_depth` | `int` | количество bit для каждого значения y/u/v. Один из: 8, 10, 12. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `yuv_matrix` | `const SharpYuvConversionMatrix *` | Матрица преобразования RGB в YUV. Значения матрицы обычно |

```c
SHARPYUV_EXTERN int SharpYuvConvert ( const void * r_ptr , const void * g_ptr , const void * b_ptr , int rgb_step , int rgb_stride , int rgb_bit_depth , void * y_ptr , int y_stride , void * u_ptr , int u_stride , void * v_ptr , int v_stride , int yuv_bit_depth , int width , int height , const SharpYuvConversionMatrix * yuv_matrix )
```

Преобразует RGB в YUV420 с использованием алгоритма понижающей дискретизации, который минимизирует артефакты, вызванные субдискретизацией цветности. Это медленнее, чем стандартная понижающая дискретизация (усреднение значений 4 UV ). Предполагается, что изображение будет подвергнуто повышению дискретизации с использованием билинейного фильтра. Если вместо этого используется ближайший сосед, изображение с повышенным разрешением может выглядеть хуже, чем при стандартном понижении разрешения. r_ptr, g_ptr, b_ptr:  pointer на исходные каналы r, g и b. Должен указывать на buffer uint8_t, если rgb_bit_depth — это 8, или на buffer uint16_t в противном случае. каналы r, g и b. Если rgb_bit_depth > 8, оно должно быть кратно 2. каналы r, g и b. Если rgb_bit_depth > 8, оно должно быть кратно 2. Примечание. Входной bit 16 усекается до bit 14 перед преобразованием в yuv. y_ptr, u_ptr, v_ptr: pointer на каналы назначения y, u и v. Должен указывать на buffer uint8_t, если yuv_bit_depth — это 8, или на buffer uint16_t в противном случае. y_stride, u_stride, v_stride: Расстояние в byte между двумя соседними по вертикали пикселями в каналах y, u и v. Если yuv_bit_depth > 8, , они должны быть кратны 2. ширина, высота: ширина и высота изображения в пикселях зависят от входного rgb_bit_depth. Эта function вызывает SharpYuvConvertWithOptions с function передачи по умолчанию kSharpYuvTransferFunctionSrgb.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libwebp\SharpYuvConvert(r_ptr := input_r_ptr; g_ptr := input_g_ptr; b_ptr := input_b_ptr; rgb_step := input_rgb_step; rgb_stride := input_rgb_stride; rgb_bit_depth := input_rgb_bit_depth; y_ptr := input_y_ptr; y_stride := input_y_stride; u_ptr := input_u_ptr; u_stride := input_u_stride; v_ptr := input_v_ptr; v_stride := input_v_stride; yuv_bit_depth := input_yuv_bit_depth; width := input_width; height := input_height; yuv_matrix := input_yuv_matrix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sharpyuv.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L113) · [sharpyuv.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L141)


<a id="method-capi_a3f16b6895972261"></a>
## `SharpYuvConvertWithOptions`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r_ptr` | `const void *` | Параметр исходного C-объявления. |
| `g_ptr` | `const void *` | Параметр исходного C-объявления. |
| `b_ptr` | `const void *` | Параметр исходного C-объявления. |
| `rgb_step` | `int` | Параметр исходного C-объявления. |
| `rgb_stride` | `int` | Параметр исходного C-объявления. |
| `rgb_bit_depth` | `int` | Параметр исходного C-объявления. |
| `y_ptr` | `void *` | Параметр исходного C-объявления. |
| `y_stride` | `int` | Параметр исходного C-объявления. |
| `u_ptr` | `void *` | Параметр исходного C-объявления. |
| `u_stride` | `int` | Параметр исходного C-объявления. |
| `v_ptr` | `void *` | Параметр исходного C-объявления. |
| `v_stride` | `int` | Параметр исходного C-объявления. |
| `yuv_bit_depth` | `int` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `options` | `const SharpYuvOptions *` | Параметр исходного C-объявления. |

```c
SHARPYUV_EXTERN int SharpYuvConvertWithOptions ( const void * r_ptr , const void * g_ptr , const void * b_ptr , int rgb_step , int rgb_stride , int rgb_bit_depth , void * y_ptr , int y_stride , void * u_ptr , int u_stride , void * v_ptr , int v_stride , int yuv_bit_depth , int width , int height , const SharpYuvOptions * options )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libwebp\SharpYuvConvertWithOptions(r_ptr := input_r_ptr; g_ptr := input_g_ptr; b_ptr := input_b_ptr; rgb_step := input_rgb_step; rgb_stride := input_rgb_stride; rgb_bit_depth := input_rgb_bit_depth; y_ptr := input_y_ptr; y_stride := input_y_stride; u_ptr := input_u_ptr; u_stride := input_u_stride; v_ptr := input_v_ptr; v_stride := input_v_stride; yuv_bit_depth := input_yuv_bit_depth; width := input_width; height := input_height; options := input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sharpyuv.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L168)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5306b2a0a522c21d"></a>
## `SharpYuvGetConversionMatrix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matrix_type` | `SharpYuvMatrixType` | Параметр исходного C-объявления. |

```c
SHARPYUV_EXTERN const SharpYuvConversionMatrix * SharpYuvGetConversionMatrix ( SharpYuvMatrixType matrix_type )
```

Возвращает pointer на матрицу для одного из предопределенных цветовых пространств.

**Native result:** `const SharpYuvConversionMatrix *`.

**Форма вызова:**

```lm2
image\libwebp\SharpYuvGetConversionMatrix(matrix_type := input_matrix_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sharpyuv_csp.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L57) · [sharpyuv_csp.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L58)


<a id="method-capi_923c374bd2f7b612"></a>
## `SharpYuvGetVersion`

### Аргументы

Без аргументов.

```c
SHARPYUV_EXTERN int SharpYuvGetVersion ( void )
```

Возвращает номер версии библиотеки, упакованный в шестнадцатеричном формате. См. SHARPYUV_VERSION.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libwebp\SharpYuvGetVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sharpyuv.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L64) · [sharpyuv.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L66)


<a id="method-capi_59aa25eea6cdbcaa"></a>
## `SharpYuvOptionsInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `yuv_matrix` | `const SharpYuvConversionMatrix *` | Параметр исходного C-объявления. |
| `options` | `SharpYuvOptions *` | Параметр исходного C-объявления. |

```c
static SHARPYUV_INLINE int SharpYuvOptionsInit ( const SharpYuvConversionMatrix * yuv_matrix , SharpYuvOptions * options )
```

Всегда следует вызывать для инициализации новой structure SharpYuvOptions перед изменением. Перед использованием object 'options' необходимо, чтобы функция SharpYuvOptionsInit() завершилась успешно.

**Native result:** `SHARPYUV_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\SharpYuvOptionsInit(yuv_matrix := input_yuv_matrix; options := input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sharpyuv.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L160) · [sharpyuv.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L163)


<a id="method-capi_ec3ae1364141ef06"></a>
## `SharpYuvOptionsInitInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const SharpYuvConversionMatrix *` | Параметр исходного C-объявления. |
| `arg2` | `SharpYuvOptions *` | Параметр исходного C-объявления. |
| `arg3` | `int` | Параметр исходного C-объявления. |

```c
SHARPYUV_EXTERN int SharpYuvOptionsInitInternal ( const SharpYuvConversionMatrix * , SharpYuvOptions * , int )
```

Внутренняя, с проверкой версии, точка входа

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libwebp\SharpYuvOptionsInitInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sharpyuv.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L156) · [sharpyuv.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L157)


<a id="method-capi_66075bf45dd6b172"></a>
## `WebPAnimDecoderDelete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `WebPAnimDecoder *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPAnimDecoderDelete ( WebPAnimDecoder * dec )
```

Удаляет object WebPAnimDecoder. parameter: dec - instance декодера (вход/выход), который необходимо удалить.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimDecoderDelete(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L360) · [demux.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L363)


<a id="method-capi_18d57f56c95fea96"></a>
## `WebPAnimDecoderGetDemuxer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const WebPAnimDecoder *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN const WebPDemuxer * WebPAnimDecoderGetDemuxer ( const WebPAnimDecoder * dec )
```

Возьмите внутренний object демультиплексора. Получение object демультиплексора может быть полезно, если вы хотите использовать операции, доступные только через демультиплексор; например чтобы получить метаданные XMP/EXIF/ICC . Возвращенный object демультиплексора принадлежит 'dec' и действителен только до следующего вызова WebPAnimDecoderDelete().

parameter:
dec — instance декодера (in), из которого должен быть получен object демультиплексора.

**Native result:** `WEBP_NODISCARD const WebPDemuxer *`.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimDecoderGetDemuxer(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L349) · [demux.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L357)


<a id="method-capi_02dde58c9e069586"></a>
## `WebPAnimDecoderGetInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const WebPAnimDecoder *` | Параметр исходного C-объявления. |
| `info` | `WebPAnimInfo *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderGetInfo ( const WebPAnimDecoder * dec , WebPAnimInfo * info )
```

Получите глобальную информацию об анимации. parameter: dec - instance декодера (in), из которого нужно получить информацию. info — глобальная информация (out), полученная из анимации.

**Результат:** Правда об успехе.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimDecoderGetInfo(dec := input_dec; info := input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L307) · [demux.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L313)


<a id="method-capi_13a135dceeaaa027"></a>
## `WebPAnimDecoderGetNext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `WebPAnimDecoder *` | Параметр исходного C-объявления. |
| `buf` | `uint8_t * *` | Параметр исходного C-объявления. |
| `timestamp` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderGetNext ( WebPAnimDecoder * dec , uint8_t * * buf , int * timestamp )
```

Получите следующий frame из 'dec' на основе parameter, предоставленных WebPAnimDecoderNew(). Это будет полностью реконструированный холст размера canvas_width * 4 * canvas_height, а не только подпрямоугольник frame. Возвращенный buffer 'buf' действителен только до следующего вызова WebPAnimDecoderGetNext(), WebPAnimDecoderReset() или WebPAnimDecoderDelete(). parameter: dec - instance декодера (вход/выход), из которого должен быть получен следующий frame. buf — декодированный frame (out). timestamp — (out) timestamp frame в миллисекундах.

**Результат:** Ложь, если какой-либо из argument равен NULL, или если произошла ошибка синтаксического анализа или декодирования, или если frame больше нет. В противном случае возвращает true.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimDecoderGetNext(dec := input_dec; buf := input_buf; timestamp := input_timestamp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L316) · [demux.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L328)


<a id="method-capi_dfcac8f66bb386c1"></a>
## `WebPAnimDecoderHasMoreFrames`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const WebPAnimDecoder *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderHasMoreFrames ( const WebPAnimDecoder * dec )
```

Проверьте, осталось ли еще frame для декодирования. parameter: dec - instance декодера (in), который необходимо проверить.

**Результат:** Верно, если 'dec' не является NULL и некоторые frame еще не декодированы.
В противном случае возвращает ложь.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimDecoderHasMoreFrames(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L332) · [demux.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L338)


<a id="method-capi_95db820e57ddacec"></a>
## `WebPAnimDecoderNew`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `webp_data` | `const WebPData *` | Параметр исходного C-объявления. |
| `dec_options` | `const WebPAnimDecoderOptions *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE WebPAnimDecoder * WebPAnimDecoderNew ( const WebPData * webp_data , const WebPAnimDecoderOptions * dec_options )
```

Создает и инициализирует object WebPAnimDecoder. parameter: битовый поток webp_data - (in) WebP. Это должно оставаться неизменным в течение всего срока существования выходного object WebPAnimDecoder. dec_options - (in) parameter декодирования. Можно передать NULL, чтобы выбрать разумные значения по умолчанию (в частности, будет выбран цветовой режим MODE_RGBA).

**Результат:** pointer на вновь созданный object WebPAnimDecoder или NULL в случае ошибки синтаксического анализа, недопустимой опции или ошибки memory.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimDecoderNew(webp_data := input_webp_data; dec_options := input_dec_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L281) · [demux.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L291)


<a id="method-capi_e22a86c2433a1f0e"></a>
## `WebPAnimDecoderNewInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const WebPData *` | Параметр исходного C-объявления. |
| `arg2` | `const WebPAnimDecoderOptions *` | Параметр исходного C-объявления. |
| `arg3` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN WebPAnimDecoder * WebPAnimDecoderNewInternal ( const WebPData * , const WebPAnimDecoderOptions * , int )
```

Внутренняя точка входа с проверкой версии.

**Native result:** `WEBP_NODISCARD WebPAnimDecoder *`.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimDecoderNewInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L277) · [demux.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L278)


<a id="method-capi_942e9c1c9740dc84"></a>
## `WebPAnimDecoderOptionsInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec_options` | `WebPAnimDecoderOptions *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE int WebPAnimDecoderOptionsInit ( WebPAnimDecoderOptions * dec_options )
```

Всегда следует вызывать для инициализации новой structure WebPAnimDecoderOptions перед изменением. Возвращает false в случае несоответствия версий. Прежде чем использовать object 'dec_options', WebPAnimDecoderOptionsInit() должен завершиться успешно.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimDecoderOptionsInit(dec_options := input_dec_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L267) · [demux.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L271)


<a id="method-capi_30b8d87f1888b07c"></a>
## `WebPAnimDecoderOptionsInitInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `WebPAnimDecoderOptions *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderOptionsInitInternal ( WebPAnimDecoderOptions * , int )
```

Внутренняя точка входа с проверкой версии.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimDecoderOptionsInitInternal(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L263) · [demux.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L264)


<a id="method-capi_98afffb434fd0f73"></a>
## `WebPAnimDecoderReset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `WebPAnimDecoder *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPAnimDecoderReset ( WebPAnimDecoder * dec )
```

Сбрасывает object WebPAnimDecoder, чтобы следующий вызов WebPAnimDecoderGetNext() перезапустил декодирование с 1-го frame. Это будет полезно, когда все frame необходимо декодировать несколько раз (например, info.loop_count раз) без разрушения и воссоздания object 'dec'. parameter: dec - instance декодера (вход/выход), который необходимо сбросить.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimDecoderReset(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L341) · [demux.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L347)


<a id="method-capi_8ac153563341d092"></a>
## `WebPAnimEncoderAdd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `WebPAnimEncoder *` | Параметр исходного C-объявления. |
| `frame` | `struct WebPPicture *` | Параметр исходного C-объявления. |
| `timestamp_ms` | `int` | Параметр исходного C-объявления. |
| `config` | `const struct WebPConfig *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimEncoderAdd ( WebPAnimEncoder * enc , struct WebPPicture * frame , int timestamp_ms , const struct WebPConfig * config )
```

Оптимизируйте данный frame для WebP, закодируйте его и добавьте в object WebPAnimEncoder. Последний вызов 'WebPAnimEncoderAdd' должен иметь значение Frame = NULL, что указывает на то, что больше фреймы добавляться не будут. Этот вызов также используется для определения продолжительности последнего frame. parameter: enc - (входной/выходной) object, к которому должен быть добавлен frame. frame - (входящие/исходящие) данные frame в format ARGB или YUV(A). Если он имеет format YUV(A), он будет преобразован в ARGB, что приведет к небольшой потере. timestamp_ms - (in) timestamp этого frame в миллисекундах. Продолжительность frame будет рассчитываться как "timestamp of next frame - timestamp of this frame". Следовательно, timestamp должны быть в неубывающем порядке. config — parameter кодировки (in); можно передать NULL, чтобы выбрать разумные значения по умолчанию.

**Результат:** В случае ошибки возвращается false, и frame->error_code устанавливается соответствующим образом.
В противном случае возвращает true.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimEncoderAdd(enc := input_enc; frame := input_frame; timestamp_ms := input_timestamp_ms; config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L485) · [mux.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L503)


<a id="method-capi_331ec3ec049d6de6"></a>
## `WebPAnimEncoderAssemble`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `WebPAnimEncoder *` | Параметр исходного C-объявления. |
| `webp_data` | `WebPData *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimEncoderAssemble ( WebPAnimEncoder * enc , WebPData * webp_data )
```

Соберите все добавленные frame в битовый поток WebP. Этому вызову должен предшествовать вызов 'WebPAnimEncoderAdd' с фреймом = NULL; в противном случае продолжительность последнего frame будет оценена внутренне. parameter: enc - (входной/выходной) object, из которого собираются frame. webp_data - (out)  сгенерировал битовый поток WebP.

**Результат:** Правда об успехе.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimEncoderAssemble(enc := input_enc; webp_data := input_webp_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L507) · [mux.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L516)


<a id="method-capi_77e7f4934113d429"></a>
## `WebPAnimEncoderDelete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `WebPAnimEncoder *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPAnimEncoderDelete ( WebPAnimEncoder * enc )
```

Удаляет object WebPAnimEncoder. parameter: enc - (входной/выходной) object, который необходимо удалить.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimEncoderDelete(enc := input_enc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L529) · [mux.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L532)


<a id="method-capi_dc7c09c5d15e6571"></a>
## `WebPAnimEncoderDeleteChunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `WebPAnimEncoder *` | Параметр исходного C-объявления. |
| `fourcc` | `const char [ 4 ]` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderDeleteChunk ( WebPAnimEncoder * enc , const char fourcc [ 4 ] )
```

Удаляет чанк с заданным 'fourcc' из object enc. parameter: enc - object (входной/выходной), из которого необходимо удалить чанк. fourcc - (in) array символов, содержащий Fourcc чанка; например, "ICCP", "XMP ", "EXIF", и т. д.

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если enc или fourcc — это NULL.
WEBP_MUX_NOT_FOUND - , если enc не содержит чанка с заданным fourcc.
WEBP_MUX_OK - об успехе.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimEncoderDeleteChunk(enc := input_enc; fourcc := input_fourcc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L573) · [mux.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L582)


<a id="method-capi_47df5d34aefabc8f"></a>
## `WebPAnimEncoderGetChunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `const WebPAnimEncoder *` | Параметр исходного C-объявления. |
| `fourcc` | `const char [ 4 ]` | Параметр исходного C-объявления. |
| `chunk_data` | `WebPData *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderGetChunk ( const WebPAnimEncoder * enc , const char fourcc [ 4 ] , WebPData * chunk_data )
```

Получает ссылку на данные чанка с идентификатором 'fourcc' в object enc. Вызывающая сторона не должна освобождать возвращенные данные. parameter: enc — object (in), из которого должны быть извлечены данные чанка; fourcc — (in) array символов, содержащий Fourcc чанка; например, "ICCP", "XMP ", "EXIF", и т. д. chunk_data - (out)  вернул данные фрагмента

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если enc, fourcc или chunk_data — это NULL.
WEBP_MUX_NOT_FOUND - , если enc не содержит чанка с заданным идентификатором.
WEBP_MUX_OK - об успехе.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimEncoderGetChunk(enc := input_enc; fourcc := input_fourcc; chunk_data := input_chunk_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L559) · [mux.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L570)


<a id="method-capi_32e7b163ed690ccb"></a>
## `WebPAnimEncoderGetError`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `WebPAnimEncoder *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN const char * WebPAnimEncoderGetError ( WebPAnimEncoder * enc )
```

Получите string ошибки, соответствующую самому последнему вызову, используя 'enc'. Возвращенная string принадлежит 'enc' и действительна только до следующего вызова WebPAnimEncoderAdd(), WebPAnimEncoderAssemble() или WebPAnimEncoderDelete(). parameter: enc - object (вход/выход), из которого должна быть получена string ошибки.

**Результат:** NULL, если 'enc' равен NULL. В противном случае возвращается string ошибки, если при последнем вызове 'enc' произошла ошибка, или пустая string, если последний вызов был успешным.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimEncoderGetError(enc := input_enc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L519) · [mux.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L527)


<a id="method-capi_eddeea7843a4610a"></a>
## `WebPAnimEncoderNew`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `enc_options` | `const WebPAnimEncoderOptions *` | Параметр исходного C-объявления. |

```c
static WEBP_INLINE WebPAnimEncoder * WebPAnimEncoderNew ( int width , int height , const WebPAnimEncoderOptions * enc_options )
```

Создает и инициализирует object WebPAnimEncoder. parameter: ширина/высота - ширина холста (in) и высота анимации. enc_options - (in) parameter кодирования; можно передать NULL, чтобы выбрать разумные значения по умолчанию.

**Результат:** pointer на вновь созданный object WebPAnimEncoder.
Или NULL в случае ошибки memory.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimEncoderNew(width := input_width; height := input_height; enc_options := input_enc_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L471) · [mux.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L479)


<a id="method-capi_d730e3cbc79234f2"></a>
## `WebPAnimEncoderNewInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `int` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |
| `arg3` | `const WebPAnimEncoderOptions *` | Параметр исходного C-объявления. |
| `arg4` | `int` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPAnimEncoder * WebPAnimEncoderNewInternal ( int , int , const WebPAnimEncoderOptions * , int )
```

Внутренняя точка входа с проверкой версии.

**Native result:** `WebPAnimEncoder *`.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimEncoderNewInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L467) · [mux.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L468)


<a id="method-capi_1f31a2390d092af0"></a>
## `WebPAnimEncoderOptionsInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc_options` | `WebPAnimEncoderOptions *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE int WebPAnimEncoderOptionsInit ( WebPAnimEncoderOptions * enc_options )
```

Всегда следует вызывать для инициализации новой structure WebPAnimEncoderOptions перед изменением. Возвращает false в случае несоответствия версий. Прежде чем использовать object 'enc_options', WebPAnimEncoderOptionsInit() должен завершиться успешно.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimEncoderOptionsInit(enc_options := input_enc_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L458) · [mux.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L462)


<a id="method-capi_a11af4e57cb8981c"></a>
## `WebPAnimEncoderOptionsInitInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `WebPAnimEncoderOptions *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN int WebPAnimEncoderOptionsInitInternal ( WebPAnimEncoderOptions * , int )
```

Внутренняя точка входа с проверкой версии.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimEncoderOptionsInitInternal(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L454) · [mux.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L455)


<a id="method-capi_19887ada13b0669f"></a>
## `WebPAnimEncoderSetChunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `WebPAnimEncoder *` | Параметр исходного C-объявления. |
| `fourcc` | `const char [ 4 ]` | Параметр исходного C-объявления. |
| `chunk_data` | `const WebPData *` | Параметр исходного C-объявления. |
| `copy_data` | `int` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderSetChunk ( WebPAnimEncoder * enc , const char fourcc [ 4 ] , const WebPData * chunk_data , int copy_data )
```

------------------------------------------------------------------------------ Фрагменты, не являющиеся изображениями.

Примечание. Через API фрагментов следует управлять только фрагментами, не связанными с изображениями.
(Часки, связанные с изображением: "ANMF", "VP8 ", "VP8L"  и "ALPH").

Добавляет чанк с идентификатором 'fourcc' и данными 'chunk_data' в object enc.
Любой существующий фрагмент(ы) с таким же идентификатором будет удален.
parameter:
enc - object (входной/выходной), к которому должен быть добавлен чанк fourcc - (in) array символов, содержащий fourcc данного чанка; например, "ICCP", "XMP ", "EXIF", и т. д.
chunk_data - (in)  данные фрагмента, которые необходимо добавить.
Значение copy_data - (in)  1 указывает, что данные WILL будут скопированы в object enc, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPAnimEncoderAssemble().

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если enc, fourcc или chunk_data — это ошибка распределения memory NULL.
WEBP_MUX_MEMORY_ERROR - on.
WEBP_MUX_OK - об успехе.

**Форма вызова:**

```lm2
image\libwebp\WebPAnimEncoderSetChunk(enc := input_enc; fourcc := input_fourcc; chunk_data := input_chunk_data; copy_data := input_copy_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L534) · [mux.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L555)


<a id="method-capi_9f8553d3d6c17151"></a>
## `WebPBlendAlpha`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |
| `background_rgb` | `uint32_t` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPBlendAlpha ( WebPPicture * picture , uint32_t background_rgb )
```

Удалите информацию о прозрачности (если она присутствует), смешав цвет с цветом фона 'background_rgb' (указанным как 24-битный триплет RGB). После этого вызова все альфа-значения сбрасываются на 0xff.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPBlendAlpha(picture := input_picture; background_rgb := input_background_rgb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L533) · [encode.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L536)


<a id="method-capi_0660ce97ef65a01f"></a>
## `WebPCleanupTransparentArea`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPCleanupTransparentArea ( WebPPicture * picture )
```

Вспомогательная function: учитывая плоскость ширины x высоты образцов RGBA или YUV(A), очищайте или сглаживайте образцы YUV или RGB в полностью прозрачной области, чтобы улучшить сжимаемость (хотя никаких гарантий нет).

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPCleanupTransparentArea(picture := input_picture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L523) · [encode.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L526)


<a id="method-capi_bcedf8aa6239e448"></a>
## `WebPConfigInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `WebPConfig *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE int WebPConfigInit ( WebPConfig * config )
```

Всегда следует вызывать для инициализации новой structure WebPConfig перед изменением. Возвращает false в случае несоответствия версий. WebPConfigInit() должен завершиться успешно, прежде чем использовать object 'config'. Обратите внимание, что значения по умолчанию — без потерь = 0 и качество = 75.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\WebPConfigInit(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L172) · [encode.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L176)


<a id="method-capi_6ff3241037a0669c"></a>
## `WebPConfigInitInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `WebPConfig *` | Параметр исходного C-объявления. |
| `arg2` | `WebPPreset` | Параметр исходного C-объявления. |
| `arg3` | `float` | Параметр исходного C-объявления. |
| `arg4` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPConfigInitInternal ( WebPConfig * , WebPPreset , float , int )
```

Внутренняя, с проверкой версии, точка входа

------------------------------------------------------------------------------ WebPConfig
------------------------------------------------------------------------------

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPConfigInitInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [config_enc.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/config_enc.c#L23) · [encode.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L168) · [encode.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L169)


<a id="method-capi_282e1e9e6eda26bd"></a>
## `WebPConfigLosslessPreset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `WebPConfig *` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPConfigLosslessPreset ( WebPConfig * config , int level )
```

Активируйте режим сжатия без потерь с желаемым уровнем эффективности между 0 (самое быстрое, самое низкое сжатие) и 9 (медленное, лучшее сжатие). Хорошим уровнем по умолчанию является '6', обеспечивающий справедливый компромисс между скоростью сжатия и конечным размером сжатого файла. Эта function перезапишет несколько field из конфигурации: 'method', 'quality'  и 'lossless'. Возвращает false в случае ошибки parameter.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPConfigLosslessPreset(config := input_config; level := input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L192) · [encode.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L198)


<a id="method-capi_3645636bbc685ea3"></a>
## `WebPConfigPreset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `WebPConfig *` | Параметр исходного C-объявления. |
| `preset` | `WebPPreset` | Параметр исходного C-объявления. |
| `quality` | `float` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE int WebPConfigPreset ( WebPConfig * config , WebPPreset preset , float quality )
```

Эта function инициализирует конфигурацию в соответствии с заранее определенным набором parameter (обозначаемых 'preset') и заданным коэффициентом качества. Эту function можно вызвать как замену WebPConfigInit(). Вернет false в случае ошибки.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\WebPConfigPreset(config := input_config; preset := input_preset; quality := input_quality)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L181) · [encode.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L185)


<a id="method-capi_33279b1754e93e04"></a>
## `WebPDataClear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `webp_data` | `WebPData *` | Параметр исходного C-объявления. |

```c
static WEBP_INLINE void WebPDataClear ( WebPData * webp_data )
```

Очищает содержимое object 'webp_data' путем вызова WebPFree(). Не освобождает сам object.

**Native result:** `WEBP_INLINE void`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
image\libwebp\WebPDataClear(webp_data := input_webp_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux_types.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L72) · [mux_types.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L74) · [example_util.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/example_util.c#L80)


<a id="method-capi_7144bfcf73b1bf73"></a>
## `WebPDataCopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const WebPData *` | Параметр исходного C-объявления. |
| `dst` | `WebPData *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE int WebPDataCopy ( const WebPData * src , WebPData * dst )
```

Выделяет необходимое пространство для 'dst' и копирует содержимое 'src'. Возвращает true в случае успеха.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\WebPDataCopy(src := input_src; dst := input_dst)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux_types.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L81) · [mux_types.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L83)


<a id="method-capi_ed404817c844e0d8"></a>
## `WebPDataInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `webp_data` | `WebPData *` | Параметр исходного C-объявления. |

```c
static WEBP_INLINE void WebPDataInit ( WebPData * webp_data )
```

Инициализирует содержимое object 'webp_data' значениями по умолчанию.

**Native result:** `WEBP_INLINE void`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
image\libwebp\WebPDataInit(webp_data := input_webp_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux_types.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L65) · [mux_types.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L66) · [example_util.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/example_util.c#L73)


<a id="method-capi_591f64bd91e96981"></a>
## `WebPDecode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `config` | `WebPDecoderConfig *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN VP8StatusCode WebPDecode ( const uint8_t * data , size_t data_size , WebPDecoderConfig * config )
```

Неинкрементная версия. Эта версия декодирует сразу все данные с учетом 'config'. Возвращает статус декодирования (который должен быть VP8_STATUS_OK, если декодирование прошло успешно). Обратите внимание, что 'config' не может быть NULL.

**Native result:** `VP8StatusCode`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecode(data := input_data; data_size := input_data_size; config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L505) · [decode.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L508)


<a id="method-capi_cc476b7a228e3ee0"></a>
## `WebPDecodeARGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeARGB ( const uint8_t * data , size_t data_size , int * width , int * height )
```

То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные A, R, G, B, A, R, G, B....

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeARGB(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L64) · [decode.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L65)


<a id="method-capi_7050e504f2cc5009"></a>
## `WebPDecodeARGBInto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `output_buffer` | `uint8_t *` | Параметр исходного C-объявления. |
| `output_buffer_size` | `size_t` | Параметр исходного C-объявления. |
| `output_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeARGBInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeARGBInto(data := input_data; data_size := input_data_size; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acf44acd46b24af9"></a>
## `WebPDecodeBGR`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGR ( const uint8_t * data , size_t data_size , int * width , int * height )
```

То же, что и WebPDecodeRGB, но возвращает упорядоченные данные B, G, R, B, G, R....

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeBGR(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L77) · [decode.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L78)


<a id="method-capi_02837e3b1257497e"></a>
## `WebPDecodeBGRA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRA ( const uint8_t * data , size_t data_size , int * width , int * height )
```

То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные B, G, R, A, B, G, R, A....

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeBGRA(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L68) · [decode.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L69)


<a id="method-capi_c82e687311322e00"></a>
## `WebPDecodeBGRAInto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `output_buffer` | `uint8_t *` | Параметр исходного C-объявления. |
| `output_buffer_size` | `size_t` | Параметр исходного C-объявления. |
| `output_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRAInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeBGRAInto(data := input_data; data_size := input_data_size; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dfc8b2d3fbe836af"></a>
## `WebPDecodeBGRInto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `output_buffer` | `uint8_t *` | Параметр исходного C-объявления. |
| `output_buffer_size` | `size_t` | Параметр исходного C-объявления. |
| `output_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeBGRInto(data := input_data; data_size := input_data_size; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b9f63238488dda1"></a>
## `WebPDecodeRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGB ( const uint8_t * data , size_t data_size , int * width , int * height )
```

То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные R, G, B, R, G, B.... Если битовый поток содержит прозрачность, он игнорируется.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeRGB(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L72) · [decode.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L74)


<a id="method-capi_bc8d3e78c0477a13"></a>
## `WebPDecodeRGBA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBA ( const uint8_t * data , size_t data_size , int * width , int * height )
```

Декодирует изображения WebP, на которые указывает 'data', и возвращает образцы RGBA вместе с размерами *ширины и *высоты. Выборки в memory располагаются в следующем порядке: R, G, B, A, R, G, B, A... в порядке сканирования (независимо от порядка байтов). Возвращенный pointer следует удалить, вызвав WebPFree(). Возвращает NULL в случае ошибки.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeRGBA(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L56) · [decode.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L61)


<a id="method-capi_c1b65e9bbb83cc6d"></a>
## `WebPDecodeRGBAInto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `output_buffer` | `uint8_t *` | Параметр исходного C-объявления. |
| `output_buffer_size` | `size_t` | Параметр исходного C-объявления. |
| `output_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBAInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

Эти пять function являются вариантами предыдущих и декодируют изображение непосредственно в заранее выделенный buffer 'output_buffer'. Максимальный объем памяти, доступный в этом buffer, обозначается 'output_buffer_size'. Если этого storage недостаточно (или произошла ошибка), возвращается NULL. В противном случае для удобства возвращается output_buffer. parameter 'output_stride' определяет расстояние (в byte) между строками развертки. Следовательно, ожидается, что output_buffer_size будет как минимум output_stride x высота изображения.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeRGBAInto(data := input_data; data_size := input_data_size; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L95) · [decode.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L103)


<a id="method-capi_45e3764ce25cc545"></a>
## `WebPDecodeRGBInto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `output_buffer` | `uint8_t *` | Параметр исходного C-объявления. |
| `output_buffer_size` | `size_t` | Параметр исходного C-объявления. |
| `output_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

Варианты RGB и BGR. Здесь также информация о прозрачности, если она присутствует, будет удалена и проигнорирована.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeRGBInto(data := input_data; data_size := input_data_size; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L113) · [decode.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L115)


<a id="method-capi_fc1103b16018c4f2"></a>
## `WebPDecodeYUV`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |
| `u` | `uint8_t * *` | Параметр исходного C-объявления. |
| `v` | `uint8_t * *` | Параметр исходного C-объявления. |
| `stride` | `int *` | Параметр исходного C-объявления. |
| `uv_stride` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeYUV ( const uint8_t * data , size_t data_size , int * width , int * height , uint8_t * * u , uint8_t * * v , int * stride , int * uv_stride )
```

Декодируйте изображения WebP, на которые указывает 'data', в format Y'UV(*). Возвращаемый pointer — это buffer выборок Y. По возвращении *u и *v будут указывать на данные цветности U и V. Эти buffer U и V не нужно передавать в WebPFree(), в отличие от возвращаемого buffer Y luma. Размеры плоскостей U и V равны (*width + 1) / 2  и (*height + 1) / 2. ). При возврате buffer Y имеет stride, возвращаемый как «*stride», а U и V имеют общий stride, возвращаемый как «*uv_stride». 'width' и 'height' могут быть NULL, остальные pointer быть не должны. Возвращает NULL в случае ошибки. (*) Также называется Y'CbCr. См.: https://en.wikipedia.org/wiki/YCbCr.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeYUV(data := input_data; data_size := input_data_size; width := input_width; height := input_height; u := input_u; v := input_v; stride := input_stride; uv_stride := input_uv_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L81) · [decode.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L91)


<a id="method-capi_2a8dbbe51df85a97"></a>
## `WebPDecodeYUVInto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `luma` | `uint8_t *` | Параметр исходного C-объявления. |
| `luma_size` | `size_t` | Параметр исходного C-объявления. |
| `luma_stride` | `int` | Параметр исходного C-объявления. |
| `u` | `uint8_t *` | Параметр исходного C-объявления. |
| `u_size` | `size_t` | Параметр исходного C-объявления. |
| `u_stride` | `int` | Параметр исходного C-объявления. |
| `v` | `uint8_t *` | Параметр исходного C-объявления. |
| `v_size` | `size_t` | Параметр исходного C-объявления. |
| `v_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeYUVInto ( const uint8_t * data , size_t data_size , uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride )
```

WebPDecodeYUVInto() — это вариант WebPDecodeYUV(), который работает непосредственно с предварительно выделенными buffer плоскостей яркости/цветности. Эта function требует передачи stride: одного для плоскости яркости и по одному для каждой из цветных. Размер каждого buffer плоскости передается как 'luma_size', 'u_size'  и 'v_size' соответственно. Возвращается pointer на плоскость яркости ('*luma') или NULL, если во время декодирования произошла ошибка (или если некоторые buffer оказались слишком маленькими).

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDecodeYUVInto(data := input_data; data_size := input_data_size; luma := input_luma; luma_size := input_luma_size; luma_stride := input_luma_stride; u := input_u; u_size := input_u_size; u_stride := input_u_stride; v := input_v; v_size := input_v_size; v_stride := input_v_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L122) · [decode.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L129)


<a id="method-capi_3204c87f4198c840"></a>
## `WebPDemux`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const WebPData *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE WebPDemuxer * WebPDemux ( const WebPData * data )
```

Анализирует полный файл WebP, заданный 'data'. Для отдельных изображений может отсутствовать только заголовок файла WebP или заголовок файла и заголовок фрагмента. Возвращает object WebPDemuxer при успешном анализе, в противном случае — NULL.

**Native result:** `WEBP_NODISCARD WEBP_INLINE WebPDemuxer *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemux(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L94) · [demux.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L97)


<a id="method-capi_fdd599e080b05f82"></a>
## `WebPDemuxDelete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dmux` | `WebPDemuxer *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPDemuxDelete ( WebPDemuxer * dmux )
```

Освобождает memory, связанную с 'dmux'.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxDelete(dmux := input_dmux)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L114) · [demux.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L115)


<a id="method-capi_b6c544d4c0221619"></a>
## `WebPDemuxGetChunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dmux` | `const WebPDemuxer *` | Параметр исходного C-объявления. |
| `fourcc` | `const char [ 4 ]` | Параметр исходного C-объявления. |
| `chunk_number` | `int` | Параметр исходного C-объявления. |
| `iter` | `WebPChunkIterator *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxGetChunk ( const WebPDemuxer * dmux , const char fourcc [ 4 ] , int chunk_number , WebPChunkIterator * iter )
```

Извлекает instance 'chunk_number' чанка с идентификатором 'fourcc' из 'dmux'. 'fourcc'  — array символов, содержащего Fourcc возвращаемого чанка, например "ICCP", "XMP ", "EXIF", etc. Установка 'chunk_number' равным 0 вернет последний фрагмент в наборе. Возвращает true, если чанк найден, и false в противном случае. Доступ к payload фрагмента изображения осуществляется через WebPDemuxGetFrame() и связанные function. Вызовите WebPDemuxReleaseChunkIterator(), когда использование iterator будет завершено. примечание: 'dmux' должен сохраняться на протяжении всего lifetime iterator.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxGetChunk(dmux := input_dmux; fourcc := input_fourcc; chunk_number := input_chunk_number; iter := input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L199) · [demux.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L208)


<a id="method-capi_91749a3286fe859c"></a>
## `WebPDemuxGetFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dmux` | `const WebPDemuxer *` | Параметр исходного C-объявления. |
| `frame_number` | `int` | Параметр исходного C-объявления. |
| `iter` | `WebPIterator *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxGetFrame ( const WebPDemuxer * dmux , int frame_number , WebPIterator * iter )
```

Извлекает frame 'frame_number' из 'dmux'. 'iter->fragment' указывает на frame при возврате из этой function. Установка 'frame_number' равным 0 вернет последний frame изображения. Возвращает false, если 'dmux' равен NULL или frame 'frame_number' отсутствует. Вызовите WebPDemuxReleaseIterator() после завершения использования iterator. примечание: 'dmux' должен сохраняться в течение всего срока службы 'iter'.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxGetFrame(dmux := input_dmux; frame_number := input_frame_number; iter := input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L164) · [demux.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L170)


<a id="method-capi_299a4f1be02a42b0"></a>
## `WebPDemuxGetI`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dmux` | `const WebPDemuxer *` | Параметр исходного C-объявления. |
| `feature` | `WebPFormatFeature` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN uint32_t WebPDemuxGetI ( const WebPDemuxer * dmux , WebPFormatFeature feature )
```

Получите значение 'feature' из 'dmux'. примечание: значения действительны только в том случае, если использовался WebPDemux() или WebPDemuxPartial() вернул состояние > WEBP_DEMUX_PARSING_HEADER. Если 'feature' — WEBP_FF_FORMAT_FLAGS, возвращаемое значение представляет собой побитовую комбинацию значений WebPFeatureFlags. Если 'feature' — WEBP_FF_LOOP_COUNT, WEBP_FF_BACKGROUND_COLOR, , возвращаемое значение имеет смысл только в том случае, если битовый поток анимирован.

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxGetI(dmux := input_dmux; feature := input_feature)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L133) · [demux.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L140)


<a id="method-capi_7d7641b573db065d"></a>
## `WebPDemuxInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const WebPData *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |
| `arg3` | `WebPDemuxState *` | Параметр исходного C-объявления. |
| `arg4` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN WebPDemuxer * WebPDemuxInternal ( const WebPData * , int , WebPDemuxState * , int )
```

Внутренняя, с проверкой версии, точка входа

**Native result:** `WEBP_NODISCARD WebPDemuxer *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L90) · [demux.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L91)


<a id="method-capi_10a1fda2e3ec0ba4"></a>
## `WebPDemuxNextChunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `WebPChunkIterator *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxNextChunk ( WebPChunkIterator * iter )
```

Устанавливает 'iter->chunk' так, чтобы он указывал на следующий ('iter->chunk_num' + 1) или предыдущий ('iter->chunk_num' - 1) чанк. Эти function не зацикливаются. Возвращает true в случае успеха и false в противном случае.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxNextChunk(iter := input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L213) · [demux.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L216)


<a id="method-capi_5524db8ae23c92ae"></a>
## `WebPDemuxNextFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `WebPIterator *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxNextFrame ( WebPIterator * iter )
```

Устанавливает 'iter->fragment' так, чтобы он указывал на следующий ('iter->frame_num' + 1) или предыдущий ('iter->frame_num' - 1) frame. Эти function не зацикливаются. Возвращает true в случае успеха и false в противном случае.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxNextFrame(iter := input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L173) · [demux.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L176)


<a id="method-capi_8fd0075f38566ecf"></a>
## `WebPDemuxPartial`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const WebPData *` | Параметр исходного C-объявления. |
| `state` | `WebPDemuxState *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE WebPDemuxer * WebPDemuxPartial ( const WebPData * data , WebPDemuxState * state )
```

Анализирует возможно неполный файл WebP, заданный 'data'. Если 'state' не NULL, он будет установлен для указания состояния демультиплексора. Возвращает NULL в случае ошибки или если данных недостаточно для начала анализа; и object WebPDemuxer при успешном анализе. Обратите внимание, что WebPDemuxer сохраняет внутренние pointer на сегмент memory 'data'. Если эти данные нестабильны, object демультиплексора следует удалить (путем вызова WebPDemuxDelete()) и повторного вызова WebPDemuxPartial() для новых данных. Обычно это недорогая операция.

**Native result:** `WEBP_NODISCARD WEBP_INLINE WebPDemuxer *`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxPartial(data := input_data; state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L101) · [demux.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L109)


<a id="method-capi_698356ffdf68dc4a"></a>
## `WebPDemuxPrevChunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `WebPChunkIterator *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxPrevChunk ( WebPChunkIterator * iter )
```

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxPrevChunk(iter := input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76f0738567f8ad79"></a>
## `WebPDemuxPrevFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `WebPIterator *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxPrevFrame ( WebPIterator * iter )
```

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxPrevFrame(iter := input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L177)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20a1b105fc736cfa"></a>
## `WebPDemuxReleaseChunkIterator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `WebPChunkIterator *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPDemuxReleaseChunkIterator ( WebPChunkIterator * iter )
```

Освобождает всю memory, связанную с 'iter'. Должен быть вызван перед уничтожением связанного WebPDemuxer с помощью WebPDemuxDelete().

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxReleaseChunkIterator(iter := input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L219) · [demux.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L222)


<a id="method-capi_ad8121c5f1924fc7"></a>
## `WebPDemuxReleaseIterator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `WebPIterator *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPDemuxReleaseIterator ( WebPIterator * iter )
```

Освобождает всю memory, связанную с 'iter'. Должен вызываться перед любыми последующими вызовами WebPDemuxGetChunk() на том же итере. Кроме того, его необходимо вызывать перед уничтожением связанного WebPDemuxer с помощью WebPDemuxDelete().

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPDemuxReleaseIterator(iter := input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [demux.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L179) · [demux.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L183)


<a id="method-capi_3a66edfca53c289c"></a>
## `WebPEncode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const WebPConfig *` | Параметр исходного C-объявления. |
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPEncode ( const WebPConfig * config , WebPPicture * picture )
```

------------------------------------------------------------------------------ Главный вызов

Основной вызов кодирования после инициализации конфигурации и изображения.
Размер 'picture' должен быть меньше 16384x16384 (см. WEBP_MAX_DIMENSION), а object 'config' должен быть допустимым.
Возвращает false в случае ошибки, в противном случае — true.
В случае ошибки картинка->error_code соответствующим образом обновляется.
'picture' может хранить исходные сэмплы как на входе YUV(A), так и на входе ARGB, в зависимости от значения 'picture->use_argb'. Настоятельно рекомендуется использовать первое для кодирования с потерями, а второе — для кодирования без потерь (когда config.lossless имеет значение true). Обеспечивается автоматическое преобразование из одного format в другой, но оба они несут некоторые потери.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPEncode(config := input_config; picture := input_picture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L538) · [encode.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L551)


<a id="method-capi_11353bcd24426031"></a>
## `WebPEncodeBGR`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bgr` | `const uint8_t *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `quality_factor` | `float` | Параметр исходного C-объявления. |
| `output` | `uint8_t * *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN size_t WebPEncodeBGR ( const uint8_t * bgr , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
image\libwebp\WebPEncodeBGR(bgr := input_bgr; width := input_width; height := input_height; stride := input_stride; quality_factor := input_quality_factor; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21425cae84b9447b"></a>
## `WebPEncodeBGRA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bgra` | `const uint8_t *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `quality_factor` | `float` | Параметр исходного C-объявления. |
| `output` | `uint8_t * *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN size_t WebPEncodeBGRA ( const uint8_t * bgra , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
image\libwebp\WebPEncodeBGRA(bgra := input_bgra; width := input_width; height := input_height; stride := input_stride; quality_factor := input_quality_factor; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a034e6bffe8912dd"></a>
## `WebPEncodeLosslessBGR`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bgr` | `const uint8_t *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `output` | `uint8_t * *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN size_t WebPEncodeLosslessBGR ( const uint8_t * bgr , int width , int height , int stride , uint8_t * * output )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
image\libwebp\WebPEncodeLosslessBGR(bgr := input_bgr; width := input_width; height := input_height; stride := input_stride; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5a390aaaab8bf80"></a>
## `WebPEncodeLosslessBGRA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bgra` | `const uint8_t *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `output` | `uint8_t * *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN size_t WebPEncodeLosslessBGRA ( const uint8_t * bgra , int width , int height , int stride , uint8_t * * output )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
image\libwebp\WebPEncodeLosslessBGRA(bgra := input_bgra; width := input_width; height := input_height; stride := input_stride; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f3f71e28ae90bc4"></a>
## `WebPEncodeLosslessRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rgb` | `const uint8_t *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `output` | `uint8_t * *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN size_t WebPEncodeLosslessRGB ( const uint8_t * rgb , int width , int height , int stride , uint8_t * * output )
```

Эти function эквивалентны вышеописанным, но сжимают без потерь. Файлы обычно больше format с потерями, но не страдают от потерь при сжатии. Обратите внимание, что эти function, как и версии с потерями, используют настройки библиотеки по умолчанию. Для режима без потерь это означает, что 'exact' отключен. Значения RGB в прозрачных областях будут изменены для улучшения сжатия. Чтобы избежать этого, используйте WebPEncode() и установите для WebPConfig::exact значение 1.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
image\libwebp\WebPEncodeLosslessRGB(rgb := input_rgb; width := input_width; height := input_height; stride := input_stride; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L64) · [encode.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L71)


<a id="method-capi_9c0f880d78e94f4e"></a>
## `WebPEncodeLosslessRGBA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rgba` | `const uint8_t *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `output` | `uint8_t * *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN size_t WebPEncodeLosslessRGBA ( const uint8_t * rgba , int width , int height , int stride , uint8_t * * output )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
image\libwebp\WebPEncodeLosslessRGBA(rgba := input_rgba; width := input_width; height := input_height; stride := input_stride; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e3a9aecffd47348"></a>
## `WebPEncodeRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rgb` | `const uint8_t *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `quality_factor` | `float` | Параметр исходного C-объявления. |
| `output` | `uint8_t * *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN size_t WebPEncodeRGB ( const uint8_t * rgb , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

------------------------------------------------------------------------------ Звонок из одного окна! Без вопросов:

Возвращает размер сжатых данных (на который указывает *output) или 0, если произошла ошибка. Сжатые данные должны быть освобождены вызывающей стороной с помощью вызова «WebPFree(*output)».
Эти function сжимают с использованием format с потерями, а quality_factor может изменяться от 0 (меньший выходной файл, более низкое качество) до 100 (лучшее качество, больший выходной результат).

**Native result:** `size_t`.

**Форма вызова:**

```lm2
image\libwebp\WebPEncodeRGB(rgb := input_rgb; width := input_width; height := input_height; stride := input_stride; quality_factor := input_quality_factor; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L42) · [encode.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L51)


<a id="method-capi_7a9b281277c1c9f6"></a>
## `WebPEncodeRGBA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rgba` | `const uint8_t *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `quality_factor` | `float` | Параметр исходного C-объявления. |
| `output` | `uint8_t * *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN size_t WebPEncodeRGBA ( const uint8_t * rgba , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
image\libwebp\WebPEncodeRGBA(rgba := input_rgba; width := input_width; height := input_height; stride := input_stride; quality_factor := input_quality_factor; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3cb9e938104f69fa"></a>
## `WebPFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPFree ( void * ptr )
```

Освобождает memory, возвращаемую function WebPDecode*() (из decode.h).

**Native result:** `void`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
image\libwebp\WebPFree(ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [types.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L86) · [types.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L87) · [example_util.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/example_util.c#L79)


<a id="method-capi_d20537252f8d2b7d"></a>
## `WebPFreeDecBuffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `WebPDecBuffer *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPFreeDecBuffer ( WebPDecBuffer * buffer )
```

Освободите всю memory, связанную с buffer. Всегда должен вызываться последним. Примечание: не освобождает саму structure 'buffer'.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPFreeDecBuffer(buffer := input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L228) · [decode.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L230)


<a id="method-capi_b4fa37c89c11a23d"></a>
## `WebPGetDecoderVersion`

### Аргументы

Без аргументов.

```c
WEBP_EXTERN int WebPGetDecoderVersion ( void )
```

Возвращает номер версии декодера, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной/версии. Например: v2.5.7 — 0x020507.

**Native result:** `int`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Пример LMX:**

```lm2
image\libwebp\WebPGetDecoderVersion()
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 67072. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
image\libwebp\WebPGetDecoderVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [decode.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L39) · [decode.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L41) · [webpinfo.c:1155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpinfo.c#L1155)


<a id="method-capi_63dd141c89e87558"></a>
## `WebPGetDemuxVersion`

### Аргументы

Без аргументов.

```c
WEBP_EXTERN int WebPGetDemuxVersion ( void )
```

------------------------------------------------------------------------------

Возвращает номер версии демультиплексной библиотеки, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной/версии. Например: v2.5.7 — 0x020507.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libwebp\WebPGetDemuxVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [demux.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L73) · [demux.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L77)


<a id="method-capi_c90284965b3412c7"></a>
## `WebPGetEncoderVersion`

### Аргументы

Без аргументов.

```c
WEBP_EXTERN int WebPGetEncoderVersion ( void )
```

Возвращает номер версии кодировщика, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной/версии. Например: v2.5.7 — 0x020507.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libwebp\WebPGetEncoderVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [encode.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L38) · [encode.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L40)


<a id="method-capi_c741ecf142d92c30"></a>
## `WebPGetFeatures`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `features` | `WebPBitstreamFeatures *` | Параметр исходного C-объявления. |

```c
static WEBP_INLINE VP8StatusCode WebPGetFeatures ( const uint8_t * data , size_t data_size , WebPBitstreamFeatures * features )
```

Извлеките function из битового потока. structure *features заполняется информацией, полученной из битового потока. Возвращает VP8_STATUS_OK при успешном извлечении объектов. Возвращает VP8_STATUS_NOT_ENOUGH_DATA, когда для извлечения объектов из заголовков требуется больше данных. В остальных случаях возвращает ошибку. Примечание. Следующие последовательности фрагментов (до необработанных данных VP8/VP8L ) считаются допустимыми для этой function: RIFF + VP8(L) RIFF + VP8X + (необязательные фрагменты) + VP8(L) ALPH + VP8 <-- Недопустимый format WebP: разрешен только для внутренних целей. VP8(L) <-- Недопустимый format WebP: разрешен только для внутренних целей.

**Native result:** `WEBP_INLINE VP8StatusCode`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPGetFeatures(data := input_data; data_size := input_data_size; features := input_features)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L429) · [decode.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L440) · [webpinfo.c:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpinfo.c#L800)


<a id="method-capi_16104e47d61a86fa"></a>
## `WebPGetFeaturesInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |
| `arg3` | `WebPBitstreamFeatures *` | Параметр исходного C-объявления. |
| `arg4` | `int` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN VP8StatusCode WebPGetFeaturesInternal ( const uint8_t * , size_t , WebPBitstreamFeatures * , int )
```

Внутренняя, с проверкой версии, точка входа

**Native result:** `VP8StatusCode`.

**Форма вызова:**

```lm2
image\libwebp\WebPGetFeaturesInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L425) · [decode.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L426)


<a id="method-capi_7c1bbc2db18b2bae"></a>
## `WebPGetInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPGetInfo ( const uint8_t * data , size_t data_size , int * width , int * height )
```

Получите основную информацию заголовка: ширину, высоту. Эта function также проверяет заголовок, возвращая true в случае успеха и false в противном случае. '*width' и '*height' действительны только при успешном возврате. pointer 'width' и 'height' могут передаваться NULL, если они считаются нерелевантными. Примечание. Следующие последовательности фрагментов (до необработанных данных VP8/VP8L ) считаются допустимыми для этой function: RIFF + VP8(L) RIFF + VP8X + (необязательные фрагменты) + VP8(L) ALPH + VP8 <-- Недопустимый format WebP: разрешен только для внутренних целей. VP8(L) <- Недопустимый format WebP: разрешен только для внутренних целей.

------------------------------------------------------------------------------ WebPGetInfo()

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPGetInfo(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [webp_dec.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/webp_dec.c#L715) · [decode.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L43) · [decode.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L53)


<a id="method-capi_876e6ad063c417b6"></a>
## `WebPGetMuxVersion`

### Аргументы

Без аргументов.

```c
WEBP_EXTERN int WebPGetMuxVersion ( void )
```

------------------------------------------------------------------------------

Возвращает номер версии библиотеки мультиплексирования, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной версии/версии. Например: v2.5.7 — 0x020507.

**Native result:** `int`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPGetMuxVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [mux.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L98) · [mux.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L102) · [webpmux.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L741)


<a id="method-capi_bf53114ed94e0da4"></a>
## `WebPIAppend`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `idec` | `WebPIDecoder *` | Параметр исходного C-объявления. |
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN VP8StatusCode WebPIAppend ( WebPIDecoder * idec , const uint8_t * data , size_t data_size )
```

Копирует и декодирует следующие доступные данные. Возвращает VP8_STATUS_OK, когда изображение успешно декодировано. Возвращает VP8_STATUS_SUSPENDED, если ожидается больше данных. В остальных случаях возвращает ошибку.

**Native result:** `VP8StatusCode`.

**Форма вызова:**

```lm2
image\libwebp\WebPIAppend(idec := input_idec; data := input_data; data_size := input_data_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L330) · [decode.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L333)


<a id="method-capi_c2c085d0415ee669"></a>
## `WebPIDecGetRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `idec` | `const WebPIDecoder *` | Параметр исходного C-объявления. |
| `last_y` | `int *` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |
| `stride` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPIDecGetRGB ( const WebPIDecoder * idec , int * last_y , int * width , int * height , int * stride )
```

Возвращает декодированное на данный момент изображение RGB/A. Возвращает NULL, если выходные параметры еще не инициализированы. type вывода RGB/A соответствует цветовому пространству, указанному во время вызова WebPINewDecoder() или WebPINewRGB(). *last_y — index последней декодированной строки в порядке растрового сканирования. Некоторые pointer (*last_y, *width и т. д.) могут иметь вид NULL, если соответствующая информация не требуется. Значения в этих pointer действительны только при успешном возврате (не NULL).

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPIDecGetRGB(idec := input_idec; last_y := input_last_y; width := input_width; height := input_height; stride := input_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L344) · [decode.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L351)


<a id="method-capi_b2d698f8b40eca13"></a>
## `WebPIDecGetYUV`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `idec` | `const WebPIDecoder *` | Параметр исходного C-объявления. |
| `last_y` | `int *` | Параметр исходного C-объявления. |
| `u` | `uint8_t * *` | Параметр исходного C-объявления. |
| `v` | `uint8_t * *` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |
| `stride` | `int *` | Параметр исходного C-объявления. |
| `uv_stride` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE uint8_t * WebPIDecGetYUV ( const WebPIDecoder * idec , int * last_y , uint8_t * * u , uint8_t * * v , int * width , int * height , int * stride , int * uv_stride )
```

Устаревшая версия WebPIDecGetYUVA() без альфа-версии: она будет игнорировать информацию об альфа-версии (если она присутствует). Сохранено для обратной совместимости.

**Native result:** `WEBP_NODISCARD WEBP_INLINE uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPIDecGetYUV(idec := input_idec; last_y := input_last_y; u := input_u; v := input_v; width := input_width; height := input_height; stride := input_stride; uv_stride := input_uv_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L363) · [decode.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L365)


<a id="method-capi_40d124326ab6c82f"></a>
## `WebPIDecGetYUVA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `idec` | `const WebPIDecoder *` | Параметр исходного C-объявления. |
| `last_y` | `int *` | Параметр исходного C-объявления. |
| `u` | `uint8_t * *` | Параметр исходного C-объявления. |
| `v` | `uint8_t * *` | Параметр исходного C-объявления. |
| `a` | `uint8_t * *` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |
| `stride` | `int *` | Параметр исходного C-объявления. |
| `uv_stride` | `int *` | Параметр исходного C-объявления. |
| `a_stride` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPIDecGetYUVA ( const WebPIDecoder * idec , int * last_y , uint8_t * * u , uint8_t * * v , uint8_t * * a , int * width , int * height , int * stride , int * uv_stride , int * a_stride )
```

То же, что и выше, для получения изображения YUVA. Возвращает pointer на плоскость яркости или NULL в случае ошибки. Если информация об альфе отсутствует, будет возвращен pointer альфа «*a» NULL.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Форма вызова:**

```lm2
image\libwebp\WebPIDecGetYUVA(idec := input_idec; last_y := input_last_y; u := input_u; v := input_v; a := input_a; width := input_width; height := input_height; stride := input_stride; uv_stride := input_uv_stride; a_stride := input_a_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L355) · [decode.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L358)


<a id="method-capi_b7074d203398c28e"></a>
## `WebPIDecode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `config` | `WebPDecoderConfig *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPIDecode ( const uint8_t * data , size_t data_size , WebPDecoderConfig * config )
```

Создайте экземпляр нового object инкрементного декодера с запрошенной конфигурацией. Битовый поток можно передать с помощью parameter 'data' и 'data_size', и в этом случае функции будут проанализированы и сохранены в config->input. В противном случае 'data' может быть NULL, и анализ не произойдет. Обратите внимание, что 'config' также может быть NULL, и в этом случае используется конфигурация по умолчанию. Если 'config' не NULL, он должен пережить object WebPIDecoder, поскольку будут использоваться некоторые ссылки на его field. Внутренняя копия 'config' не создается. Возвращаемый object WebPIDecoder всегда необходимо удалять, вызывая WebPIDelete(). Возвращает NULL в случае ошибки (и config->status тогда будет отражать состояние ошибки, если оно доступно).

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Форма вызова:**

```lm2
image\libwebp\WebPIDecode(data := input_data; data_size := input_data_size; config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L491) · [decode.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L502)


<a id="method-capi_3decc44ce71f3c18"></a>
## `WebPIDecodedArea`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `idec` | `const WebPIDecoder *` | Параметр исходного C-объявления. |
| `left` | `int *` | Параметр исходного C-объявления. |
| `top` | `int *` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN const WebPDecBuffer * WebPIDecodedArea ( const WebPIDecoder * idec , int * left , int * top , int * width , int * height )
```

Общий вызов для получения информации об отображаемой области. Если это не NULL, pointer влево/вправо/ширина/высота заполняются видимой прямоугольной областью. Возвращает NULL в случае, если object инкрементального декодера находится в недопустимом состоянии. В противном случае возвращает pointer на внутреннее представление. Эта structure доступна read-only, привязана к сроку службы WebPIDecoder и не должна изменяться.

**Native result:** `WEBP_NODISCARD const WebPDecBuffer *`.

**Форма вызова:**

```lm2
image\libwebp\WebPIDecodedArea(idec := input_idec; left := input_left; top := input_top; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L372) · [decode.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L378)


<a id="method-capi_bce7062b00b5902f"></a>
## `WebPIDelete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `idec` | `WebPIDecoder *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPIDelete ( WebPIDecoder * idec )
```

Удаляет object WebPIDecoder и связанную с ним memory. Всегда должен вызываться, если WebPINewDecoder, WebPINewRGB или WebPINewYUV завершились успешно.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPIDelete(idec := input_idec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L326) · [decode.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L328)


<a id="method-capi_0c211d5c4434c924"></a>
## `WebPINewDecoder`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `output_buffer` | `WebPDecBuffer *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewDecoder ( WebPDecBuffer * output_buffer )
```

Создает новый инкрементный декодер с предоставленным parameter buffer. Этому output_buffer можно передать NULL, и в этом случае используется output buffer по умолчанию (с MODE_RGB). В противном случае сохраняется внутренняя ссылка на 'output_buffer', а это означает, что срок жизни 'output_buffer' должен быть больше, чем у возвращаемого object WebPIDecoder. Предоставленное содержимое 'output_buffer' не должно изменяться между вызовами WebPIAppend() или WebPIUpdate(), если для parameter output_buffer.is_external_memory не установлено значение 0. В таком случае разрешено изменять pointer, размер и stride output_buffer.u.RGBA или output_buffer.u.YUVA при условии, что они остаются в допустимых пределах. Все остальные field WebPDecBuffer должны оставаться постоянными между вызовами. Возвращает NULL, если выделение не удалось.

------------------------------------------------------------------------------ Публичные function

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Форма вызова:**

```lm2
image\libwebp\WebPINewDecoder(output_buffer := input_output_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [idec_dec.c:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/idec_dec.c#L658) · [decode.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L273) · [decode.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L285)


<a id="method-capi_7ff7f15c485b24fd"></a>
## `WebPINewRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `csp` | `WEBP_CSP_MODE` | Параметр исходного C-объявления. |
| `output_buffer` | `uint8_t *` | Параметр исходного C-объявления. |
| `output_buffer_size` | `size_t` | Параметр исходного C-объявления. |
| `output_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewRGB ( WEBP_CSP_MODE csp , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить выборки RGB/A, указанные 'csp', в предварительно выделенный buffer 'output_buffer'. Размер этого buffer составляет не менее 'output_buffer_size', а stride (расстояние в byte между двумя строками развертки) определяется 'output_stride'. Кроме того, output_buffer можно передать NULL, и в этом случае output buffer будет выделен автоматически при запуске декодирования. Цветовое пространство 'csp' учитывается при выделении этого buffer. Все остальные parameter игнорируются. Возвращает NULL, если выделение не удалось или некоторые parameter недействительны.

------------------------------------------------------------------------------ Обертка для WebPINewDecoder

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Форма вызова:**

```lm2
image\libwebp\WebPINewRGB(csp := input_csp; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [idec_dec.c:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/idec_dec.c#L712) · [decode.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L288) · [decode.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L298)


<a id="method-capi_0059a7469d5b820e"></a>
## `WebPINewYUV`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `luma` | `uint8_t *` | Параметр исходного C-объявления. |
| `luma_size` | `size_t` | Параметр исходного C-объявления. |
| `luma_stride` | `int` | Параметр исходного C-объявления. |
| `u` | `uint8_t *` | Параметр исходного C-объявления. |
| `u_size` | `size_t` | Параметр исходного C-объявления. |
| `u_stride` | `int` | Параметр исходного C-объявления. |
| `v` | `uint8_t *` | Параметр исходного C-объявления. |
| `v_size` | `size_t` | Параметр исходного C-объявления. |
| `v_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewYUV ( uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride )
```

Устаревшая версия выше, без альфа-плоскости. Сохранено для обратной совместимости.

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Форма вызова:**

```lm2
image\libwebp\WebPINewYUV(luma := input_luma; luma_size := input_luma_size; luma_stride := input_luma_stride; u := input_u; u_size := input_u_size; u_stride := input_u_stride; v := input_v; v_size := input_v_size; v_stride := input_v_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L319) · [decode.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L321)


<a id="method-capi_2cee5b557c32f941"></a>
## `WebPINewYUVA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `luma` | `uint8_t *` | Параметр исходного C-объявления. |
| `luma_size` | `size_t` | Параметр исходного C-объявления. |
| `luma_stride` | `int` | Параметр исходного C-объявления. |
| `u` | `uint8_t *` | Параметр исходного C-объявления. |
| `u_size` | `size_t` | Параметр исходного C-объявления. |
| `u_stride` | `int` | Параметр исходного C-объявления. |
| `v` | `uint8_t *` | Параметр исходного C-объявления. |
| `v_size` | `size_t` | Параметр исходного C-объявления. |
| `v_stride` | `int` | Параметр исходного C-объявления. |
| `a` | `uint8_t *` | Параметр исходного C-объявления. |
| `a_size` | `size_t` | Параметр исходного C-объявления. |
| `a_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewYUVA ( uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride , uint8_t * a , size_t a_size , int a_stride )
```

Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить необработанные образцы яркости/цветности в предварительно выделенные плоскости, если они предоставлены. Плоскость яркости определяется pointer 'luma', размером 'luma_size' и stride 'luma_stride'. Аналогично, плоскость цветности-u задается parameter 'u', 'u_size'  и 'u_stride', а плоскость цветности-v — 'v' и 'v_size'. То же самое и с альфа-плоскостью. pointer 'a' можно передать через NULL, если плоскость прозрачности не интересует. И наоборот, 'luma' может быть передан NULL, если предварительно выделенные плоскости не указаны. В этом случае output buffer будет автоматически выделен (с помощью MODE_YUVA) при запуске декодирования. Все parameter тогда игнорируются. Возвращает NULL, если выделение не удалось или parameter недействителен.

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Форма вызова:**

```lm2
image\libwebp\WebPINewYUVA(luma := input_luma; luma_size := input_luma_size; luma_stride := input_luma_stride; u := input_u; u_size := input_u_size; u_stride := input_u_stride; v := input_v; v_size := input_v_size; v_stride := input_v_stride; a := input_a; a_size := input_a_size; a_stride := input_a_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L302) · [decode.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L313)


<a id="method-capi_ef922be3d8759220"></a>
## `WebPIUpdate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `idec` | `WebPIDecoder *` | Параметр исходного C-объявления. |
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN VP8StatusCode WebPIUpdate ( WebPIDecoder * idec , const uint8_t * data , size_t data_size )
```

Вариант вышеуказанной function, который будет использоваться, когда buffer данных с самого начала содержит частичные данные. В этом случае buffer данных не копируется во внутреннюю memory. Обратите внимание, что значение pointer 'data' может меняться между вызовами WebPIUpdate, например, когда размер buffer данных изменяется для соответствия большим данным.

**Native result:** `VP8StatusCode`.

**Форма вызова:**

```lm2
image\libwebp\WebPIUpdate(idec := input_idec; data := input_data; data_size := input_data_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L336) · [decode.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L341)


<a id="method-capi_1b850d7d394cb499"></a>
## `WebPInitDecBuffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `WebPDecBuffer *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE int WebPInitDecBuffer ( WebPDecBuffer * buffer )
```

Инициализируйте structure как пустую. Должен быть вызван перед любым другим использованием. Возвращает false в случае несоответствия версий

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\WebPInitDecBuffer(buffer := input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L222) · [decode.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L224)


<a id="method-capi_75c532d2ee127464"></a>
## `WebPInitDecBufferInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `WebPDecBuffer *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPInitDecBufferInternal ( WebPDecBuffer * , int )
```

Внутренняя, с проверкой версии, точка входа

-------------------------------------------------------------- Конструкторы/деструкторы

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPInitDecBufferInternal(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [buffer_dec.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/buffer_dec.c#L230) · [decode.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L219) · [decode.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L220)


<a id="method-capi_f5a5d54ac7373102"></a>
## `WebPInitDecoderConfig`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `WebPDecoderConfig *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE int WebPInitDecoderConfig ( WebPDecoderConfig * config )
```

Инициализируйте конфигурацию как пустую. Эту function всегда следует вызывать первой, если не требуется вызывать WebPGetFeatures(). Возвращает false в случае несоответствующей версии.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\WebPInitDecoderConfig(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L478) · [decode.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L481)


<a id="method-capi_a70d581cb47c50cf"></a>
## `WebPInitDecoderConfigInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `WebPDecoderConfig *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPInitDecoderConfigInternal ( WebPDecoderConfig * , int )
```

Внутренняя, с проверкой версии, точка входа

------------------------------------------------------------------------------ Расширенное декодирование API

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPInitDecoderConfigInternal(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [webp_dec.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/webp_dec.c#L736) · [decode.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L474) · [decode.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L475)


<a id="method-capi_f6024dfd2dc0da83"></a>
## `WebPIsAlphaMode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mode` | `WEBP_CSP_MODE` | Параметр исходного C-объявления. |

```c
static WEBP_INLINE int WebPIsAlphaMode ( WEBP_CSP_MODE mode )
```

**Native result:** `WEBP_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\WebPIsAlphaMode(mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L171)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_488d43f9ec949f60"></a>
## `WebPIsPremultipliedMode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mode` | `WEBP_CSP_MODE` | Параметр исходного C-объявления. |

```c
static WEBP_INLINE int WebPIsPremultipliedMode ( WEBP_CSP_MODE mode )
```

Несколько полезных макросов:

**Native result:** `WEBP_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\WebPIsPremultipliedMode(mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L165) · [decode.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L166)


<a id="method-capi_2dee8587081f65cc"></a>
## `WebPIsRGBMode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mode` | `WEBP_CSP_MODE` | Параметр исходного C-объявления. |

```c
static WEBP_INLINE int WebPIsRGBMode ( WEBP_CSP_MODE mode )
```

**Native result:** `WEBP_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\WebPIsRGBMode(mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L177)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07bd0548b060a900"></a>
## `WebPMalloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN void * WebPMalloc ( size_t size )
```

Выделяет 'size' byte memory. Возвращает NULL в случае ошибки. memory необходимо освободить, вызвав WebPFree(). Эта function доступна в базовой библиотеке 'libwebp'.

Публичные function API.

**Native result:** `WEBP_NODISCARD void *`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
image\libwebp\WebPMalloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utils.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/utils/utils.c#L224) · [types.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L81) · [types.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L84) · [example_util.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/example_util.c#L106)


<a id="method-capi_338aa5b20e2e9a84"></a>
## `WebPMemoryWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `data_size` | `size_t` | Параметр исходного C-объявления. |
| `picture` | `const WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPMemoryWrite ( const uint8_t * data , size_t data_size , const WebPPicture * picture )
```

Пользовательский модуль записи, который будет использоваться с WebPMemoryWriter, как custom_ptr. По завершении write.mem и write.size будут хранить закодированные данные. write.mem необходимо освободить, вызвав WebPMemoryWriterClear.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPMemoryWrite(data := input_data; data_size := input_data_size; picture := input_picture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L261) · [encode.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L264)


<a id="method-capi_112432d11545be18"></a>
## `WebPMemoryWriterClear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `writer` | `WebPMemoryWriter *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPMemoryWriterClear ( WebPMemoryWriter * writer )
```

Для освобождения memory write->mem необходимо вызвать следующую команду. Сам object 'writer' не освобождается.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPMemoryWriterClear(writer := input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L258) · [encode.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L260)


<a id="method-capi_d1f8d903f7ae051a"></a>
## `WebPMemoryWriterInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `writer` | `WebPMemoryWriter *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPMemoryWriterInit ( WebPMemoryWriter * writer )
```

Перед любым использованием необходимо сначала вызвать следующее.

------------------------------------------------------------------------------
WebPMemoryWriter: запись в memory.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPMemoryWriterInit(writer := input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [picture_enc.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_enc.c#L188) · [encode.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L255) · [encode.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L256)


<a id="method-capi_92cd8b0256c94397"></a>
## `WebPMuxAssemble`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `WebPMux *` | Параметр исходного C-объявления. |
| `assembled_data` | `WebPData *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxAssemble ( WebPMux * mux , WebPData * assembled_data )
```

Собирает все фрагменты в format WebP RIFF и возвращает в format 'assembled_data'. Эта function также проверяет object мультиплексора. Примечание. Содержимое 'assembled_data' будет проигнорировано и перезаписано. Кроме того, содержимое 'assembled_data' выделяется с помощью WebPMalloc() и не принадлежит object 'mux'. Он должен быть освобожден вызывающей стороной путем вызова WebPDataClear(). Всегда безопасно вызывать WebPDataClear() по возвращении, даже в случае ошибки. parameter: mux - object (вход/выход), фрагменты которого должны быть собраны. assembled_data - (out) assembled данные WebP.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxAssemble(mux := input_mux; assembled_data := input_assembled_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L386) · [mux.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L401) · [webpmux.c:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L434)


<a id="method-capi_4e495e7a65bdb14b"></a>
## `WebPMuxCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bitstream` | `const WebPData *` | Параметр исходного C-объявления. |
| `copy_data` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE WebPMux * WebPMuxCreate ( const WebPData * bitstream , int copy_data )
```

Создает object мультиплексирования из необработанных данных, заданных в format WebP RIFF. parameter: битовый поток - (in) данные битового потока в format WebP RIFF copy_data - (in) value 1 указывает, что данные WILL копируются в object мультиплексора, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать в течение всего времени существования object мультиплексирования.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxCreate(bitstream := input_bitstream; copy_data := input_copy_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L130) · [mux.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L140) · [webpmux.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L403)


<a id="method-capi_c67f2c99f5ae8dc2"></a>
## `WebPMuxCreateInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const WebPData *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |
| `arg3` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN WebPMux * WebPMuxCreateInternal ( const WebPData * , int , int )
```

------------------------------------------------------------------------------ Создайте мультиплексный object из данных WebP-RIFF.

**Native result:** `WEBP_NODISCARD WebPMux *`.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxCreateInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [muxread.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxread.c#L184) · [mux.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L127)


<a id="method-capi_4ae08005508cae8b"></a>
## `WebPMuxDelete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `WebPMux *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPMuxDelete ( WebPMux * mux )
```

Удаляет object мультиплексирования. parameter: mux - object (вход/выход), который необходимо удалить.

**Native result:** `void`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxDelete(mux := input_mux)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L118) · [mux.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L121) · [webpmux.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L478)


<a id="method-capi_7b617a39a3d0712a"></a>
## `WebPMuxDeleteChunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `WebPMux *` | Параметр исходного C-объявления. |
| `fourcc` | `const char [ 4 ]` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxDeleteChunk ( WebPMux * mux , const char fourcc [ 4 ] )
```

Удаляет чанк с заданным 'fourcc' из object мультиплексирования. parameter: mux - object (входной/выходной), из которого необходимо удалить чанк fourcc - (in) array символов, содержащий Fourcc чанка; например, "ICCP", "XMP ", "EXIF" и т. д.

------------------------------------------------------------------------------ Удалить API(s).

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxDeleteChunk(mux := input_mux; fourcc := input_fourcc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [muxedit.c:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxedit.c#L383) · [mux.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L188) · [mux.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L198) · [webpmux.c:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L1213)


<a id="method-capi_b1f340c9d7d08b34"></a>
## `WebPMuxDeleteFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `WebPMux *` | Параметр исходного C-объявления. |
| `nth` | `uint32_t` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxDeleteFrame ( WebPMux * mux , uint32_t nth )
```

Удаляет frame из object мультиплексирования. nth=0 имеет особое значение — последняя позиция. parameter: mux - object (входной/выходной), из которого должен быть удален frame nth - (in) Позиция, из которой должен быть удален frame

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор равен NULL.
WEBP_MUX_NOT_FOUND - . Если перед удалением в object мультиплексирования меньше n-ных frame.
WEBP_MUX_OK - об успехе.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxDeleteFrame(mux := input_mux; nth := input_nth)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L275) · [mux.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L285)


<a id="method-capi_0d295b5817b0c8a5"></a>
## `WebPMuxGetAnimationParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `const WebPMux *` | Параметр исходного C-объявления. |
| `params` | `WebPMuxAnimParams *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxGetAnimationParams ( const WebPMux * mux , WebPMuxAnimParams * params )
```

Получает parameter анимации из object мультиплексирования. parameter: mux — object (in), из которого извлекаются parameter анимации. params — parameter анимации (out), извлеченные из фрагмента ANIM.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxGetAnimationParams(mux := input_mux; params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L312) · [mux.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L320) · [webpmux.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L223)


<a id="method-capi_2e8cb8d63b3f2d90"></a>
## `WebPMuxGetCanvasSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `const WebPMux *` | Параметр исходного C-объявления. |
| `width` | `int *` | Параметр исходного C-объявления. |
| `height` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxGetCanvasSize ( const WebPMux * mux , int * width , int * height )
```

Получает размер холста из object мультиплексирования. Примечание. Этот method предполагает, что чанк VP8X, если он присутствует, обновлен. То есть object мультиплексора не изменялся с момента последнего вызова WebPMuxAssemble() или WebPMuxCreate(). parameter: mux — object (in), из которого нужно получить размер холста, ширина — ширина холста (out), высота — высота холста (out).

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxGetCanvasSize(mux := input_mux; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L344) · [mux.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L356) · [webpmux.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L196)


<a id="method-capi_52e3cd93051553c8"></a>
## `WebPMuxGetChunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `const WebPMux *` | Параметр исходного C-объявления. |
| `fourcc` | `const char [ 4 ]` | Параметр исходного C-объявления. |
| `chunk_data` | `WebPData *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxGetChunk ( const WebPMux * mux , const char fourcc [ 4 ] , WebPData * chunk_data )
```

Получает ссылку на данные фрагмента с идентификатором 'fourcc' в object mux. Вызывающий код НЕ должен освобождать возвращённые данные. parameter: mux — (in) object, из которого извлекаются данные фрагмента; fourcc — (in) array символов с кодом fourcc фрагмента, например "ICCP", "XMP ", "EXIF"; chunk_data — (out) возвращаемые данные фрагмента.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxGetChunk(mux := input_mux; fourcc := input_fourcc; chunk_data := input_chunk_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L173) · [mux.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L185) · [webpmux.c:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L270)


<a id="method-capi_8f8c59b620975263"></a>
## `WebPMuxGetFeatures`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `const WebPMux *` | Параметр исходного C-объявления. |
| `flags` | `uint32_t *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxGetFeatures ( const WebPMux * mux , uint32_t * flags )
```

Получает flag функций из object мультиплексирования. Примечание. Этот method предполагает, что чанк VP8X, если он присутствует, обновлен. То есть object мультиплексора не изменялся с момента последнего вызова WebPMuxAssemble() или WebPMuxCreate(). parameter: mux — object (in), из которого должны быть извлечены функции, flag — (out) flag, указывающие, какие функции присутствуют в object мультиплексирования. Это будет OR с различными значениями flag. Enum 'WebPFeatureFlags' можно использовать для проверки отдельных значений flag.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxGetFeatures(mux := input_mux; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L359) · [mux.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L372) · [webpmux.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L200)


<a id="method-capi_546caf516e3a1cb7"></a>
## `WebPMuxGetFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `const WebPMux *` | Параметр исходного C-объявления. |
| `nth` | `uint32_t` | Параметр исходного C-объявления. |
| `frame` | `WebPMuxFrameInfo *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxGetFrame ( const WebPMux * mux , uint32_t nth , WebPMuxFrameInfo * frame )
```

Получает n-й frame из object мультиплексирования. Содержимое «frame->bitstream» выделяется с помощью WebPMalloc() и не принадлежит object 'mux'. Он должен быть освобожден вызывающей стороной путем вызова WebPDataClear(). nth=0 имеет особое значение — последняя позиция. parameter: mux — object (in), из которого должна быть получена информация nth — index (in) frame в frame object мультиплексирования — (out) данные возвращенного frame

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxGetFrame(mux := input_mux; nth := input_nth; frame := input_frame)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L257) · [mux.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L272) · [webpmux.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L239)


<a id="method-capi_98e2050dd796478f"></a>
## `WebPMuxNew`

### Аргументы

Без аргументов.

```c
WEBP_NODISCARD static WEBP_INLINE WebPMux * WebPMuxNew ( void )
```

Создает пустой object мультиплексирования.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxNew()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [mux.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L110) · [mux.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L114) · [webpmux.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L445)


<a id="method-capi_553417cff9b70485"></a>
## `WebPMuxNumChunks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `const WebPMux *` | Параметр исходного C-объявления. |
| `id` | `WebPChunkId` | Параметр исходного C-объявления. |
| `num_elements` | `int *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxNumChunks ( const WebPMux * mux , WebPChunkId id , int * num_elements )
```

Получает количество фрагментов с заданным 'id' в object мультиплексирования. parameter: mux - object (in), из которого должна быть получена информация. id - идентификатор чанка (in), указывающий type чанка. num_elements - (out) Количество чанков с заданным идентификатором чанка.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxNumChunks(mux := input_mux; id := input_id; num_elements := input_num_elements)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L375) · [mux.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L383) · [webpmux.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L228)


<a id="method-capi_b86c576fa2d14c62"></a>
## `WebPMuxPushFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `WebPMux *` | Параметр исходного C-объявления. |
| `frame` | `const WebPMuxFrameInfo *` | Параметр исходного C-объявления. |
| `copy_data` | `int` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxPushFrame ( WebPMux * mux , const WebPMuxFrameInfo * frame , int copy_data )
```

Добавляет frame в конец object мультиплексирования. Примечания: (1)frame.id должен быть WEBP_CHUNK_ANMF (2) . Для установки неанимированного изображения вместо этого используйте WebPMuxSetImage(). (3) type отправляемого frame должен совпадать с type frame в мультиплексоре. (4) Поскольку WebP поддерживает только четные offset, любое нечетное offset будет привязано к четному местоположению с помощью: offset &= ~1 parameter: mux - object (входной/выходной), к которому должен быть добавлен frame frame - данные frame (in). Значение copy_data - (in)  1 указывает, что данные WILL будут скопированы в object мультиплексора, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxPushFrame(mux := input_mux; frame := input_frame; copy_data := input_copy_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L236) · [mux.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L254) · [webpmux.c:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L1031)


<a id="method-capi_e2f8107d9aa69ed5"></a>
## `WebPMuxSetAnimationParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `WebPMux *` | Параметр исходного C-объявления. |
| `params` | `const WebPMuxAnimParams *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxSetAnimationParams ( WebPMux * mux , const WebPMuxAnimParams * params )
```

Устанавливает parameter анимации в object мультиплексирования. Все существующие фрагменты ANIM будут удалены. parameter: mux - object (вход/выход), в котором должен быть установлен/добавлен чанк ANIM params - parameter анимации (in).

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxSetAnimationParams(mux := input_mux; params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L300) · [mux.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L309) · [webpmux.c:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L455)


<a id="method-capi_71108fe4dc023c97"></a>
## `WebPMuxSetCanvasSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `WebPMux *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxSetCanvasSize ( WebPMux * mux , int width , int height )
```

------------------------------------------------------------------------------ Разные утилиты.

Устанавливает размер холста для object мультиплексирования. Ширину и высоту можно указать явно или оставить равными нулю (0, 0).
* . Когда ширина и высота указаны явно, эта граница frame применяется во время последующих вызовов WebPMuxAssemble(), и выдается сообщение об ошибке, если какой-либо анимированный frame не полностью помещается в холст.
* Если не указано (0, 0), ), построенный холст получит границы frame из ограничительной рамки для всех frame после вызова WebPMuxAssemble().
parameter:
Mux - object (in), для которого должен быть установлен размер холста width - ширина холста (in) высота - высота холста (in)

**Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор NULL; или ширина или высота недействительны или выходят за пределы WEBP_MUX_OK — в случае успеха.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxSetCanvasSize(mux := input_mux; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L323) · [mux.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L341)


<a id="method-capi_55e09cd02e043d3a"></a>
## `WebPMuxSetChunk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `WebPMux *` | Параметр исходного C-объявления. |
| `fourcc` | `const char [ 4 ]` | Параметр исходного C-объявления. |
| `chunk_data` | `const WebPData *` | Параметр исходного C-объявления. |
| `copy_data` | `int` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxSetChunk ( WebPMux * mux , const char fourcc [ 4 ] , const WebPData * chunk_data , int copy_data )
```

------------------------------------------------------------------------------ Фрагменты, не являющиеся изображениями.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxSetChunk(mux := input_mux; fourcc := input_fourcc; chunk_data := input_chunk_data; copy_data := input_copy_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [muxedit.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxedit.c#L186) · [mux.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L145) · [mux.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L169) · [webpmux.c:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L468)


<a id="method-capi_7d7fc335f32bad84"></a>
## `WebPMuxSetImage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mux` | `WebPMux *` | Параметр исходного C-объявления. |
| `bitstream` | `const WebPData *` | Параметр исходного C-объявления. |
| `copy_data` | `int` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN WebPMuxError WebPMuxSetImage ( WebPMux * mux , const WebPData * bitstream , int copy_data )
```

Задаёт изображение без анимации в mux object. Примечание: все существующие изображения, включая frames, будут удалены. Parameters: mux - (in/out) object, в котором нужно задать изображение; bitstream - (in) может быть raw VP8/VP8L bitstream либо WebP-файлом с одним изображением без анимации; copy_data - (in) значение 1 означает обязательное копирование данных (WILL) в mux object, а значение 0 — отсутствие копирования. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

**Форма вызова:**

```lm2
image\libwebp\WebPMuxSetImage(mux := input_mux; bitstream := input_bitstream; copy_data := input_copy_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L219) · [mux.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L233) · [webpmux.c:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L934)


<a id="method-capi_5e113a2544a5e9d5"></a>
## `WebPNewInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN WebPMux * WebPNewInternal ( int )
```

**Native result:** `WEBP_NODISCARD WebPMux *`.

**Форма вызова:**

```lm2
image\libwebp\WebPNewInternal(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mux.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3855bbfb12460cb1"></a>
## `WebPPictureARGBToYUVA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |
| `arg2` | `WebPEncCSP` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureARGBToYUVA ( WebPPicture * picture , WebPEncCSP )
```

Преобразует данные изображения->argb в format YUV420A. parameter 'colorspace' устарел и должен быть равен WEBP_YUV420. По возвращении для Picture->use_argb устанавливается значение false. Обнаруживается наличие реальных непрозрачных прозрачных значений, и 'colorspace' будет соответствующим образом скорректирован. Обратите внимание, что этот method является method с потерями. Возвращает false в случае ошибки.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureARGBToYUVA(picture := input_picture; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L490) · [encode.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L496)


<a id="method-capi_efc7ce8b34c5de44"></a>
## `WebPPictureARGBToYUVADithered`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |
| `colorspace` | `WebPEncCSP` | Параметр исходного C-объявления. |
| `dithering` | `float` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureARGBToYUVADithered ( WebPPicture * picture , WebPEncCSP colorspace , float dithering )
```

То же, что и WebPPictureARGBToYUVA(), но преобразование выполняется с использованием псевдослучайного сглаживания с силой 'dithering' между 0.0 (без сглаживания) и 1.0 (максимальное сглаживание). Это полезно для фотографического изображения.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureARGBToYUVADithered(picture := input_picture; colorspace := input_colorspace; dithering := input_dithering)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L499) · [encode.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L503)


<a id="method-capi_c6293a0054d472f3"></a>
## `WebPPictureAlloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureAlloc ( WebPPicture * picture )
```

------------------------------------------------------------------------------ Утилиты WebPPicture

Удобство распределения/освобождения на основе изображения->ширины/высоты:
Выделите buffer y/u/v в соответствии со спецификацией цветового пространства/ширины/высоты.
Примечание! Эта function при необходимости освободит предыдущий buffer.
Возвращает false в случае ошибки memory.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureAlloc(picture := input_picture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L383) · [encode.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L390)


<a id="method-capi_b0af5fbd0891501e"></a>
## `WebPPictureCopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const WebPPicture *` | Параметр исходного C-объявления. |
| `dst` | `WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureCopy ( const WebPPicture * src , WebPPicture * dst )
```

Скопируйте пиксели из *src в *dst, используя WebPPictureAlloc. По возвращении *dst будет полностью владеть скопированными пикселями (это не представление). Изображение 'dst' не нужно инициализировать, поскольку его содержимое перезаписывается. Возвращает false в случае ошибки memory allocation.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureCopy(src := input_src; dst := input_dst)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L399) · [encode.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L403)


<a id="method-capi_554798a652cb77cd"></a>
## `WebPPictureCrop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |
| `left` | `int` | Параметр исходного C-объявления. |
| `top` | `int` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureCrop ( WebPPicture * picture , int left , int top , int width , int height )
```

самостоятельно обрезает изображение до прямоугольника, определяемого параметрами сверху/слева/ширины/высоты. Возвращает false в случае ошибки распределения memory или если прямоугольник находится за пределами исходного изображения. Прямоугольник представления определяется координатами пикселя верхнего левого угла (слева, сверху), а также его шириной и высотой. Этот прямоугольник должен полностью находиться внутри исходного изображения 'src'. Если исходное изображение использует цветовое пространство YUV420, верхняя и левая координаты будут привязаны к четным значениям.

------------------------------------------------------------------------------ Обрезка изображения

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureCrop(picture := input_picture; left := input_left; top := input_top; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [picture_rescale_enc.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_rescale_enc.c#L129) · [encode.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L429) · [encode.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L437)


<a id="method-capi_2e616f07a958eee0"></a>
## `WebPPictureDistortion`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const WebPPicture *` | Параметр исходного C-объявления. |
| `ref` | `const WebPPicture *` | Параметр исходного C-объявления. |
| `metric_type` | `int` | Параметр исходного C-объявления. |
| `result` | `float [ 5 ]` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureDistortion ( const WebPPicture * src , const WebPPicture * ref , int metric_type , float result [ 5 ] )
```

Вычислите метрику искажения PSNR, SSIM  или LSIM между двумя изображениями. Результаты находятся в dB и сохраняются в result[] в порядке B/G/R/A/All. Искажение всегда выполняется с использованием сэмплов ARGB. Следовательно, если на входе YUV(A), изображение будет внутренне преобразовано в ARGB (только для измерения). Внимание: эта function довольно требовательна к CPU.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureDistortion(src := input_src; ref := input_ref; metric_type := input_metric_type; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L419) · [encode.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L424)


<a id="method-capi_d68dbbff80857238"></a>
## `WebPPictureFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN void WebPPictureFree ( WebPPicture * picture )
```

Освободите memory, выделенную function WebPPictureAlloc() или WebPPictureImport*(). Обратите внимание, что эта function _not_ освобождает memory, используемую самим object 'picture'. Помимо memory (которая освобождается), все остальные field 'picture' сохраняются.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureFree(picture := input_picture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L392) · [encode.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L397)


<a id="method-capi_82525eb4e2140649"></a>
## `WebPPictureHasTransparency`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `const WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN int WebPPictureHasTransparency ( const WebPPicture * picture )
```

Сканируйте изображение 'picture' на наличие не полностью непрозрачных значений альфа. В таком случае возвращает true. В противном случае возвращается false (указывая, что альфа-плоскость можно вообще игнорировать, например).

Проверка наличия непрозрачной альфа.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureHasTransparency(picture := input_picture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [picture_csp_enc.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L71) · [encode.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L528) · [encode.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L531)


<a id="method-capi_9b6600820a66fa70"></a>
## `WebPPictureImportBGR`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |
| `bgr` | `const uint8_t *` | Параметр исходного C-объявления. |
| `bgr_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGR ( WebPPicture * picture , const uint8_t * bgr , int bgr_stride )
```

Варианты вышеописанного, но с входом BGR(A|X).

Публичный API

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureImportBGR(picture := input_picture; bgr := input_bgr; bgr_stride := input_bgr_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [picture_csp_enc.c:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L800) · [encode.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L482) · [encode.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L483)


<a id="method-capi_3fabaaadcf2b9009"></a>
## `WebPPictureImportBGRA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |
| `bgra` | `const uint8_t *` | Параметр исходного C-объявления. |
| `bgra_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGRA ( WebPPicture * picture , const uint8_t * bgra , int bgra_stride )
```

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureImportBGRA(picture := input_picture; bgra := input_bgra; bgra_stride := input_bgra_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L485)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b4ffb27024b6476"></a>
## `WebPPictureImportBGRX`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |
| `bgrx` | `const uint8_t *` | Параметр исходного C-объявления. |
| `bgrx_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGRX ( WebPPicture * picture , const uint8_t * bgrx , int bgrx_stride )
```

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureImportBGRX(picture := input_picture; bgrx := input_bgrx; bgrx_stride := input_bgrx_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L487)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef4ae24ae06a305d"></a>
## `WebPPictureImportRGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |
| `rgb` | `const uint8_t *` | Параметр исходного C-объявления. |
| `rgb_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGB ( WebPPicture * picture , const uint8_t * rgb , int rgb_stride )
```

function преобразования цветового пространства для импорта образцов RGB. Предыдущий buffer будет освобожден, если таковой имеется. *buffer RGB должен иметь размер не менее высоты * rgb_stride. Возвращает false в случае ошибки memory.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureImportRGB(picture := input_picture; rgb := input_rgb; rgb_stride := input_rgb_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L467) · [encode.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L471)


<a id="method-capi_46fff7a4c70ddf21"></a>
## `WebPPictureImportRGBA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |
| `rgba` | `const uint8_t *` | Параметр исходного C-объявления. |
| `rgba_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGBA ( WebPPicture * picture , const uint8_t * rgba , int rgba_stride )
```

То же, но для buffer RGBA.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureImportRGBA(picture := input_picture; rgba := input_rgba; rgba_stride := input_rgba_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L473) · [encode.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L474)


<a id="method-capi_a920d631d26adc6b"></a>
## `WebPPictureImportRGBX`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |
| `rgbx` | `const uint8_t *` | Параметр исходного C-объявления. |
| `rgbx_stride` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGBX ( WebPPicture * picture , const uint8_t * rgbx , int rgbx_stride )
```

То же, но для buffer RGBA. Импортирует RGB напрямую из input buffer битового format 32, игнорируя альфа-канал. Избегает необходимости копировать данные во временный 24-битовый buffer RGB для импорта только RGB.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureImportRGBX(picture := input_picture; rgbx := input_rgbx; rgbx_stride := input_rgbx_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L476) · [encode.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L479)


<a id="method-capi_363ed8a9161e8e96"></a>
## `WebPPictureInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD static WEBP_INLINE int WebPPictureInit ( WebPPicture * picture )
```

Всегда следует вызывать для инициализации structure. Возвращает false в случае несоответствия версий. Прежде чем использовать object 'picture', WebPPictureInit() должен завершиться успешно. Обратите внимание, что по умолчанию use_argb имеет значение false, а цветовое пространство — WEBP_YUV420.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureInit(picture := input_picture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L375) · [encode.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L379)


<a id="method-capi_e5338d740ac471af"></a>
## `WebPPictureInitInternal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `WebPPicture *` | Параметр исходного C-объявления. |
| `arg2` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureInitInternal ( WebPPicture * , int )
```

Внутренняя, с проверкой версии, точка входа

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureInitInternal(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L372) · [encode.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L373)


<a id="method-capi_b0d4e07f72c1625e"></a>
## `WebPPictureIsView`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `const WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_EXTERN int WebPPictureIsView ( const WebPPicture * picture )
```

Возвращает true, если 'picture' на самом деле является представлением и, следовательно, не владеет memory для пикселей.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureIsView(picture := input_picture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L455) · [encode.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L457)


<a id="method-capi_26c23d0e50a69b94"></a>
## `WebPPictureRescale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureRescale ( WebPPicture * picture , int width , int height )
```

Измените масштаб изображения до нового размера по ширине x высоте. Если 'width' или 'height' (но не оба) равны 0, соответствующий размер будет рассчитан с сохранением соотношения сторон. Гамма-коррекция не применяется. Возвращает false в случае ошибки (неверный parameter или недостаточно memory).

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureRescale(picture := input_picture; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L459) · [encode.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L464)


<a id="method-capi_fadabf15267dc761"></a>
## `WebPPictureSharpARGBToYUVA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureSharpARGBToYUVA ( WebPPicture * picture )
```

Выполняет понижающую дискретизацию 'sharp' RGBA->YUVA420  и преобразование цветового пространства. В случае обрезки цвета понижающая дискретизация выполняется с особой осторожностью. Этот method примерно в 2 раза медленнее, чем WebPPictureARGBToYUVA(), но обеспечивает лучшее и четкое представление YUV. Возвращает false в случае ошибки.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureSharpARGBToYUVA(picture := input_picture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L506) · [encode.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L511)


<a id="method-capi_6dde8040c7426fc4"></a>
## `WebPPictureSmartARGBToYUVA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureSmartARGBToYUVA ( WebPPicture * picture )
```

сохранено для обратной совместимости:

для обратной совместимости

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureSmartARGBToYUVA(picture := input_picture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [picture_csp_enc.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L664) · [encode.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L512) · [encode.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L513)


<a id="method-capi_21241bef99fb79c2"></a>
## `WebPPictureView`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const WebPPicture *` | Параметр исходного C-объявления. |
| `left` | `int` | Параметр исходного C-объявления. |
| `top` | `int` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `dst` | `WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureView ( const WebPPicture * src , int left , int top , int width , int height , WebPPicture * dst )
```

Извлекает вид из изображения 'src' в 'dst'. Прямоугольник представления определяется координатами пикселя верхнего левого угла (слева, сверху), а также его шириной и высотой. Этот прямоугольник должен полностью находиться внутри исходного изображения 'src'. Если исходное изображение использует цветовое пространство YUV420, верхняя и левая координаты будут привязаны к четным значениям. Изображение 'src' должно пережить изображение 'dst'. Допускается самоизвлечение изображения ('src' равно 'dst') как средство быстрого кадрирования (но учтите, что при этом исходный размер будет потерян). Изображение 'dst' не нужно инициализировать с помощью WebPPictureInit(), если оно отличается от 'src', поскольку его содержимое будет перезаписано. Возвращает false в случае недопустимых parameter.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureView(src := input_src; left := input_left; top := input_top; width := input_width; height := input_height; dst := input_dst)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L440) · [encode.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L451)


<a id="method-capi_d49fe368a3e3a503"></a>
## `WebPPictureYUVAToARGB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `picture` | `WebPPicture *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureYUVAToARGB ( WebPPicture * picture )
```

Преобразует изображение->yuv в изображение->argb и устанавливает для изображения->use_argb значение true. format ввода должен быть YUV_420 или YUV_420A. Преобразование из YUV420 в ARGB также несет небольшие потери. Обратите внимание, что использование этого цветового пространства не рекомендуется, если у вас есть доступ к необработанным образцам ARGB, поскольку использование YUV420 приводит к сравнительно большим потерям. Возвращает false в случае ошибки.

------------------------------------------------------------------------------ вызов для конвертации YUVA -> ARGB

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPictureYUVAToARGB(picture := input_picture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [picture_csp_enc.c:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L669) · [encode.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L515) · [encode.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L521)


<a id="method-capi_efc409fc96fe2be2"></a>
## `WebPPlaneDistortion`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const uint8_t *` | Параметр исходного C-объявления. |
| `src_stride` | `size_t` | Параметр исходного C-объявления. |
| `ref` | `const uint8_t *` | Параметр исходного C-объявления. |
| `ref_stride` | `size_t` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `x_step` | `size_t` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |
| `distortion` | `float *` | Параметр исходного C-объявления. |
| `result` | `float *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPlaneDistortion ( const uint8_t * src , size_t src_stride , const uint8_t * ref , size_t ref_stride , int width , int height , size_t x_step , int type , float * distortion , float * result )
```

Вычислите одиночное искажение для упакованных плоскостей образцов. 'src' будет сравниваться с 'ref', а необработанное искажение будет сохранено в «*distortion». Уточненная метрика (log(MSE), log(1 - ssim),...» будет сохранена в «*result». 'x_step' — это горизонтальный stride (в byte) между выборками. «src/ref_stride» — расстояние в byte между строками. Возвращает false в случае ошибки (неправильный parameter, ошибка memory allocation, ...).

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPPlaneDistortion(src := input_src; src_stride := input_src_stride; ref := input_ref; ref_stride := input_ref_stride; width := input_width; height := input_height; x_step := input_x_step; type := input_type; distortion := input_distortion; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L406) · [encode.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L413)


<a id="method-capi_c415a924a107d3a6"></a>
## `WebPValidateConfig`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const WebPConfig *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPValidateConfig ( const WebPConfig * config )
```

Возвращает true, если 'config' не NULL и все parameter конфигурации находятся в допустимых диапазонах.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPValidateConfig(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [encode.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L201) · [encode.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L203)


<a id="method-capi_08225e06c96dde3f"></a>
## `WebPValidateDecoderConfig`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `const WebPDecoderConfig *` | Параметр исходного C-объявления. |

```c
WEBP_NODISCARD WEBP_EXTERN int WebPValidateDecoderConfig ( const WebPDecoderConfig * config )
```

Возвращает true, если 'config' не NULL и все parameter конфигурации находятся в допустимых диапазонах.

**Native result:** `WEBP_NODISCARD int`.

**Форма вызова:**

```lm2
image\libwebp\WebPValidateDecoderConfig(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decode.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L486) · [decode.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L488)
