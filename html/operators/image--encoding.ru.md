# Кодирование и запись

Кодирование и запись — библиотеки cute_png, libspng, libwebp, LodePNG, QOI, SDL 3 и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L83596) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2430) | Работа с PNG и распаковка DEFLATE. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L74427) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L78414) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| QOI | [Справка](../../docs/core_catalog/bindings/graphics_qoi.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L80595) | Кодирование и декодирование Quite OK Image. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L75638) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L81482) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\WebPAnimEncoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L76811)
- [`image\WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L75702)
- [`image\WebPConfigInit`](../../docs/core_catalog/bindings/image.lm2#L76660)
- [`image\WebPConfigInitInternal`](../../docs/core_catalog/bindings/image.lm2#L76103)
- [`image\WebPConfigLosslessPreset`](../../docs/core_catalog/bindings/image.lm2#L75739)
- [`image\WebPConfigPreset`](../../docs/core_catalog/bindings/image.lm2#L76077)
- [`image\WebPMemoryWriterInit`](../../docs/core_catalog/bindings/image.lm2#L77107)
- [`image\WebPPictureAlloc`](../../docs/core_catalog/bindings/image.lm2#L77005)
- [`image\WebPPictureCopy`](../../docs/core_catalog/bindings/image.lm2#L77066)
- [`image\WebPPictureCrop`](../../docs/core_catalog/bindings/image.lm2#L75852)
- [`image\WebPPictureImportBGR`](../../docs/core_catalog/bindings/image.lm2#L76170)
- [`image\WebPPictureImportBGRA`](../../docs/core_catalog/bindings/image.lm2#L76182)
- [`image\WebPPictureImportBGRX`](../../docs/core_catalog/bindings/image.lm2#L76194)
- [`image\WebPPictureImportRGB`](../../docs/core_catalog/bindings/image.lm2#L76206)
- [`image\WebPPictureImportRGBA`](../../docs/core_catalog/bindings/image.lm2#L76218)
- [`image\WebPPictureImportRGBX`](../../docs/core_catalog/bindings/image.lm2#L76230)
- [`image\WebPPictureInit`](../../docs/core_catalog/bindings/image.lm2#L77020)
- [`image\WebPPictureInitInternal`](../../docs/core_catalog/bindings/image.lm2#L75717)
- [`image\WebPPictureRescale`](../../docs/core_catalog/bindings/image.lm2#L75776)
- [`image\WebPPictureView`](../../docs/core_catalog/bindings/image.lm2#L75868)
- [`image\WebPValidateConfig`](../../docs/core_catalog/bindings/image.lm2#L76670)
- [`image\lodepng_compress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L79063)
- [`image\lodepng_decompress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L79073)
- [`image\lodepng_encoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L79078)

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

- [`image\WebPAnimEncoderAdd`](../../docs/core_catalog/bindings/image.lm2#L76258)
- [`image\WebPAnimEncoderAssemble`](../../docs/core_catalog/bindings/image.lm2#L76801)
- [`image\WebPAnimEncoderDelete`](../../docs/core_catalog/bindings/image.lm2#L76785)
- [`image\WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L75964)
- [`image\WebPAnimEncoderGetChunk`](../../docs/core_catalog/bindings/image.lm2#L76002)
- [`image\WebPAnimEncoderGetError`](../../docs/core_catalog/bindings/image.lm2#L76790)
- [`image\WebPAnimEncoderNew`](../../docs/core_catalog/bindings/image.lm2#L75657)
- [`image\WebPAnimEncoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L75671)
- [`image\WebPAnimEncoderSetChunk`](../../docs/core_catalog/bindings/image.lm2#L76028)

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

- [`image\WebPEncode`](../../docs/core_catalog/bindings/image.lm2#L76686)
- [`image\WebPEncodeBGR`](../../docs/core_catalog/bindings/image.lm2#L75792)
- [`image\WebPEncodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L75807)
- [`image\WebPEncodeLosslessBGR`](../../docs/core_catalog/bindings/image.lm2#L75883)
- [`image\WebPEncodeLosslessBGRA`](../../docs/core_catalog/bindings/image.lm2#L75897)
- [`image\WebPEncodeLosslessRGB`](../../docs/core_catalog/bindings/image.lm2#L75911)
- [`image\WebPEncodeLosslessRGBA`](../../docs/core_catalog/bindings/image.lm2#L75925)
- [`image\WebPEncodeRGB`](../../docs/core_catalog/bindings/image.lm2#L75822)
- [`image\WebPEncodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L75837)
- [`image\WebPGetEncoderVersion`](../../docs/core_catalog/bindings/image.lm2#L77155)
- [`image\lodepng_encode`](../../docs/core_catalog/bindings/image.lm2#L78647)
- [`image\lodepng_encode24`](../../docs/core_catalog/bindings/image.lm2#L78626)
- [`image\lodepng_encode24_file`](../../docs/core_catalog/bindings/image.lm2#L78734)
- [`image\lodepng_encode32`](../../docs/core_catalog/bindings/image.lm2#L78631)
- [`image\lodepng_encode32_file`](../../docs/core_catalog/bindings/image.lm2#L78739)
- [`image\lodepng_encode_file`](../../docs/core_catalog/bindings/image.lm2#L78720)
- [`image\lodepng_encode_memory`](../../docs/core_catalog/bindings/image.lm2#L78516)
- [`image\lodepng_zlib_compress`](../../docs/core_catalog/bindings/image.lm2#L78557)
- [`image\lodepng_zlib_decompress`](../../docs/core_catalog/bindings/image.lm2#L78562)
- [`image\qoi_encode`](../../docs/core_catalog/bindings/image.lm2#L80630)
- [`image\spng_encode_chunks`](../../docs/core_catalog/bindings/image.lm2#L74733)
- [`image\spng_encode_image`](../../docs/core_catalog/bindings/image.lm2#L74601)
- [`image\spng_encode_row`](../../docs/core_catalog/bindings/image.lm2#L74574)
- [`image\spng_encode_scanline`](../../docs/core_catalog/bindings/image.lm2#L74586)
- [`image\stb_compress_bc4_block`](../../docs/core_catalog/bindings/image.lm2#L85202)
- [`image\stb_compress_bc5_block`](../../docs/core_catalog/bindings/image.lm2#L85213)
- [`image\stb_compress_dxt_block`](../../docs/core_catalog/bindings/image.lm2#L84793)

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

- [`image\SaveBMP`](../../docs/core_catalog/bindings/image.lm2#L82379) — Сохранить поверхность в файл BMP.
- [`image\SaveBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L81929) — Сохранить поверхность в формате BMP в поток SDL с поддержкой перемещения позиции.
- [`image\SavePNG`](../../docs/core_catalog/bindings/image.lm2#L82384) — Сохранить поверхность в файл PNG.
- [`image\SavePNG_IO`](../../docs/core_catalog/bindings/image.lm2#L81934) — Сохранить поверхность в формате PNG в поток SDL с поддержкой перемещения позиции.
- [`image\WriteSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L81756) — Записать один пиксель поверхности.
- [`image\WriteSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L81739) — Записать один пиксель поверхности.
- [`image\WebPMemoryWrite`](../../docs/core_catalog/bindings/image.lm2#L76410)
- [`image\WebPMemoryWriterClear`](../../docs/core_catalog/bindings/image.lm2#L77102)
- [`image\cp_default_save_atlas`](../../docs/core_catalog/bindings/image.lm2#L2513)
- [`image\cp_save_png`](../../docs/core_catalog/bindings/image.lm2#L2540)
- [`image\cp_save_png_to_memory`](../../docs/core_catalog/bindings/image.lm2#L2575)
- [`image\lodepng_save_file`](../../docs/core_catalog/bindings/image.lm2#L78764)
- [`image\qoi_write`](../../docs/core_catalog/bindings/image.lm2#L80642)
- [`image\stbi_flip_vertically_on_write`](../../docs/core_catalog/bindings/image.lm2#L83678)
- [`image\stbi_write_bmp`](../../docs/core_catalog/bindings/image.lm2#L84303)
- [`image\stbi_write_bmp_strided`](../../docs/core_catalog/bindings/image.lm2#L84256)
- [`image\stbi_write_bmp_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L83854)
- [`image\stbi_write_bmp_to_func`](../../docs/core_catalog/bindings/image.lm2#L83792)
- [`image\stbi_write_hdr`](../../docs/core_catalog/bindings/image.lm2#L84308)
- [`image\stbi_write_hdr_strided`](../../docs/core_catalog/bindings/image.lm2#L84261)
- [`image\stbi_write_hdr_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L83859)
- [`image\stbi_write_hdr_to_func`](../../docs/core_catalog/bindings/image.lm2#L83797)
- [`image\stbi_write_jpg`](../../docs/core_catalog/bindings/image.lm2#L84329)
- [`image\stbi_write_jpg_strided`](../../docs/core_catalog/bindings/image.lm2#L84288)
- [`image\stbi_write_jpg_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L83820)
- [`image\stbi_write_jpg_to_func`](../../docs/core_catalog/bindings/image.lm2#L83837)
- [`image\stbi_write_png`](../../docs/core_catalog/bindings/image.lm2#L84266)
- [`image\stbi_write_png_to_func`](../../docs/core_catalog/bindings/image.lm2#L83864)
- [`image\stbi_write_tga`](../../docs/core_catalog/bindings/image.lm2#L84313)
- [`image\stbi_write_tga_strided`](../../docs/core_catalog/bindings/image.lm2#L84271)
- [`image\stbi_write_tga_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L83869)
- [`image\stbi_write_tga_to_func`](../../docs/core_catalog/bindings/image.lm2#L83802)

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

- [`image\WebPBlendAlpha`](../../docs/core_catalog/bindings/image.lm2#L76580)
- [`image\WebPCleanupTransparentArea`](../../docs/core_catalog/bindings/image.lm2#L77000)
- [`image\WebPPictureARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L76064)
- [`image\WebPPictureARGBToYUVADithered`](../../docs/core_catalog/bindings/image.lm2#L76089)
- [`image\WebPPictureDistortion`](../../docs/core_catalog/bindings/image.lm2#L76244)
- [`image\WebPPictureFree`](../../docs/core_catalog/bindings/image.lm2#L77010)
- [`image\WebPPictureHasTransparency`](../../docs/core_catalog/bindings/image.lm2#L77015)
- [`image\WebPPictureIsView`](../../docs/core_catalog/bindings/image.lm2#L77025)
- [`image\WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L77030)
- [`image\WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L77035)
- [`image\WebPPictureYUVAToARGB`](../../docs/core_catalog/bindings/image.lm2#L77040)
- [`image\WebPPlaneDistortion`](../../docs/core_catalog/bindings/image.lm2#L76501)

<a id="family-encoding-deflate"></a>
### Сжатие и коды Хаффмана

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `in`, `insize`, `settings` | Входные байты, их длина и настройки DEFLATE. |
| `out`, `outsize` | Адреса указателя на выходной буфер и его размера. |
| `frequencies`, `numcodes`, `lengths`, `maxbitlen` | Частоты символов, число кодов, выходные длины кодов и максимальная допустимая длина в битах. |

- [`image\lodepng_deflate`](../../docs/core_catalog/bindings/image.lm2#L78547)
- [`image\lodepng_huffman_code_lengths`](../../docs/core_catalog/bindings/image.lm2#L78676)

<a id="family-encoding-paths"></a>
### Подготовка имени файла

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `input` | Исходная строка wchar_t. |
| `buffer`, `bufferlen` | Выходной буфер UTF-8 и его ёмкость в байтах. |

- [`image\stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L85048)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
