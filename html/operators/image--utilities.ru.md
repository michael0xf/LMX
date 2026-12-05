# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки cute_png, LibNSBMP, libspng, libwebp, LodePNG, NanoJPEG и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L92943) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2669) | Работа с PNG и распаковка DEFLATE. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L82815) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L87221) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L88885) | Декодирование baseline JPEG в буферы библиотеки. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L84154) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSBMP | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L82306) | Анализ BMP и ICO, выбор ближайшего размера значка и декодирование через предоставленные приложением обработчики растровых изображений. |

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

- [`image\hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L100896)
- [`image\hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L100897)
- [`image\hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L100899)
- [`image\hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L100900)
- [`image\hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L100898)

<a id="family-utilities-arithmetic"></a>
### Целочисленные вычисления и шум

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `value_to_be_divided`, `value_to_divide_by` | Делимое и делитель. Суффиксы floor/ceil/trunc выбирают направление округления частного и согласованный с ним остаток. |

- [`image\stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L101112)
- [`image\stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L101113)
- [`image\stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L101114)
- [`image\stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L101124)
- [`image\stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L101125)
- [`image\stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L101126)

<a id="example-capi_6da1feb467611d74"></a>
#### Пример: `image\stb_div_eucl`

Евклидово целочисленное деление с неотрицательным остатком.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\stb\prepared\stb_div_eucl(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `value_to_be_divided` | `-7` — Знаковое делимое. |
| `value_to_divide_by` | `3` — Положительный ненулевой делитель. |

В проверке примера ожидается: `-3`.

[Пример на LMX](../../docs/core_catalog/bindings/base_stb.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/base_stb.help.lmx#L70)

<a id="family-utilities-errors"></a>
### Сообщения об ошибках

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `err` | Код ошибки для spng_strerror. stbi_failure_reason не принимает аргументов и возвращает описание последнего отказа декодера. |

- [`image\spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L101104)
- [`image\stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L101144)

<a id="family-utilities-memory"></a>
### Память и завершение работы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `info` | Завершаемый контекст или описание изображения. |
| `p`, `ptr`, `img`, `retval_from_stbi_load` | Выделенная память для освобождения соответствующей библиотекой. |
| `size`, `sz`, `nelem` | Размер выделяемого блока или число элементов. |
| `file`, `line` | Место вызова для учёта выделений памяти. |

- [`image\WebPFree`](../../docs/core_catalog/bindings/image.lm2#L100791)
- [`image\WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L100819)
- [`image\bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L100873) — Завершить обработку BMP перед уничтожением объекта.
- [`image\cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L100877)
- [`image\cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L100878)
- [`image\ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L100903) — Завершить обработку ICO перед уничтожением объекта.
- [`image\lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L100967)
- [`image\lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L100981)
- [`image\njDone`](../../docs/core_catalog/bindings/image.lm2#L100994)
- [`image\spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L101042)
- [`image\stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L101116)
- [`image\stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L101119)
- [`image\stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L101120)
- [`image\stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L101121)
- [`image\stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L101122)
- [`image\stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L101123)
- [`image\stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L101148)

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

- [`image\bmp_create`](../../docs/core_catalog/bindings/image.lm2#L100870) — Инициализировать объект растрового изображения перед анализом.
- [`image\ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L100902) — Инициализировать объект значка перед анализом.
- [`image\lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L100930)
- [`image\lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L100941)
- [`image\lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L100969)
- [`image\lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L100970)
- [`image\lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L100980)
- [`image\lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L100983)
- [`image\njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L100995)
- [`image\njGetImage`](../../docs/core_catalog/bindings/image.lm2#L100996)
- [`image\njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L100998)
- [`image\njInit`](../../docs/core_catalog/bindings/image.lm2#L100999)
- [`image\spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L101043)
- [`image\spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L101044)
- [`image\spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L101063)
- [`image\spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L101064)
- [`image\spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L101065)
- [`image\spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L101066)
- [`image\spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L101068)
- [`image\spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L101069)
- [`image\spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L101070)
- [`image\spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L101082)
- [`image\spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L101088)
- [`image\spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L101089)
- [`image\spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L101090)
- [`image\spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L101091)
- [`image\spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L101093)
- [`image\spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L101094)
- [`image\spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L101095)
- [`image\spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L101096)
- [`image\spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L101105)
- [`image\stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L101106)
- [`image\stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L101107)
- [`image\stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L101108)

<a id="example-capi_ce856e10ad48ded1"></a>
#### Пример: `image\njGetWidth`

Чтение ширины 16 после успешного декодирования baseline JPEG 16 × 8.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\nanojpeg\prepared\njGetWidth(request := activeRequest)
```

Условия примера:

- Перед вызовом этого метода чтения без аргументов пример выполняет `njInit` и успешно декодирует полный baseline JPEG размером 16×8.
- Изолируйте глобальный декодер от параллельных вызовов декодирования и завершения. Освободите его буферы через `njDone`.

В проверке примера ожидается: `16`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx#L61)

<a id="family-utilities-source"></a>
### Сборка текста из включаемых фрагментов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `str`, `strs`, `count`, `filename` | Входной текст, массив фрагментов с их количеством или исходный файл. |
| `inject`, `path_to_includes`, `filename_for_line_directive` | Вставляемый текст, каталог включаемых файлов и имя исходника для директив строк. |
| `error` | Буфер сообщения об ошибке. |

- [`image\stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L101115)
- [`image\stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L101117)
- [`image\stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L101118)

<a id="family-utilities-info"></a>
### Формат изображения и выбор значка

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `filename`, `f`, `buffer`, `len`, `clbk`, `user` | Источник изображения: файл, ограниченный буфер или обработчики чтения с пользовательскими данными. |
| `x`, `y`, `comp` | Выходные ширина, высота и число каналов при чтении сведений об изображении. |
| `ico`, `width`, `height` | Контейнер значков и требуемый размер для выбора подходящего изображения. |

- [`image\ico_find`](../../docs/core_catalog/bindings/image.lm2#L100904) — Найти наиболее подходящий BMP в коллекции ICO.
- [`image\stbi_info`](../../docs/core_catalog/bindings/image.lm2#L101149)
- [`image\stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L101150)
- [`image\stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L101151)
- [`image\stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L101152)
- [`image\stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101153)
- [`image\stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L101154)
- [`image\stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L101155)
- [`image\stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101156)
- [`image\stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L101157)
- [`image\stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L101158)
- [`image\stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L101159)
- [`image\stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101160)
- [`image\stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L101161)
- [`image\stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L101162)
- [`image\stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L101163)
- [`image\stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101164)

<a id="example-capi_f7586062245cbde5"></a>
#### Пример: `image\ico_find`

Выбор точного размера 32 × 32 из разобранного ICO с изображениями 16 × 16 и 32 × 32.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\libnsbmp\prepared\ico_find(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx#L61) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx#L92)

<a id="family-utilities-keys"></a>
### Ключи строк

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `n` | Число, из которого строится строка test_<n>. Результат лежит в общей памяти функции и заменяется следующим вызовом. |

- [`image\strkey`](../../docs/core_catalog/bindings/image.lm2#L101280)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
