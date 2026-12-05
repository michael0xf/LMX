# Метаданные и части файла

Метаданные и части файла — библиотеки libspng, LodePNG и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L74427) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L78414) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L80035) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |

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

- [`image\lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L78817)
- [`image\lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L79023)
- [`image\lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L78822)
- [`image\lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L78662)
- [`image\lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L78827)
- [`image\lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L78832)
- [`image\lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L78446)
- [`image\lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L78451)
- [`image\lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L78837)
- [`image\lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L78842)
- [`image\lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L78863)
- [`image\lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L78868)
- [`image\lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L78847)
- [`image\lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L78852)
- [`image\lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L78421)
- [`image\lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L78879)
- [`image\lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L78778)
- [`image\spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L74793)
- [`image\spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L74805)
- [`image\spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L74665)
- [`image\spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L74628)

<a id="family-metadata-text"></a>
### Текстовые записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info`, `color` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Ключи и текстовые записи, язык и перевод ключа; у операций рисования текста — строка, шрифт, холст и положение. |

- [`image\lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L78999)
- [`image\lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L79011)
- [`image\lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L78925)
- [`image\lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L78930)
- [`image\lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L79114)
- [`image\olivec_text`](../../docs/core_catalog/bindings/image.lm2#L80321)
- [`image\spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L75024)
- [`image\spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L74652)

<a id="family-metadata-color"></a>
### Цветовой профиль и прозрачность

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image\spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L74744)
- [`image\spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L74760)
- [`image\spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L74776)
- [`image\spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L74854)
- [`image\spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L74843)
- [`image\spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L74881)
- [`image\spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L74941)
- [`image\spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L74995)
- [`image\spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L75012)
- [`image\spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L74973)
- [`image\spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L75051)
- [`image\spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L74749)
- [`image\spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L74765)
- [`image\spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L74781)
- [`image\spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L74455)
- [`image\spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L74677)
- [`image\spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L74886)
- [`image\spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L74946)
- [`image\spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L75000)
- [`image\spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L74640)
- [`image\spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L74702)
- [`image\spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L75056)

<a id="family-metadata-fields"></a>
### Остальные свойства изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `hist`, `exif`, `exif_size`, `time` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image\lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L78915)
- [`image\lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L78689)
- [`image\spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L74816)
- [`image\spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L74865)
- [`image\spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L75035)
- [`image\spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L74821)
- [`image\spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L74870)
- [`image\spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L75040)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
