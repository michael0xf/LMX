# Метаданные и части файла

Метаданные и части файла — библиотеки libspng, LodePNG и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_libspng.lm3) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_olive.lm3) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |

<a id="purpose-metadata"></a>
## Метаданные и части файла

Метаданные описывают изображение и его представление: текст, цветовой профиль, прозрачность и служебные части PNG. Операции с chunk читают или создают отдельную часть файла; декодирование пикселей выполняется отдельно.

Например, подпись PNG хранится в текстовой части, отдельно от пикселей. Найдите или создайте нужную текстовую запись, затем сохраните изображение с обновлёнными метаданными.

<a id="family-metadata-chunks"></a>
### Части PNG и контроль целостности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `chunk`, `chunks`, `n_chunks`, `type`, `length`, `chunk_size`, `data`, `cache_size`, `out`, `outsize`, `in`, `insize`, `pos`, `end` | Тип и содержимое PNG-частей, их количество, размер и границы в буфере. CRC вычисляется по данным выбранной части. |

- [`image\lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L735)
- [`image\lodepng_chunk_append`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L747)
- [`image\lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L761)
- [`image\lodepng_chunk_create`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L773)
- [`image\lodepng_chunk_data`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L789)
- [`image\lodepng_chunk_data_const`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L801)
- [`image\lodepng_chunk_find`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L813)
- [`image\lodepng_chunk_find_const`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L827)
- [`image\lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L841)
- [`image\lodepng_chunk_length`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L853)
- [`image\lodepng_chunk_next`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L865)
- [`image\lodepng_chunk_next_const`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L878)
- [`image\lodepng_chunk_private`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L891)
- [`image\lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L903)
- [`image\lodepng_chunk_type`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L915)
- [`image\lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L928)
- [`image\lodepng_inspect_chunk`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1535)
- [`image\spng_get_chunk_limits`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L787)
- [`image\spng_get_unknown_chunks`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1053)
- [`image\spng_set_chunk_limits`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1106)
- [`image\spng_set_unknown_chunks`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1400)

<a id="family-metadata-text"></a>
### Текстовые записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info`, `color` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Ключи и текстовые записи, язык и перевод ключа; у операций рисования текста — строка, шрифт, холст и положение. |

- [`image\lodepng_add_itext`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L693)
- [`image\lodepng_add_text`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L709)
- [`image\lodepng_clear_itext`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L965)
- [`image\lodepng_clear_text`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L977)
- [`image\lodepng_error_text`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1389)
- [`image\olivec_text`](../../docs/core_catalog/bindings/graphics_olive.lm3#L502)
- [`image\spng_get_text`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1013)
- [`image\spng_set_text`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1360)

<a id="family-metadata-color"></a>
### Цветовой профиль и прозрачность

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image\spng_get_bkgd`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L748)
- [`image\spng_get_chrm`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L761)
- [`image\spng_get_chrm_int`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L774)
- [`image\spng_get_gama`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L814)
- [`image\spng_get_gama_int`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L827)
- [`image\spng_get_iccp`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L853)
- [`image\spng_get_phys`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L920)
- [`image\spng_get_sbit`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L973)
- [`image\spng_get_splt`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L986)
- [`image\spng_get_srgb`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1000)
- [`image\spng_get_trns`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1040)
- [`image\spng_set_bkgd`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1067)
- [`image\spng_set_chrm`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1080)
- [`image\spng_set_chrm_int`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1093)
- [`image\spng_set_gama`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1147)
- [`image\spng_set_gama_int`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1160)
- [`image\spng_set_iccp`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1186)
- [`image\spng_set_phys`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1253)
- [`image\spng_set_sbit`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1320)
- [`image\spng_set_splt`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1333)
- [`image\spng_set_srgb`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1347)
- [`image\spng_set_trns`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1387)

<a id="family-metadata-fields"></a>
### Остальные свойства изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `hist`, `exif`, `exif_size`, `time` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image\lodepng_clear_exif`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L941)
- [`image\lodepng_set_exif`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1642)
- [`image\spng_get_exif`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L801)
- [`image\spng_get_hist`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L840)
- [`image\spng_get_time`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1027)
- [`image\spng_set_exif`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1134)
- [`image\spng_set_hist`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1173)
- [`image\spng_set_time`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1374)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
