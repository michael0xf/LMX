# Кодирование и запись

Кодирование и запись — библиотеки cute_png, libspng, libwebp, LodePNG, QOI, SDL 3 и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67935) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L1977) | Работа с PNG и распаковка DEFLATE. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L60178) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L63513) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| QOI | [Справка](../../docs/core_catalog/bindings/graphics_qoi.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L65346) | Кодирование и декодирование Quite OK Image. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L61013) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L66063) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-encoding"></a>
## Кодирование и запись

Кодер получает пиксели с известными размерами и форматом и создаёт байты выбранного формата. Настройки качества, сжатия и фильтрации задавайте перед кодированием; результатом может быть файл, буфер или последовательность частей потока.

Например, строка из двух пикселей RGBA8 содержит восемь входных байтов. Кодеру передаются также ширина 2, высота 1 и соответствующий формат; длину сжатого результата сообщает операция кодирования.

<a id="family-encoding-settings"></a>
### Настройка кодера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `config`, `enc_options`, `settings`, `picture`, `writer` | Настройки кодера, состояние PNG/WebP, изображение и накопитель результата. Перед заполнением полей вызовите соответствующий Init. |
| `rgb`, `rgba`, `bgr`, `bgra`, `rgbx`, `bgrx` | Входные пиксели изображения, строки или блока. RGB/BGR/RGBA задаёт порядок и число каналов; block-компрессоры stb принимают блок 4 × 4 пикселя. |
| `width`, `height` | Ширина и высота изображения в пикселях. |
| `rgb_stride`, `rgba_stride`, `bgr_stride`, `bgra_stride`, `rgbx_stride`, `bgrx_stride` | Шаг между началами строк пикселей в байтах. |
| `src`, `dst` | Исходное и целевое описание WebPPicture: Copy создаёт копию пикселей, View описывает область исходного изображения. |
| `left`, `top` | Левый верхний угол выбираемой области изображения. |
| `preset`, `quality`, `level` | Набор настроек, качество WebP от 0 до 100 и уровень lossless-предустановки от 0 до 9. |
| `arg1`, `arg2`, `arg3`, `arg4` | WebPConfigInitInternal: config, preset, quality, версия ABI. У WebPAnimEncoderOptionsInitInternal/WebPPictureInitInternal arg1 — описание для инициализации, arg2 — версия ABI. |

- [`image\WebPAnimEncoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L62986)

  Should always be called, to initialize a fresh WebPAnimEncoderOptions structure before modification. Returns false in case of version mismatch. WebPAnimEncoderOptionsInit() must have succeeded before using the 'enc_options' object.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimEncoderOptionsInit(enc_options := input_enc_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mux.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L458) · [mux.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_1f31a2390d092af0).

- [`image\WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L62299)

  Internal, version-checked, entry point.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimEncoderOptionsInitInternal(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mux.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L454) · [mux.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a11af4e57cb8981c).

- [`image\WebPConfigInit`](../../docs/core_catalog/bindings/image.lm2#L63026)

  Should always be called, to initialize a fresh WebPConfig structure before modification. Returns false in case of version mismatch. WebPConfigInit() must have succeeded before using the 'config' object. Note that the default values are lossless=0 and quality=75.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPConfigInit(config := input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L172) · [encode.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_bcedf8aa6239e448).

- [`image\WebPConfigInitInternal`](../../docs/core_catalog/bindings/image.lm2#L62407)

  Internal, version-checked, entry point

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPConfigInitInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [config_enc.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/config_enc.c#L23) · [encode.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_6ff3241037a0669c).

- [`image\WebPConfigLosslessPreset`](../../docs/core_catalog/bindings/image.lm2#L62423)

  Activate the lossless compression mode with the desired efficiency level between 0 (fastest, lowest compression) and 9 (slower, best compression). A good default level is '6', providing a fair tradeoff between compression speed and final compressed size. This function will overwrite several fields from config: 'method', 'quality' and 'lossless'. Returns false in case of parameter error.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPConfigLosslessPreset(config := input_config; level := input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L192) · [encode.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_282e1e9e6eda26bd).

- [`image\WebPConfigPreset`](../../docs/core_catalog/bindings/image.lm2#L62390)

  This function will initialize the configuration according to a predefined set of parameters (referred to by 'preset') and a given quality factor. This function can be called as a replacement to WebPConfigInit(). Will return false in case of error.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPConfigPreset(config := input_config; preset := input_preset; quality := input_quality)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L181) · [encode.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3645636bbc685ea3).

- [`image\WebPMemoryWriterInit`](../../docs/core_catalog/bindings/image.lm2#L63153)

  The following must be called first before any use.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPMemoryWriterInit(writer := input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [picture_enc.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_enc.c#L188) · [encode.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d1f8d903f7ae051a).

- [`image\WebPPictureAlloc`](../../docs/core_catalog/bindings/image.lm2#L63186)

  ------------------------------------------------------------------------------ WebPPicture utils

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureAlloc(picture := input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L383) · [encode.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c6293a0054d472f3).

- [`image\WebPPictureCopy`](../../docs/core_catalog/bindings/image.lm2#L61673)

  Copy the pixels of *src into *dst, using WebPPictureAlloc. Upon return, *dst will fully own the copied pixels (this is not a view). The 'dst' picture need not be initialized as its content is overwritten. Returns false in case of memory allocation error.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureCopy(src := input_src; dst := input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L399) · [encode.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b0af5fbd0891501e).

- [`image\WebPPictureCrop`](../../docs/core_catalog/bindings/image.lm2#L62800)

  self-crops a picture to the rectangle defined by top/left/width/height. Returns false in case of memory allocation error, or if the rectangle is outside of the source picture. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture. If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureCrop(picture := input_picture; left := input_left; top := input_top; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [picture_rescale_enc.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_rescale_enc.c#L129) · [encode.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_554798a652cb77cd).

- [`image\WebPPictureImportBGR`](../../docs/core_catalog/bindings/image.lm2#L62665)

  Variants of the above, but taking BGR(A|X) input.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureImportBGR(picture := input_picture; bgr := input_bgr; bgr_stride := input_bgr_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [picture_csp_enc.c:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L800) · [encode.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9b6600820a66fa70).

- [`image\WebPPictureImportBGRA`](../../docs/core_catalog/bindings/image.lm2#L62678)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureImportBGRA(picture := input_picture; bgra := input_bgra; bgra_stride := input_bgra_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3fabaaadcf2b9009).

- [`image\WebPPictureImportBGRX`](../../docs/core_catalog/bindings/image.lm2#L62691)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureImportBGRX(picture := input_picture; bgrx := input_bgrx; bgrx_stride := input_bgrx_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0b4ffb27024b6476).

- [`image\WebPPictureImportRGB`](../../docs/core_catalog/bindings/image.lm2#L62706)

  Colorspace conversion function to import RGB samples. Previous buffer will be free'd, if any. *rgb buffer should have a size of at least height * rgb_stride. Returns false in case of memory error.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureImportRGB(picture := input_picture; rgb := input_rgb; rgb_stride := input_rgb_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L467) · [encode.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ef4ae24ae06a305d).

- [`image\WebPPictureImportRGBA`](../../docs/core_catalog/bindings/image.lm2#L62720)

  Same, but for RGBA buffer.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureImportRGBA(picture := input_picture; rgba := input_rgba; rgba_stride := input_rgba_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L473) · [encode.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_46fff7a4c70ddf21).

- [`image\WebPPictureImportRGBX`](../../docs/core_catalog/bindings/image.lm2#L62735)

  Same, but for RGBA buffer. Imports the RGB direct from the 32-bit format input buffer ignoring the alpha channel. Avoids needing to copy the data to a temporary 24-bit RGB buffer to import the RGB only.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureImportRGBX(picture := input_picture; rgbx := input_rgbx; rgbx_stride := input_rgbx_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L476) · [encode.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a920d631d26adc6b).

- [`image\WebPPictureInit`](../../docs/core_catalog/bindings/image.lm2#L63176)

  Should always be called, to initialize the structure. Returns false in case of version mismatch. WebPPictureInit() must have succeeded before using the 'picture' object. Note that, by default, use_argb is false and colorspace is WEBP_YUV420.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureInit(picture := input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L375) · [encode.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_363ed8a9161e8e96).

- [`image\WebPPictureInitInternal`](../../docs/core_catalog/bindings/image.lm2#L62761)

  Internal, version-checked, entry point

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureInitInternal(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L372) · [encode.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e5338d740ac471af).

- [`image\WebPPictureRescale`](../../docs/core_catalog/bindings/image.lm2#L62778)

  Rescale a picture to new dimension width x height. If either 'width' or 'height' (but not both) is 0 the corresponding dimension will be calculated preserving the aspect ratio. No gamma correction is applied. Returns false in case of error (invalid parameter or insufficient memory).

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureRescale(picture := input_picture; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L459) · [encode.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_26c23d0e50a69b94).

- [`image\WebPPictureView`](../../docs/core_catalog/bindings/image.lm2#L61658)

  Extracts a view from 'src' picture into 'dst'. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture. If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values. Picture 'src' must out-live 'dst' picture. Self-extraction of view is allowed ('src' equal to 'dst') as a mean of fast-cropping (but note that doing so, the original dimension will be lost). Picture 'dst' need not be initialized with WebPPictureInit() if it is different from 'src', since its content will be overwritten. Returns false in case of invalid parameters.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureView(src := input_src; left := input_left; top := input_top; width := input_width; height := input_height; dst := input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L440) · [encode.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_21241bef99fb79c2).

- [`image\WebPValidateConfig`](../../docs/core_catalog/bindings/image.lm2#L61078)

  Returns true if 'config' is non-NULL and all configuration parameters are within their valid ranges.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPValidateConfig(config := input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L201) · [encode.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c415a924a107d3a6).

- [`image\lodepng_compress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L64399)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_compress_settings_init(settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:375](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_58558a2265a70e46).

- [`image\lodepng_decompress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L64417)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_decompress_settings_init(settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:342](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a68ef3d835bd314a).

- [`image\lodepng_encoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L64426)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_encoder_settings_init(settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:943](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L943)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_088c0b6c09bb3563).

<a id="family-encoding-frames"></a>
### Кодирование последовательности кадров

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `config`, `enc_options`, `enc` | Настройки кодера, состояние PNG/WebP, изображение и накопитель результата. Перед заполнением полей вызовите соответствующий Init. |
| `width`, `height` | Ширина и высота изображения в пикселях. |
| `frame`, `timestamp_ms` | Пиксели очередного кадра и время начала показа в миллисекундах. Заключительный Add с пустым указателем frame задаёт время окончания анимации. |
| `webp_data` | Выходное описание собранного массива байтов WebP. |
| `fourcc`, `chunk_data`, `copy_data` | Код части контейнера, её байты и выбор копирования. При copy_data = 0 исходная память остаётся доступной контейнеру. |
| `arg1`, `arg2`, `arg3`, `arg4` | У WebPAnimEncoderNewInternal: ширина, высота, настройки анимации и версия ABI. |

- [`image\WebPAnimEncoderAdd`](../../docs/core_catalog/bindings/image.lm2#L62356)

  Optimize the given frame for WebP, encode it and add it to the WebPAnimEncoder object. The last call to 'WebPAnimEncoderAdd' should be with frame = NULL, which indicates that no more frames are to be added. This call is also used to determine the duration of the last frame. Parameters: enc - (in/out) object to which the frame is to be added. frame - (in/out) frame data in ARGB or YUV(A) format. If it is in YUV(A) format, it will be converted to ARGB, which incurs a small loss. timestamp_ms - (in) timestamp of this frame in milliseconds. Duration of a frame would be calculated as "timestamp of next frame - timestamp of this frame". Hence, timestamps should be in non-decreasing order. config - (in) encoding options; can be passed NULL to pick reasonable defaults.

  **Результат:** On error, returns false and frame->error_code is set appropriately.
  Otherwise, returns true.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimEncoderAdd(enc := input_enc; frame := input_frame; timestamp_ms := input_timestamp_ms; config := input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mux.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L485) · [mux.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8ac153563341d092).

- [`image\WebPAnimEncoderAssemble`](../../docs/core_catalog/bindings/image.lm2#L62373)

  Assemble all frames added so far into a WebP bitstream. This call should be preceded by a call to 'WebPAnimEncoderAdd' with frame = NULL; if not, the duration of the last frame will be internally estimated. Parameters: enc - (in/out) object from which the frames are to be assembled. webp_data - (out) generated WebP bitstream.

  **Результат:** True on success.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimEncoderAssemble(enc := input_enc; webp_data := input_webp_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mux.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L507) · [mux.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L516)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_331ec3ec049d6de6).

- [`image\WebPAnimEncoderDelete`](../../docs/core_catalog/bindings/image.lm2#L62973)

  Deletes the WebPAnimEncoder object. Parameters: enc - (in/out) object to be deleted

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimEncoderDelete(enc := input_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mux.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L529) · [mux.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_77e7f4934113d429).

- [`image\WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L62335)

  Deletes the chunk with the given 'fourcc' from the enc object. Parameters: enc - (in/out) object from which the chunk is to be deleted fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT - if enc or fourcc is NULL.
  WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given fourcc.
  WEBP_MUX_OK - on success.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimEncoderDeleteChunk(enc := input_enc; fourcc := input_fourcc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mux.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L573) · [mux.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_dc7c09c5d15e6571).

- [`image\WebPAnimEncoderGetChunk`](../../docs/core_catalog/bindings/image.lm2#L61225)

  Gets a reference to the data of the chunk with id 'fourcc' in the enc object. The caller should NOT free the returned data. Parameters: enc - (in) object from which the chunk data is to be fetched fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc. chunk_data - (out) returned chunk data

  **Результат:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
  WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given id.
  WEBP_MUX_OK - on success.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimEncoderGetChunk(enc := input_enc; fourcc := input_fourcc; chunk_data := input_chunk_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mux.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L559) · [mux.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_47df5d34aefabc8f).

- [`image\WebPAnimEncoderGetError`](../../docs/core_catalog/bindings/image.lm2#L62964)

  Get error string corresponding to the most recent call using 'enc'. The returned string is owned by 'enc' and is valid only until the next call to WebPAnimEncoderAdd() or WebPAnimEncoderAssemble() or WebPAnimEncoderDelete(). Parameters: enc - (in/out) object from which the error string is to be fetched.

  **Результат:** NULL if 'enc' is NULL. Otherwise, returns the error string if the last call
  to 'enc' had an error, or an empty string if the last call was a success.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimEncoderGetError(enc := input_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mux.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L519) · [mux.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_32e7b163ed690ccb).

- [`image\WebPAnimEncoderNew`](../../docs/core_catalog/bindings/image.lm2#L62236)

  Creates and initializes a WebPAnimEncoder object. Parameters: width/height - (in) canvas width and height of the animation. enc_options - (in) encoding options; can be passed NULL to pick reasonable defaults.

  **Результат:** A pointer to the newly created WebPAnimEncoder object.
  Or NULL in case of memory error.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimEncoderNew(width := input_width; height := input_height; enc_options := input_enc_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mux.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L471) · [mux.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_eddeea7843a4610a).

- [`image\WebPAnimEncoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L62253)

  Internal, version-checked, entry point.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimEncoderNewInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mux.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L467) · [mux.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d730e3cbc79234f2).

- [`image\WebPAnimEncoderSetChunk`](../../docs/core_catalog/bindings/image.lm2#L62318)

  ------------------------------------------------------------------------------ Non-image chunks.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
  WEBP_MUX_MEMORY_ERROR - on memory allocation error.
  WEBP_MUX_OK - on success.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimEncoderSetChunk(enc := input_enc; fourcc := input_fourcc; chunk_data := input_chunk_data; copy_data := input_copy_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mux.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L534) · [mux.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_19887ada13b0669f).

<a id="family-encoding-memory"></a>
### Кодирование в память

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `config`, `settings`, `state`, `ctx`, `picture`, `desc` | Настройки кодера, состояние PNG/WebP, изображение и накопитель результата. Перед заполнением полей вызовите соответствующий Init. |
| `image`, `img`, `data`, `rgb`, `rgba`, `bgr`, `bgra`, `row`, `scanline`, `src_r_one_byte_per_pixel`, `src_rg_two_byte_per_pixel`, `src_rgba_four_bytes_per_pixel` | Входные пиксели изображения, строки или блока. RGB/BGR/RGBA задаёт порядок и число каналов; block-компрессоры stb принимают блок 4 × 4 пикселя. |
| `width`, `height`, `w`, `h` | Ширина и высота изображения в пикселях. |
| `stride` | Шаг между началами строк пикселей в байтах. |
| `out`, `output`, `outsize`, `out_len` | Выходные адреса выделенного буфера и размера результата. WebPEncodeRGB* возвращает размер как результат метода; QOI записывает его в out_len. |
| `dest` | Выходной блок stb: 8 байтов для BC4/DXT1 и 16 байтов для BC5/DXT5. alpha выбирает DXT1 либо DXT5. |
| `in`, `insize` | Входные байты zlib и их длина при сжатии/распаковке. |
| `len`, `fmt`, `flags` | Размер входной памяти spng в байтах, формат пикселей и флаги кодирования. |
| `filename` | Имя файла для вариантов lodepng с окончанием _file. |
| `quality_factor`, `bitdepth`, `colortype`, `alpha`, `mode` | Качество WebP 0…100, тип/разрядность PNG или режим/наличие alpha для block-компрессора. |

- [`image\WebPEncode`](../../docs/core_catalog/bindings/image.lm2#L61238)

  ------------------------------------------------------------------------------ Main call

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPEncode(config := input_config; picture := input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L538) · [encode.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3a66edfca53c289c).

- [`image\WebPEncodeBGR`](../../docs/core_catalog/bindings/image.lm2#L61693)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPEncodeBGR(bgr := input_bgr; width := input_width; height := input_height; stride := input_stride; quality_factor := input_quality_factor; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_11353bcd24426031).

- [`image\WebPEncodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L61712)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPEncodeBGRA(bgra := input_bgra; width := input_width; height := input_height; stride := input_stride; quality_factor := input_quality_factor; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_21425cae84b9447b).

- [`image\WebPEncodeLosslessBGR`](../../docs/core_catalog/bindings/image.lm2#L61770)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPEncodeLosslessBGR(bgr := input_bgr; width := input_width; height := input_height; stride := input_stride; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a034e6bffe8912dd).

- [`image\WebPEncodeLosslessBGRA`](../../docs/core_catalog/bindings/image.lm2#L61787)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPEncodeLosslessBGRA(bgra := input_bgra; width := input_width; height := input_height; stride := input_stride; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e5a390aaaab8bf80).

- [`image\WebPEncodeLosslessRGB`](../../docs/core_catalog/bindings/image.lm2#L61807)

  These functions are the equivalent of the above, but compressing in a lossless manner. Files are usually larger than lossy format, but will not suffer any compression loss. Note these functions, like the lossy versions, use the library's default settings. For lossless this means 'exact' is disabled. RGB values in transparent areas will be modified to improve compression. To avoid this, use WebPEncode() and set WebPConfig::exact to 1.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPEncodeLosslessRGB(rgb := input_rgb; width := input_width; height := input_height; stride := input_stride; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L64) · [encode.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8f3f71e28ae90bc4).

- [`image\WebPEncodeLosslessRGBA`](../../docs/core_catalog/bindings/image.lm2#L61824)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPEncodeLosslessRGBA(rgba := input_rgba; width := input_width; height := input_height; stride := input_stride; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9c0f880d78e94f4e).

- [`image\WebPEncodeRGB`](../../docs/core_catalog/bindings/image.lm2#L61733)

  ------------------------------------------------------------------------------ One-stop-shop call! No questions asked:

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPEncodeRGB(rgb := input_rgb; width := input_width; height := input_height; stride := input_stride; quality_factor := input_quality_factor; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L42) · [encode.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_4e3a9aecffd47348).

- [`image\WebPEncodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L61752)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPEncodeRGBA(rgba := input_rgba; width := input_width; height := input_height; stride := input_stride; quality_factor := input_quality_factor; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7a9b281277c1c9f6).

- [`image\WebPGetEncoderVersion`](../../docs/core_catalog/bindings/image.lm2#L62902)

  Return the encoder's version number, packed in hexadecimal using 8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPGetEncoderVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [encode.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L38) · [encode.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c90284965b3412c7).

- [`image\lodepng_encode`](../../docs/core_catalog/bindings/image.lm2#L63848)

  This function allocates the out buffer with standard malloc and stores the size in *outsize.

  **Фрагмент исходного примера:**

  ```c
  LodePNGState state;

  lodepng_state_init(&state);
  /*optionally customize the state*/

  error = lodepng_encode(&png, &pngsize, image, width, height, &state);
  if(!error) lodepng_save_file(png, pngsize, filename);

  /*if there's an error, display it*/
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  lodepng_state_cleanup(&state);
  free(png);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  Источник: [lodepng.h:1014](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1014) · [lodepng.h:1015](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1015)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ed4873d25120d1e5).

- [`image\lodepng_encode24`](../../docs/core_catalog/bindings/image.lm2#L63988)

  Same as lodepng_encode_memory, but always encodes from 24-bit RGB raw image.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_encode24(out := input_out; outsize := input_outsize; image := input_image; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:216](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L216) · [lodepng.h:217](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_0c064af48e4e2820).

- [`image\lodepng_encode24_file`](../../docs/core_catalog/bindings/image.lm2#L63722)

  Same as lodepng_encode_file, but always encodes from 24-bit RGB raw image.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_encode24_file(filename := input_filename; image := input_image; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:240](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L240) · [lodepng.h:244](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_408cd4b16bc67690).

- [`image\lodepng_encode32`](../../docs/core_catalog/bindings/image.lm2#L63998)

  Same as lodepng_encode_memory, but always encodes from 32-bit RGBA raw image.

  **Фрагмент исходного примера:**

  ```c
  */
  void encodeTwoSteps(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
    unsigned char* png;
    size_t pngsize;

    unsigned error = lodepng_encode32(&png, &pngsize, image, width, height);
    if(!error) lodepng_save_file(png, pngsize, filename);

    /*if there's an error, display it*/
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

    free(png);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  Источник: [lodepng.h:212](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L212) · [lodepng.h:213](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_15df76dd4fba9072).

- [`image\lodepng_encode32_file`](../../docs/core_catalog/bindings/image.lm2#L63731)

  Same as lodepng_encode_file, but always encodes from 32-bit RGBA raw image.

  **Фрагмент исходного примера:**

  ```c
  Encode from raw pixels to disk with a single function call
  The image argument has width * height RGBA pixels or width * height * 4 bytes
  */
  void encodeOneStep(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
    /*Encode the image*/
    unsigned error = lodepng_encode32_file(filename, image, width, height);

    /*if there's an error, display it*/
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));
  }

  /*
  Example 2
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  Источник: [lodepng.h:233](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L233) · [lodepng.h:237](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_83cc33ae18519da7).

- [`image\lodepng_encode_file`](../../docs/core_catalog/bindings/image.lm2#L63705)

  Converts raw pixel data into a PNG file on disk. Same as the other encode functions, but instead takes a filename as output.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_encode_file(filename := input_filename; image := input_image; w := input_w; h := input_h; colortype := input_colortype; bitdepth := input_bitdepth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:221](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L221) · [lodepng.h:229](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_da57b44af1e26f1d).

- [`image\lodepng_encode_memory`](../../docs/core_catalog/bindings/image.lm2#L63905)

  Converts raw pixel data into a PNG image in memory. The colortype and bitdepth of the output PNG image cannot be chosen, they are automatically determined by the colortype, bitdepth and content of the input pixel data. Note: for 16-bit per channel colors, needs big endian format like PNG does. Must be freed after usage with free(*out). w * h * (bytes per pixel), bytes per pixel depends on colortype and bitdepth.

  **Результат:** LodePNG error code (0 means no error).

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_encode_memory(out := input_out; outsize := input_outsize; image := input_image; w := input_w; h := input_h; colortype := input_colortype; bitdepth := input_bitdepth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:192](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L192) · [lodepng.h:208](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_91bd9cc5e98c4bfb).

- [`image\lodepng_zlib_compress`](../../docs/core_catalog/bindings/image.lm2#L63969)

  Compresses data with Zlib. Reallocates the out buffer and appends the data. Zlib adds a small header and trailer around the deflate data. The data is output in the format of the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_zlib_compress(out := input_out; outsize := input_outsize; in := input_in; insize := input_insize; settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:1141](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1141) · [lodepng.h:1148](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1148)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_1deed667362136f4).

- [`image\lodepng_zlib_decompress`](../../docs/core_catalog/bindings/image.lm2#L63879)

  Decompresses Zlib data. Reallocates the out buffer and appends the data. The data must be according to the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_zlib_decompress(out := input_out; outsize := input_outsize; in := input_in; insize := input_insize; settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:1129](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1129) · [lodepng.h:1135](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1135)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_f23d619238289cc6).

- [`image\qoi_encode`](../../docs/core_catalog/bindings/image.lm2#L65391)

  Encode raw RGB or RGBA pixels into a QOI image in memory.

  **Форма вызова:**

  ```lm2
  image\qoi\qoi_encode(data := input_data; desc := input_desc; out_len := input_out_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qoi.h:270](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L270) · [qoi.h:278](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_de18374fa8b80584).

- [`image\spng_encode_chunks`](../../docs/core_catalog/bindings/image.lm2#L60889)

  **Форма вызова:**

  ```lm2
  image\libspng\spng_encode_chunks(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [spng.h:482](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_e8f0e78507f64cd6).

- [`image\spng_encode_image`](../../docs/core_catalog/bindings/image.lm2#L60295)

  Encode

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  Источник: [spng.h:476](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L476) · [spng.h:477](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_07743c075eb49b7e).

- [`image\spng_encode_row`](../../docs/core_catalog/bindings/image.lm2#L60262)

  **Форма вызова:**

  ```lm2
  image\libspng\spng_encode_row(ctx := input_ctx; row := input_row; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [spng.h:481](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_05ef9982c7700f1a).

- [`image\spng_encode_scanline`](../../docs/core_catalog/bindings/image.lm2#L60276)

  Progressive encode

  **Форма вызова:**

  ```lm2
  image\libspng\spng_encode_scanline(ctx := input_ctx; scanline := input_scanline; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [spng.h:479](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L479) · [spng.h:480](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_200cb244074c7024).

- [`image\stb_compress_bc4_block`](../../docs/core_catalog/bindings/image.lm2#L68835)

  **Форма вызова:**

  ```lm2
  image\stb\stb_compress_bc4_block(dest := input_dest; src_r_one_byte_per_pixel := input_src_r_one_byte_per_pixel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_dxt.h:60](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_53676c15ead4d085).

- [`image\stb_compress_bc5_block`](../../docs/core_catalog/bindings/image.lm2#L68846)

  **Форма вызова:**

  ```lm2
  image\stb\stb_compress_bc5_block(dest := input_dest; src_rg_two_byte_per_pixel := input_src_rg_two_byte_per_pixel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_dxt.h:61](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8e54211c2571b933).

- [`image\stb_compress_dxt_block`](../../docs/core_catalog/bindings/image.lm2#L68862)

  **Форма вызова:**

  ```lm2
  image\stb\stb_compress_dxt_block(dest := input_dest; src_rgba_four_bytes_per_pixel := input_src_rgba_four_bytes_per_pixel; alpha := input_alpha; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_dxt.h:59](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a195492b4a42878c).

<a id="family-encoding-output"></a>
### Запись в файл или поток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `data` | В stbi_write*/qoi_write — входные пиксели; в WebPMemoryWrite — уже закодированная порция байтов, добавляемая в writer. |
| `picture`, `writer` | WebPPicture, чьё поле custom_ptr указывает на WebPMemoryWriter; writer хранит накапливаемые байты и освобождается через Clear. |
| `surface` | Поверхность SDL, которую сохраняют целиком либо изменяют через WriteSurfacePixel. |
| `desc` | Настройки кодера, состояние PNG/WebP, изображение и накопитель результата. Перед заполнением полей вызовите соответствующий Init. |
| `img` | Входные пиксели изображения, строки или блока. RGB/BGR/RGBA задаёт порядок и число каналов; block-компрессоры stb принимают блок 4 × 4 пикселя. |
| `w`, `h` | Ширина и высота изображения в пикселях. |
| `stride_in_bytes` | Шаг между началами строк пикселей в байтах. |
| `file`, `file_name`, `filename`, `dst`, `func`, `context`, `closeio` | Выходной файл/поток или callback записи с данными context. closeio задаёт закрытие потока после записи. |
| `buffer`, `buffersize`, `data_size` | Готовые байты файла и их длина для lodepng_save_file; у WebPMemoryWrite data_size — длина порции, накапливаемой writer. |
| `x`, `y`, `r`, `g`, `b`, `a` | В SDL_WriteSurfacePixel x/y — координаты, r/g/b/a — записываемый цвет. В stbi_write_jpg x/y — размеры изображения. |
| `comp`, `quality`, `flip_boolean` | Число каналов, качество JPEG и включение вертикального отражения перед записью. |
| `out_path_image`, `out_path_atlas_txt`, `atlas`, `imgs`, `img_count`, `names` | Файлы изображения/описания атласа, пиксели атласа и массив описаний спрайтов с их количеством и именами. |

- [`image\SaveBMP`](../../docs/core_catalog/bindings/image.lm2#L67089)

  Save a surface to a file in BMP format.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\SaveBMP(surface := input_surface; file := input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L620) · [SDL_surface.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L642)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f79eab64b1311f46).

- [`image\SaveBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L67279)

  Save a surface to a seekable SDL data stream in BMP format.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\SaveBMP_IO(surface := input_surface; dst := input_dst; closeio := input_closeio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L594) · [SDL_surface.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L618)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7afedbc6933c8b51).

- [`image\SavePNG`](../../docs/core_catalog/bindings/image.lm2#L67097)

  Save a surface to a file in PNG format.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\SavePNG(surface := input_surface; file := input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L714) · [SDL_surface.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L730)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6b72834e54a8247).

- [`image\SavePNG_IO`](../../docs/core_catalog/bindings/image.lm2#L67288)

  Save a surface to a seekable SDL data stream in PNG format.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\SavePNG_IO(surface := input_surface; dst := input_dst; closeio := input_closeio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L694) · [SDL_surface.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L712)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4fbf337035cd760).

- [`image\WriteSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L67173)

  Writes a single pixel to a surface.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\WriteSurfacePixel(surface := input_surface; x := input_x; y := input_y; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1714) · [SDL_surface.h:1738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1738)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42b1c98d7e3dedd5).

- [`image\WriteSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L67197)

  Writes a single pixel to a surface.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\WriteSurfacePixelFloat(surface := input_surface; x := input_x; y := input_y; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1740) · [SDL_surface.h:1761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1761)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81995cd50ea221f0).

- [`image\WebPMemoryWrite`](../../docs/core_catalog/bindings/image.lm2#L61872)

  The custom writer to be used with WebPMemoryWriter as custom_ptr. Upon completion, writer.mem and writer.size will hold the coded data. writer.mem must be freed by calling WebPMemoryWriterClear.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPMemoryWrite(data := input_data; data_size := input_data_size; picture := input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L261) · [encode.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_338aa5b20e2e9a84).

- [`image\WebPMemoryWriterClear`](../../docs/core_catalog/bindings/image.lm2#L63147)

  The following must be called to deallocate writer->mem memory. The 'writer' object itself is not deallocated.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPMemoryWriterClear(writer := input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L258) · [encode.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_112432d11545be18).

- [`image\cp_default_save_atlas`](../../docs/core_catalog/bindings/image.lm2#L2056)

  A decent "default" function, ready to use out-of-the-box. Saves out an easy to parse text formatted info file along with an atlas image. `names` param can be optionally NULL.

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_default_save_atlas(out_path_image := input_out_path_image; out_path_atlas_txt := input_out_path_atlas_txt; atlas := input_atlas; imgs := input_imgs; img_count := input_img_count; names := input_names)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L163) · [cute_png.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_9686327f68b1fc15).

- [`image\cp_save_png`](../../docs/core_catalog/bindings/image.lm2#L2034)

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_save_png(file_name := input_file_name; img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_37079dffbc2f0d45).

- [`image\cp_save_png_to_memory`](../../docs/core_catalog/bindings/image.lm2#L2010)

  Saves a png file to memory. Call CUTE_PNG_FREE on .data when done.

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_save_png_to_memory(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L153) · [cute_png.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_6e4e61fa1afc35de).

- [`image\lodepng_save_file`](../../docs/core_catalog/bindings/image.lm2#L63775)

  Save a file from buffer to disk. Warning, if it exists, this function overwrites the file without warning!

  **Результат:** error code (0 means ok)

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and encode in-memory

  **Фрагмент исходного примера:**

  ```c
  void encodeTwoSteps(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
    unsigned char* png;
    size_t pngsize;

    unsigned error = lodepng_encode32(&png, &pngsize, image, width, height);
    if(!error) lodepng_save_file(png, pngsize, filename);

    /*if there's an error, display it*/
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

    free(png);
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  Источник: [lodepng.h:1181](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1181) · [lodepng.h:1192](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1192)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_cb9fea4228524dbd).

- [`image\qoi_write`](../../docs/core_catalog/bindings/image.lm2#L65360)

  Encode raw RGB or RGBA pixels into a QOI image and write it to the file system. The qoi_desc struct must be filled with the image width, height, number of channels (3 = RGB, 4 = RGBA) and the colorspace.

  **Фрагмент исходного примера:**

  ```c
  int encoded = 0;
  if (STR_ENDS_WITH(argv[2], ".png")) {
          encoded = stbi_write_png(argv[2], w, h, channels, pixels, 0);
  }
  else if (STR_ENDS_WITH(argv[2], ".qoi")) {
          encoded = qoi_write(argv[2], pixels, &(qoi_desc){
                  .width = w,
                  .height = h,
                  .channels = channels,
                  .colorspace = QOI_SRGB
          });
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Входной PNG/QOI и выходное имя с расширением .png либо .qoi.

  Источник: [qoi.h:245](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L245) · [qoi.h:252](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_fcd773a6b86139d2).

- [`image\stbi_flip_vertically_on_write`](../../docs/core_catalog/bindings/image.lm2#L68039)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_flip_vertically_on_write(flip_boolean := input_flip_boolean)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:227](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_07b5de06ebbabf2a).

- [`image\stbi_write_bmp`](../../docs/core_catalog/bindings/image.lm2#L68176)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_bmp(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:199](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e7dac00cd0de75cd).

- [`image\stbi_write_bmp_strided`](../../docs/core_catalog/bindings/image.lm2#L68223)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_bmp_strided(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:204](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fe87935f800455ea).

- [`image\stbi_write_bmp_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L69502)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_bmp_strided_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:222](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_196ddfa85b99d7ce).

- [`image\stbi_write_bmp_to_func`](../../docs/core_catalog/bindings/image.lm2#L69586)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_bmp_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:217](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_135b6d9467943518).

- [`image\stbi_write_hdr`](../../docs/core_catalog/bindings/image.lm2#L68203)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_hdr(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:201](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3abea94ea4efe8b4).

- [`image\stbi_write_hdr_strided`](../../docs/core_catalog/bindings/image.lm2#L68263)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_hdr_strided(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:206](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2150fc436d2c35e5).

- [`image\stbi_write_hdr_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L69546)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_hdr_strided_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:224](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_168e7d846adbfff3).

- [`image\stbi_write_hdr_to_func`](../../docs/core_catalog/bindings/image.lm2#L69566)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_hdr_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:219](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_10df3bd1855df4b9).

- [`image\stbi_write_jpg`](../../docs/core_catalog/bindings/image.lm2#L68158)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_jpg(filename := input_filename; x := input_x; y := input_y; comp := input_comp; data := input_data; quality := input_quality)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:202](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4ce20466e35d80b5).

- [`image\stbi_write_jpg_strided`](../../docs/core_catalog/bindings/image.lm2#L68285)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_jpg_strided(filename := input_filename; x := input_x; y := input_y; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes; quality := input_quality)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:207](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_51941b5f51f8bb98).

- [`image\stbi_write_jpg_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L69480)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_jpg_strided_to_func(func := input_func; context := input_context; x := input_x; y := input_y; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes; quality := input_quality)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:225](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a74df54f1ea5e88f).

- [`image\stbi_write_jpg_to_func`](../../docs/core_catalog/bindings/image.lm2#L69618)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_jpg_to_func(func := input_func; context := input_context; x := input_x; y := input_y; comp := input_comp; data := input_data; quality := input_quality)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:220](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0882fbcc24af6f94).

- [`image\stbi_write_png`](../../docs/core_catalog/bindings/image.lm2#L68233)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_png(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:198](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_76cc157f49b4c6ed).

- [`image\stbi_write_png_to_func`](../../docs/core_catalog/bindings/image.lm2#L69513)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_png_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:216](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cd058da881dd03c8).

- [`image\stbi_write_tga`](../../docs/core_catalog/bindings/image.lm2#L68185)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_tga(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:200](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0148f501eb511ee9).

- [`image\stbi_write_tga_strided`](../../docs/core_catalog/bindings/image.lm2#L68243)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_tga_strided(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:205](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2f0fb5a827958057).

- [`image\stbi_write_tga_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L69524)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_tga_strided_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:223](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4ab832acd61d92df).

- [`image\stbi_write_tga_to_func`](../../docs/core_catalog/bindings/image.lm2#L69596)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_write_tga_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:218](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_d19eab730276fe09).

<a id="family-encoding-picture"></a>
### Подготовка пикселей и оценка искажений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `metric_type`, `type`, `distortion`, `result` | Метрика: 0 — PSNR, 1 — SSIM, 2 — LSIM. PictureDistortion заполняет пять оценок в dB: B, G, R, A и общую. PlaneDistortion записывает исходное distortion и вычисленную оценку result. |
| `x_step` | Расстояние между соседними сравниваемыми отсчётами в строке, в байтах. |
| `picture` | Изображение WebP для преобразования, проверки прозрачности или освобождения пикселей. |
| `background_rgb`, `colorspace`, `arg2`, `dithering` | Фоновый RGB для смешивания alpha, формат YUVA и степень dithering. У WebPPictureARGBToYUVA формат называется arg2. |
| `src`, `ref`, `src_stride`, `ref_stride`, `width`, `height` | Проверяемые и эталонные пиксели, их byte stride, размеры и расстояние между сравниваемыми отсчётами. |

- [`image\WebPBlendAlpha`](../../docs/core_catalog/bindings/image.lm2#L62748)

  Remove the transparency information (if present) by blending the color with the background color 'background_rgb' (specified as 24bit RGB triplet). After this call, all alpha values are reset to 0xff.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPBlendAlpha(picture := input_picture; background_rgb := input_background_rgb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L533) · [encode.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9f8553d3d6c17151).

- [`image\WebPCleanupTransparentArea`](../../docs/core_catalog/bindings/image.lm2#L63219)

  Helper function: given a width x height plane of RGBA or YUV(A) samples clean-up or smoothen the YUV or RGB samples under fully transparent area, to help compressibility (no guarantee, though).

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPCleanupTransparentArea(picture := input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L523) · [encode.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0660ce97ef65a01f).

- [`image\WebPPictureARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L62634)

  Converts picture->argb data to the YUV420A format. The 'colorspace' parameter is deprecated and should be equal to WEBP_YUV420. Upon return, picture->use_argb is set to false. The presence of real non-opaque transparent values is detected, and 'colorspace' will be adjusted accordingly. Note that this method is lossy. Returns false in case of error.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureARGBToYUVA(picture := input_picture; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L490) · [encode.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3855bbfb12460cb1).

- [`image\WebPPictureARGBToYUVADithered`](../../docs/core_catalog/bindings/image.lm2#L62650)

  Same as WebPPictureARGBToYUVA(), but the conversion is done using pseudo-random dithering with a strength 'dithering' between 0.0 (no dithering) and 1.0 (maximum dithering). This is useful for photographic picture.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureARGBToYUVADithered(picture := input_picture; colorspace := input_colorspace; dithering := input_dithering)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L499) · [encode.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_efc7ce8b34c5de44).

- [`image\WebPPictureDistortion`](../../docs/core_catalog/bindings/image.lm2#L61634)

  Compute PSNR, SSIM or LSIM distortion metric between two pictures. Results are in dB, stored in result[] in the B/G/R/A/All order. The distortion is always performed using ARGB samples. Hence if the input is YUV(A), the picture will be internally converted to ARGB (just for the measurement). Warning: this function is rather CPU-intensive.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureDistortion(src := input_src; ref := input_ref; metric_type := input_metric_type; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L419) · [encode.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2e616f07a958eee0).

- [`image\WebPPictureFree`](../../docs/core_catalog/bindings/image.lm2#L63227)

  Release the memory allocated by WebPPictureAlloc() or WebPPictureImport*(). Note that this function does _not_ free the memory used by the 'picture' object itself. Besides memory (which is reclaimed) all other fields of 'picture' are preserved.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureFree(picture := input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L392) · [encode.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d68dbbff80857238).

- [`image\WebPPictureHasTransparency`](../../docs/core_catalog/bindings/image.lm2#L61113)

  Scan the picture 'picture' for the presence of non fully opaque alpha values. Returns true in such case. Otherwise returns false (indicating that the alpha plane can be ignored altogether e.g.).

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureHasTransparency(picture := input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [picture_csp_enc.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L71) · [encode.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L528)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_82525eb4e2140649).

- [`image\WebPPictureIsView`](../../docs/core_catalog/bindings/image.lm2#L61119)

  Returns true if the 'picture' is actually a view and therefore does not own the memory for pixels.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureIsView(picture := input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L455) · [encode.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b0d4e07f72c1625e).

- [`image\WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L63194)

  Performs 'sharp' RGBA->YUVA420 downsampling and colorspace conversion Downsampling is handled with extra care in case of color clipping. This method is roughly 2x slower than WebPPictureARGBToYUVA() but produces better and sharper YUV representation. Returns false in case of error.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureSharpARGBToYUVA(picture := input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L506) · [encode.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_fadabf15267dc761).

- [`image\WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L63200)

  kept for backward compatibility:

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureSmartARGBToYUVA(picture := input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [picture_csp_enc.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L664) · [encode.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_6dde8040c7426fc4).

- [`image\WebPPictureYUVAToARGB`](../../docs/core_catalog/bindings/image.lm2#L63209)

  Converts picture->yuv to picture->argb and sets picture->use_argb to true. The input format must be YUV_420 or YUV_420A. The conversion from YUV420 to ARGB incurs a small loss too. Note that the use of this colorspace is discouraged if one has access to the raw ARGB samples, since using YUV420 is comparatively lossy. Returns false in case of error.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPictureYUVAToARGB(picture := input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [picture_csp_enc.c:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L669) · [encode.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d49fe368a3e3a503).

- [`image\WebPPlaneDistortion`](../../docs/core_catalog/bindings/image.lm2#L61856)

  Compute the single distortion for packed planes of samples. 'src' will be compared to 'ref', and the raw distortion stored into '*distortion'. The refined metric (log(MSE), log(1 - ssim),...' will be stored in '*result'. 'x_step' is the horizontal stride (in bytes) between samples. 'src/ref_stride' is the byte distance between rows. Returns false in case of error (bad parameter, memory allocation error, ...).

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPPlaneDistortion(src := input_src; src_stride := input_src_stride; ref := input_ref; ref_stride := input_ref_stride; width := input_width; height := input_height; x_step := input_x_step; type := input_type; distortion := input_distortion; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encode.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L406) · [encode.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_efc409fc96fe2be2).

<a id="family-encoding-deflate"></a>
### Сжатие и коды Хаффмана

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `in`, `insize`, `settings` | Входные байты, их длина и настройки DEFLATE. |
| `out`, `outsize` | Адреса указателя на выходной буфер и его размера. |
| `frequencies`, `numcodes`, `lengths`, `maxbitlen` | Частоты символов, число кодов, выходные длины кодов и максимальная допустимая длина в битах. |

- [`image\lodepng_deflate`](../../docs/core_catalog/bindings/image.lm2#L63957)

  Compress a buffer with deflate. See RFC 1951. Out buffer must be freed after use.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_deflate(out := input_out; outsize := input_outsize; in := input_in; insize := input_insize; settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:1159](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1159) · [lodepng.h:1160](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1160)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_b7e11434f67873aa).

- [`image\lodepng_huffman_code_lengths`](../../docs/core_catalog/bindings/image.lm2#L64326)

  Find length-limited Huffman code for given frequencies. This function is in the public interface only for tests, it's used internally by lodepng_deflate.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_huffman_code_lengths(lengths := input_lengths; frequencies := input_frequencies; numcodes := input_numcodes; maxbitlen := input_maxbitlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:1152](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1152) · [lodepng.h:1156](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1156)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_2b3eeeea8f4cc6d0).

<a id="family-encoding-paths"></a>
### Подготовка имени файла

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `input` | Исходная строка wchar_t. |
| `buffer`, `bufferlen` | Выходной буфер UTF-8 и его ёмкость в байтах. |

- [`image\stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L70174)

  **Форма вызова:**

  ```lm2
  image\stb\stbiw_convert_wchar_to_utf8(buffer := input_buffer; bufferlen := input_bufferlen; input := input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image_write.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_75c40c0af4d9dd45).

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
