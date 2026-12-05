# Операторы языка

[Каталог документов](catalog.ru.md)

Справочник операций Lingvamyxa (LMX), стандартных методов и адаптеров C-библиотек. Имена расположены по группам из документации проекта. Большие перечни разделены по библиотекам и исходным заголовкам.

- **[Базовые операторы](operators/basic.ru.md)** — выражения, присваивание, массивы, вызовы и управляющие формы.
- **[Системные операторы](operators/sys.ru.md)** — `sys\`: типы, память, имена, компиляция и сериализация.

В списках ниже — 33 256 записей C-каталога, 221 путь стандартных методов и 24 именованные матричные операции. Варианты семейств показаны отдельно под исходными именами.

## Содержание

- [Структуры, вызовы и обработка данных](#theme-core)
- [Математика, числа и вычисления](#theme-math)
- [Форматы, базы данных и хранение](#theme-data)
- [Графика, звук и интерфейс](#theme-media)
- [Сети и криптография](#theme-network)
- [Система, устройства и инструменты](#theme-system)
- [Использование C-адаптеров](#c-adapter-use)

<a id="theme-core"></a>
## Структуры, вызовы и обработка данных

### [Вызовы и композиция методов](operators/call.ru.md)

`call` · Операций: 36.

### [Структуры и граф](operators/graph.ru.md)

`graph` · Операций: 26.

### [Необязательные значения](operators/maybe.ru.md)

`maybe` · Операций: 10.

### [Сообщения](operators/message.ru.md)

`message` · Операций: 1.

### [Текстовые шаблоны](operators/pattern.ru.md)

`pattern` · Операций: 41.

### [Результаты и отказы](operators/result.ru.md)

`result` · Операций: 8.

### [Последовательности](operators/seq.ru.md)

`seq` · Операций: 541.

| Раздел | Операций |
| --- | ---: |
| [klib](operators/seq--base-klib.ru.md) | 149 |
| [stb](operators/seq--base-stb.ru.md) | 16 |
| [STC](operators/seq--base-stc.ru.md) | 140 |
| [Embedded Artistry libc](operators/seq--bundles-extra-ea-libc.ru.md) | 5 |
| [gb](operators/seq--bundles-extra-gb.ru.md) | 5 |
| [APR](operators/seq--platform-extra-apr.ru.md) | 47 |
| [APR-util](operators/seq--platform-extra-apr-util.ru.md) | 76 |
| [SDL3](operators/seq--platform-extra-sdl3.ru.md) | 25 |
| [netCDF](operators/seq--scientific-formats-netcdf.ru.md) | 9 |

### [Текст](operators/text.ru.md)

`text` · Операций: 294.

### [Регулярные выражения](operators/text-regex.ru.md)

`text\regex` · Операций: 241.

### [Поиск в тексте](operators/text-search.ru.md)

`text\search` · Операций: 18.

### [Unicode](operators/text-unicode.ru.md)

`text\unicode` · Операций: 125.

<a id="theme-math"></a>
## Математика, числа и вычисления

### [Астрономические вычисления](operators/astro.ru.md)

`astro` · Операций: 254.

### [Геометрия и координаты](operators/geo.ru.md)

`geo` · Операций: 212.

### [Пересечения и столкновения](operators/geo-collision.ru.md)

`geo\collision` · Операций: 119.

### [Разбиение геометрических фигур](operators/geo-tessellation.ru.md)

`geo\tessellation` · Операций: 11.

### [Математические операторы](operators/math.ru.md)

`math` · Операций: 225.

### [Фильтры](operators/math-filter.ru.md)

`math\filter` · Операций: 31.

### [Аппроксимация](operators/math-fit.ru.md)

`math\fit` · Операций: 26.

### [Численное интегрирование](operators/math-integrate.ru.md)

`math\integrate` · Операций: 367.

### [Линейная алгебра](operators/math-linear.ru.md)

`math\linear` · Операций: 2474.

| Раздел | Операций |
| --- | ---: |
| [linmath](operators/math-linear--base-linmath.ru.md) | 64 |
| [cglm — cglm/aabb2d.h … cglm/call/clipspace/persp_lh_no.h](operators/math-linear--extras-cglm--01.ru.md) | 240 |
| [cglm — cglm/call/clipspace/persp_lh_zo.h … cglm/call/mat2.h](operators/math-linear--extras-cglm--02.ru.md) | 246 |
| [cglm — cglm/call/mat2x3.h … cglm/call/vec2.h](operators/math-linear--extras-cglm--03.ru.md) | 203 |
| [cglm — cglm/call/vec3.h … cglm/clipspace/persp_lh_zo.h](operators/math-linear--extras-cglm--04.ru.md) | 247 |
| [cglm — cglm/clipspace/persp_rh_no.h … cglm/ivec4.h](operators/math-linear--extras-cglm--05.ru.md) | 250 |
| [cglm — cglm/mat2.h … cglm/struct/clipspace/ortho_lh_no.h](operators/math-linear--extras-cglm--06.ru.md) | 248 |
| [cglm — cglm/struct/clipspace/ortho_lh_zo.h … cglm/struct/ivec3.h](operators/math-linear--extras-cglm--07.ru.md) | 224 |
| [cglm — cglm/struct/ivec4.h … cglm/struct/vec2-ext.h](operators/math-linear--extras-cglm--08.ru.md) | 211 |
| [cglm — cglm/struct/vec2.h … cglm/util.h](operators/math-linear--extras-cglm--09.ru.md) | 230 |
| [cglm — cglm/vec2-ext.h … cglm/vec4.h](operators/math-linear--extras-cglm--10.ru.md) | 234 |
| [libfixmatrix](operators/math-linear--numeric-extra-libfixmatrix.ru.md) | 53 |

### [Дифференциальные уравнения](operators/math-ode.ru.md)

`math\ode` · Операций: 7.

### [Оптимизация](operators/math-optimize.ru.md)

`math\optimize` · Операций: 5.

### [Сплайны](operators/math-spline.ru.md)

`math\spline` · Операций: 89.

### [Преобразования сигналов](operators/math-transform.ru.md)

`math\transform` · Операций: 131.

### [Машинное обучение](operators/ml.ru.md)

`ml` · Операций: 398.

### [Векторные представления](operators/ml-embedding.ru.md)

`ml\embedding` · Операций: 2.

### [Операции NNabla](operators/ml-nnabla.ru.md)

`ml\nnabla` · Операций: 213.

### [Целые произвольной точности](operators/number-bigint.ru.md)

`number\bigint` · Операций: 284.

### [Десятичная арифметика](operators/number-decimal.ru.md)

`number\decimal` · Операций: 618.

| Раздел | Операций |
| --- | ---: |
| [decnumber — decnumber/decContext.h … decnumber/decQuad.h](operators/number-decimal--base-decnumber--01.ru.md) | 241 |
| [decnumber — decnumber/decSingle.h … decnumber/decimal64.h](operators/number-decimal--base-decnumber--02.ru.md) | 39 |
| [mpdecimal — mpdecimal/libmpdec/mpdecimal.h.in: mpd_abs … mpd_qsqrt](operators/number-decimal--base-mpdecimal--01.ru.md) | 250 |
| [mpdecimal — mpdecimal/libmpdec/mpdecimal.h.in: mpd_qsset_i32 … mpd_zerocoeff](operators/number-decimal--base-mpdecimal--02.ru.md) | 88 |

### [Арифметика с фиксированной точкой](operators/number-fixed.ru.md)

`number\fixed` · Операций: 48.

### [Числа с плавающей точкой](operators/number-float.ru.md)

`number\float` · Операций: 232.

### [Вещественная арифметика](operators/number-real.ru.md)

`number\real` · Операций: 206.

### [Орбиты](operators/orbit.ru.md)

`orbit` · Операций: 14.

### [Случайные числа](operators/random.ru.md)

`random` · Операций: 329.

### [Тензоры](operators/tensor.ru.md)

`tensor` · Операций: 154.

<a id="theme-data"></a>
## Форматы, базы данных и хранение

### [Архивы и сжатие](operators/archive.ru.md)

`archive` · Операций: 964.

| Раздел | Операций |
| --- | ---: |
| [Kuba ZIP](operators/archive--archives-kuba-zip.ru.md) | 43 |
| [LZMA SDK — lzma_sdk/C/7z.h … lzma_sdk/C/SwapBytes.h](operators/archive--archives-lzma-sdk--01.ru.md) | 229 |
| [LZMA SDK — lzma_sdk/C/Threads.h … lzma_sdk/C/XzEnc.h](operators/archive--archives-lzma-sdk--02.ru.md) | 77 |
| [zstd](operators/archive--archives-zstd.ru.md) | 186 |
| [zlib](operators/archive--base-zlib.ru.md) | 96 |
| [heatshrink](operators/archive--storage-extra-heatshrink.ru.md) | 12 |
| [lz4](operators/archive--systems-lz4.ru.md) | 113 |
| [microtar](operators/archive--systems-microtar.ru.md) | 14 |
| [miniz](operators/archive--systems-miniz.ru.md) | 134 |
| [minizip](operators/archive--xlsxio-minizip.ru.md) | 60 |

### [Хранилища данных](operators/db.ru.md)

`db` · Операций: 45.

### [Документные базы данных](operators/db-document.ru.md)

`db\document` · Операций: 936.

| Раздел | Операций |
| --- | ---: |
| [MongoDB C Driver — mongo_c_driver/src/libbson/src/bson/bson-bcon.h … mongo_c_driver/src/libmongoc/src/mongoc/mongoc-bulk-operation.h](operators/db-document--databases-mongo-c-driver--01.ru.md) | 250 |
| [MongoDB C Driver — mongo_c_driver/src/libmongoc/src/mongoc/mongoc-bulkwrite.h … mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h](operators/db-document--databases-mongo-c-driver--02.ru.md) | 231 |
| [MongoDB C Driver — mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client.h … mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-concern.h](operators/db-document--databases-mongo-c-driver--03.ru.md) | 239 |
| [MongoDB C Driver — mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h … mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h](operators/db-document--databases-mongo-c-driver--04.ru.md) | 216 |

### [Базы данных во flash-памяти](operators/db-flash.ru.md)

`db\flash` · Операций: 32.

### [Redis](operators/db-redis.ru.md)

`db\redis` · Операций: 305.

### [SQL](operators/db-sql.ru.md)

`db\sql` · Операций: 592.

| Раздел | Операций |
| --- | ---: |
| [SQLite — sqlite3/sqlite3.h: sqlite3_activate_cerod … sqlite3_strnicmp](operators/db-sql--base-sqlite3--01.ru.md) | 250 |
| [SQLite — sqlite3/sqlite3.h: sqlite3_system_errno … sqlite3session_table_filter](operators/db-sql--base-sqlite3--02.ru.md) | 117 |
| [APR-util](operators/db-sql--platform-extra-apr-util.ru.md) | 32 |
| [postgresql-libpq](operators/db-sql--postgresql-postgresql-libpq.ru.md) | 193 |

### [Векторный поиск в SQL](operators/db-sql-vector.ru.md)

`db\sql\vector` · Операций: 3.

### [Бинарные форматы данных](operators/document-binary.ru.md)

`document\binary` · Операций: 1170.

| Раздел | Операций |
| --- | ---: |
| [cmp](operators/document-binary--archives-cmp.ru.md) | 170 |
| [mpack — mpack/src/mpack/mpack-common.h … mpack/src/mpack/mpack-expect.h](operators/document-binary--archives-mpack--01.ru.md) | 171 |
| [mpack — mpack/src/mpack/mpack-node.h … mpack/src/mpack/mpack-writer.h](operators/document-binary--archives-mpack--02.ru.md) | 229 |
| [nanopb](operators/document-binary--archives-nanopb.ru.md) | 39 |
| [APR](operators/document-binary--platform-extra-apr.ru.md) | 24 |
| [APR-util](operators/document-binary--platform-extra-apr-util.ru.md) | 6 |
| [SDL3](operators/document-binary--platform-extra-sdl3.ru.md) | 4 |
| [qcbor — qcbor/inc/qcbor/UsefulBuf.h … qcbor/inc/qcbor/qcbor_decode.h](operators/document-binary--storage-extra-qcbor--01.ru.md) | 107 |
| [qcbor — qcbor/inc/qcbor/qcbor_encode.h: QCBOREncode_AddB64Text … QCBOREncode_Tell](operators/document-binary--storage-extra-qcbor--02.ru.md) | 200 |
| [qcbor — qcbor/inc/qcbor/qcbor_spiffy_decode.h: QCBORDecode_EnterArray … QCBORDecode_Rewind](operators/document-binary--storage-extra-qcbor--03.ru.md) | 130 |
| [tinycbor](operators/document-binary--storage-extra-tinycbor.ru.md) | 90 |

### [BSON](operators/document-bson.ru.md)

`document\bson` · Операций: 322.

### [Конфигурационные форматы](operators/document-config.ru.md)

`document\config` · Операций: 96.

### [HDF5](operators/document-hdf5.ru.md)

`document\hdf5` · Операций: 1016.

| Раздел | Операций |
| --- | ---: |
| [HDF5 — hdf5/hl/src/H5DOpublic.h … hdf5/src/H5FDcore.h](operators/document-hdf5--scientific-formats-hdf5--01.ru.md) | 223 |
| [HDF5 — hdf5/src/H5FDdevelop.h … hdf5/src/H5Mpublic.h](operators/document-hdf5--scientific-formats-hdf5--02.ru.md) | 231 |
| [HDF5 — hdf5/src/H5Opublic.h … hdf5/src/H5PLpublic.h](operators/document-hdf5--scientific-formats-hdf5--03.ru.md) | 58 |
| [HDF5 — hdf5/src/H5Ppublic.h: H5Padd_merge_committed_dtype_path … H5Punregister](operators/document-hdf5--scientific-formats-hdf5--04.ru.md) | 227 |
| [HDF5 — hdf5/src/H5Rpublic.h … hdf5/src/H5VLnative.h](operators/document-hdf5--scientific-formats-hdf5--05.ru.md) | 247 |
| [HDF5 — hdf5/src/H5VLpublic.h … hdf5/src/H5public.h](operators/document-hdf5--scientific-formats-hdf5--06.ru.md) | 30 |

### [JSON](operators/document-json.ru.md)

`document\json` · Операций: 214.

### [Картографические данные](operators/document-map.ru.md)

`document\map` · Операций: 9.

### [Разметка документов](operators/document-markup.ru.md)

`document\markup` · Операций: 123.

### [Файлы матриц](operators/document-matrix.ru.md)

`document\matrix` · Операций: 65.

### [netCDF](operators/document-netcdf.ru.md)

`document\netcdf` · Операций: 1407.

| Раздел | Операций |
| --- | ---: |
| [netCDF — netcdf.h: nc__create … nc_put_vara](operators/document-netcdf--scientific-formats-netcdf--01.ru.md) | 250 |
| [netCDF — netcdf.h: nc_put_vara_double … ncvarrename](operators/document-netcdf--scientific-formats-netcdf--02.ru.md) | 101 |
| [netCDF — netcdf_aux.h … netcdf_vutils.h](operators/document-netcdf--scientific-formats-netcdf--03.ru.md) | 132 |
| [PnetCDF — pnetcdf.h.in: cdl_hdr_close … ncmpi_get_varn_ulonglong_all](operators/document-netcdf--scientific-formats-pnetcdf--01.ru.md) | 250 |
| [PnetCDF — pnetcdf.h.in: ncmpi_get_varn_ushort … ncmpi_mget_var1_uchar_all](operators/document-netcdf--scientific-formats-pnetcdf--02.ru.md) | 250 |
| [PnetCDF — pnetcdf.h.in: ncmpi_mget_var1_uint … ncmpi_put_att_ubyte](operators/document-netcdf--scientific-formats-pnetcdf--03.ru.md) | 250 |
| [PnetCDF — pnetcdf.h.in: ncmpi_put_att_uchar … ncmpi_wait_all](operators/document-netcdf--scientific-formats-pnetcdf--04.ru.md) | 174 |

### [PDF](operators/document-pdf.ru.md)

`document\pdf` · Операций: 247.

### [Схемы данных](operators/document-schema.ru.md)

`document\schema` · Операций: 99.

### [Электронные таблицы](operators/document-sheet.ru.md)

`document\sheet` · Операций: 67.

### [Табличные данные](operators/document-table.ru.md)

`document\table` · Операций: 19.

### [XML](operators/document-xml.ru.md)

`document\xml` · Операций: 1073.

| Раздел | Операций |
| --- | ---: |
| [APR-util](operators/document-xml--platform-extra-apr-util.ru.md) | 12 |
| [libxml2 — libxml/SAX2.h … libxml/nanohttp.h](operators/document-xml--scientific-formats-libxml2--01.ru.md) | 220 |
| [libxml2 — libxml/parser.h … libxml/threads.h](operators/document-xml--scientific-formats-libxml2--02.ru.md) | 223 |
| [libxml2 — libxml/tree.h … libxml/uri.h](operators/document-xml--scientific-formats-libxml2--03.ru.md) | 188 |
| [libxml2 — libxml/valid.h … libxml/xmlmodule.h](operators/document-xml--scientific-formats-libxml2--04.ru.md) | 202 |
| [libxml2 — libxml/xmlreader.h … libxml/xpointer.h](operators/document-xml--scientific-formats-libxml2--05.ru.md) | 228 |

### [XPath](operators/document-xpath.ru.md)

`document\xpath` · Операций: 158.

### [Хеширование](operators/hash.ru.md)

`hash` · Операций: 173.

<a id="theme-media"></a>
## Графика, звук и интерфейс

### [Звук](operators/audio.ru.md)

`audio` · Операций: 1275.

| Раздел | Операций |
| --- | ---: |
| [cute_sound](operators/audio--bundles-extra-cute-sound.ru.md) | 54 |
| [TinySoundFont](operators/audio--media-TinySoundFont.ru.md) | 51 |
| [dr_flac](operators/audio--media-dr-flac.ru.md) | 31 |
| [dr_mp3](operators/audio--media-dr-mp3.ru.md) | 29 |
| [dr_wav](operators/audio--media-dr-wav.ru.md) | 94 |
| [jo_mp1](operators/audio--media-jo-mp1.ru.md) | 1 |
| [miniaudio — miniaudio/miniaudio.h: ma_aligned_free … ma_device_uninit](operators/audio--media-miniaudio--01.ru.md) | 250 |
| [miniaudio — miniaudio/miniaudio.h: ma_duplex_rb_init … ma_noise_set_type](operators/audio--media-miniaudio--02.ru.md) | 250 |
| [miniaudio — miniaudio/miniaudio.h: ma_noise_uninit … ma_sound_group_get_directional_attenuation_factor](operators/audio--media-miniaudio--03.ru.md) | 250 |
| [miniaudio — miniaudio/miniaudio.h: ma_sound_group_get_doppler_factor … ma_waveform_uninit](operators/audio--media-miniaudio--04.ru.md) | 184 |
| [minimp3](operators/audio--media-minimp3.ru.md) | 23 |
| [SDL3](operators/audio--platform-extra-sdl3.ru.md) | 58 |

### [Обработка сигналов](operators/audio-dsp.ru.md)

`audio\dsp` · Операций: 2390.

| Раздел | Операций |
| --- | ---: |
| [liquid-dsp — liquid.h: agc_crcf_copy … cpfskmod_create](operators/audio-dsp--acoustic-liquid-dsp--01.ru.md) | 250 |
| [liquid-dsp — liquid.h: cpfskmod_create_gmsk … fft_run](operators/audio-dsp--acoustic-liquid-dsp--02.ru.md) | 250 |
| [liquid-dsp — liquid.h: fft_shift … firpfb_crcf_create_default](operators/audio-dsp--acoustic-liquid-dsp--03.ru.md) | 250 |
| [liquid-dsp — liquid.h: firpfb_crcf_create_drnyquist … iirdecim_rrrf_execute](operators/audio-dsp--acoustic-liquid-dsp--04.ru.md) | 250 |
| [liquid-dsp — liquid.h: iirdecim_rrrf_execute_block … liquid_logger_close_file](operators/audio-dsp--acoustic-liquid-dsp--05.ru.md) | 250 |
| [liquid-dsp — liquid.h: liquid_logger_create … msequence_advance](operators/audio-dsp--acoustic-liquid-dsp--06.ru.md) | 250 |
| [liquid-dsp — liquid.h: msequence_copy … polyf_expandroots](operators/audio-dsp--acoustic-liquid-dsp--07.ru.md) | 250 |
| [liquid-dsp — liquid.h: polyf_expandroots2 … resamp_rrrf_print](operators/audio-dsp--acoustic-liquid-dsp--08.ru.md) | 250 |
| [liquid-dsp — liquid.h: resamp_rrrf_reset … symsync_crcf_get_tau](operators/audio-dsp--acoustic-liquid-dsp--09.ru.md) | 250 |
| [liquid-dsp — liquid.h: symsync_crcf_is_locked … windowf_write](operators/audio-dsp--acoustic-liquid-dsp--10.ru.md) | 140 |

### [Передача данных через звук](operators/audio-modem.ru.md)

`audio\modem` · Операций: 82.

### [CSS](operators/document-css.ru.md)

`document\css` · Операций: 162.

### [DOM](operators/document-dom.ru.md)

`document\dom` · Операций: 790.

| Раздел | Операций |
| --- | ---: |
| [libdom — dom/core/attr.h … libdom/bindings/xml/xmlparser.h](operators/document-dom--netsurf-extra-libdom--01.ru.md) | 242 |
| [libdom — dom/html/html_area_element.h … dom/html/html_legend_element.h](operators/document-dom--netsurf-extra-libdom--02.ru.md) | 249 |
| [libdom — dom/html/html_li_element.h … dom/html/html_tablecol_element.h](operators/document-dom--netsurf-extra-libdom--03.ru.md) | 243 |
| [libdom — dom/html/html_tablerow_element.h … dom/walk.h](operators/document-dom--netsurf-extra-libdom--04.ru.md) | 56 |

### [HTML](operators/document-html.ru.md)

`document\html` · Операций: 70.

### [Изображения](operators/image.ru.md)

`image` · Операций: 655.

| Раздел | Операций |
| --- | ---: |
| [stb](operators/image--base-stb.ru.md) | 180 |
| [cute_png](operators/image--bundles-extra-cute-png.ru.md) | 16 |
| [gifdec](operators/image--graphics-gifdec.ru.md) | 6 |
| [libspng](operators/image--graphics-libspng.ru.md) | 64 |
| [lodepng](operators/image--graphics-lodepng.ru.md) | 76 |
| [msf_gif](operators/image--graphics-msf-gif.ru.md) | 7 |
| [nanojpeg](operators/image--graphics-nanojpeg.ru.md) | 8 |
| [olive](operators/image--graphics-olive.ru.md) | 23 |
| [qoi](operators/image--graphics-qoi.ru.md) | 4 |
| [tjpgdec](operators/image--graphics-tjpgdec.ru.md) | 2 |
| [tpng](operators/image--graphics-tpng.ru.md) | 1 |
| [jo_gif](operators/image--media-jo-gif.ru.md) | 3 |
| [libwebp](operators/image--media-libwebp.ru.md) | 148 |
| [libnsbmp](operators/image--netsurf-extra-libnsbmp.ru.md) | 9 |
| [libnsgif](operators/image--netsurf-extra-libnsgif.ru.md) | 14 |
| [SDL3](operators/image--platform-extra-sdl3.ru.md) | 94 |

### [Штрихкоды](operators/image-barcode.ru.md)

`image\barcode` · Операций: 81.

### [Захват изображений](operators/image-capture.ru.md)

`image\capture` · Операций: 15.

### [QR-коды](operators/image-code.ru.md)

`image\code` · Операций: 24.

### [Графика и GPU](operators/image-gpu.ru.md)

`image\gpu` · Операций: 4018.

| Раздел | Операций |
| --- | ---: |
| [Sokol — lmx_sokol_backend.h … sokol/sokol_log.h](operators/image-gpu--graphics-sokol--01.ru.md) | 244 |
| [Sokol — sokol/sokol_time.h … sokol/util/sokol_shape.h](operators/image-gpu--graphics-sokol--02.ru.md) | 204 |
| [SDL3 — SDL3/SDL_blendmode.h … SDL3/SDL_egl.h](operators/image-gpu--platform-extra-sdl3--01.ru.md) | 158 |
| [SDL3 — SDL3/SDL_gpu.h … SDL3/SDL_metal.h](operators/image-gpu--platform-extra-sdl3--02.ru.md) | 100 |
| [SDL3 — SDL3/SDL_opengl.h: glAccum … glMultiTexCoord2i](operators/image-gpu--platform-extra-sdl3--03.ru.md) | 250 |
| [SDL3 — SDL3/SDL_opengl.h: glMultiTexCoord2iARB … glViewport](operators/image-gpu--platform-extra-sdl3--04.ru.md) | 204 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glAccumxOES … glConvolutionParameterxOES](operators/image-gpu--platform-extra-sdl3--05.ru.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glConvolutionParameterxvOES … glFragmentLightModelfSGIX](operators/image-gpu--platform-extra-sdl3--06.ru.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glFragmentLightModelfvSGIX … glGetPathColorGenfvNV](operators/image-gpu--platform-extra-sdl3--07.ru.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glGetPathColorGenivNV … glIglooInterfaceSGIX](operators/image-gpu--platform-extra-sdl3--08.ru.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glImageTransformParameterfHP … glMultiTexParameterivEXT](operators/image-gpu--platform-extra-sdl3--09.ru.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glMultiTexRenderbufferEXT … glProgramUniform2i64vNV](operators/image-gpu--platform-extra-sdl3--10.ru.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glProgramUniform2iEXT … glSignalSemaphoreui64NVX](operators/image-gpu--platform-extra-sdl3--11.ru.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glSignalVkFenceNV … glUniform2ui64vARB](operators/image-gpu--platform-extra-sdl3--12.ru.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glUniform2ui64vNV … glVertexAttrib4fvARB](operators/image-gpu--platform-extra-sdl3--13.ru.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glVertexAttrib4fvNV … glWindowPos3iv](operators/image-gpu--platform-extra-sdl3--14.ru.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glWindowPos3ivARB … glWriteMaskEXT](operators/image-gpu--platform-extra-sdl3--15.ru.md) | 18 |
| [SDL3 — SDL3/SDL_opengles2_gl2ext.h: glActiveShaderProgramEXT … glWaitSyncAPPLE](operators/image-gpu--platform-extra-sdl3--16.ru.md) | 231 |
| [SDL3 — SDL3/SDL_render.h … SDL3/SDL_vulkan.h](operators/image-gpu--platform-extra-sdl3--17.ru.md) | 109 |

### [Изображения в HDF5](operators/image-hdf5.ru.md)

`image\hdf5` · Операций: 12.

### [Графические сцены](operators/image-scene.ru.md)

`image\scene` · Операций: 42.

### [Спрайты](operators/image-sprite.ru.md)

`image\sprite` · Операций: 16.

### [SVG](operators/image-svg.ru.md)

`image\svg` · Операций: 3.

### [TIFF](operators/image-tiff.ru.md)

`image\tiff` · Операций: 194.

### [Шрифты](operators/text-font.ru.md)

`text\font` · Операций: 64.

### [Пользовательский интерфейс](operators/ui.ru.md)

`ui` · Операций: 702.

| Раздел | Операций |
| --- | ---: |
| [tinyfiledialogs](operators/ui--extras-tinyfiledialogs.ru.md) | 24 |
| [microui](operators/ui--graphics-microui.ru.md) | 63 |
| [Nuklear — nuklear/nuklear.h: nk__begin … nk_input_motion](operators/ui--graphics-nuklear--01.ru.md) | 250 |
| [Nuklear — nuklear/nuklear.h: nk_input_mouse_clicked … nk_tooltipfv](operators/ui--graphics-nuklear--02.ru.md) | 250 |
| [Nuklear — nuklear/nuklear.h: nk_tooltipfv_offset … nk_window_show_if](operators/ui--graphics-nuklear--03.ru.md) | 67 |
| [SDL3](operators/ui--platform-extra-sdl3.ru.md) | 48 |

### [Окна](operators/ui-window.ru.md)

`ui\window` · Операций: 114.

### [Видео](operators/video.ru.md)

`video` · Операций: 251.

<a id="theme-network"></a>
## Сети и криптография

### [Криптография](operators/crypto.ru.md)

`crypto` · Операций: 1610.

| Раздел | Операций |
| --- | ---: |
| [libsodium — sodium/core.h … sodium/crypto_generichash.h](operators/crypto--base-libsodium--01.ru.md) | 248 |
| [libsodium — sodium/crypto_generichash_blake2b.h … sodium/crypto_pwhash_scryptsalsa208sha256.h](operators/crypto--base-libsodium--02.ru.md) | 247 |
| [libsodium — sodium/crypto_scalarmult.h … sodium/utils.h](operators/crypto--base-libsodium--03.ru.md) | 245 |
| [Mbed TLS — mbedtls/aes.h … mbedtls/dhm.h](operators/crypto--base-mbedtls--01.ru.md) | 245 |
| [Mbed TLS — mbedtls/ecdh.h … mbedtls/pk.h](operators/crypto--base-mbedtls--02.ru.md) | 249 |
| [Mbed TLS — mbedtls/pkcs12.h … psa/crypto_compat.h](operators/crypto--base-mbedtls--03.ru.md) | 244 |
| [Mbed TLS — psa/crypto_extra.h … psa/crypto_values.h](operators/crypto--base-mbedtls--04.ru.md) | 52 |
| [APR-util](operators/crypto--platform-extra-apr-util.ru.md) | 21 |
| [monocypher](operators/crypto--systems-monocypher.ru.md) | 59 |

### [Сертификаты](operators/crypto-certificate.ru.md)

`crypto\certificate` · Операций: 77.

### [Сетевые операции](operators/net.ru.md)

`net` · Операций: 868.

| Раздел | Операций |
| --- | ---: |
| [curl](operators/net--base-curl.ru.md) | 156 |
| [Mbed TLS](operators/net--base-mbedtls.ru.md) | 13 |
| [cute_net](operators/net--bundles-extra-cute-net.ru.md) | 42 |
| [lwIP — lwip/acd.h … lwip/nd6.h](operators/net--control-extra-lwip--01.ru.md) | 250 |
| [lwIP — lwip/netbuf.h … lwip/timeouts.h](operators/net--control-extra-lwip--02.ru.md) | 235 |
| [lwIP — lwip/udp.h: udp_bind … udp_sendto_if_src_chksum](operators/net--control-extra-lwip--03.ru.md) | 20 |
| [APR](operators/net--platform-extra-apr.ru.md) | 44 |
| [APR-util](operators/net--platform-extra-apr-util.ru.md) | 4 |
| [dyad](operators/net--systems-dyad.ru.md) | 29 |
| [enet](operators/net--systems-enet.ru.md) | 75 |

### [CAN](operators/net-can.ru.md)

`net\can` · Операций: 26.

### [Обнаружение сетевых служб](operators/net-discovery.ru.md)

`net\discovery` · Операций: 44.

### [DNS](operators/net-dns.ru.md)

`net\dns` · Операций: 139.

### [Сетевые события](operators/net-event.ru.md)

`net\event` · Операций: 479.

| Раздел | Операций |
| --- | ---: |
| [libevent — event2/buffer.h … event2/event.h](operators/net-event--network-extra-libevent--01.ru.md) | 250 |
| [libevent — event2/event_compat.h … event2/util.h](operators/net-event--network-extra-libevent--02.ru.md) | 211 |
| [APR](operators/net-event--platform-extra-apr.ru.md) | 18 |

### [HTTP](operators/net-http.ru.md)

`net\http` · Операций: 38.

### [Modbus](operators/net-modbus.ru.md)

`net\modbus` · Операций: 29.

### [MQTT](operators/net-mqtt.ru.md)

`net\mqtt` · Операций: 108.

### [SSH](operators/net-ssh.ru.md)

`net\ssh` · Операций: 138.

### [TLS](operators/net-tls.ru.md)

`net\tls` · Операций: 160.

<a id="theme-system"></a>
## Система, устройства и инструменты

### [Коды коррекции ошибок](operators/code-channel.ru.md)

`code\channel` · Операций: 42.

### [Генерация машинного кода](operators/code-jit.ru.md)

`code\jit` · Операций: 96.

### [Проверки программ](operators/code-test.ru.md)

`code\test` · Операций: 75.

### [Управление и регулирование](operators/control.ru.md)

`control` · Операций: 2.

### [Файлы и каталоги](operators/fs.ru.md)

`fs` · Операций: 264.

### [Ввод и вывод](operators/io.ru.md)

`io` · Операций: 59.

### [Устройства](operators/io-device.ru.md)

`io\device` · Операций: 23.

### [Устройства ввода](operators/io-input.ru.md)

`io\input` · Операций: 235.

### [Операционная система](operators/os.ru.md)

`os` · Операций: 316.

### [Память](operators/os-memory.ru.md)

`os\memory` · Операций: 158.

### [Пути файловой системы](operators/os-path.ru.md)

`os\path` · Операций: 42.

### [Потоки и синхронизация](operators/os-thread.ru.md)

`os\thread` · Операций: 327.

### [Время](operators/os-time.ru.md)

`os\time` · Операций: 35.

### [Датчики](operators/sensor.ru.md)

`sensor` · Операций: 70.

### [Терминал](operators/ui-terminal.ru.md)

`ui\terminal` · Операций: 156.

<a id="c-adapter-use"></a>
## Использование C-адаптеров

В C-группах приведены имена из каталога и нативные сигнатуры. Входы и результат LMX задаёт соседний адаптер. Библиотека используется с соответствующим native-профилем; владельцы буферов, ресурсов и callbacks сохраняются на требуемое время.

Примеры перенесены из справок адаптеров. Параметр request передаёт подготовленный CallRequest с нативными аргументами, описанными рядом с листингом. Прямые скалярные адаптеры принимают объявленные аргументы. Краткие справки из C-заголовков и описания нативных данных примеров сохранены в исходной формулировке.

[Контракты C-адаптеров](../docs/core_catalog/CATALOG_FORMAT.ru.md) · [Примеры и устройство request](../docs/core_catalog/help/FORMAT.md) · [Каталог стандартных методов](../docs/core_catalog/core/inventory.lmx)

[Каталог документов](catalog.ru.md)
