# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки cute_png, LibNSBMP, libspng, libwebp, LodePNG, NanoJPEG и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | Работа с PNG и распаковка DEFLATE. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_libspng.lm3) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | Декодирование baseline JPEG в буферы библиотеки. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_libwebp.lm3) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSBMP | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3) | Анализ BMP и ICO, выбор ближайшего размера значка и декодирование через предоставленные приложением обработчики растровых изображений. |

<a id="purpose-utilities"></a>
## Контексты, память и диагностика

Контексты хранят параметры и рабочую память декодеров. Здесь также находятся самостоятельные помощники из того же набора исходников: контейнеры, целочисленные вычисления, шум и синтез сигнала. Они разделены по назначению ниже.

<a id="family-utilities-wave"></a>
### Синтез звуковой волны

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `hex` | Состояние генератора волны. |
| `num_samples`, `output`, `freq` | Число выходных отсчётов, массив результата и частота в циклах на один отсчёт. |
| `reflect`, `peak_time`, `half_height`, `zero_wait` | Форма волны: отражение, положение пика, значение в конце полупериода и пауза на нуле. |
| `width`, `oversample`, `user_buffer` | Настройки рабочего фильтра и предоставленная приложением рабочая память. |

- [`image\hexwave_change`](../../docs/core_catalog/bindings/base_stb.lm3#L2468)
- [`image\hexwave_create`](../../docs/core_catalog/bindings/base_stb.lm3#L2484)
- [`image\hexwave_init`](../../docs/core_catalog/bindings/base_stb.lm3#L2515)
- [`image\hexwave_shutdown`](../../docs/core_catalog/bindings/base_stb.lm3#L2529)
- [`image\hexwave_generate_samples`](../../docs/core_catalog/bindings/base_stb.lm3#L2500)

<a id="family-utilities-arithmetic"></a>
### Целочисленные вычисления и шум

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `value_to_be_divided`, `value_to_divide_by` | Делимое и делитель. Суффиксы floor/ceil/trunc выбирают направление округления частного и согласованный с ним остаток. |

- [`image\stb_div_eucl`](../../docs/core_catalog/bindings/base_stb.lm3#L2624)
- [`image\stb_div_floor`](../../docs/core_catalog/bindings/base_stb.lm3#L2637)
- [`image\stb_div_trunc`](../../docs/core_catalog/bindings/base_stb.lm3#L2650)
- [`image\stb_mod_eucl`](../../docs/core_catalog/bindings/base_stb.lm3#L2790)
- [`image\stb_mod_floor`](../../docs/core_catalog/bindings/base_stb.lm3#L2803)
- [`image\stb_mod_trunc`](../../docs/core_catalog/bindings/base_stb.lm3#L2816)

<a id="example-capi_6da1feb467611d74"></a>
#### Пример: `image\stb_div_eucl`

Евклидово целочисленное деление с неотрицательным остатком.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_stb\capi_6da1feb467611d74(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `value_to_be_divided` | `-7` — Знаковое делимое. |
| `value_to_divide_by` | `3` — Положительный ненулевой делитель. |

В проверке примера ожидается: `-3`.

[Пример на LMX](../../docs/core_catalog/bindings/base_stb.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/base_stb.help.lmx#L69)

<a id="family-utilities-errors"></a>
### Сообщения об ошибках

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `err` | Код ошибки для spng_strerror. stbi_failure_reason не принимает аргументов и возвращает описание последнего отказа декодера. |

- [`image\spng_strerror`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1414)
- [`image\stbi_failure_reason`](../../docs/core_catalog/bindings/base_stb.lm3#L3408)

<a id="family-utilities-memory"></a>
### Память и завершение работы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `info` | Завершаемый контекст или описание изображения. |
| `p`, `ptr`, `img`, `retval_from_stbi_load` | Выделенная память для освобождения соответствующей библиотекой. |
| `size`, `sz`, `nelem` | Размер выделяемого блока или число элементов. |
| `file`, `line` | Место вызова для учёта выделений памяти. |

- [`image\WebPFree`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2351)
- [`image\WebPMalloc`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2701)
- [`image\bmp_finalise`](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3#L142) — Завершить обработку BMP перед уничтожением объекта.
- [`image\cp_free_indexed_png`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L194)
- [`image\cp_free_png`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L206)
- [`image\ico_finalise`](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3#L181) — Завершить обработку ICO перед уничтожением объекта.
- [`image\lodepng_info_cleanup`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1482)
- [`image\lodepng_state_cleanup`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1671)
- [`image\njDone`](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3#L94)
- [`image\spng_ctx_free`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L585)
- [`image\stb_include_free`](../../docs/core_catalog/bindings/base_stb.lm3#L2678)
- [`image\stb_leakcheck_calloc`](../../docs/core_catalog/bindings/base_stb.lm3#L2723)
- [`image\stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/base_stb.lm3#L2738)
- [`image\stb_leakcheck_free`](../../docs/core_catalog/bindings/base_stb.lm3#L2749)
- [`image\stb_leakcheck_malloc`](../../docs/core_catalog/bindings/base_stb.lm3#L2761)
- [`image\stb_leakcheck_realloc`](../../docs/core_catalog/bindings/base_stb.lm3#L2775)
- [`image\stbi_image_free`](../../docs/core_catalog/bindings/base_stb.lm3#L3455)

<a id="family-utilities-contexts"></a>
### Контексты и параметры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `lexer` | Действующий контекст PNG, изображения или сканирования текста. |
| `alloc`, `callbacks`, `rw_func`, `user` | Аллокатор, обработчики работы с изображением/потоком и пользовательские данные. |
| `in`, `insize`, `buf`, `len`, `file`, `input_stream`, `input_stream_end`, `store_length`, `string_store` | Входная память/поток и рабочее хранилище сканера. Передаваемые границы определяют доступный диапазон. |
| `option`, `flags`, `value`, `ancillary`, `critical`, `error` | Выбранная настройка, её значение и политика обработки ошибок частей PNG. |
| `w`, `h`, `width`, `height`, `ihdr`, `plte`, `profile`, `profile_size`, `row_info`, `info` | Размеры и описания изображения, палитры, профиля и текущей строки. |
| `name`, `loc`, `offs`, `size`, `where` | Имя, позиция и границы запрашиваемого или устанавливаемого элемента. |

- [`image\bmp_create`](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3#L104) — Инициализировать объект растрового изображения перед анализом.
- [`image\ico_collection_create`](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3#L168) — Инициализировать объект значка перед анализом.
- [`image\lodepng_clear_icc`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L953)
- [`image\lodepng_crc32`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1096)
- [`image\lodepng_info_init`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1507)
- [`image\lodepng_inspect`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1519)
- [`image\lodepng_set_icc`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1656)
- [`image\lodepng_state_init`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1696)
- [`image\njGetHeight`](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3#L105)
- [`image\njGetImage`](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3#L116)
- [`image\njGetWidth`](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3#L138)
- [`image\njInit`](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3#L149)
- [`image\spng_ctx_new`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L597)
- [`image\spng_ctx_new2`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L609)
- [`image\spng_get_ihdr`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L866)
- [`image\spng_get_image_limits`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L879)
- [`image\spng_get_offs`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L893)
- [`image\spng_get_option`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L906)
- [`image\spng_get_plte`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L933)
- [`image\spng_get_png_buffer`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L946)
- [`image\spng_get_row_info`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L960)
- [`image\spng_set_crc_action`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1120)
- [`image\spng_set_ihdr`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1199)
- [`image\spng_set_image_limits`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1212)
- [`image\spng_set_offs`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1226)
- [`image\spng_set_option`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1239)
- [`image\spng_set_plte`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1266)
- [`image\spng_set_png_buffer`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1279)
- [`image\spng_set_png_file`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1293)
- [`image\spng_set_png_stream`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1306)
- [`image\spng_version_string`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1426)
- [`image\stb_c_lexer_get_location`](../../docs/core_catalog/bindings/base_stb.lm3#L2541)
- [`image\stb_c_lexer_get_token`](../../docs/core_catalog/bindings/base_stb.lm3#L2555)
- [`image\stb_c_lexer_init`](../../docs/core_catalog/bindings/base_stb.lm3#L2567)

<a id="example-capi_ce856e10ad48ded1"></a>
#### Пример: `image\njGetWidth`

Чтение ширины 16 после успешного декодирования baseline JPEG 16 × 8.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_nanojpeg\capi_ce856e10ad48ded1(request := activeRequest)
```

Условия примера:

- Перед вызовом этого метода чтения без аргументов пример выполняет `njInit` и успешно декодирует полный baseline JPEG размером 16×8.
- Изолируйте глобальный декодер от параллельных вызовов декодирования и завершения. Освободите его буферы через `njDone`.

В проверке примера ожидается: `16`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx#L60)

<a id="family-utilities-source"></a>
### Сборка текста из включаемых фрагментов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `str`, `strs`, `count`, `filename` | Входной текст, массив фрагментов с их количеством или исходный файл. |
| `inject`, `path_to_includes`, `filename_for_line_directive` | Вставляемый текст, каталог включаемых файлов и имя исходника для директив строк. |
| `error` | Буфер сообщения об ошибке. |

- [`image\stb_include_file`](../../docs/core_catalog/bindings/base_stb.lm3#L2663)
- [`image\stb_include_string`](../../docs/core_catalog/bindings/base_stb.lm3#L2690)
- [`image\stb_include_strings`](../../docs/core_catalog/bindings/base_stb.lm3#L2706)

<a id="family-utilities-info"></a>
### Формат изображения и выбор значка

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `filename`, `f`, `buffer`, `len`, `clbk`, `user` | Источник изображения: файл, ограниченный буфер или обработчики чтения с пользовательскими данными. |
| `x`, `y`, `comp` | Выходные ширина, высота и число каналов при чтении сведений об изображении. |
| `ico`, `width`, `height` | Контейнер значков и требуемый размер для выбора подходящего изображения. |

- [`image\ico_find`](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3#L193) — Найти наиболее подходящий BMP в коллекции ICO.
- [`image\stbi_info`](../../docs/core_catalog/bindings/base_stb.lm3#L3467)
- [`image\stbi_info2`](../../docs/core_catalog/bindings/base_stb.lm3#L3482)
- [`image\stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/base_stb.lm3#L3494)
- [`image\stbi_info2_from_file`](../../docs/core_catalog/bindings/base_stb.lm3#L3507)
- [`image\stbi_info2_from_memory`](../../docs/core_catalog/bindings/base_stb.lm3#L3519)
- [`image\stbi_info_from_callbacks`](../../docs/core_catalog/bindings/base_stb.lm3#L3532)
- [`image\stbi_info_from_file`](../../docs/core_catalog/bindings/base_stb.lm3#L3548)
- [`image\stbi_info_from_memory`](../../docs/core_catalog/bindings/base_stb.lm3#L3563)
- [`image\stbi_is_16_bit`](../../docs/core_catalog/bindings/base_stb.lm3#L3579)
- [`image\stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/base_stb.lm3#L3591)
- [`image\stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/base_stb.lm3#L3604)
- [`image\stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/base_stb.lm3#L3616)
- [`image\stbi_is_hdr`](../../docs/core_catalog/bindings/base_stb.lm3#L3629)
- [`image\stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/base_stb.lm3#L3641)
- [`image\stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/base_stb.lm3#L3654)
- [`image\stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/base_stb.lm3#L3666)

<a id="example-capi_f7586062245cbde5"></a>
#### Пример: `image\ico_find`

Выбор точного размера 32 × 32 из разобранного ICO с изображениями 16 × 16 и 32 × 32.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libnsbmp\capi_f7586062245cbde5(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ico` | Живой `ico_collection`, инициализированный с корректными callback растровых изображений и успешно обработанный `ico_analyse` на полном ICO с двумя изображениями 16×16 и 32×32. |
| `width` | `32` — Требуемая ширина значка. |
| `height` | `32` — Требуемая высота значка. |

Условия примера:

- Возвращённый `bmp_image` заимствован у коллекции. Байты ICO и коллекция должны оставаться живыми; затем завершите работу коллекции.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx#L59) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx#L91)

<a id="family-utilities-keys"></a>
### Ключи строк

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `n` | Число, из которого строится строка test_<n>. Результат лежит в общей памяти функции и заменяется следующим вызовом. |

- [`image\strkey`](../../docs/core_catalog/bindings/base_stb.lm3#L6535)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
