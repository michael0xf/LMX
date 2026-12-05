# Декодирование и чтение

Декодирование и чтение — библиотеки cute_png, gifdec, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, NanoJPEG, QOI, SDL 3, stb и TJpgDec.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L92943) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2669) | Работа с PNG и распаковка DEFLATE. |
| gifdec | [Справка](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2993) | Декодирование кадров GIF и композиция RGB-изображений с использованием действующего декодера и его текущей палитры. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L82815) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L87221) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L88885) | Декодирование baseline JPEG в буферы библиотеки. |
| QOI | [Справка](../../docs/core_catalog/bindings/graphics_qoi.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L89630) | Кодирование и декодирование Quite OK Image. |
| TJpgDec | [Справка](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L100542) | Декодирование baseline JPEG через синхронный обработчик потока и рабочий пул памяти вызывающего. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L84154) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSBMP | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L82306) | Анализ BMP и ICO, выбор ближайшего размера значка и декодирование через предоставленные приложением обработчики растровых изображений. |
| LibNSGIF | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L82507) | Сканирование и декодирование анимированного GIF с различением общей палитры и палитр отдельных кадров. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L90609) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-decoding"></a>
## Декодирование и чтение

Декодер превращает сжатые байты в пиксели. Сначала прочитайте размеры и формат, затем подготовьте выходную память либо получите её от декодера. Потоковые формы продолжают разбор по мере поступления данных.

<a id="family-decoding-decoder"></a>
### Подготовка декодера и сведения о результате

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `dec`, `idec`, `dec_options`, `info`, `features` | Состояние декодера, его настройки или выходное описание изображения. Метод Init готовит настройки, Decode читает подготовленное состояние. |
| `data`, `data_size`, `buffer`, `len`, `ibuffer`, `ilen` | Входные закодированные байты и их длина. У spng_decode_image/row len задаёт ёмкость выходной памяти; spng_decoded_image_size записывает туда требуемый размер. |
| `outlen`, `obuffer`, `olen`, `u`, `v`, `a` | Результат декодирования: готовый буфер либо выходной указатель на выделенную память. *_size и olen у Into/New ограничивают доступную память в байтах; outsize/outlen возвращают размер выделенного результата. |
| `width`, `height` | Ширина и высота в пикселях: чтение сведений/декодирование заполняет их; cp_load_blank получает требуемый размер пустого изображения. |
| `stride`, `uv_stride`, `a_stride` | Шаг строки пикселей или отдельной плоскости в байтах. GetRGB/GetYUV возвращает шаг вместе с адресами готового результата; Into/New принимает шаг предоставленной памяти. |
| `initial_size`, `parse_header` | Начальная ёмкость выделяемого буфера и признак наличия заголовка zlib. |
| `last_y` | Количество уже декодированных строк, доступных через текущий выходной буфер. |
| `webp_data` | Описание входного массива байтов WebP-анимации. |
| `arg1`, `arg2`, `arg3`, `arg4` | У WebPAnimDecoderNewInternal: данные WebP, настройки, версия ABI. У WebPGetFeaturesInternal: входные байты, их длина, выходные характеристики, версия ABI — в порядке arg1…arg4. |

- [`image\WebPAnimDecoderDelete`](../../docs/core_catalog/bindings/image.lm2#L100726)
- [`image\WebPAnimDecoderGetInfo`](../../docs/core_catalog/bindings/image.lm2#L100728)
- [`image\WebPAnimDecoderNew`](../../docs/core_catalog/bindings/image.lm2#L100731)
- [`image\WebPAnimDecoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L100732)
- [`image\WebPAnimDecoderReset`](../../docs/core_catalog/bindings/image.lm2#L100735)
- [`image\WebPGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L100796)
- [`image\WebPGetFeaturesInternal`](../../docs/core_catalog/bindings/image.lm2#L100797)
- [`image\WebPGetInfo`](../../docs/core_catalog/bindings/image.lm2#L100798)
- [`image\WebPIDecGetRGB`](../../docs/core_catalog/bindings/image.lm2#L100801)
- [`image\WebPIDecGetYUV`](../../docs/core_catalog/bindings/image.lm2#L100802)
- [`image\WebPIDecGetYUVA`](../../docs/core_catalog/bindings/image.lm2#L100803)
- [`image\stbi_zlib_decode_malloc_guesssize_headerflag`](../../docs/core_catalog/bindings/image.lm2#L101205)
- [`image\stbi_zlib_decode_noheader_buffer`](../../docs/core_catalog/bindings/image.lm2#L101206)
- [`image\stbi_zlib_decode_noheader_malloc`](../../docs/core_catalog/bindings/image.lm2#L101207)

<a id="family-decoding-incremental"></a>
### Чтение кадрами и порциями

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `output_buffer` | В WebPINewDecoder — описание WebPDecBuffer; в WebPINewRGB — память пикселей с указанными ёмкостью и шагом строки. |
| `ctx`, `dec`, `idec`, `config` | Состояние декодера, его настройки или выходное описание изображения. Метод Init готовит настройки, Decode читает подготовленное состояние. |
| `data`, `data_size` | Для Append — новая порция байтов; для Update — весь доступный префикс потока. data_size задаёт его текущую длину. |
| `buffer`, `len` | Для stbi_load_gif_from_memory — входные байты GIF и длина. WebPInitDecBuffer инициализирует описание buffer; у spng_decode_row/scanline len — ёмкость выходной строки. |
| `buf`, `timestamp` | WebPAnimDecoderGetNext возвращает адрес кадра и время конца его показа в миллисекундах. Буфер принадлежит декодеру. |
| `left`, `top`, `width`, `height` | Выходные положение и размеры уже декодированной области. |
| `x`, `y`, `z`, `delays`, `comp`, `req_comp` | У stbi_load_gif_from_memory: выходные ширина, высота, число кадров и задержки кадров в миллисекундах; comp сообщает исходные каналы, req_comp выбирает выходные. |
| `out`, `output_buffer_size`, `luma`, `luma_size`, `u`, `u_size`, `v`, `v_size`, `a`, `a_size` | Результат декодирования: готовый буфер либо выходной указатель на выделенную память. *_size и olen у Into/New ограничивают доступную память в байтах; outsize/outlen возвращают размер выделенного результата. |
| `csp`, `mode` | Число/состав каналов результата. У stbi channels_in_file/comp возвращает число каналов исходного файла, desired_channels/req_comp выбирает выход; bitdepth задаёт биты компонента. |
| `output_stride`, `luma_stride`, `u_stride`, `v_stride`, `a_stride` | Шаг строки пикселей или отдельной плоскости в байтах. GetRGB/GetYUV возвращает шаг вместе с адресами готового результата; Into/New принимает шаг предоставленной памяти. |
| `arg1`, `arg2` | У WebPInitDecBufferInternal/WebPInitDecoderConfigInternal: arg1 — заполняемое описание буфера/конфигурации, arg2 — версия ABI декодера. |

- [`image\WebPAnimDecoderGetNext`](../../docs/core_catalog/bindings/image.lm2#L100729)
- [`image\WebPAnimDecoderHasMoreFrames`](../../docs/core_catalog/bindings/image.lm2#L100730)
- [`image\WebPIAppend`](../../docs/core_catalog/bindings/image.lm2#L100800)
- [`image\WebPIDecode`](../../docs/core_catalog/bindings/image.lm2#L100804)
- [`image\WebPIDecodedArea`](../../docs/core_catalog/bindings/image.lm2#L100805)
- [`image\WebPIDelete`](../../docs/core_catalog/bindings/image.lm2#L100806)
- [`image\WebPINewDecoder`](../../docs/core_catalog/bindings/image.lm2#L100807)
- [`image\WebPINewRGB`](../../docs/core_catalog/bindings/image.lm2#L100808)
- [`image\WebPINewYUV`](../../docs/core_catalog/bindings/image.lm2#L100809)
- [`image\WebPINewYUVA`](../../docs/core_catalog/bindings/image.lm2#L100810)
- [`image\WebPIUpdate`](../../docs/core_catalog/bindings/image.lm2#L100811)
- [`image\WebPInitDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L100812)
- [`image\WebPInitDecBufferInternal`](../../docs/core_catalog/bindings/image.lm2#L100813)
- [`image\WebPInitDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L100814)
- [`image\WebPInitDecoderConfigInternal`](../../docs/core_catalog/bindings/image.lm2#L100815)
- [`image\WebPIsAlphaMode`](../../docs/core_catalog/bindings/image.lm2#L100816)
- [`image\WebPIsPremultipliedMode`](../../docs/core_catalog/bindings/image.lm2#L100817)
- [`image\WebPIsRGBMode`](../../docs/core_catalog/bindings/image.lm2#L100818)
- [`image\spng_decode_row`](../../docs/core_catalog/bindings/image.lm2#L101047)
- [`image\spng_decode_scanline`](../../docs/core_catalog/bindings/image.lm2#L101048)
- [`image\stbi_load_gif_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101175)

<a id="family-decoding-files"></a>
### Чтение из файла или потока

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `f`, `file`, `filename`, `src`, `clbk`, `user`, `closeio` | Файл, поток или callbacks чтения; user передаётся callbacks, closeio задаёт закрытие потока после загрузки. |
| `jd` | Состояние декодера, его настройки или выходное описание изображения. Метод Init готовит настройки, Decode читает подготовленное состояние. |
| `out`, `outsize` | Результат декодирования: готовый буфер либо выходной указатель на выделенную память. *_size и olen у Into/New ограничивают доступную память в байтах; outsize/outlen возвращают размер выделенного результата. |
| `w`, `h` | Ширина и высота в пикселях: чтение сведений/декодирование заполняет их; cp_load_blank получает требуемый размер пустого изображения. |
| `channels_in_file`, `desired_channels`, `bitdepth`, `colortype` | Число/состав каналов результата. У stbi channels_in_file/comp возвращает число каналов исходного файла, desired_channels/req_comp выбирает выход; bitdepth задаёт биты компонента. |
| `x`, `y` | Выходные размеры изображения в stbi_load*. |
| `infunc`, `dev`, `pool`, `sz_pool` | Callback чтения JPEG, его контекст и рабочая память с размером в байтах. pool сохраняется на время работы декодера jd. |

- [`image\LoadBMP`](../../docs/core_catalog/bindings/image.lm2#L100675) — Загрузить изображение BMP из файла.
- [`image\LoadBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L100676) — Загрузить изображение BMP из потока SDL с поддержкой изменения позиции.
- [`image\LoadPNG`](../../docs/core_catalog/bindings/image.lm2#L100677) — Загрузить изображение PNG из файла.
- [`image\LoadPNG_IO`](../../docs/core_catalog/bindings/image.lm2#L100678) — Загрузить изображение PNG из потока SDL с поддержкой изменения позиции.
- [`image\LoadSurface`](../../docs/core_catalog/bindings/image.lm2#L100679) — Загрузить изображение BMP или PNG из файла.
- [`image\LoadSurface_IO`](../../docs/core_catalog/bindings/image.lm2#L100680) — Загрузить изображение BMP или PNG из потока SDL с поддержкой изменения позиции.
- [`image\jd_prepare`](../../docs/core_catalog/bindings/image.lm2#L100906)
- [`image\lodepng_decode24_file`](../../docs/core_catalog/bindings/image.lm2#L100944)
- [`image\lodepng_decode32_file`](../../docs/core_catalog/bindings/image.lm2#L100946)
- [`image\lodepng_decode_file`](../../docs/core_catalog/bindings/image.lm2#L100947)
- [`image\lodepng_load_file`](../../docs/core_catalog/bindings/image.lm2#L100975)
- [`image\stbi_load_16_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L101169)
- [`image\stbi_load_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L101171)
- [`image\stbi_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L101172)
- [`image\stbi_load_from_file_16`](../../docs/core_catalog/bindings/image.lm2#L101173)
- [`image\stbi_loadf_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L101177)
- [`image\stbi_loadf_from_file`](../../docs/core_catalog/bindings/image.lm2#L101178)

<a id="example-capi_2d369764c2d816c7"></a>
#### Пример: `image\jd_prepare`

Поток из 16 нулевых байтов заканчивается до маркера SOI и возвращает JDR_INP.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\tjpgdec\prepared\jd_prepare(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `jd` | Доступный для записи пустой `JDEC`, принадлежащий этому примеру. |
| `infunc` | Допустимый синхронный callback ввода, читающий из `dev` и возвращающий число фактически прочитанных байтов либо 0 при EOF. Возвращаемое значение вычисляется без обмена Message. |
| `pool` | Корректно выровненный доступный для записи рабочий пул из 4096 байтов. |
| `sz_pool` | `4096` — Фактическая ёмкость пула в байтах. |
| `dev` | Живое состояние потока примера ровно для 16 нулевых байтов, первоначально со смещением 0. |

Условия примера:

- Callback, состояние потока и пул должны жить до возврата из вызова. Ожидаемая ошибка связана с достижением EOF потока, а не с нехваткой памяти пула.
- Требуется явное чтение порядкового значения `JRESULT`: сохранённая модель результата — `NativeValue`.

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx#L65) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx#L86)

<a id="family-decoding-memory"></a>
### Декодирование памяти и чтение пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state`, `dec`, `jd`, `bmp`, `gif`, `config`, `dec_options`, `desc`, `settings` | Состояние декодера, его настройки или выходное описание изображения. Метод Init готовит настройки, Decode читает подготовленное состояние. |
| `data`, `data_size`, `buffer`, `len`, `in`, `insize`, `ibuffer`, `ilen`, `jpeg`, `png_data`, `png_length`, `in_bytes`, `size` | Входные закодированные байты и их длина. У spng_decode_image/row len задаёт ёмкость выходной памяти; spng_decoded_image_size записывает туда требуемый размер. |
| `out`, `outsize`, `outlen`, `obuffer`, `olen`, `output_buffer`, `output_buffer_size`, `out_bytes`, `luma`, `luma_size`, `u`, `u_size`, `v`, `v_size`, `a`, `bitmap` | Результат декодирования: готовый буфер либо выходной указатель на выделенную память. *_size и olen у Into/New ограничивают доступную память в байтах; outsize/outlen возвращают размер выделенного результата. |
| `width`, `height`, `w`, `h` | Ширина и высота в пикселях: чтение сведений/декодирование заполняет их; cp_load_blank получает требуемый размер пустого изображения. |
| `channels`, `channels_in_file`, `desired_channels`, `bitdepth`, `colortype`, `fmt` | Число/состав каналов результата. У stbi channels_in_file/comp возвращает число каналов исходного файла, desired_channels/req_comp выбирает выход; bitdepth задаёт биты компонента. |
| `stride`, `output_stride`, `luma_stride`, `u_stride`, `v_stride`, `uv_stride` | Шаг строки пикселей или отдельной плоскости в байтах. GetRGB/GetYUV возвращает шаг вместе с адресами готового результата; Into/New принимает шаг предоставленной памяти. |
| `filename`, `file_name` | Файл, поток или callbacks чтения; user передаётся callbacks, closeio задаёт закрытие потока после загрузки. |
| `initial_size` | Начальная ёмкость выделяемого буфера и признак наличия заголовка zlib. |
| `surface`, `r`, `g`, `b` | Поверхность SDL и выходные компоненты прочитанного пикселя; параметр a получает alpha. |
| `x`, `y` | В SDL_ReadSurfacePixel — координаты читаемого пикселя; в stbi_load* — выходные ширина и высота изображения. |
| `frame`, `transparent_colour` | Номер декодируемого кадра GIF или цвет, используемый для прозрачных пикселей BMP. |
| `outfunc`, `scale` | Callback вывода JPEG-блоков и коэффициент уменьшения декодируемого изображения. |
| `flags`, `flag_true_if_should_flip`, `flag_true_if_should_unpremultiply` | Флаги декодирования и включение вертикального отражения/снятия premultiplied alpha в stb_image. |
| `arg1`, `arg2` | У WebPAnimDecoderOptionsInitInternal: arg1 — заполняемые настройки анимации, arg2 — версия ABI. |

- [`image\ReadSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L100690) — Прочитать один пиксель поверхности.
- [`image\ReadSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L100691) — Прочитать один пиксель поверхности.
- [`image\WebPAnimDecoderGetDemuxer`](../../docs/core_catalog/bindings/image.lm2#L100727)
- [`image\WebPAnimDecoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L100733)
- [`image\WebPAnimDecoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L100734)
- [`image\WebPDecode`](../../docs/core_catalog/bindings/image.lm2#L100756)
- [`image\WebPDecodeARGB`](../../docs/core_catalog/bindings/image.lm2#L100757)
- [`image\WebPDecodeARGBInto`](../../docs/core_catalog/bindings/image.lm2#L100758)
- [`image\WebPDecodeBGR`](../../docs/core_catalog/bindings/image.lm2#L100759)
- [`image\WebPDecodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L100760)
- [`image\WebPDecodeBGRAInto`](../../docs/core_catalog/bindings/image.lm2#L100761)
- [`image\WebPDecodeBGRInto`](../../docs/core_catalog/bindings/image.lm2#L100762)
- [`image\WebPDecodeRGB`](../../docs/core_catalog/bindings/image.lm2#L100763)
- [`image\WebPDecodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L100764)
- [`image\WebPDecodeRGBAInto`](../../docs/core_catalog/bindings/image.lm2#L100765)
- [`image\WebPDecodeRGBInto`](../../docs/core_catalog/bindings/image.lm2#L100766)
- [`image\WebPDecodeYUV`](../../docs/core_catalog/bindings/image.lm2#L100767)
- [`image\WebPDecodeYUVInto`](../../docs/core_catalog/bindings/image.lm2#L100768) — Декодировать WebP в YUV непосредственно в заранее выделенные буферы яркости и цветности.
- [`image\WebPGetDecoderVersion`](../../docs/core_catalog/bindings/image.lm2#L100793)
- [`image\WebPValidateDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L100866)
- [`image\bmp_decode`](../../docs/core_catalog/bindings/image.lm2#L100871)
- [`image\bmp_decode_trans`](../../docs/core_catalog/bindings/image.lm2#L100872) — Декодировать BMP с ограниченной прозрачностью.
- [`image\cp_inflate`](../../docs/core_catalog/bindings/image.lm2#L100879)
- [`image\cp_load_blank`](../../docs/core_catalog/bindings/image.lm2#L100880)
- [`image\cp_load_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L100881)
- [`image\cp_load_indexed_png_mem`](../../docs/core_catalog/bindings/image.lm2#L100882)
- [`image\cp_load_png`](../../docs/core_catalog/bindings/image.lm2#L100883)
- [`image\cp_load_png_mem`](../../docs/core_catalog/bindings/image.lm2#L100884)
- [`image\cp_load_png_wh`](../../docs/core_catalog/bindings/image.lm2#L100885)
- [`image\jd_decomp`](../../docs/core_catalog/bindings/image.lm2#L100905)
- [`image\lodepng_decode`](../../docs/core_catalog/bindings/image.lm2#L100942)
- [`image\lodepng_decode24`](../../docs/core_catalog/bindings/image.lm2#L100943)
- [`image\lodepng_decode32`](../../docs/core_catalog/bindings/image.lm2#L100945)
- [`image\lodepng_decode_memory`](../../docs/core_catalog/bindings/image.lm2#L100948)
- [`image\lodepng_decoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L100949)
- [`image\lodepng_inflate`](../../docs/core_catalog/bindings/image.lm2#L100966)
- [`image\njDecode`](../../docs/core_catalog/bindings/image.lm2#L100993)
- [`image\nsgif_frame_decode`](../../docs/core_catalog/bindings/image.lm2#L101005) — Декодировать кадр GIF.
- [`image\qoi_decode`](../../docs/core_catalog/bindings/image.lm2#L101038)
- [`image\spng_decode_chunks`](../../docs/core_catalog/bindings/image.lm2#L101045)
- [`image\spng_decode_image`](../../docs/core_catalog/bindings/image.lm2#L101046)
- [`image\spng_decoded_image_size`](../../docs/core_catalog/bindings/image.lm2#L101049)
- [`image\stbi_load`](../../docs/core_catalog/bindings/image.lm2#L101167)
- [`image\stbi_load_16`](../../docs/core_catalog/bindings/image.lm2#L101168)
- [`image\stbi_load_16_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101170)
- [`image\stbi_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101174)
- [`image\stbi_loadf`](../../docs/core_catalog/bindings/image.lm2#L101176)
- [`image\stbi_loadf_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101179)
- [`image\stbi_set_flip_vertically_on_load`](../../docs/core_catalog/bindings/image.lm2#L101180)
- [`image\stbi_set_flip_vertically_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L101181)
- [`image\stbi_set_unpremultiply_on_load`](../../docs/core_catalog/bindings/image.lm2#L101182)
- [`image\stbi_set_unpremultiply_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L101183)
- [`image\stbi_zlib_decode_buffer`](../../docs/core_catalog/bindings/image.lm2#L101202)
- [`image\stbi_zlib_decode_malloc`](../../docs/core_catalog/bindings/image.lm2#L101203)
- [`image\stbi_zlib_decode_malloc_guesssize`](../../docs/core_catalog/bindings/image.lm2#L101204)

<a id="example-capi_b4fa37c89c11a23d"></a>
#### Пример: `image\WebPGetDecoderVersion`

Декодер версии 1.6.0 сообщает числовой код 67072.

```lmx
Examples:
    usage:
        return: int
        run:
            return: image\WebPGetDecoderVersion()
```

Условия примера:

- Проверка определяет закреплённую поставляемую версию декодера. Для другой подключённой системной версии ожидаемую версию следует задать отдельно.

В проверке примера ожидается: `67072`.

[Пример на LMX](../../docs/core_catalog/bindings/media_libwebp.help.lmx#L42) · [Тест на LMX](../../docs/core_catalog/bindings/media_libwebp.help.lmx#L55)

<a id="example-capi_aaeba1d4aaa853bc"></a>
#### Пример: `image\cp_inflate`

Распаковка одного несжатого блока DEFLATE с байтами abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\cute_png\prepared\cp_inflate(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `in` | Доступные для чтения байты `[1, 3, 0, 252, 255, 97, 98, 99]`: последний несжатый блок, `LEN = 3`, дополнение `0xFFFC`, данные `abc`. |
| `in_bytes` | `8` — Точное число сжатых байтов. |
| `out` | Доступный для записи нативный буфер ровно из трёх байтов, первоначально заполненный нулями. |
| `out_bytes` | `3` — Ёмкость выходного буфера в байтах. |

Условия примера:

- Оба буфера с заданными границами должны жить до завершения вызова. Проверка примера также должна сравнить декодированный результат с `[97, 98, 99]`.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx#L62) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx#L83)

<a id="example-capi_3d56ff4bdb00c6eb"></a>
#### Пример: `image\qoi_decode`

Отклонение 22 нулевых байтов как неверного заголовка QOI до выделения пикселей.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\qoi\prepared\qoi_decode(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | Ровно 22 доступных для чтения нулевых байта. |
| `size` | `22` — Фактическая длина данных в байтах. |
| `desc` | Доступный для записи живой `qoi_desc`; после отклонения заголовка его поля не считаются достоверными. |
| `channels` | `4` — Запросить RGBA, если вход окажется корректным. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_qoi.help.lmx#L61) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_qoi.help.lmx#L82)

<a id="example-capi_990f3d70ee3bd816"></a>
#### Пример: `image\spng_decoded_image_size`

Определение размера RGBA8 для корректного PNG 1 × 1: требуется 4 байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\libspng\prepared\spng_decoded_image_size(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ctx` | Живой декодирующий `spng_ctx`, которому через `spng_set_png_buffer` передан полный корректный PNG размером 1×1. |
| `fmt` | `1` — `SPNG_FMT_RGBA8` из используемого заголовка. |
| `len` | Доступный для записи нативный `size_t`, установленный в контрольное значение. |

Условия примера:

- Заимствованные входные байты PNG должны жить до освобождения контекста.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_libspng.help.lmx#L58) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_libspng.help.lmx#L79)

<a id="family-decoding-container"></a>
### Подготовка изображения и освобождение буфера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `bmp`, `ico` | Описание BMP либо контейнера ICO, заполняемое анализом входных данных. |
| `data`, `size` | Входные байты BMP/ICO и их длина. |
| `fname`, `filename` | Имя загружаемого файла GIF/QOI. |
| `desc`, `channels` | Выходное описание QOI и требуемое число цветовых каналов. |
| `buffer` | Описание декодированного буфера WebP, память которого освобождает WebPFreeDecBuffer. |

- [`image\WebPFreeDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L100792)
- [`image\bmp_analyse`](../../docs/core_catalog/bindings/image.lm2#L100869) — Проанализировать BMP перед декодированием.
- [`image\gd_open_gif`](../../docs/core_catalog/bindings/image.lm2#L100893)
- [`image\ico_analyse`](../../docs/core_catalog/bindings/image.lm2#L100901) — Проанализировать ICO перед декодированием.
- [`image\qoi_read`](../../docs/core_catalog/bindings/image.lm2#L101040)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
