# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки cute_png, LibNSBMP, libspng, libwebp, LodePNG, NanoJPEG и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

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

- `image\hexwave_change`
- `image\hexwave_create`
- `image\hexwave_init`
- `image\hexwave_shutdown`
- `image\hexwave_generate_samples`

<a id="family-utilities-arithmetic"></a>
### Целочисленные вычисления и шум

- `image\stb_div_eucl`
- `image\stb_div_floor`
- `image\stb_div_trunc`
- `image\stb_mod_eucl`
- `image\stb_mod_floor`
- `image\stb_mod_trunc`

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

- `image\spng_strerror`
- `image\stbi_failure_reason`

<a id="family-utilities-memory"></a>
### Память и завершение работы

- `image\WebPFree`
- `image\WebPMalloc`
- `image\bmp_finalise` — Завершить обработку BMP перед уничтожением объекта.
- `image\cp_free_indexed_png`
- `image\cp_free_png`
- `image\ico_finalise` — Завершить обработку ICO перед уничтожением объекта.
- `image\lodepng_info_cleanup`
- `image\lodepng_state_cleanup`
- `image\njDone`
- `image\spng_ctx_free`
- `image\stb_include_free`
- `image\stb_leakcheck_calloc`
- `image\stb_leakcheck_dumpmem`
- `image\stb_leakcheck_free`
- `image\stb_leakcheck_malloc`
- `image\stb_leakcheck_realloc`
- `image\stbi_image_free`

<a id="family-utilities-contexts"></a>
### Контексты и параметры

- `image\bmp_create` — Инициализировать объект растрового изображения перед анализом.
- `image\ico_collection_create` — Инициализировать объект значка перед анализом.
- `image\lodepng_clear_icc`
- `image\lodepng_crc32`
- `image\lodepng_info_init`
- `image\lodepng_inspect`
- `image\lodepng_set_icc`
- `image\lodepng_state_init`
- `image\njGetHeight`
- `image\njGetImage`
- `image\njGetWidth`
- `image\njInit`
- `image\spng_ctx_new`
- `image\spng_ctx_new2`
- `image\spng_get_ihdr`
- `image\spng_get_image_limits`
- `image\spng_get_offs`
- `image\spng_get_option`
- `image\spng_get_plte`
- `image\spng_get_png_buffer`
- `image\spng_get_row_info`
- `image\spng_set_crc_action`
- `image\spng_set_ihdr`
- `image\spng_set_image_limits`
- `image\spng_set_offs`
- `image\spng_set_option`
- `image\spng_set_plte`
- `image\spng_set_png_buffer`
- `image\spng_set_png_file`
- `image\spng_set_png_stream`
- `image\spng_version_string`
- `image\stb_c_lexer_get_location`
- `image\stb_c_lexer_get_token`
- `image\stb_c_lexer_init`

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

- `image\stb_include_file`
- `image\stb_include_string`
- `image\stb_include_strings`

<a id="family-utilities-info"></a>
### Формат изображения и выбор значка

- `image\ico_find` — Найти наиболее подходящий BMP в коллекции ICO.
- `image\stbi_info`
- `image\stbi_info2`
- `image\stbi_info2_from_callbacks`
- `image\stbi_info2_from_file`
- `image\stbi_info2_from_memory`
- `image\stbi_info_from_callbacks`
- `image\stbi_info_from_file`
- `image\stbi_info_from_memory`
- `image\stbi_is_16_bit`
- `image\stbi_is_16_bit_from_callbacks`
- `image\stbi_is_16_bit_from_file`
- `image\stbi_is_16_bit_from_memory`
- `image\stbi_is_hdr`
- `image\stbi_is_hdr_from_callbacks`
- `image\stbi_is_hdr_from_file`
- `image\stbi_is_hdr_from_memory`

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

- `image\strkey`

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
