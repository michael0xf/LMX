# Метаданные и части файла

Метаданные и части файла — библиотеки libspng, LodePNG и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L82815) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L87221) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L89024) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |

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

- [`image\lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L100913)
- [`image\lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L100914)
- [`image\lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L100915)
- [`image\lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L100916)
- [`image\lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L100917)
- [`image\lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L100918)
- [`image\lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L100919)
- [`image\lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L100920)
- [`image\lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L100921)
- [`image\lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L100922)
- [`image\lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L100923)
- [`image\lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L100924)
- [`image\lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L100925)
- [`image\lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L100926)
- [`image\lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L100927)
- [`image\lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L100928)
- [`image\lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L100971)
- [`image\spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L101057)
- [`image\spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L101077)
- [`image\spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L101081)
- [`image\spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L101103)

<a id="family-metadata-text"></a>
### Текстовые записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info`, `color` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Ключи и текстовые записи, язык и перевод ключа; у операций рисования текста — строка, шрифт, холст и положение. |

- [`image\lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L100910)
- [`image\lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L100911)
- [`image\lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L100931)
- [`image\lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L100932)
- [`image\lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L100960)
- [`image\olivec_text`](../../docs/core_catalog/bindings/image.lm2#L101032)
- [`image\spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L101074)
- [`image\spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L101100)

<a id="family-metadata-color"></a>
### Цветовой профиль и прозрачность

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image\spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L101054)
- [`image\spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L101055)
- [`image\spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L101056)
- [`image\spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L101059)
- [`image\spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L101060)
- [`image\spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L101062)
- [`image\spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L101067)
- [`image\spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L101071)
- [`image\spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L101072)
- [`image\spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L101073)
- [`image\spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L101076)
- [`image\spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L101078)
- [`image\spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L101079)
- [`image\spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L101080)
- [`image\spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L101084)
- [`image\spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L101085)
- [`image\spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L101087)
- [`image\spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L101092)
- [`image\spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L101097)
- [`image\spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L101098)
- [`image\spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L101099)
- [`image\spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L101102)

<a id="family-metadata-fields"></a>
### Остальные свойства изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `hist`, `exif`, `exif_size`, `time` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image\lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L100929)
- [`image\lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L100979)
- [`image\spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L101058)
- [`image\spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L101061)
- [`image\spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L101075)
- [`image\spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L101083)
- [`image\spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L101086)
- [`image\spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L101101)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
