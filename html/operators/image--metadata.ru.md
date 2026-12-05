# Метаданные и части файла

Метаданные и части файла — библиотеки libspng, LodePNG и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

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

- `image\lodepng_chunk_ancillary`
- `image\lodepng_chunk_append`
- `image\lodepng_chunk_check_crc`
- `image\lodepng_chunk_create`
- `image\lodepng_chunk_data`
- `image\lodepng_chunk_data_const`
- `image\lodepng_chunk_find`
- `image\lodepng_chunk_find_const`
- `image\lodepng_chunk_generate_crc`
- `image\lodepng_chunk_length`
- `image\lodepng_chunk_next`
- `image\lodepng_chunk_next_const`
- `image\lodepng_chunk_private`
- `image\lodepng_chunk_safetocopy`
- `image\lodepng_chunk_type`
- `image\lodepng_chunk_type_equals`
- `image\lodepng_inspect_chunk`
- `image\spng_get_chunk_limits`
- `image\spng_get_unknown_chunks`
- `image\spng_set_chunk_limits`
- `image\spng_set_unknown_chunks`

<a id="family-metadata-text"></a>
### Текстовые записи

- `image\lodepng_add_itext`
- `image\lodepng_add_text`
- `image\lodepng_clear_itext`
- `image\lodepng_clear_text`
- `image\lodepng_error_text`
- `image\olivec_text`
- `image\spng_get_text`
- `image\spng_set_text`

<a id="family-metadata-color"></a>
### Цветовой профиль и прозрачность

- `image\spng_get_bkgd`
- `image\spng_get_chrm`
- `image\spng_get_chrm_int`
- `image\spng_get_gama`
- `image\spng_get_gama_int`
- `image\spng_get_iccp`
- `image\spng_get_phys`
- `image\spng_get_sbit`
- `image\spng_get_splt`
- `image\spng_get_srgb`
- `image\spng_get_trns`
- `image\spng_set_bkgd`
- `image\spng_set_chrm`
- `image\spng_set_chrm_int`
- `image\spng_set_gama`
- `image\spng_set_gama_int`
- `image\spng_set_iccp`
- `image\spng_set_phys`
- `image\spng_set_sbit`
- `image\spng_set_splt`
- `image\spng_set_srgb`
- `image\spng_set_trns`

<a id="family-metadata-fields"></a>
### Остальные свойства изображения

- `image\lodepng_clear_exif`
- `image\lodepng_set_exif`
- `image\spng_get_exif`
- `image\spng_get_hist`
- `image\spng_get_time`
- `image\spng_set_exif`
- `image\spng_set_hist`
- `image\spng_set_time`

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
