# Изображения в HDF5

Изображения в HDF5 — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Группа: `image\hdf5`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | [Каталог](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx) |

## Содержание

- [Чтение и создание изображений](#purpose-images)
- [Палитры](#purpose-palettes)

<a id="purpose-images"></a>
## Чтение и создание изображений

- [`image\hdf5\H5IMget_image_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L772) — Получить сведения об изображении dset_name в файле или группе loc_id.
- [`image\hdf5\H5IMis_image`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L776) — Проверить, является ли набор dset_name в файле или группе loc_id изображением по спецификации HDF5 Image and Palette.
- [`image\hdf5\H5IMmake_image_24bit`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L779) — Создать и записать 24-битное изображение dset_name в файле или группе loc_id.
- [`image\hdf5\H5IMmake_image_8bit`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L780) — Создать и записать 8-битное изображение dset_name в файле или группе loc_id.
- [`image\hdf5\H5IMread_image`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L782) — Прочитать изображение dset_name из файла или группы loc_id.

<a id="purpose-palettes"></a>
## Палитры

- [`image\hdf5\H5IMget_npalettes`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L773) — Получить число палитр, связанных с изображением image_name.
- [`image\hdf5\H5IMget_palette`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L774) — Получить палитру изображения image_name по индексу pal_number, считая от нуля.
- [`image\hdf5\H5IMget_palette_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L775) — Получить размеры палитры изображения image_name по индексу pal_number, считая от нуля.
- [`image\hdf5\H5IMis_palette`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L777) — Проверить, является ли набор dset_name в файле или группе loc_id палитрой по спецификации HDF5 Image and Palette.
- [`image\hdf5\H5IMlink_palette`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L778) — Прикрепить палитру pal_name к изображению image_name.
- [`image\hdf5\H5IMmake_palette`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L781) — Создать и записать палитру pal_name.
- [`image\hdf5\H5IMunlink_palette`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L783) — Отсоединить палитру от изображения image_name.

[Все группы операторов](../operators.ru.md)
